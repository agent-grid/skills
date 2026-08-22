#!/usr/bin/env python3

import argparse
import re
from pathlib import Path
from typing import Optional


HEADING = "## Screenshots"
BEGIN_MARKER = "<!-- pr-screenshots:begin -->"
END_MARKER = "<!-- pr-screenshots:end -->"
LEGACY_BEGIN_MARKER = "<!-- agq-screenshots:begin -->"
LEGACY_END_MARKER = "<!-- agq-screenshots:end -->"


def update_body(body: str, screenshot_content: str) -> str:
    marker_block = render_marker_block(screenshot_content)
    marker_pair = find_marker_pair(body)

    if marker_pair:
        return replace_marked_block(body, marker_block, *marker_pair)

    return replace_unmarked_section(body, marker_block)


def main() -> None:
    parser = argparse.ArgumentParser(description="Update only the Screenshots block in a pull request body")
    parser.add_argument("--body", required=True, type=Path)
    parser.add_argument("--screenshots", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    body = args.body.read_text()
    screenshot_content = args.screenshots.read_text()
    updated_body = update_body(body, screenshot_content)

    args.output.write_text(updated_body)


def normalize_text(value: str) -> str:
    return value.rstrip() + "\n"


def render_marker_block(screenshot_content: str) -> str:
    content = screenshot_content.strip("\r\n")
    marker_comments = (
        BEGIN_MARKER,
        END_MARKER,
        LEGACY_BEGIN_MARKER,
        LEGACY_END_MARKER,
    )
    contains_h2 = any(re.match(r"^##\s", line) for line in content.splitlines())

    if contains_h2 or any(marker in content for marker in marker_comments):
        raise ValueError("screenshot content must not contain a flush-left H2 or marker comments")

    return f"{BEGIN_MARKER}\n{content}\n{END_MARKER}"


def find_marker_pair(body: str) -> Optional[tuple[str, str]]:
    canonical_counts = (body.count(BEGIN_MARKER), body.count(END_MARKER))
    legacy_counts = (body.count(LEGACY_BEGIN_MARKER), body.count(LEGACY_END_MARKER))
    has_canonical_marker = any(canonical_counts)
    has_legacy_marker = any(legacy_counts)

    if has_canonical_marker and has_legacy_marker:
        raise ValueError("pull request body must not mix canonical and legacy screenshot markers")

    if has_canonical_marker:
        validate_marker_pair(body, BEGIN_MARKER, END_MARKER, canonical_counts)
        return BEGIN_MARKER, END_MARKER

    if has_legacy_marker:
        validate_marker_pair(body, LEGACY_BEGIN_MARKER, LEGACY_END_MARKER, legacy_counts)
        return LEGACY_BEGIN_MARKER, LEGACY_END_MARKER

    return None


def validate_marker_pair(body: str, begin_marker: str, end_marker: str, counts: tuple[int, int]) -> None:
    if counts != (1, 1):
        raise ValueError("pull request body must contain exactly one complete screenshot marker pair")

    if body.index(begin_marker) > body.index(end_marker):
        raise ValueError("screenshot markers are out of order")


def replace_marked_block(body: str, marker_block: str, begin_marker: str, end_marker: str) -> str:
    begin_index = body.index(begin_marker)
    end_index = body.index(end_marker, begin_index) + len(end_marker)
    return body[:begin_index] + marker_block + body[end_index:]


def replace_unmarked_section(body: str, marker_block: str) -> str:
    lines = body.splitlines()
    heading_indexes = [index for index, line in enumerate(lines) if line == HEADING]

    if len(heading_indexes) > 1:
        raise ValueError("pull request body contains more than one Screenshots heading")

    rendered_section = [HEADING, "", marker_block]

    if not heading_indexes:
        return normalize_text("\n".join(lines + ["", *rendered_section]))

    heading_index = heading_indexes[0]
    boundary_index = find_section_boundary(lines, heading_index + 1)
    updated_lines = lines[:heading_index] + rendered_section + [""] + lines[boundary_index:]
    return normalize_text("\n".join(updated_lines))


def find_section_boundary(lines: list[str], start_index: int) -> int:
    for index in range(start_index, len(lines)):
        if lines[index].startswith("## ") or lines[index].startswith("<details"):
            return index

    return len(lines)


if __name__ == "__main__":
    main()
