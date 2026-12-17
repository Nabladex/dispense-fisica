#!/usr/bin/env python3
"""
Deterministic, idempotent LaTeX syntactic sanitizer for statmech/lezioni/*.tex.

- Protects all \\begin{verbatim}...\\end{verbatim} blocks and verifies
  byte-for-byte SHA-256 identity before and after sanitization.
- Fixes ONLY objective, deterministic LaTeX syntax errors (outside verbatim
  and comments), without altering prose, notation, or scientific content.
- Supports --check (dry-run) and default apply mode.
- Inventories verbatim blocks, residual Unicode characters, and any
  ambiguous syntax issues for statmech/audit_report.md.
"""

import argparse
import hashlib
import json
import re
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

REPO_ROOT = Path("/home/antigravity/Nabladex/dispense-fisica")
LEZIONI_DIR = REPO_ROOT / "statmech" / "lezioni"

MATH_ENVS = {
    "equation", "equation*", "align", "align*", "gather", "gather*",
    "multline", "multline*", "eqnarray", "eqnarray*", "flalign", "flalign*",
    "alignat", "alignat*",
}
TABULAR_ENVS = {"tabular", "tabular*", "longtable", "array", "tabularx"}

VALID_DELIM_RE = (
    r"(?:[\(\)\[\]|./]|\\[\{\}|]|"
    r"\\(?:langle|rangle|lfloor|rfloor|lceil|rceil|backslash|"
    r"uparrow|downarrow|updownarrow|Uparrow|Downarrow|Updownarrow))"
)

UNICODE_MATH_MAP = {
    "α": r"\alpha", "β": r"\beta", "γ": r"\gamma", "δ": r"\delta",
    "ε": r"\varepsilon", "ζ": r"\zeta", "η": r"\eta", "θ": r"\theta",
    "ι": r"\iota", "κ": r"\kappa", "λ": r"\lambda", "μ": r"\mu",
    "ν": r"\nu", "ξ": r"\xi", "π": r"\pi", "ρ": r"\rho",
    "σ": r"\sigma", "τ": r"\tau", "υ": r"\upsilon", "φ": r"\varphi",
    "χ": r"\chi", "ψ": r"\psi", "ω": r"\omega",
    "Γ": r"\Gamma", "Δ": r"\Delta", "Θ": r"\Theta", "Λ": r"\Lambda",
    "Ξ": r"\Xi", "Π": r"\Pi", "Σ": r"\Sigma", "Υ": r"\Upsilon",
    "Φ": r"\Phi", "Ψ": r"\Psi", "Ω": r"\Omega",
    "→": r"\to", "←": r"\leftarrow", "↔": r"\leftrightarrow",
    "⇒": r"\Rightarrow", "⇐": r"\Leftarrow", "⇔": r"\Leftrightarrow",
    "≈": r"\approx", "≃": r"\simeq", "≡": r"\equiv", "≠": r"\neq",
    "≤": r"\leq", "≥": r"\geq", "∝": r"\propto", "⊃": r"\supset",
    "∂": r"\partial", "∞": r"\infty", "×": r"\times", "±": r"\pm",
    "∓": r"\mp", "·": r"\cdot", "∫": r"\int", "∑": r"\sum",
    "∏": r"\prod", "√": r"\sqrt{}", "†": r"\dagger", "ħ": r"\hbar",
    "ℓ": r"\ell", "□": r"\Box", "⟨": r"\langle", "⟩": r"\rangle",
}

INVISIBLE_CHARS = {"\u200b", "\u200c", "\u200d", "\ufeff"}

INVERTED_SLASH_CMDS = (
    "alpha|beta|gamma|delta|epsilon|varepsilon|zeta|eta|theta|vartheta|"
    "iota|kappa|lambda|mu|nu|xi|pi|rho|sigma|tau|upsilon|phi|varphi|chi|psi|omega|"
    "Gamma|Delta|Theta|Lambda|Xi|Pi|Sigma|Upsilon|Phi|Psi|Omega|"
    "frac|sqrt|partial|infty|cdot|times|pm|mp|leq|geq|neq|approx|equiv|sim|simeq|"
    "propto|to|rightarrow|leftarrow|leftrightarrow|Rightarrow|Leftarrow|Leftrightarrow|"
    "langle|rangle|bar|hat|tilde|vec|dot|ddot|mathcal|mathrm|mathbf|text|textbf|textit|"
    "begin|end|left|right|sum|prod|int|oint|lim|log|ln|exp|sin|cos|tan|det|Tr|tr|"
    "dagger|hbar|ell|Box"
)


def tokenize_regions(text: str):
    """
    Split text into non-overlapping segments preserving exact concatenation:
    (region_type, start_line, content, meta)
    where region_type in {'verbatim', 'comment', 'math', 'text'}.
    """
    segments = []
    i = 0
    n = len(text)
    line_no = 1
    mode = "text"
    math_delim = None
    buf = []
    seg_start_line = 1
    tabular_depth = 0

    def flush(m, meta=None):
        if buf:
            segments.append((m, seg_start_line, "".join(buf), meta))
            buf.clear()

    while i < n:
        if mode == "verbatim":
            end_idx = text.find(r"\end{verbatim}", i)
            if end_idx == -1:
                buf.append(text[i:])
                line_no += text[i:].count("\n")
                flush("verbatim")
                break
            chunk = text[i:end_idx + len(r"\end{verbatim}")]
            buf.append(chunk)
            line_no += chunk.count("\n")
            flush("verbatim")
            i = end_idx + len(r"\end{verbatim}")
            mode = "text"
            seg_start_line = line_no
            continue

        ch = text[i]

        if mode == "text" and text.startswith(r"\begin{verbatim}", i):
            flush("text", {"tabular": tabular_depth > 0})
            mode = "verbatim"
            seg_start_line = line_no
            buf.append(r"\begin{verbatim}")
            i += len(r"\begin{verbatim}")
            continue

        if ch == "%":
            bs = 0
            j = i - 1
            while j >= 0 and text[j] == "\\":
                bs += 1
                j -= 1
            if bs % 2 == 0:
                flush(mode, {"delim": math_delim, "tabular": tabular_depth > 0})
                nl = text.find("\n", i)
                if nl == -1:
                    segments.append(("comment", line_no, text[i:], None))
                    break
                segments.append(("comment", line_no, text[i:nl], None))
                i = nl
                seg_start_line = line_no
                continue

        if ch == "\\":
            if i + 1 < n and text[i + 1] in ("$", "\\", "%", "_", "&", "#", "{", "}"):
                buf.append(text[i:i + 2])
                i += 2
                continue
            if mode == "text":
                if text.startswith(r"\[", i):
                    flush("text", {"tabular": tabular_depth > 0})
                    mode = "math"
                    math_delim = r"\["
                    seg_start_line = line_no
                    buf.append(r"\[")
                    i += 2
                    continue
                if text.startswith(r"\(", i):
                    flush("text", {"tabular": tabular_depth > 0})
                    mode = "math"
                    math_delim = r"\("
                    seg_start_line = line_no
                    buf.append(r"\(")
                    i += 2
                    continue
                m_beg = re.match(r"\\begin\{([^}]+)\}", text[i:])
                if m_beg:
                    env = m_beg.group(1)
                    if env in TABULAR_ENVS:
                        flush("text", {"tabular": tabular_depth > 0})
                        tabular_depth += 1
                    if env in MATH_ENVS:
                        flush("text", {"tabular": tabular_depth > 0})
                        mode = "math"
                        math_delim = f"env:{env}"
                        seg_start_line = line_no
                        buf.append(m_beg.group(0))
                        i += len(m_beg.group(0))
                        continue
                m_end = re.match(r"\\end\{([^}]+)\}", text[i:])
                if m_end:
                    env = m_end.group(1)
                    if env in TABULAR_ENVS and tabular_depth > 0:
                        flush("text", {"tabular": tabular_depth > 0})
                        tabular_depth -= 1
            elif mode == "math":
                if math_delim == r"\[" and text.startswith(r"\]", i):
                    buf.append(r"\]")
                    flush("math", {"delim": math_delim})
                    mode = "text"
                    math_delim = None
                    seg_start_line = line_no
                    i += 2
                    continue
                if math_delim == r"\(" and text.startswith(r"\)", i):
                    buf.append(r"\)")
                    flush("math", {"delim": math_delim})
                    mode = "text"
                    math_delim = None
                    seg_start_line = line_no
                    i += 2
                    continue
                if math_delim and math_delim.startswith("env:"):
                    env_name = math_delim[4:]
                    tok = f"\\end{{{env_name}}}"
                    if text.startswith(tok, i):
                        buf.append(tok)
                        flush("math", {"delim": math_delim})
                        mode = "text"
                        math_delim = None
                        seg_start_line = line_no
                        i += len(tok)
                        continue

        if ch == "$":
            if mode == "text":
                if i + 1 < n and text[i + 1] == "$":
                    flush("text", {"tabular": tabular_depth > 0})
                    mode = "math"
                    math_delim = "$$"
                    seg_start_line = line_no
                    buf.append("$$")
                    i += 2
                    continue
                flush("text", {"tabular": tabular_depth > 0})
                mode = "math"
                math_delim = "$"
                seg_start_line = line_no
                buf.append("$")
                i += 1
                continue
            elif mode == "math":
                if math_delim == "$$" and i + 1 < n and text[i + 1] == "$":
                    buf.append("$$")
                    flush("math", {"delim": math_delim})
                    mode = "text"
                    math_delim = None
                    seg_start_line = line_no
                    i += 2
                    continue
                if math_delim == "$":
                    buf.append("$")
                    flush("math", {"delim": math_delim})
                    mode = "text"
                    math_delim = None
                    seg_start_line = line_no
                    i += 1
                    continue

        if ch == "\n":
            line_no += 1
        buf.append(ch)
        i += 1

    flush(mode, {"delim": math_delim, "tabular": tabular_depth > 0})
    return segments, mode


def fix_double_scripts(expr: str, stats: Counter, file_stats: Counter) -> str:
    """Fix double superscripts/subscripts like a^b^c -> a^{b^c}."""
    pat_sup = re.compile(r"\^(\\[a-zA-Z]+|[a-zA-Z0-9])\^(\{[^{}]*\}|\\[a-zA-Z]+|[a-zA-Z0-9])")
    pat_sub = re.compile(r"_(\\[a-zA-Z]+|[a-zA-Z0-9])_(\{[^{}]*\}|\\[a-zA-Z]+|[a-zA-Z0-9])")
    while True:
        new_expr, c1 = pat_sup.subn(r"^{\1^{\2}}", expr)
        new_expr, c2 = pat_sub.subn(r"_{\1_{\2}}", new_expr)
        if c1 + c2 == 0:
            break
        stats["double_scripts"] += c1 + c2
        file_stats["double_scripts"] += c1 + c2
        expr = new_expr
    return expr


def sanitize_math_segment(expr: str, delim: str | None, stats: Counter, file_stats: Counter) -> str:
    def bump(key: str, count: int):
        if count:
            stats[key] += count
            file_stats[key] += count

    # 1. Fix broken Markdown-to-LaTeX subscript `*{...}` -> `_{...}` and `*X` -> `_X`
    expr, c_star_brace = re.subn(r"([A-Za-z0-9\}\)])\*\s*\{", r"\1_{", expr)
    expr, c_star_char = re.subn(r"([A-Za-z0-9\}\)])\*([A-Za-z0-9])(?![A-Za-z0-9])", r"\1_\2", expr)
    bump("broken_subscript_star", c_star_brace + c_star_char)

    # 2. Fix pandoc-mangled \left / \right missing `[` / `]` delimiters
    expr, c_left_f = re.subn(r"\\leftf'\(H\)", r"\\left[ f'(H)", expr)
    expr, c_left_frac = re.subn(r"\\left\\frac", r"\\left[ \\frac", expr)
    expr, c_right_missing = re.subn(
        rf"\\right(?![a-zA-Z])(?![ \t]*{VALID_DELIM_RE})",
        r"\\right]",
        expr,
    )
    bump("malformed_left_right", c_left_f + c_left_frac + c_right_missing)

    # 3. Inside \[ ... \] display math: fix spurious `\)` -> `)` and trailing single `\` at EOL
    if delim == r"\[":
        expr, c_spurious_paren = re.subn(r"\\\)", ")", expr)
        bump("spurious_math_paren_close", c_spurious_paren)

        lines = expr.split("\n")
        new_lines = []
        c_trailing = 0
        for ln in lines:
            new_ln = re.sub(r"(?<!\\)\\[ \t]*$", "", ln)
            if new_ln != ln:
                new_ln = new_ln.rstrip(" \t")
                c_trailing += 1
            new_lines.append(new_ln)
        expr = "\n".join(new_lines)
        bump("trailing_backslash_in_math", c_trailing)

    # 4. Fix inverted slash macros (e.g. /Delta -> \Delta)
    expr, c_slash = re.subn(rf"(?<![a-zA-Z0-9:])/({INVERTED_SLASH_CMDS})\b", r"\\\1", expr)
    bump("inverted_slash_macros", c_slash)

    # 5. Fix double superscripts/subscripts
    expr = fix_double_scripts(expr, stats, file_stats)

    # 6. Strip invisible Unicode / normalize NBSP / replace Unicode math symbols
    out_chars = []
    for ch in expr:
        if ch in INVISIBLE_CHARS:
            bump("invisible_unicode", 1)
            continue
        if ch == "\u00a0":
            out_chars.append(" ")
            bump("nbsp_normalized", 1)
            continue
        if ch in UNICODE_MATH_MAP:
            out_chars.append(UNICODE_MATH_MAP[ch])
            bump("unicode_math_replaced", 1)
            continue
        out_chars.append(ch)
    return "".join(out_chars)


def sanitize_text_segment(text: str, is_tabular: bool, stats: Counter, file_stats: Counter) -> str:
    def bump(key: str, count: int):
        if count:
            stats[key] += count
            file_stats[key] += count

    # 1. Fix inverted slash macros in text
    text, c_slash = re.subn(rf"(?<![a-zA-Z0-9:])/({INVERTED_SLASH_CMDS})\b", r"\\\1", text)
    bump("inverted_slash_macros", c_slash)

    # 2. Escape unescaped _, #, ^ (and & outside tabular) and clean invisible/NBSP/Unicode math
    chars_to_escape = "_#^" if is_tabular else "_&#^"
    out = []
    i = 0
    n = len(text)
    while i < n:
        ch = text[i]
        if ch == "\\" and i + 1 < n:
            out.append(text[i:i + 2])
            i += 2
            continue
        if ch in INVISIBLE_CHARS:
            bump("invisible_unicode", 1)
            i += 1
            continue
        if ch == "\u00a0":
            out.append(" ")
            bump("nbsp_normalized", 1)
            i += 1
            continue
        if ch in chars_to_escape:
            out.append("\\" + ch)
            bump("unescaped_text_specials", 1)
            i += 1
            continue
        if ch in UNICODE_MATH_MAP:
            out.append("$" + UNICODE_MATH_MAP[ch] + "$")
            bump("unicode_math_replaced", 1)
            i += 1
            continue
        out.append(ch)
        i += 1
    return "".join(out)


def check_ambiguous(filename: str, text: str, segments, end_mode: str, ambiguous: list):
    if end_mode != "text":
        ambiguous.append({
            "file": filename,
            "line": len(text.splitlines()),
            "issue": f"Unclosed math/verbatim mode at EOF ({end_mode})",
            "snippet": text.splitlines()[-1][:100] if text.splitlines() else "",
        })

    # Environment balance (excluding verbatim & comments)
    env_stack = []
    in_verb = False
    for idx, line in enumerate(text.splitlines(), 1):
        if r"\begin{verbatim}" in line:
            in_verb = True
            if r"\end{verbatim}" in line:
                in_verb = False
            continue
        if in_verb:
            if r"\end{verbatim}" in line:
                in_verb = False
            continue
        clean = re.sub(r"(?<!\\)%.*", "", line)
        for m in re.finditer(r"\\(begin|end)\{([^}]+)\}", clean):
            kind, name = m.group(1), m.group(2)
            if kind == "begin":
                env_stack.append((name, idx))
            else:
                if not env_stack:
                    ambiguous.append({"file": filename, "line": idx, "issue": f"Extra \\end{{{name}}}", "snippet": line.strip()[:100]})
                elif env_stack[-1][0] != name:
                    ambiguous.append({"file": filename, "line": idx, "issue": f"Mismatched \\end{{{name}}} (expected {env_stack[-1][0]} from L{env_stack[-1][1]})", "snippet": line.strip()[:100]})
                    env_stack.pop()
                else:
                    env_stack.pop()
    for name, idx in env_stack:
        ambiguous.append({"file": filename, "line": idx, "issue": f"Unclosed \\begin{{{name}}}", "snippet": ""})

    # Math checks: brace balance, \left/\right count & delimiter validity, malformed \frac
    for kind, lno, content, _ in segments:
        if kind != "math":
            continue
        depth = 0
        i = 0
        n = len(content)
        while i < n:
            if content[i] == "\\":
                i += 2
                continue
            if content[i] == "{":
                depth += 1
            elif content[i] == "}":
                depth -= 1
                if depth < 0:
                    ambiguous.append({"file": filename, "line": lno, "issue": "Extra closing brace }", "snippet": content.strip()[:100]})
                    depth = 0
            i += 1
        if depth != 0:
            ambiguous.append({"file": filename, "line": lno, "issue": f"Unclosed brace {{ (depth={depth})", "snippet": content.strip()[:100]})

        lefts = len(re.findall(r"\\left(?![a-zA-Z])", content))
        rights = len(re.findall(r"\\right(?![a-zA-Z])", content))
        if lefts != rights:
            ambiguous.append({"file": filename, "line": lno, "issue": f"\\left/\\right count mismatch ({lefts} vs {rights})", "snippet": content.strip()[:100]})

        for m in re.finditer(r"\\(?:d|t)?frac(?![a-zA-Z])\s*(?:$|[}\)\]$])", content):
            ambiguous.append({"file": filename, "line": lno, "issue": "Malformed \\frac", "snippet": content.strip()[:100]})

        # Flag bare operator commutator without brackets (e.g. `= \hat{H}, \hat{\rho}`)
        if re.search(r"=\s*\\hat\{H\},\s*\\hat\{\\rho\}", content):
            ambiguous.append({
                "file": filename,
                "line": lno,
                "issue": "Possible missing commutator brackets `[...]` (pandoc artifact from Markdown `\\[...\\]`)",
                "snippet": content.strip().replace("\n", " ")[:120],
            })


def extract_verbatim_blocks(filename: str, text: str) -> list[dict]:
    blocks = []
    lines = text.splitlines()
    in_verb = False
    start_line = 0
    buf = []
    for idx, line in enumerate(lines, 1):
        if not in_verb and r"\begin{verbatim}" in line:
            in_verb = True
            start_line = idx
            buf = [line]
            continue
        if in_verb:
            buf.append(line)
            if r"\end{verbatim}" in line:
                in_verb = False
                raw_block = "\n".join(buf)
                sha = hashlib.sha256(raw_block.encode("utf-8")).hexdigest()
                blocks.append({
                    "file": filename,
                    "line_start": start_line,
                    "line_end": idx,
                    "sha256": sha,
                    "raw": raw_block,
                })
    return blocks


def collect_residual_unicode(segments, unicode_counts: Counter, unicode_examples: dict, filename: str):
    for kind, lno, content, _ in segments:
        if kind in ("verbatim", "comment"):
            continue
        for ch in content:
            if ord(ch) > 127:
                unicode_counts[ch] += 1
                if ch not in unicode_examples:
                    unicode_examples[ch] = {
                        "codepoint": f"U+{ord(ch):04X}",
                        "char": ch,
                        "name": unicodedata.name(ch, "?"),
                        "example": f"{filename}:L{lno}",
                    }


def process_file(
    path: Path,
    check_only: bool,
    stats: Counter,
    per_file_stats: dict,
    ambiguous: list,
    verbatim_inv: list,
    unicode_counts: Counter,
    unicode_examples: dict,
):
    orig = path.read_text(encoding="utf-8")
    vb_before = extract_verbatim_blocks(path.name, orig)
    segments, end_mode = tokenize_regions(orig)

    file_stats = Counter()
    new_parts = []
    for kind, lno, content, meta in segments:
        if kind in ("verbatim", "comment"):
            new_parts.append(content)
        elif kind == "math":
            delim = meta.get("delim") if meta else None
            new_parts.append(sanitize_math_segment(content, delim, stats, file_stats))
        elif kind == "text":
            is_tab = bool(meta and meta.get("tabular"))
            new_parts.append(sanitize_text_segment(content, is_tab, stats, file_stats))

    updated = "".join(new_parts)

    # Verify byte-for-byte identity of verbatim blocks
    vb_after = extract_verbatim_blocks(path.name, updated)
    if len(vb_before) != len(vb_after) or [b["sha256"] for b in vb_before] != [b["sha256"] for b in vb_after]:
        raise RuntimeError(f"Verbatim block integrity check FAILED in {path.name}!")

    for b in vb_after:
        verbatim_inv.append({
            "file": b["file"],
            "line_start": b["line_start"],
            "line_end": b["line_end"],
            "sha256": b["sha256"],
        })

    upd_segments, upd_end_mode = tokenize_regions(updated)
    check_ambiguous(path.name, updated, upd_segments, upd_end_mode, ambiguous)
    collect_residual_unicode(upd_segments, unicode_counts, unicode_examples, path.name)

    if file_stats:
        per_file_stats[path.name] = dict(file_stats)

    if updated != orig:
        stats["files_modified"] += 1
        if not check_only:
            path.write_text(updated, encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description="Deterministic LaTeX sanitizer for statmech/lezioni/*.tex")
    parser.add_argument("--check", "--dry-run", dest="check_only", action="store_true", help="Dry-run: do not modify files on disk")
    parser.add_argument("--json-out", type=Path, help="Optional path to write JSON summary")
    args = parser.parse_args()

    stats = Counter()
    per_file_stats = {}
    ambiguous = []
    verbatim_inv = []
    unicode_counts = Counter()
    unicode_examples = {}

    files = sorted(LEZIONI_DIR.glob("*.tex"))
    for path in files:
        process_file(
            path, args.check_only, stats, per_file_stats,
            ambiguous, verbatim_inv, unicode_counts, unicode_examples,
        )

    fix_keys = (
        "broken_subscript_star",
        "malformed_left_right",
        "spurious_math_paren_close",
        "trailing_backslash_in_math",
        "double_scripts",
        "inverted_slash_macros",
        "unescaped_text_specials",
        "invisible_unicode",
        "nbsp_normalized",
        "unicode_math_replaced",
    )

    residual_unicode = [
        {
            "codepoint": unicode_examples[ch]["codepoint"],
            "char": ch,
            "name": unicode_examples[ch]["name"],
            "count": cnt,
            "example": unicode_examples[ch]["example"],
        }
        for ch, cnt in unicode_counts.most_common()
    ]

    summary = {
        "mode": "check" if args.check_only else "apply",
        "files_scanned": len(files),
        "files_modified": stats["files_modified"],
        "fixes": {k: stats[k] for k in fix_keys},
        "total_fixes": sum(stats[k] for k in fix_keys),
        "per_file_fixes": per_file_stats,
        "verbatim_blocks_count": len(verbatim_inv),
        "verbatim_blocks": verbatim_inv,
        "residual_unicode": residual_unicode,
        "ambiguous_count": len(ambiguous),
        "ambiguous": ambiguous,
    }

    if args.json_out:
        args.json_out.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
