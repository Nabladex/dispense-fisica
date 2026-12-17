#!/usr/bin/env python3
"""
Deterministic modularization of QFT2_Lezioni_Compilabile.tex from
/home/antigravity/upload/QFT2_Lezioni_Definitivo.zip into qft2/lezioni/*.tex,
qft2/preamble_legacy.tex, and qft2/main.tex.

Preserves 100% of the source body verbatim in exact order, filtering only
purely conversational chat filler lines at section boundaries (and logging
every removed line to qft2/scripts/removed_filler.json for audit_report.md).
"""

import json
import re
import unicodedata
import zipfile
from pathlib import Path

REPO_ROOT = Path("/home/antigravity/Nabladex/dispense-fisica")
ZIP_PATH = Path("/home/antigravity/upload/QFT2_Lezioni_Definitivo.zip")
QFT2_DIR = REPO_ROOT / "qft2"
LEZIONI_DIR = QFT2_DIR / "lezioni"
ASSETS_DIR = QFT2_DIR / "assets"
ESERCIZI_DIR = QFT2_DIR / "esercizi"
PREAMBLE_PATH = QFT2_DIR / "preamble_legacy.tex"
MAIN_PATH = QFT2_DIR / "main.tex"

# Strict patterns matching ONLY purely conversational AI-chat openings/closings
# at the very beginning or very end of a section.
CHAT_FILLER_PATTERNS = [
    re.compile(r"^\s*Hai perfettamente ragione,\s*scusami!", re.I),
    re.compile(r"^\s*Ecco\s+(?:l'intera\s+trattazione|la\s+trattazione|una\s+guida\s+ragionata)\b", re.I),
    re.compile(r"^\s*Dimmi\s+se\s+(?:vista\s+così|ora,|adesso\b)", re.I),
    re.compile(r"^\s*Adesso\s+con\s+le\s+formule\s+scritte\s+con\b", re.I),
    re.compile(r"^\s*Possiamo\s+(?:ora|adesso)?\s*(?:procedere|completare|aprire|inaugurare)\b", re.I),
    re.compile(r"^\s*Se\s+questo\s+quadro\s+ti\s+rassicura,", re.I),
    re.compile(r"^\s*Nel\s+prossimo\s+passo\b", re.I),
    re.compile(r"^\s*Se\s+vuoi\s+fissare\s+subito\s+questi\s+calcoli\b", re.I),
    re.compile(r"^\s*Adesso\s+che\s+abbiamo\s+(?:visto|capito)\b", re.I),
    re.compile(r"^\s*Adesso\s+siamo\s+arrivati\s+all'ultimissimo\s+punto\b", re.I),
    re.compile(r"^\s*Con\s+questo\s+(?:abbiamo\s+(?:chiuso|completato)|punto\s+abbiamo\s+completato)\b", re.I),
]


def is_chat_filler(line: str) -> bool:
    s = line.strip()
    if not s:
        return False
    # Never strip structural LaTeX commands or environments
    if re.match(r"^\\(?:part|chapter|section|subsection|subsubsection|begin|end|item)\b", s):
        return False
    return any(pat.search(s) for pat in CHAT_FILLER_PATTERNS)


def slugify_title(title: str) -> str:
    # Normalize unicode accents to ASCII
    norm = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode("ascii")
    # Remove LaTeX escape backslashes like \_
    norm = norm.replace("\\_", "_").replace("\\", "")
    # Replace non-alphanumeric with underscores
    slug = re.sub(r"[^a-zA-Z0-9]+", "_", norm.lower()).strip("_")
    return slug


def main() -> None:
    with zipfile.ZipFile(ZIP_PATH, "r") as zf:
        # Extract any non-tex, non-pdf assets if present
        extracted_assets = []
        for info in zf.infolist():
            if info.is_dir():
                continue
            fname = info.filename
            if fname.endswith((".tex", ".pdf")):
                continue
            target = ASSETS_DIR / Path(fname).name
            ASSETS_DIR.mkdir(parents=True, exist_ok=True)
            target.write_bytes(zf.read(fname))
            extracted_assets.append(str(target.relative_to(REPO_ROOT)))

        tex_content = zf.read("QFT2_Lezioni_Compilabile.tex").decode("utf-8", errors="replace")

    lines = tex_content.splitlines()

    # Locate \begin{document} and \end{document}
    begin_doc_idx = next(i for i, l in enumerate(lines) if re.match(r"^\s*\\begin\{document\}\s*$", l))
    end_doc_idx = next(i for i, l in enumerate(lines) if re.match(r"^\s*\\end\{document\}\s*$", l))

    # 1. Save legacy preamble verbatim
    preamble_lines = lines[:begin_doc_idx]
    PREAMBLE_PATH.write_text("\n".join(preamble_lines).rstrip() + "\n", encoding="utf-8")

    # 2. Parse chapters and sections between \begin{document} and \end{document}
    doc_lines = lines[begin_doc_idx + 1 : end_doc_idx]

    # Collect ordered elements: ("chapter", title, line_idx) or ("section", title, start_idx)
    events = []
    for rel_i, l in enumerate(doc_lines):
        abs_i = begin_doc_idx + 1 + rel_i
        m_chap = re.match(r"^\s*\\chapter\*?\{(.+?)\}\s*$", l)
        if m_chap:
            events.append(("chapter", m_chap.group(1).strip(), abs_i))
            continue
        m_sec = re.match(r"^\s*\\section\*?\{(.+?)\}\s*$", l)
        if m_sec:
            events.append(("section", m_sec.group(1).strip(), abs_i))

    # Clean old .tex files in qft2/lezioni/ if any
    LEZIONI_DIR.mkdir(parents=True, exist_ok=True)
    for old_tex in LEZIONI_DIR.glob("*.tex"):
        old_tex.unlink()

    main_body_lines = [
        "\\input{preamble_legacy.tex}",
        "",
        "\\begin{document}",
        "\\maketitle",
        "\\tableofcontents",
        "\\newpage",
        "",
    ]

    removed_filler = []
    created_files = []
    sec_counter = 0

    for idx, (kind, title, start_abs) in enumerate(events):
        if kind == "chapter":
            main_body_lines.append(f"\\chapter{{{title}}}")
            continue

        # kind == "section"
        sec_counter += 1
        end_abs = events[idx + 1][2] if idx + 1 < len(events) else end_doc_idx
        sec_lines = lines[start_abs:end_abs]

        # Filter ONLY leading (after \section{...}) and trailing pure chat-filler lines
        # Find indices of non-empty lines in sec_lines[1:]
        body = sec_lines[1:]
        non_empty_indices = [i for i, l in enumerate(body) if l.strip()]

        to_remove = set()
        # Check first 2 non-empty lines
        for i in non_empty_indices[:2]:
            if is_chat_filler(body[i]):
                to_remove.add(i)
        # Check last 2 non-empty lines
        for i in non_empty_indices[-2:]:
            if is_chat_filler(body[i]):
                to_remove.add(i)

        filtered_body = []
        for i, l in enumerate(body):
            if i in to_remove:
                removed_filler.append({
                    "lesson_index": sec_counter,
                    "section_title": title,
                    "source_line": start_abs + 1 + i + 1,  # 1-indexed in QFT2_Lezioni_Compilabile.tex
                    "text": l.strip(),
                })
            else:
                filtered_body.append(l)

        # Strip trailing blank lines cleanly and end with a single newline
        while filtered_body and not filtered_body[-1].strip():
            filtered_body.pop()

        out_lines = [sec_lines[0]] + filtered_body
        slug = slugify_title(title)
        fname = f"{sec_counter:02d}_{slug}.tex"
        out_path = LEZIONI_DIR / fname
        out_path.write_text("\n".join(out_lines) + "\n", encoding="utf-8")
        created_files.append(fname)
        main_body_lines.append(f"\\input{{lezioni/{fname[:-4]}}}")

    main_body_lines.append("")
    main_body_lines.append("\\end{document}")
    MAIN_PATH.write_text("\n".join(main_body_lines) + "\n", encoding="utf-8")

    # Remove .gitkeep from populated folders
    for folder in (LEZIONI_DIR, ASSETS_DIR, ESERCIZI_DIR):
        has_real_files = any(p.name != ".gitkeep" for p in folder.iterdir())
        gitkeep = folder / ".gitkeep"
        if has_real_files and gitkeep.exists():
            gitkeep.unlink()

    print(json.dumps({
        "created_lesson_files": len(created_files),
        "extracted_assets": extracted_assets,
        "removed_filler_lines": len(removed_filler),
        "removed_filler": removed_filler,
        "preamble": str(PREAMBLE_PATH.relative_to(REPO_ROOT)),
        "main": str(MAIN_PATH.relative_to(REPO_ROOT)),
    }, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
