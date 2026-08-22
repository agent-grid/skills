#!/usr/bin/env python3

import argparse
from pathlib import Path


HEADING = "## Screenshots"
BEGIN_MARKER = "<!-- pr-screenshots:begin -->"
END_MARKER = "<!-- pr-screenshots:end -->"


def update_body(body: str, screenshot_content: str) -> str:
    normalized_body = normalize_text(body)
    marker_block = render_marker_block(screenshot_content)
    begin_count = normalized_body.count(BEGIN_MARKER)
    end_count = normalized_body.count(END_MARKER)

    if begin_count or end_count:
        validate_markers(normalized_body, begin_count, end_count)
        return replace_marked_block(normalized_body, marker_block)

    return replace_unmarked_section(normalized_body, marker_block)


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
    content = screenshot_content.strip()

    if HEADING in content or BEGIN_MARKER in content or END_MARKER in content:
        raise ValueError("screenshot content must not contain the heading or marker comments")

    return f"{BEGIN_MARKER}\n{content}\n{END_MARKER}"


def validate_markers(body: str, begin_count: int, end_count: int) -> None:
    if begin_count != 1 or end_count != 1:
        raise ValueError("pull request body must contain exactly one complete screenshot marker pair")

    if body.index(BEGIN_MARKER) > body.index(END_MARKER):
        raise ValueError("screenshot markers are out of order")


def replace_marked_block(body: str, marker_block: str) -> str:
    before, marked_and_after = body.split(BEGIN_MARKER, 1)
    _, after = marked_and_after.split(END_MARKER, 1)
    return normalize_text(before.rstrip() + "\n" + marker_block + after)


def replace_unmarked_section(body: str, marker_block: str) -> str:
    lines = body.splitlines()
    heading_indexes = [index for index, line in enumerate(lines) if line.strip() == HEADING]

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
        stripped_line = lines[index].lstrip()

        if stripped_line.startswith("## ") or stripped_line.startswith("<details"):
            return index

    return len(lines)


if __name__ == "__main__":
    main()
