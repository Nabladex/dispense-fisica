#!/usr/bin/env python3
"""
Shared deterministic text-processing and audit utilities for Statistical Mechanics.
Used by export_and_audit_drive.py and subsequent offline micro-chat scripts.
"""

import hashlib
import re
from pathlib import Path

LATEX_STRUCTURAL_CMDS = (
    r"part|chapter|section|subsection|subsubsection|paragraph|subparagraph|"
    r"textbf|textit|texttt|emph|underline|textrm|textsf|textsc|"
    r"begin|end|item|label|ref|eqref|pageref|cite|footnote|"
    r"par|noindent|newline|linebreak|pagebreak|clearpage|newpage|"
    r"vspace|hspace|smallskip|medskip|bigskip|centering|raggedright|"
    r"hline|cline|caption|title|author|date|maketitle|tableofcontents|"
    r"documentclass|usepackage|include|input|graphicspath|includegraphics"
)


def natural_lesson_key(lesson_id: str) -> tuple:
    """Sort key for dotted lesson IDs like 1.1, 1.1.1, 1.2, ..., 6.4."""
    parts = []
    for p in lesson_id.split("."):
        try:
            parts.append((0, int(p)))
        except ValueError:
            parts.append((1, p))
    return tuple(parts)


def extract_lesson_id(name: str) -> str:
    """Extract leading dotted lesson ID (e.g., '1.1', '2.5.1') from a filename or title."""
    m = re.match(r"^\s*(\d+(?:\.\d+)+)\b", name.strip())
    if m:
        return m.group(1)
    return name.strip()


def sanitize_filename(name: str) -> str:
    """Create a deterministic, filesystem-safe filename preserving accents and dots."""
    s = name.strip().replace("/", "_").replace("\\", "_")
    s = re.sub(r"\s+", "_", s)
    s = re.sub(r"[^0-9A-Za-zÀ-ÖØ-öø-ÿ._-]", "", s)
    return s


def compute_sha256(path: Path) -> str:
    """Compute SHA-256 hex digest of a file."""
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def strip_markup_plain_words(text: str, is_tex: bool = False) -> list[str]:
    """
    Extract plain-text alphanumeric words from Markdown or LaTeX source,
    stripping markup/commands consistently for quantitative comparison.
    """
    if is_tex:
        # Remove LaTeX comments (unescaped %)
        text = re.sub(r"(?<!\\)%.*", "", text)
    else:
        # Unescape Markdown-escaped punctuation (e.g. \=, \_, \-, \., \[, \], \(, \))
        text = re.sub(r"\\([!.\-\[\]_*#+$()=])", r"\1", text)

    # Strip \begin{env} and \end{env}
    text = re.sub(r"\\begin\{[^}]*\}|\\end\{[^}]*\}", " ", text)

    if is_tex:
        text = re.sub(rf"\\(?:{LATEX_STRUCTURAL_CMDS})\*?\b", " ", text)

    # Remove remaining LaTeX command names (\alpha, \frac, etc.)
    text = re.sub(r"\\[a-zA-Z]+\*?", " ", text)
    # Remove markup delimiters and math symbols
    text = re.sub(r"[\$\\{}*#_`~|<>^]", " ", text)

    return re.findall(r"[0-9A-Za-zÀ-ÖØ-öø-ÿ]+", text)


def count_text_stats(text: str, is_tex: bool = False) -> dict:
    """Return line count, character count, and plain-text word count."""
    words = strip_markup_plain_words(text, is_tex=is_tex)
    return {
        "lines": len(text.splitlines()),
        "chars": len(text),
        "words": len(words),
    }
