#!/usr/bin/env python3
"""
Deterministic audit of QFT2 sources:
- Lists and exports lessons from Google Drive folder 'Lezioni Gemini/' (or loads baseline in --offline mode)
- Inspects QFT2_Lezioni_Definitivo.zip (.tex structure and per-section plain-text word counts)
- Compares 1:1 Drive vs Zip in natural order, flagging missing, truncated, or >2% word-count drift
- Saves Drive baseline to qft2/scripts/drive_baseline.json
- Generates qft2/audit_report.md
"""

import argparse
import concurrent.futures
import json
import os
import re
import subprocess
import sys
import zipfile
from pathlib import Path

REPO_ROOT = Path("/home/antigravity/Nabladex/dispense-fisica")
ZIP_PATH = Path("/home/antigravity/upload/QFT2_Lezioni_Definitivo.zip")
DRIVE_FOLDER_ID = "1MejrQ3VSCeGxGDDocC2qEXeDpVbsx681"
DRIVE_CACHE_DIR = Path("/tmp/qft2_drive_cache")

BASELINE_PATH = REPO_ROOT / "qft2" / "scripts" / "drive_baseline.json"
REPORT_PATH = REPO_ROOT / "qft2" / "audit_report.md"

LATEX_STRUCTURAL_CMDS = (
    r"part|chapter|section|subsection|subsubsection|paragraph|subparagraph|"
    r"textbf|textit|texttt|emph|underline|textrm|textsf|textsc|"
    r"begin|end|item|label|ref|eqref|pageref|cite|footnote|"
    r"par|noindent|newline|linebreak|pagebreak|clearpage|newpage|"
    r"vspace|hspace|smallskip|medskip|bigskip|centering|raggedright|"
    r"hline|cline|caption|title|author|date|maketitle|tableofcontents"
)


def natural_lesson_key(lesson_id: str) -> tuple:
    parts = []
    for p in lesson_id.split("."):
        try:
            parts.append((0, int(p)))
        except ValueError:
            parts.append((1, p))
    return tuple(parts)


def extract_lesson_id(name: str) -> str:
    m = re.match(r"^\s*(\d+(?:\.\d+)+)\b", name.strip())
    if m:
        return m.group(1)
    return name.strip()


def strip_markup_plain_words(text: str, is_tex: bool = False) -> list[str]:
    if is_tex:
        # Remove LaTeX comments (unescaped %)
        text = re.sub(r"(?<!\\)%.*", "", text)
        # Remove structural/formatting LaTeX command names (keep brace contents)
        text = re.sub(rf"\\(?:{LATEX_STRUCTURAL_CMDS})\*?\b", " ", text)
        # Remove environment names inside {env} after begin/end was stripped?
        # Better: strip \begin{env} and \end{env} completely before stripping commands
    else:
        # Unescape markdown-escaped punctuation like \!, \., \-, \[, \], \_, \*
        text = re.sub(r"\\([!.\-\[\]_*#+$()])", r"\1", text)

    # Remove common LaTeX/Markdown delimiters and braces
    text = re.sub(r"\\begin\{[^}]*\}|\\end\{[^}]*\}", " ", text)
    if is_tex:
        text = re.sub(rf"\\(?:{LATEX_STRUCTURAL_CMDS})\*?\b", " ", text)

    # Remove remaining LaTeX commands (\alpha, \frac, etc.)?
    # Keep math symbols stripped consistently in both Drive and TeX:
    # Replace backslashes, braces, dollars, markdown symbols with spaces
    text = re.sub(r"\\[a-zA-Z]+\*?", " ", text)
    text = re.sub(r"[\$\\{}*#_`~|<>^]", " ", text)
    # Extract alphanumeric word tokens
    return re.findall(r"[0-9A-Za-zÀ-ÖØ-öø-ÿ]+", text)


def fetch_drive_listing() -> list[dict]:
    cmd = [
        "gdrive",
        "readonly",
        "ls",
        DRIVE_FOLDER_ID,
        "--max",
        "0",
        "--json",
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, check=True)
    items = json.loads(res.stdout)
    return items


def export_drive_doc(item: dict) -> dict:
    DRIVE_CACHE_DIR.mkdir(parents=True, exist_ok=True)
    doc_id = item["id"]
    name = item["name"]
    mime = item.get("mimeType", "")
    out_path = DRIVE_CACHE_DIR / f"{doc_id}.md"

    if not out_path.exists() or out_path.stat().st_size == 0:
        cmd = [
            "gdrive",
            "readonly",
            "export",
            doc_id,
            str(out_path),
            "--format",
            "md",
        ]
        subprocess.run(cmd, capture_output=True, text=True, check=True)

    content = out_path.read_text(encoding="utf-8", errors="replace")
    words = strip_markup_plain_words(content, is_tex=False)
    lesson_id = extract_lesson_id(name)

    return {
        "id": doc_id,
        "lesson_id": lesson_id,
        "name": name,
        "mimeType": mime,
        "format": "Google Doc (exported md)" if "document" in mime else mime,
        "size_bytes": int(item.get("size", 0) or 0),
        "modifiedTime": item.get("modifiedTime", ""),
        "word_count": len(words),
        "char_count": len(content),
    }


def load_or_fetch_drive(offline: bool) -> list[dict]:
    if offline:
        if not BASELINE_PATH.exists():
            raise FileNotFoundError(f"Offline mode requested but {BASELINE_PATH} not found.")
        data = json.loads(BASELINE_PATH.read_text(encoding="utf-8"))
        return data["lessons"]

    items = fetch_drive_listing()
    lessons = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        futures = [pool.submit(export_drive_doc, item) for item in items]
        for fut in concurrent.futures.as_completed(futures):
            lessons.append(fut.result())

    lessons.sort(key=lambda x: natural_lesson_key(x["lesson_id"]))

    baseline = {
        "drive_folder_id": DRIVE_FOLDER_ID,
        "drive_folder_name": "Lezioni Gemini/",
        "total_lessons": len(lessons),
        "lessons": lessons,
    }
    BASELINE_PATH.parent.mkdir(parents=True, exist_ok=True)
    BASELINE_PATH.write_text(json.dumps(baseline, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return lessons


def inspect_zip() -> tuple[list[dict], dict[str, dict], list[str]]:
    with zipfile.ZipFile(ZIP_PATH, "r") as zf:
        zip_files = [
            {"filename": info.filename, "file_size": info.file_size, "compress_size": info.compress_size}
            for info in zf.infolist()
        ]
        tex_names = [f["filename"] for f in zip_files if f["filename"].endswith(".tex")]
        if not tex_names:
            raise RuntimeError("No .tex file found in zip archive.")

        tex_content = zf.read(tex_names[0]).decode("utf-8", errors="replace")

    lines = tex_content.splitlines()
    chapters = []
    section_starts = []

    for idx, line in enumerate(lines):
        m_chap = re.match(r"^\s*\\chapter\*?\{(.+?)\}\s*$", line)
        if m_chap:
            chapters.append(m_chap.group(1).strip())
        m_sec = re.match(r"^\s*\\section\*?\{(.+?)\}\s*$", line)
        if m_sec:
            section_starts.append((idx, m_sec.group(1).strip()))

    sections = {}
    for i, (start_idx, sec_title) in enumerate(section_starts):
        end_idx = section_starts[i + 1][0] if i + 1 < len(section_starts) else len(lines)
        # Exclude any trailing \chapter{...} line belonging to the next module
        body_lines = []
        for l in lines[start_idx + 1 : end_idx]:
            if re.match(r"^\s*\\chapter\*?\{", l):
                break
            if re.match(r"^\s*\\end\{document\}", l):
                break
            body_lines.append(l)
        body = "\n".join(body_lines)
        words = strip_markup_plain_words(body, is_tex=True)
        lesson_id = extract_lesson_id(sec_title)
        sections[lesson_id] = {
            "lesson_id": lesson_id,
            "section_title": sec_title,
            "line_start": start_idx + 1,
            "line_end": end_idx,
            "word_count": len(words),
            "char_count": len(body),
        }

    return zip_files, sections, chapters


def generate_report(drive_lessons: list[dict], zip_files: list[dict], zip_sections: dict[str, dict], chapters: list[str]) -> dict:
    drive_by_id = {d["lesson_id"]: d for d in drive_lessons}
    all_ids = sorted(set(drive_by_id.keys()) | set(zip_sections.keys()), key=natural_lesson_key)

    rows = []
    counts = {"OK": 0, "MANCANTE": 0, "TRONCATA": 0, "SCOSTAMENTO > 2%": 0, "EXTRA_ZIP": 0}

    for lid in all_ids:
        d = drive_by_id.get(lid)
        z = zip_sections.get(lid)

        if d and not z:
            status = "MANCANTE"
            counts["MANCANTE"] += 1
            delta_str = "N/A"
        elif z and not d:
            status = "EXTRA_ZIP"
            counts["EXTRA_ZIP"] += 1
            delta_str = "N/A"
        else:
            dw = d["word_count"]
            zw = z["word_count"]
            delta_pct = ((zw - dw) / dw * 100.0) if dw > 0 else 0.0
            delta_str = f"{delta_pct:+.2f}%"
            if zw < dw * 0.5:
                status = "TRONCATA"
                counts["TRONCATA"] += 1
            elif abs(delta_pct) > 2.0:
                status = "SCOSTAMENTO > 2%"
                counts["SCOSTAMENTO > 2%"] += 1
            else:
                status = "OK"
                counts["OK"] += 1

        rows.append({
            "lesson_id": lid,
            "drive_name": d["name"] if d else "—",
            "drive_fmt": d["format"] if d else "—",
            "drive_words": d["word_count"] if d else 0,
            "zip_title": z["section_title"] if z else "—",
            "zip_words": z["word_count"] if z else 0,
            "delta_str": delta_str,
            "status": status,
        })

    total_drive_words = sum(d["word_count"] for d in drive_lessons)
    total_zip_words = sum(z["word_count"] for z in zip_sections.values())
    total_delta = ((total_zip_words - total_drive_words) / total_drive_words * 100.0) if total_drive_words > 0 else 0.0

    md = []
    md.append("# Audit Sorgenti QFT2\n")
    md.append("## Path delle Risorse nel Container\n")
    md.append(f"- **Repository Git**: `{REPO_ROOT}`")
    md.append(f"- **Archivio Zip**: `{ZIP_PATH}`")
    md.append(f"- **Cartella Google Drive**: `Lezioni Gemini/` (Drive ID: `{DRIVE_FOLDER_ID}`)")
    md.append(f"- **Baseline JSON offline**: `{BASELINE_PATH}`\n")

    md.append("## Struttura dell'Archivio Zip\n")
    for f in zip_files:
        md.append(f"- `{f['filename']}` ({f['file_size']:,} bytes)")
    md.append(f"\nCapitoli rilevati in `QFT2_Lezioni_Compilabile.tex` ({len(chapters)}):")
    for c in chapters:
        md.append(f"- {c}")
    md.append("")

    md.append("## Riepilogo Confronto 1:1 (Drive vs Zip)\n")
    md.append(f"- **Lezioni su Google Drive**: {len(drive_lessons)}")
    md.append(f"- **Sezioni `.tex` nello Zip**: {len(zip_sections)}")
    md.append(f"- **Parole testo puro totali (Drive)**: {total_drive_words:,}")
    md.append(f"- **Parole testo puro totali (Zip)**: {total_zip_words:,} ({total_delta:+.2f}%)")
    md.append(f"- **Esito per stato**: OK={counts['OK']}, MANCANTE={counts['MANCANTE']}, TRONCATA={counts['TRONCATA']}, SCOSTAMENTO > 2%={counts['SCOSTAMENTO > 2%']}, EXTRA_ZIP={counts['EXTRA_ZIP']}\n")

    md.append("## Tabella Comparativa 1:1\n")
    md.append("| Lezione | Titolo Drive | Formato | Parole Drive | Sezione Zip | Parole Zip | Scostamento | Stato |")
    md.append("|---|---|---|---|---|---|---|---|")
    for r in rows:
        md.append(
            f"| {r['lesson_id']} | {r['drive_name']} | {r['drive_fmt']} | {r['drive_words']} | "
            f"{r['zip_title']} | {r['zip_words']} | {r['delta_str']} | {r['status']} |"
        )
    md.append("")

    REPORT_PATH.write_text("\n".join(md), encoding="utf-8")
    return {
        "drive_count": len(drive_lessons),
        "zip_count": len(zip_sections),
        "total_drive_words": total_drive_words,
        "total_zip_words": total_zip_words,
        "total_delta": total_delta,
        "counts": counts,
    }


def main():
    parser = argparse.ArgumentParser(description="Audit QFT2 Drive vs Zip sources")
    parser.add_argument("--offline", action="store_true", help="Use cached drive_baseline.json instead of querying Drive")
    args = parser.parse_args()

    drive_lessons = load_or_fetch_drive(offline=args.offline)
    zip_files, zip_sections, chapters = inspect_zip()
    summary = generate_report(drive_lessons, zip_files, zip_sections, chapters)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
