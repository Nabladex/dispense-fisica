#!/usr/bin/env python3
r"""
Deterministic modularization script for Statistical Mechanics (Micro-chat 2).
- Extracts the 28 already-structured LaTeX sections from Dispense_StatMech_Complete_Ordinate.tex
  (preserving all 5 verbatim ASCII diagrams byte-for-byte).
- Deterministically converts 1.1.1_Teorema_di_Liouville.md via pandoc (stripping only
  documented Gemini chat filler lines and chapter header) and inserts it right after 1.1.
- Writes all 29 modular .tex files into statmech/lezioni/NN_id_titolo.tex.
- Generates a minimal skeleton statmech/main.tex with all 6 chapters and 29 \input{...}.
- Removes statmech/lezioni/.gitkeep if present.
"""

import json
import re
import subprocess
import unicodedata
from pathlib import Path

from audit_utils import natural_lesson_key

REPO_ROOT = Path(__file__).resolve().parents[2]
STATMECH_DIR = REPO_ROOT / "statmech"
LEZIONI_DIR = STATMECH_DIR / "lezioni"
SCRIPTS_DIR = STATMECH_DIR / "scripts"
BASELINE_PATH = SCRIPTS_DIR / "drive_baseline.json"
RAW_TEX_PATH = (
    STATMECH_DIR
    / "sources_raw"
    / "dispense_complete"
    / "Dispense_StatMech_Complete_Ordinate.tex"
)
RAW_MD_111_PATH = (
    STATMECH_DIR / "sources_raw" / "lezioni_gemini" / "1.1.1_Teorema_di_Liouville.md"
)
MAIN_TEX_PATH = STATMECH_DIR / "main.tex"

# Exact 0-indexed lines in 1.1.1_Teorema_di_Liouville.md that are Gemini chat filler
# (plus line index 3 which is '# Modulo 1: ...' chapter heading).
FILLER_LINES_111 = {
    0: "Il problema è causato dai caratteri matematici e dai pedici formattati con le doppie barre \\\\\\[ ... \\\\\\] o con i simboli di underscore non interpretati correttamente dall'interfaccia.  ",
    1: "Ecco l'intera **Unità 1.1** completamente ripulita: ho usato la formattazione standard **\\\\\\\\... \\\\\\\\** per le formule isolate su riga intera e **\\\\\\\\( ... \\\\\\\\)** per i simboli nel testo, evitando caratteri speciali di escape. In questo modo tutto il testo e la matematica saranno perfettamente nitidi e leggibili.",
    131: "Ora che tutti i passaggi sono nitidi e ben formattati, dimmi se si legge tutto perfettamente così procediamo spediti con l'**Unità 1.2 — Il Paradosso dell'Irreversibilità e il Coarse-Graining di Gibbs**\\!  ",
}


def slugify_title(title: str) -> str:
    """Create a lowercase ASCII underscore slug matching qft2/lezioni conventions."""
    # Remove leading dotted ID if present
    s = re.sub(r"^\s*\d+(?:\.\d+)+\s*", "", title.strip())
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode("ascii")
    s = s.lower()
    s = re.sub(r"[^a-z0-9]+", "_", s)
    return s.strip("_")


def parse_tex_chapters_and_sections(tex_text: str) -> tuple[list[tuple[int, str]], dict[str, str]]:
    r"""
    Parse chapters and the 28 \section{...} blocks from Dispense_StatMech_Complete_Ordinate.tex.
    Returns:
      chapters: list of (chapter_num, chapter_title)
      sections: dict mapping lesson_id (e.g. '1.1', '2.5.1') -> exact LaTeX section body
    """
    chapters = []
    for m in re.finditer(r"^\\chapter\{([^}]+)\}", tex_text, re.MULTILINE):
        chapters.append((len(chapters) + 1, m.group(1).strip()))

    sec_matches = list(re.finditer(r"^\\section\{([^}]+)\}", tex_text, re.MULTILINE))
    sections: dict[str, str] = {}

    for i, m in enumerate(sec_matches):
        title = m.group(1).strip()
        start = m.start()
        end = sec_matches[i + 1].start() if i + 1 < len(sec_matches) else len(tex_text)
        body = tex_text[start:end]

        # Strip trailing \chapter{...}, \end{document}, or % === UNITÀ ... === comments
        body = re.split(
            r"^(?:\\chapter\{|\\end\{document\}|% === UNITÀ )",
            body,
            maxsplit=1,
            flags=re.MULTILINE,
        )[0]
        body = body.strip() + "\n"

        m_id = re.search(r"(\d+(?:\.\d+)+)", title)
        if not m_id:
            raise ValueError(f"Cannot extract lesson ID from section title: {title}")
        lid = m_id.group(1)
        sections[lid] = body

    return chapters, sections


def _unescape_math_block(math_str: str) -> str:
    """Convert Google Docs MD double-backslash LaTeX escapes back to single-backslash LaTeX."""
    math_str = math_str.replace(r"\\", "\\")
    math_str = re.sub(r"\\([=_\-+.\!*\{\}\[\]\(\)])", r"\1", math_str)
    # Restore \{ and \} if they were set braces in LaTeX (e.g. \left\{ or \{ \rho, H \})
    # Note: Google Docs MD escapes \{ as \\\{ -> after .replace('\\\\','\\') it became \{,
    # and the regex above would strip \ from \{! So only unescape = _ - + . ! *
    return math_str


def _clean_math(math_str: str) -> str:
    r"""Clean Google Docs MD math string without breaking LaTeX \{ \} \[ \]."""
    math_str = math_str.replace(r"\\", "\\")
    math_str = re.sub(r"\\([=_\-+.\!*])", r"\1", math_str)
    return math_str.strip()


def convert_111_md_to_tex(md_path: Path) -> tuple[str, list[dict]]:
    """
    Deterministically convert 1.1.1_Teorema_di_Liouville.md to LaTeX via pandoc.
    Returns (latex_body, removed_filler_log).
    """
    lines = md_path.read_text(encoding="utf-8").splitlines()
    removed_log = []
    kept_lines = []

    for idx, line in enumerate(lines):
        if idx in FILLER_LINES_111:
            removed_log.append({"line_number": idx + 1, "text": line.strip()})
            continue
        if idx == 3 and line.startswith("# Modulo 1:"):
            # Chapter title belongs in main.tex, not inside the lesson module
            continue
        kept_lines.append(line)

    text = "\n".join(kept_lines)

    # Rename '## Unità 1.1' -> '## Unità 1.1.1' so section title reflects module 1.1.1
    text = re.sub(
        r"^##\s+Unità\s+1\.1\b",
        "## Unità 1.1.1",
        text,
        count=1,
        flags=re.MULTILINE,
    )
    text = text.replace("💡 ", "")

    # Protect and normalize math blocks before pandoc:
    # 1. \\\\\[ ... \\\\\] -> $$ ... $$
    text = re.sub(
        r"\\\\\\\\\[(.*?)\\\\\\\\\]",
        lambda m: "\n$$\n" + _clean_math(m.group(1)) + "\n$$\n",
        text,
        flags=re.DOTALL,
    )
    # 2. \\\\\( ... \\\\\) -> $ ... $
    text = re.sub(
        r"\\\\\\\\\((.*?)\\\\\\\\\)",
        lambda m: "$" + _clean_math(m.group(1)) + "$",
        text,
        flags=re.DOTALL,
    )
    # 3. Standalone display math lines: \\\\ ... \\\\ (with optional leading '* ')
    def repl_standalone_math(m: re.Match) -> str:
        prefix = m.group(1) or ""
        inner = _clean_math(m.group(2))
        if prefix.strip() == "*":
            return f"* $$\n  {inner}\n  $$"
        return f"\n$$\n{inner}\n$$\n"

    text = re.sub(
        r"(?m)^(\*\s+)?\\\\\\\\(?!\\?\[)(.+?)\\\\\\\\\s*$",
        repl_standalone_math,
        text,
    )

    # Unescape remaining Markdown punctuation outside math
    text = re.sub(r"\\([=_\-+.\!*])", r"\1", text)

    res = subprocess.run(
        [
            "pandoc",
            "-f",
            "markdown-auto_identifiers",
            "-t",
            "latex",
            "--wrap=none",
        ],
        input=text,
        text=True,
        capture_output=True,
        check=True,
    )
    out = res.stdout

    # Promote heading levels to match Dispense_StatMech_Complete_Ordinate.tex:
    # ## -> \section, ### -> \subsection, #### -> \subsubsection
    out = out.replace(r"\subsubsection{", r"\SUBSUB_TMP{")
    out = out.replace(r"\subsection{", r"\section{")
    out = out.replace(r"\SUBSUB_TMP{", r"\subsection{")
    out = out.replace("\\tightlist\n", "")

    return out.strip() + "\n", removed_log


def main() -> None:
    baseline = json.loads(BASELINE_PATH.read_text(encoding="utf-8"))
    drive_files = sorted(
        baseline["lezioni_gemini"]["files"],
        key=lambda x: natural_lesson_key(x["lesson_id"]),
    )

    tex_text = RAW_TEX_PATH.read_text(encoding="utf-8")
    chapters, tex_sections = parse_tex_chapters_and_sections(tex_text)

    if len(tex_sections) != 28:
        raise RuntimeError(f"Expected 28 sections in .tex, found {len(tex_sections)}")
    if len(drive_files) != 29:
        raise RuntimeError(f"Expected 29 lessons in baseline, found {len(drive_files)}")

    LEZIONI_DIR.mkdir(parents=True, exist_ok=True)
    gitkeep = LEZIONI_DIR / ".gitkeep"
    if gitkeep.exists():
        gitkeep.unlink()

    # Remove any stale NN_*.tex files for idempotency
    for old_tex in LEZIONI_DIR.glob("*.tex"):
        old_tex.unlink()

    tex_111, removed_log_111 = convert_111_md_to_tex(RAW_MD_111_PATH)

    modules_by_chapter: dict[int, list[str]] = {c[0]: [] for c in chapters}
    total_verbatim = 0

    for idx, entry in enumerate(drive_files, start=1):
        lid = entry["lesson_id"]
        slug = slugify_title(entry["name"])
        lid_under = lid.replace(".", "_")
        filename = f"{idx:02d}_{lid_under}_{slug}.tex"
        out_path = LEZIONI_DIR / filename

        if lid == "1.1.1":
            content = tex_111
        else:
            content = tex_sections[lid]

        # Safety checks: no document wrapper or chapter inside module
        for forbidden in (r"\documentclass", r"\begin{document}", r"\end{document}", r"\chapter{"):
            if forbidden in content:
                raise RuntimeError(f"Forbidden token {forbidden} found in {filename}")

        total_verbatim += content.count(r"\begin{verbatim}")
        out_path.write_text(content, encoding="utf-8")

        chap_num = int(lid.split(".")[0])
        modules_by_chapter[chap_num].append(filename[:-4])

    if total_verbatim != 5:
        raise RuntimeError(f"Expected 5 verbatim blocks total, found {total_verbatim}")

    # Generate minimal main.tex skeleton
    main_lines = [
        r"\documentclass[11pt,a4paper]{report}",
        r"\usepackage[utf8]{inputenc}",
        r"\usepackage[T1]{fontenc}",
        r"\usepackage[italian]{babel}",
        r"\usepackage{amsmath,amssymb,amsfonts,mathtools}",
        r"\usepackage{enumitem}",
        r"\usepackage{hyperref}",
        "",
        r"% Minimal skeleton generated deterministically in Micro-chat 2.",
        r"% Full preamble.tex and titlepage will be integrated in Micro-chat 4.",
        "",
        r"\begin{document}",
        r"\tableofcontents",
        r"\clearpage",
        "",
    ]

    for chap_num, chap_title in chapters:
        main_lines.append(f"\\chapter{{{chap_title}}}")
        for mod_stem in modules_by_chapter[chap_num]:
            main_lines.append(f"\\input{{lezioni/{mod_stem}}}")
        main_lines.append("")

    main_lines.append(r"\end{document}")
    MAIN_TEX_PATH.write_text("\n".join(main_lines) + "\n", encoding="utf-8")

    print(f"Generated {len(drive_files)} modules in {LEZIONI_DIR}")
    print(f"Generated {MAIN_TEX_PATH}")
    print(f"Preserved {total_verbatim} verbatim blocks")
    print(f"Removed {len(removed_log_111)} conversational filler lines from 1.1.1")


if __name__ == "__main__":
    main()
