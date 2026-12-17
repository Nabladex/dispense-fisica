#!/usr/bin/env python3
"""
Deterministic LaTeX syntactic sanitizer for qft2/lezioni/*.tex.

Detects and deterministically fixes ONLY genuine LaTeX syntax errors,
broken math delimiters/subscripts, and pdflatex-incompatible Unicode
(outside verbatim), without altering prose or scientific content.
Also inventories all \\begin{verbatim}...\\end{verbatim} blocks and logs
any ambiguous issues to stdout / JSON for qft2/audit_report.md.
"""

import argparse
import json
import re
from collections import Counter
from pathlib import Path

REPO_ROOT = Path("/home/antigravity/Nabladex/dispense-fisica")
LEZIONI_DIR = REPO_ROOT / "qft2" / "lezioni"

MATH_ENVS = {
    "equation", "equation*", "align", "align*", "gather", "gather*",
    "multline", "multline*", "eqnarray", "eqnarray*", "flalign", "flalign*",
    "alignat", "alignat*",
}
TABULAR_ENVS = {"tabular", "tabular*", "longtable", "array", "tabularx"}

# Unicode math/Greek symbols -> LaTeX math commands (used only outside verbatim)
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


def fix_collapsed_bracket_paren(expr: str, stats: Counter) -> str:
    """
    Fix broken delimiters where `[(...)]` was converted to `\\left(...)\\right]`
    or `\\big(...)\\big]` / `\\Big(...)\\Big]` / `\\bigg(...)\\bigg]` / `\\Bigg(...)\\Bigg]`.
    Only applies when the opening `(`, paired with closing `]`, is immediately
    followed by an expression whose first unmatched `)` closes an inner group.
    """
    pattern = re.compile(r"(\\(?:left|big|Big|bigg|Bigg))\(")
    out = expr
    # Iterate from right to left so nested fixes work cleanly
    matches = list(pattern.finditer(out))
    for m in reversed(matches):
        cmd = m.group(1)
        start_paren = m.end() - 1  # index of '('
        # Scan forward for matching closing delimiter cmd + ']' or another closing
        # Track plain (...) balance inside
        paren_depth = 0
        saw_unmatched_close_paren = False
        j = m.end()
        n = len(out)
        fixed = False
        while j < n:
            if out[j] == "\\":
                # Check if this is the matching closing delimiter
                if cmd == r"\left" and out.startswith(r"\right", j):
                    rest_idx = j + len(r"\right")
                    while rest_idx < n and out[rest_idx] == " ":
                        rest_idx += 1
                    if rest_idx < n and out[rest_idx] == "]" and saw_unmatched_close_paren:
                        # Replace `\left(` with `\left[(`
                        out = out[:m.start()] + cmd + "[(" + out[m.end():]
                        stats["left_right_delimiters"] += 1
                        fixed = True
                    break
                if cmd != r"\left" and out.startswith(cmd, j):
                    rest_idx = j + len(cmd)
                    if rest_idx < n and out[rest_idx] == "]" and saw_unmatched_close_paren:
                        out = out[:m.start()] + cmd + "[(" + out[m.end():]
                        stats["left_right_delimiters"] += 1
                        fixed = True
                    break
                # Skip escaped char or command name
                m_cmd = re.match(r"\\([a-zA-Z]+|.)", out[j:])
                j += len(m_cmd.group(0))
                continue
            if out[j] == "(":
                paren_depth += 1
            elif out[j] == ")":
                if paren_depth == 0:
                    saw_unmatched_close_paren = True
                else:
                    paren_depth -= 1
            j += 1
        _ = fixed
    return out


def fix_double_scripts(expr: str, stats: Counter) -> str:
    """Fix double superscripts/subscripts like a^b^c -> a^{b^c}."""
    # Single-token superscript/subscript followed immediately by same script operator
    pat_sup = re.compile(r"\^(\\[a-zA-Z]+|[a-zA-Z0-9])\^(\{[^{}]*\}|\\[a-zA-Z]+|[a-zA-Z0-9])")
    pat_sub = re.compile(r"_(\\[a-zA-Z]+|[a-zA-Z0-9])_(\{[^{}]*\}|\\[a-zA-Z]+|[a-zA-Z0-9])")
    while True:
        new_expr, c1 = pat_sup.subn(r"^{\1^{\2}}", expr)
        new_expr, c2 = pat_sub.subn(r"_{\1_{\2}}", new_expr)
        stats["double_scripts"] += c1 + c2
        expr = new_expr
        if c1 + c2 == 0:
            break
    return expr


def sanitize_math_segment(expr: str, stats: Counter) -> str:
    # 1. Fix broken Markdown-to-LaTeX subscript `*{...}` -> `_{...}`
    new_expr, c_star = re.subn(r"([A-Za-z0-9\}\)])\*\s*\{", r"\1_{", expr)
    stats["broken_subscript_star"] += c_star
    expr = new_expr

    # 2. Fix inverted slash macros (e.g. /Delta -> \Delta)
    new_expr, c_slash = re.subn(rf"(?<![a-zA-Z0-9:])/({INVERTED_SLASH_CMDS})\b", r"\\\1", expr)
    stats["inverted_slash_macros"] += c_slash
    expr = new_expr

    # 3. Fix double superscripts/subscripts
    expr = fix_double_scripts(expr, stats)

    # 4. Fix collapsed `\left(...\right]` / `\big(...\big]` etc.
    expr = fix_collapsed_bracket_paren(expr, stats)

    # 5. Replace unsupported Unicode math/Greek characters in math mode
    out_chars = []
    for ch in expr:
        if ch in UNICODE_MATH_MAP:
            out_chars.append(UNICODE_MATH_MAP[ch])
            stats["unicode_replaced"] += 1
        else:
            out_chars.append(ch)
    return "".join(out_chars)


def sanitize_text_segment(text: str, is_tabular: bool, stats: Counter) -> str:
    # 1. Fix inverted slash macros in text
    new_text, c_slash = re.subn(rf"(?<![a-zA-Z0-9:])/({INVERTED_SLASH_CMDS})\b", r"\\\1", text)
    stats["inverted_slash_macros"] += c_slash
    text = new_text

    # 2. Escape unescaped _, #, ^ (and & outside tabular) in plain text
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
        if ch in chars_to_escape:
            out.append("\\" + ch)
            stats["unescaped_text_specials"] += 1
            i += 1
            continue
        if ch in UNICODE_MATH_MAP:
            out.append("$" + UNICODE_MATH_MAP[ch] + "$")
            stats["unicode_replaced"] += 1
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

    # Check environment balance across file (excluding verbatim & comments)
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

    # Check brace balance, \left/\right, \frac, missing script args in math segments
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


def extract_verbatim_inventory(filename: str, text: str) -> list[dict]:
    inventory = []
    lines = text.splitlines()
    in_verb = False
    start_line = 0
    body_lines = []
    for idx, line in enumerate(lines, 1):
        if not in_verb and r"\begin{verbatim}" in line:
            in_verb = True
            start_line = idx
            body_lines = []
            continue
        if in_verb:
            if r"\end{verbatim}" in line:
                in_verb = False
                non_empty = [ln.rstrip() for ln in body_lines if ln.strip()]
                preview = non_empty[:2] if non_empty else [""]
                inventory.append({
                    "file": filename,
                    "line_start": start_line,
                    "line_end": idx,
                    "preview": preview,
                })
            else:
                body_lines.append(line)
    return inventory


def process_file(path: Path, dry_run: bool, stats: Counter, ambiguous: list, verbatim_inv: list):
    orig = path.read_text(encoding="utf-8")
    verbatim_inv.extend(extract_verbatim_inventory(path.name, orig))
    segments, end_mode = tokenize_regions(orig)

    new_parts = []
    for kind, lno, content, meta in segments:
        if kind in ("verbatim", "comment"):
            new_parts.append(content)
        elif kind == "math":
            new_parts.append(sanitize_math_segment(content, stats))
        elif kind == "text":
            is_tab = bool(meta and meta.get("tabular"))
            new_parts.append(sanitize_text_segment(content, is_tab, stats))

    updated = "".join(new_parts)
    # Re-check ambiguous on updated text
    upd_segments, upd_end_mode = tokenize_regions(updated)
    check_ambiguous(path.name, updated, upd_segments, upd_end_mode, ambiguous)

    if updated != orig:
        stats["files_modified"] += 1
        if not dry_run:
            path.write_text(updated, encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description="Deterministic LaTeX sanitizer for qft2/lezioni/*.tex")
    parser.add_argument("--dry-run", action="store_true", help="Do not modify files on disk")
    parser.add_argument("--json-out", type=Path, help="Optional path to write JSON summary")
    args = parser.parse_args()

    stats = Counter()
    ambiguous = []
    verbatim_inv = []

    files = sorted(LEZIONI_DIR.glob("*.tex"))
    for path in files:
        process_file(path, args.dry_run, stats, ambiguous, verbatim_inv)

    summary = {
        "files_scanned": len(files),
        "files_modified": stats["files_modified"],
        "fixes": {
            "broken_subscript_star": stats["broken_subscript_star"],
            "left_right_delimiters": stats["left_right_delimiters"],
            "double_scripts": stats["double_scripts"],
            "inverted_slash_macros": stats["inverted_slash_macros"],
            "unescaped_text_specials": stats["unescaped_text_specials"],
            "unicode_replaced": stats["unicode_replaced"],
        },
        "total_fixes": sum(
            stats[k] for k in (
                "broken_subscript_star",
                "left_right_delimiters",
                "double_scripts",
                "inverted_slash_macros",
                "unescaped_text_specials",
                "unicode_replaced",
            )
        ),
        "verbatim_blocks_count": len(verbatim_inv),
        "verbatim_blocks": verbatim_inv,
        "ambiguous_count": len(ambiguous),
        "ambiguous": ambiguous,
    }

    if args.json_out:
        args.json_out.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print(json.dumps({k: v for k, v in summary.items() if k != "verbatim_blocks"}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
