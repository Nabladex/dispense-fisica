#!/usr/bin/env python3
"""
Idempotent, purely structural/typographic formatter for statmech/lezioni/*.tex.

Adapted from qft2/scripts/format_layout.py.
Guarantees:
- ZERO content alteration: never modifies, removes, or rewrites any word or formula.
- Never modifies any character inside verbatim blocks (verified via SHA-256).
- Detaches inline \\begin{verbatim} onto its own line with clean surrounding blank lines
  (required by fvextra/tcolorbox).
- Normalizes blank lines around \\section / \\subsection / \\subsubsection / \\paragraph
  and collapses excessive consecutive blank lines.
- Wraps ONLY unambiguously standalone single-paragraph Theorem/Definition/Observation/Example
  blocks into matching tcolorbox environments (leaves multi-paragraph or math-continuing
  statements intact).
- Inserts clean paragraph breaks inside very long plain-prose walls of text (>850 chars)
  strictly at safe sentence boundaries outside math mode and braces.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

LEZIONI_DIR = Path("/home/antigravity/Nabladex/dispense-fisica/statmech/lezioni")

BOX_ENVS = {
    "teorema": "teorema",
    "definizione": "definizione",
    "osservazione": "osservazione",
    "esempio": "esempio",
}

BOX_PATTERN = re.compile(
    r"^\\textbf\{(Teorema|Definizione|Osservazione|Esempio)([^}]*)\}\s*:?\s+(.+)$",
    re.IGNORECASE,
)

HEADING_RE = re.compile(r"^\\(?:(?:sub)*section|paragraph)\*?\{.+\}\s*$")
BEGIN_ENV_RE = re.compile(r"\\begin\{([^}]+)\}")
END_ENV_RE = re.compile(r"\\end\{([^}]+)\}")
VERBATIM_BLOCK_RE = re.compile(r"\\begin\{verbatim\}.*?\\end\{verbatim\}", flags=re.DOTALL)

LONG_PARA_THRESHOLD = 850
MIN_SPLIT_CHUNK = 250


def extract_verbatim_hashes(text: str) -> list[str]:
    return [
        hashlib.sha256(block.encode("utf-8")).hexdigest()
        for block in VERBATIM_BLOCK_RE.findall(text)
    ]


def find_safe_sentence_splits(line: str) -> list[int]:
    """
    Return character indices of spaces after sentence-ending punctuation (., ?, !)
    that lie strictly outside $...$, $$...$$, \\(...\\), \\[...\\], and {...} braces,
    followed by a new sentence start (uppercase letter or \\textbf{).
    """
    splits: list[int] = []
    in_math = False
    math_delim = ""
    brace_depth = 0
    i = 0
    n = len(line)

    while i < n:
        ch = line[i]
        if ch == "\\" and i + 1 < n:
            nxt2 = line[i + 1]
            if nxt2 == "(" and not in_math:
                in_math = True
                math_delim = "\\)"
                i += 2
                continue
            if nxt2 == ")" and in_math and math_delim == "\\)":
                in_math = False
                math_delim = ""
                i += 2
                continue
            if nxt2 == "[" and not in_math:
                in_math = True
                math_delim = "\\]"
                i += 2
                continue
            if nxt2 == "]" and in_math and math_delim == "\\]":
                in_math = False
                math_delim = ""
                i += 2
                continue
            if nxt2 in ("$", "{", "}", "%", "\\"):
                i += 2
                continue
        if ch == "$":
            if not in_math:
                if i + 1 < n and line[i + 1] == "$":
                    in_math = True
                    math_delim = "$$"
                    i += 2
                    continue
                in_math = True
                math_delim = "$"
                i += 1
                continue
            else:
                if math_delim == "$$" and i + 1 < n and line[i + 1] == "$":
                    in_math = False
                    math_delim = ""
                    i += 2
                    continue
                elif math_delim == "$":
                    in_math = False
                    math_delim = ""
                    i += 1
                    continue
        elif not in_math:
            if ch == "{":
                brace_depth += 1
            elif ch == "}" and brace_depth > 0:
                brace_depth -= 1
            elif ch in ".?!" and brace_depth == 0 and i + 2 < n and line[i + 1] == " ":
                prefix = line[max(0, i - 6) : i + 1].lower()
                if not re.search(r"\b(?:es|pag|pagg|fig|sez|cap|vs|ecc|cioè|prof|dr|n)\.$", prefix):
                    nxt = line[i + 2 :]
                    if re.match(r"^(?:[A-ZÀÈÉÌÒÓÙ]|\\textbf\{)", nxt):
                        splits.append(i + 1)
        i += 1

    return splits


def split_long_paragraph(line: str) -> tuple[list[str], int]:
    """
    Recursively split a plain-prose paragraph longer than LONG_PARA_THRESHOLD
    at the safest sentence boundary closest to its midpoint.
    """
    if len(line) <= LONG_PARA_THRESHOLD:
        return [line], 0

    candidates = [
        idx
        for idx in find_safe_sentence_splits(line)
        if idx >= MIN_SPLIT_CHUNK and (len(line) - idx - 1) >= MIN_SPLIT_CHUNK
    ]
    if not candidates:
        return [line], 0

    mid = len(line) / 2.0
    best = min(candidates, key=lambda idx: abs(idx - mid))
    left = line[:best]
    right = line[best + 1 :]

    left_parts, left_splits = split_long_paragraph(left)
    right_parts, right_splits = split_long_paragraph(right)
    return left_parts + right_parts, 1 + left_splits + right_splits


def format_tex_content(text: str) -> tuple[str, dict[str, int]]:
    stats = {
        "inline_verbatim_detached": 0,
        "heading_spacing_fixed": 0,
        "blank_lines_collapsed": 0,
        "tcolorbox_wrapped": 0,
        "long_paragraphs_split": 0,
    }

    # Step 1: Detach inline \begin{verbatim} and \end{verbatim} without touching verbatim interiors
    raw_lines = text.splitlines()
    expanded_lines: list[str] = []
    in_verb = False

    for line in raw_lines:
        if not in_verb:
            if "\\begin{verbatim}" in line:
                idx = line.index("\\begin{verbatim}")
                before = line[:idx].rstrip()
                after = line[idx + len("\\begin{verbatim}") :]
                if before:
                    expanded_lines.append(before)
                    expanded_lines.append("")
                    stats["inline_verbatim_detached"] += 1
                expanded_lines.append("\\begin{verbatim}")
                in_verb = True
                if after:
                    if "\\end{verbatim}" in after:
                        eidx = after.index("\\end{verbatim}")
                        expanded_lines.append(after[:eidx])
                        expanded_lines.append("\\end{verbatim}")
                        in_verb = False
                        rest = after[eidx + len("\\end{verbatim}") :].strip()
                        if rest:
                            expanded_lines.append("")
                            expanded_lines.append(rest)
                    else:
                        expanded_lines.append(after)
                continue
            expanded_lines.append(line.rstrip())
        else:
            if "\\end{verbatim}" in line:
                eidx = line.index("\\end{verbatim}")
                before = line[:eidx]
                after = line[eidx + len("\\end{verbatim}") :].strip()
                if before:
                    expanded_lines.append(before)
                expanded_lines.append("\\end{verbatim}")
                in_verb = False
                if after:
                    expanded_lines.append("")
                    expanded_lines.append(after)
                continue
            # Strictly preserve verbatim interior lines
            expanded_lines.append(line)

    # Step 2: Structural passes outside verbatim
    out_lines: list[str] = []
    in_verb = False
    env_stack: list[str] = []

    for i, line in enumerate(expanded_lines):
        if line == "\\begin{verbatim}":
            if out_lines and out_lines[-1] != "":
                out_lines.append("")
            out_lines.append(line)
            in_verb = True
            continue
        if in_verb:
            out_lines.append(line)
            if line == "\\end{verbatim}":
                in_verb = False
                if i + 1 < len(expanded_lines) and expanded_lines[i + 1].strip() != "":
                    out_lines.append("")
            continue

        stripped = line.strip()

        begins = BEGIN_ENV_RE.findall(stripped)
        ends = END_ENV_RE.findall(stripped)

        # Collapse consecutive blank lines
        if stripped == "":
            if out_lines and out_lines[-1] == "":
                stats["blank_lines_collapsed"] += 1
                continue
            if not out_lines:
                continue
            out_lines.append("")
            continue

        # Ensure blank line before and after headings
        if HEADING_RE.match(stripped):
            if out_lines and out_lines[-1] != "":
                out_lines.append("")
                stats["heading_spacing_fixed"] += 1
            out_lines.append(stripped)
            if i + 1 < len(expanded_lines) and expanded_lines[i + 1].strip() != "":
                out_lines.append("")
                if not HEADING_RE.match(expanded_lines[i + 1].strip()):
                    stats["heading_spacing_fixed"] += 1
            continue

        # Check strict tcolorbox wrapping only at top level and only for complete standalone sentences
        if not env_stack and not begins and not ends:
            m_box = BOX_PATTERN.match(stripped)
            if m_box and not stripped.endswith((":", ":}")):
                kind = m_box.group(1).lower()
                env_name = BOX_ENVS[kind]
                if out_lines and out_lines[-1] != "":
                    out_lines.append("")
                out_lines.append(f"\\begin{{{env_name}}}")
                out_lines.append(stripped)
                out_lines.append(f"\\end{{{env_name}}}")
                out_lines.append("")
                stats["tcolorbox_wrapped"] += 1
                continue

        # Split very long plain-prose walls of text at top level
        if (
            not env_stack
            and not begins
            and not ends
            and not stripped.startswith("\\")
            and len(stripped) > LONG_PARA_THRESHOLD
        ):
            parts, n_splits = split_long_paragraph(stripped)
            if n_splits > 0:
                stats["long_paragraphs_split"] += n_splits
                for j, part in enumerate(parts):
                    if j > 0:
                        out_lines.append("")
                    out_lines.append(part)
                continue

        out_lines.append(line)

        for b in begins:
            env_stack.append(b)
        for e in ends:
            if env_stack and env_stack[-1] == e:
                env_stack.pop()

    # Remove trailing blank lines and guarantee a single newline at EOF
    while out_lines and out_lines[-1] == "":
        out_lines.pop()

    result = "\n".join(out_lines) + "\n"
    return result, stats


def verify_zero_content_loss(before: str, after: str) -> bool:
    """Verify exact character-by-character identity modulo whitespace (and optional box tags)."""
    norm_before = re.sub(r"\s+", "", before)
    after_no_boxes = re.sub(
        r"\\(?:begin|end)\{(?:definizione|teorema|osservazione|esempio)\}",
        "",
        after,
    )
    norm_after = re.sub(r"\s+", "", after_no_boxes)
    return norm_before == norm_after


def main() -> None:
    parser = argparse.ArgumentParser(description="Idempotent structural formatter for statmech/lezioni/*.tex")
    parser.add_argument("--dry-run", action="store_true", help="Do not write changes to disk")
    parser.add_argument("--check", action="store_true", help="Exit with code 1 if any file would be modified")
    args = parser.parse_args()

    dry_run = args.dry_run or args.check

    totals: dict[str, object] = {
        "files_processed": 0,
        "files_modified": 0,
        "inline_verbatim_detached": 0,
        "heading_spacing_fixed": 0,
        "blank_lines_collapsed": 0,
        "tcolorbox_wrapped": 0,
        "long_paragraphs_split": 0,
        "verbatim_blocks_verified": 0,
        "content_integrity_failures": 0,
        "modified_files": [],
    }

    for path in sorted(LEZIONI_DIR.glob("*.tex")):
        totals["files_processed"] = int(totals["files_processed"]) + 1
        before = path.read_text(encoding="utf-8")
        before_verb_hashes = extract_verbatim_hashes(before)

        after, stats = format_tex_content(before)
        after_verb_hashes = extract_verbatim_hashes(after)

        if before_verb_hashes != after_verb_hashes:
            raise RuntimeError(f"Verbatim SHA-256 mismatch on {path.name}!")
        totals["verbatim_blocks_verified"] = int(totals["verbatim_blocks_verified"]) + len(before_verb_hashes)

        if not verify_zero_content_loss(before, after):
            totals["content_integrity_failures"] = int(totals["content_integrity_failures"]) + 1
            raise RuntimeError(f"Content integrity check failed on {path.name}!")

        if after != before:
            totals["files_modified"] = int(totals["files_modified"]) + 1
            modified_list = totals["modified_files"]
            assert isinstance(modified_list, list)
            modified_list.append(path.name)
            for k, v in stats.items():
                totals[k] = int(totals[k]) + v
            if not dry_run:
                path.write_text(after, encoding="utf-8")

    print(json.dumps(totals, indent=2))
    if args.check and int(totals["files_modified"]) > 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
