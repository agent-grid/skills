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

    def test_appends_section_when_heading_is_absent(self) -> None:
        updated = MODULE.update_body("## Why\n\nReason.\n", "evidence")

        self.assertIn(MODULE.HEADING, updated)
        self.assertIn("evidence", updated)

    def test_rejects_malformed_markers(self) -> None:
        with self.assertRaisesRegex(ValueError, "exactly one complete"):
            MODULE.update_body(f"## Screenshots\n\n{MODULE.BEGIN_MARKER}\n", "evidence")


if __name__ == "__main__":
    unittest.main()
