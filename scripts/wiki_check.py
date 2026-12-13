#!/usr/bin/env python3
"""Audit a Fate Condensed campaign vault for formatting, frontmatter, and wikilink issues.

Usage: wiki_check.py --campaign NAME [--read-only]

Style comes from the campaign profile:
  "tagline"     : line 1 is the tag line, line 3 is the single H1 (Riftrunners).
  "frontmatter" : a YAML block with the keys in "frontmatter_keys" (Lorathia).
Both styles check bullets, headings, trailing whitespace, blank-line rules,
and that every [[wikilink]] resolves to a note in the vault.
Read-only: this script reports and never edits files.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys

CAMPAIGN_DIR = pathlib.Path(__file__).resolve().parent.parent / "campaigns"
SKIP_DIRS = {"Assets", "Templates", "templates"}  # Templates hold placeholders, not finished notes.


def has_frontmatter(lines: list[str], keys: list[str]) -> list[str]:
    if not lines or lines[0].strip() != "---":
        return ["missing YAML frontmatter block"]
    try:
        end = lines[1:].index("---") + 1
    except ValueError:
        return ["frontmatter block is not closed"]
    block = "\n".join(lines[1:end])
    return [f"frontmatter missing '{k}'" for k in keys if not re.search(rf"^{k}\s*:", block, re.M)]


def audit_file(path: pathlib.Path, valid_stems: set[str], profile: dict) -> list[str]:
    issues: list[str] = []
    raw = path.read_text(encoding="utf-8")
    rel = path
    if not raw.endswith("\n") or raw.endswith("\n\n"):
        issues.append(f"{rel}: file must end with a single newline")
    if "\n\n\n" in raw:
        issues.append(f"{rel}: consecutive blank lines (3+ newlines)")

    lines = raw.splitlines()
    if not lines:
        return [f"{rel}: file is empty"]

    if profile["style"] == "tagline":
        tag = profile["tag_line"]
        if not lines[0].startswith(tag):
            issues.append(f"{rel}:1: missing '{tag}' tag line")
        if len(lines) < 3 or lines[1] != "" or not re.match(r"^# [^#]", lines[2]):
            issues.append(f"{rel}:3: expected blank line on line 2 and single H1 on line 3")
    else:
        issues += [f"{rel}: {m}" for m in has_frontmatter(lines, profile["frontmatter_keys"])]

    in_fence = False
    h1_lines: list[int] = []
    for idx, line in enumerate(lines):
        lineno = idx + 1
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if line != line.rstrip():
            issues.append(f"{rel}:{lineno}: trailing whitespace")
        if in_fence:
            continue
        if re.match(r"^# [^#]", line):
            h1_lines.append(lineno)
        if re.match(r"^\s*- ", line):
            issues.append(f"{rel}:{lineno}: use '*' instead of '-' for bullets")
        if re.search(r"(^|\s)_[^_]+_(\s|$|[.,:;!?])", line):
            issues.append(f"{rel}:{lineno}: use '*italic*' instead of '_italic_'")
        if re.match(r"^#{1,6}(\s.*)?$", line):
            if line.strip().rstrip("#").strip() == "":
                issues.append(f"{rel}:{lineno}: empty heading")
            elif idx + 1 < len(lines) and lines[idx + 1] != "":
                issues.append(f"{rel}:{lineno}: heading not followed by blank line")
        is_list = bool(re.match(r"^\s*([*]|\d+\.) ", line))
        prev_list = idx > 0 and bool(re.match(r"^\s*([*]|\d+\.) ", lines[idx - 1]))
        prev_quote = idx > 0 and lines[idx - 1].startswith(">")
        if is_list and idx > 0 and lines[idx - 1] != "" and not prev_list and not prev_quote:
            issues.append(f"{rel}:{lineno}: list missing preceding blank line")
        for match in re.finditer(r"\[\[([^\]]+)\]\]", line):
            target = match.group(1).split("|")[0].split("#")[0].strip()
            if target and target not in valid_stems:
                issues.append(f"{rel}:{lineno}: unresolved wikilink [[{match.group(1)}]]")

    if len(h1_lines) != 1:
        issues.append(f"{rel}: expected exactly 1 H1, found at lines {h1_lines}")
    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit a Fate Condensed campaign vault.")
    parser.add_argument("--campaign", required=True, help="Campaign profile name (see campaigns/).")
    parser.add_argument("--read-only", action="store_true", help="Accepted for clarity; this script never edits.")
    args = parser.parse_args()

    profile_path = CAMPAIGN_DIR / f"{args.campaign}.json"
    if not profile_path.exists():
        sys.exit(f"Unknown campaign '{args.campaign}'.")
    profile = json.loads(profile_path.read_text(encoding="utf-8"))
    root = pathlib.Path(profile["vault"])

    md_files = sorted(
        p for p in root.rglob("*.md")
        if not any(part.startswith(".") or part in SKIP_DIRS for part in p.relative_to(root).parts)
    )
    valid_stems = {p.stem for p in root.rglob("*.md")}

    issues: list[str] = []
    for md in md_files:
        issues += [i.replace(str(md), str(md.relative_to(root))) for i in audit_file(md, valid_stems, profile)]

    print(f"Checked {len(md_files)} Markdown files in {profile['name']}.")
    if issues:
        print("Issues found:")
        for issue in issues:
            print(f" - {issue}")
        return 1
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
