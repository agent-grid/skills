import importlib.util
import unittest
from pathlib import Path


SCRIPT_PATH = Path(__file__).parents[1] / "skills" / "pr-screenshots" / "scripts" / "update_pr_body.py"
SPEC = importlib.util.spec_from_file_location("update_pr_body", SCRIPT_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader
SPEC.loader.exec_module(MODULE)


class UpdatePrBodyTest(unittest.TestCase):
    def test_replaces_unmarked_section_and_preserves_details(self) -> None:
        body = """## Why

Reason.

## Screenshots

N/A

<details>
<summary>Test plan</summary>

## Nested heading
</details>
"""

        updated = MODULE.update_body(body, "| Before | After |\n|---|---|\n| a | b |")

        self.assertNotIn("N/A", updated)
        self.assertIn("<summary>Test plan</summary>", updated)
        self.assertIn("## Nested heading", updated)
        self.assertEqual(updated.count(MODULE.BEGIN_MARKER), 1)
        self.assertEqual(updated.count(MODULE.END_MARKER), 1)

    def test_refreshes_only_marked_content(self) -> None:
        body = f"""## Why

Reason.

## Screenshots

{MODULE.BEGIN_MARKER}
old
{MODULE.END_MARKER}

<details>keep me</details>
"""

        updated = MODULE.update_body(body, "new")

        self.assertNotIn("old", updated)
        self.assertIn("new", updated)
        self.assertIn("<details>keep me</details>", updated)

    def test_initial_insertion_is_byte_idempotent_on_refresh(self) -> None:
        body = "## Why\n\nReason.\n\n## Screenshots\n\nN/A\n\n<details>keep me</details>\n"

        inserted = MODULE.update_body(body, "new")
        refreshed = MODULE.update_body(inserted, "new")

        self.assertEqual(refreshed, inserted)

    def test_migrates_legacy_markers_and_preserves_surrounding_content(self) -> None:
        body = f"""## Why

Reason.

## Screenshots

{MODULE.LEGACY_BEGIN_MARKER}
old
{MODULE.LEGACY_END_MARKER}

Capture note after markers.

<details><summary>Test plan</summary>keep</details>
<details><summary>Implementation notes</summary>keep</details>
"""

        updated = MODULE.update_body(body, "new")

        self.assertNotIn("old", updated)
        self.assertNotIn("agq-screenshots", updated)
        self.assertEqual(updated.count(MODULE.BEGIN_MARKER), 1)
        self.assertEqual(updated.count(MODULE.END_MARKER), 1)
        self.assertIn("Capture note after markers.", updated)
        self.assertIn("<summary>Test plan</summary>", updated)
        self.assertIn("<summary>Implementation notes</summary>", updated)

    def test_rejects_mixed_marker_schemes(self) -> None:
        body = f"{MODULE.BEGIN_MARKER}\nold\n{MODULE.LEGACY_END_MARKER}\n"

        with self.assertRaisesRegex(ValueError, "must not mix"):
            MODULE.update_body(body, "evidence")

    def test_rejects_duplicate_legacy_markers(self) -> None:
        body = (
            f"{MODULE.LEGACY_BEGIN_MARKER}\nold\n{MODULE.LEGACY_END_MARKER}\n"
            f"{MODULE.LEGACY_BEGIN_MARKER}\nother\n{MODULE.LEGACY_END_MARKER}\n"
        )

        with self.assertRaisesRegex(ValueError, "exactly one complete"):
            MODULE.update_body(body, "evidence")

    def test_appends_section_when_heading_is_absent(self) -> None:
        updated = MODULE.update_body("## Why\n\nReason.\n", "evidence")

        self.assertIn(MODULE.HEADING, updated)
        self.assertIn("evidence", updated)

    def test_rejects_malformed_markers(self) -> None:
        with self.assertRaisesRegex(ValueError, "exactly one complete"):
            MODULE.update_body(f"## Screenshots\n\n{MODULE.BEGIN_MARKER}\n", "evidence")

    def test_rejects_flush_left_h2_in_screenshot_content(self) -> None:
        with self.assertRaisesRegex(ValueError, "flush-left H2"):
            MODULE.update_body("## Screenshots\n\nN/A\n", "## Before\n\nevidence")

    def test_allows_indented_h2_in_screenshot_content(self) -> None:
        updated = MODULE.update_body("## Screenshots\n\nN/A\n", "  ## Literal text")

        self.assertIn("  ## Literal text", updated)

    def test_only_flush_left_details_ends_unmarked_section(self) -> None:
        body = "## Screenshots\n\nold\n\n  <details>nested literal</details>\n\n<details>keep</details>\n"

        updated = MODULE.update_body(body, "new")

        self.assertNotIn("nested literal", updated)
        self.assertIn("<details>keep</details>", updated)


if __name__ == "__main__":
    unittest.main()
