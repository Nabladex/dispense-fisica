#!/usr/bin/env python3
"""
Deterministic export and quantitative audit of Statistical Mechanics sources
from Google Drive ('Lezioni Gemini' and 'Nabladex - Dispense complete').

Usage:
  python3 statmech/scripts/export_and_audit_drive.py          # Online export + audit
  python3 statmech/scripts/export_and_audit_drive.py --offline # Offline re-audit from local raw files
"""

import argparse
import concurrent.futures
import json
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path

from audit_utils import (
    compute_sha256,
    count_text_stats,
    extract_lesson_id,
    natural_lesson_key,
    sanitize_filename,
)

REPO_ROOT = Path("/home/antigravity/Nabladex/dispense-fisica")
STATMECH_DIR = REPO_ROOT / "statmech"
RAW_LEZIONI_DIR = STATMECH_DIR / "sources_raw" / "lezioni_gemini"
RAW_DISPENSE_DIR = STATMECH_DIR / "sources_raw" / "dispense_complete"
BASELINE_PATH = STATMECH_DIR / "scripts" / "drive_baseline.json"
REPORT_PATH = STATMECH_DIR / "audit_report.md"

LEZIONI_GEMINI_FOLDER_ID = "1KON5ydYoeyqmM7nnT_5hyldXtvs6ot45"
DISPENSE_COMPLETE_FOLDER_ID = "1sjaJEnmT3aHHR-5RVxkLCsDxpJLCx4uJ"

DOC_MIME = "application/vnd.google-apps.document"
FOLDER_MIME = "application/vnd.google-apps.folder"


def is_statmech_item(name: str, source_folder: str) -> bool:
    """
    Filter rule: in Lezioni Gemini all numbered lessons (1.1 .. 6.4) belong to StatMech;
    in Dispense complete only StatMech files belong to StatMech.
    """
    lower = name.lower()
    if source_folder == "dispense_complete":
        return "statmech" in lower or "stat_mech" in lower or "statistical" in lower
    # For Lezioni Gemini, check if it looks like a StatMech lesson or exclude explicit other courses
    other_courses = ("qft", "quantum field", "elettromagnetismo", "meccanica quantistica")
    if any(k in lower for k in other_courses):
        return False
    return True


def fetch_drive_listing(folder_id: str) -> list[dict]:
    cmd = ["gdrive", "readonly", "ls", folder_id, "--max", "0", "--json"]
    res = subprocess.run(cmd, capture_output=True, text=True, check=True)
    return json.loads(res.stdout)


def export_or_download_lesson(item: dict) -> dict:
    RAW_LEZIONI_DIR.mkdir(parents=True, exist_ok=True)
    doc_id = item["id"]
    name = item["name"]
    mime = item.get("mimeType", "")
    safe_base = sanitize_filename(name)

    if mime == DOC_MIME:
        out_path = RAW_LEZIONI_DIR / f"{safe_base}.md"
        if not out_path.exists() or out_path.stat().st_size == 0:
            subprocess.run(
                ["gdrive", "readonly", "export", doc_id, str(out_path), "--format", "md"],
                capture_output=True,
                text=True,
                check=True,
            )
        export_format = "Google Doc -> md"
    else:
        out_path = RAW_LEZIONI_DIR / safe_base
        if not out_path.exists() or out_path.stat().st_size == 0:
            subprocess.run(
                ["gdrive", "readonly", "download", doc_id, "--out", str(out_path)],
                capture_output=True,
                text=True,
                check=True,
            )
        export_format = f"raw ({mime})"

    is_text = out_path.suffix.lower() in {".md", ".txt", ".tex"}
    stats = {"lines": 0, "chars": 0, "words": 0}
    if is_text:
        content = out_path.read_text(encoding="utf-8", errors="replace")
        stats = count_text_stats(content, is_tex=(out_path.suffix.lower() == ".tex"))

    return {
        "id": doc_id,
        "lesson_id": extract_lesson_id(name),
        "name": name,
        "mimeType": mime,
        "format": export_format,
        "drive_size_bytes": int(item.get("size", 0) or 0),
        "modifiedTime": item.get("modifiedTime", ""),
        "local_path": str(out_path.relative_to(REPO_ROOT)),
        "local_size_bytes": out_path.stat().st_size,
        "sha256": compute_sha256(out_path),
        "lines": stats["lines"],
        "chars": stats["chars"],
        "words": stats["words"],
    }


def download_dispense_item(item: dict) -> dict:
    RAW_DISPENSE_DIR.mkdir(parents=True, exist_ok=True)
    file_id = item["id"]
    name = item["name"]
    mime = item.get("mimeType", "")
    safe_name = sanitize_filename(name)
    out_path = RAW_DISPENSE_DIR / safe_name

    if not out_path.exists() or out_path.stat().st_size == 0:
        if mime == DOC_MIME:
            out_path = RAW_DISPENSE_DIR / f"{safe_name}.md"
            subprocess.run(
                ["gdrive", "readonly", "export", file_id, str(out_path), "--format", "md"],
                capture_output=True,
                text=True,
                check=True,
            )
        else:
            subprocess.run(
                ["gdrive", "readonly", "download", file_id, "--out", str(out_path)],
                capture_output=True,
                text=True,
                check=True,
            )

    return {
        "id": file_id,
        "name": name,
        "mimeType": mime,
        "drive_size_bytes": int(item.get("size", 0) or 0),
        "modifiedTime": item.get("modifiedTime", ""),
        "local_path": str(out_path.relative_to(REPO_ROOT)),
        "local_size_bytes": out_path.stat().st_size,
        "sha256": compute_sha256(out_path),
    }


def parse_complete_tex(tex_path: Path) -> dict:
    """Parse Dispense_StatMech_Complete_Ordinate.tex into chapters, sections, stats, and anomalies."""
    text = tex_path.read_text(encoding="utf-8", errors="replace")
    full_stats = count_text_stats(text, is_tex=True)

    # Extract chapters
    chapters = re.findall(r"\\chapter\*?\{([^}]+)\}", text)

    # Split by \section{...}
    section_pattern = re.compile(r"\\section\*?\{([^}]+)\}")
    matches = list(section_pattern.finditer(text))

    sections = []
    for idx, m in enumerate(matches):
        title = m.group(1).strip()
        start = m.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
        body = text[start:end]
        stats = count_text_stats(body, is_tex=True)

        id_match = re.search(r"\b(\d+(?:\.\d+)+)\b", title)
        unit_id = id_match.group(1) if id_match else title

        sections.append(
            {
                "unit_id": unit_id,
                "title": title,
                "lines": stats["lines"],
                "chars": stats["chars"],
                "words": stats["words"],
            }
        )

    # Scan for anomalies in .tex
    anomalies = {
        "verbatim_blocks": len(re.findall(r"\\begin\{verbatim\}", text)),
        "lstlisting_blocks": len(re.findall(r"\\begin\{lstlisting\}", text)),
        "includegraphics_calls": len(re.findall(r"\\includegraphics", text)),
        "figure_envs": len(re.findall(r"\\begin\{figure\}", text)),
        "todo_markers": len(re.findall(r"\b(?:TODO|FIXME|XXX)\b", text)),
    }

    return {
        "path": str(tex_path.relative_to(REPO_ROOT)),
        "chapters": chapters,
        "full_stats": full_stats,
        "sections_count": len(sections),
        "sections_word_sum": sum(s["words"] for s in sections),
        "sections": sections,
        "anomalies": anomalies,
    }


def scan_md_anomalies(lessons: list[dict]) -> dict:
    """Scan exported Markdown lessons for images, verbatim/code blocks, citation artifacts."""
    total_code_fences = 0
    total_md_images = 0
    lessons_with_trailing_citations = 0

    for les in lessons:
        p = REPO_ROOT / les["local_path"]
        if not p.exists() or p.suffix.lower() != ".md":
            continue
        txt = p.read_text(encoding="utf-8", errors="replace")
        total_code_fences += len(re.findall(r"^```", txt, flags=re.MULTILINE)) // 2
        total_md_images += len(re.findall(r"!\[[^\]]*\]\([^)]+\)", txt))
        # Check for trailing numeric citation lists like "1-3." or "1, 4, 5:"
        if re.search(r"\b\d+(?:,\s*\d+|-\d+)+\s*[.:\\]", txt):
            lessons_with_trailing_citations += 1

    return {
        "markdown_code_fences": total_code_fences,
        "markdown_images": total_md_images,
        "lessons_with_inline_numeric_citations": lessons_with_trailing_citations,
    }


def build_comparison(lessons: list[dict], tex_sections: list[dict]) -> tuple[list[dict], dict]:
    tex_by_id = {s["unit_id"]: s for s in tex_sections}
    drive_by_id = {l["lesson_id"]: l for l in lessons}

    all_ids = sorted(set(drive_by_id.keys()) | set(tex_by_id.keys()), key=natural_lesson_key)
    rows = []
    status_counts = {"OK": 0, "SCOSTAMENTO > 2%": 0, "MANCANTE": 0, "TRONCATA": 0, "EXTRA_TEX": 0}

    for uid in all_ids:
        d = drive_by_id.get(uid)
        t = tex_by_id.get(uid)
        if d and not t:
            status = "MANCANTE"
            delta_pct = None
        elif t and not d:
            status = "EXTRA_TEX"
            delta_pct = None
        else:
            dw = d["words"]
            tw = t["words"]
            delta_pct = ((tw - dw) / dw * 100.0) if dw > 0 else 0.0
            if tw < 0.5 * dw:
                status = "TRONCATA"
            elif abs(delta_pct) > 2.0:
                status = "SCOSTAMENTO > 2%"
            else:
                status = "OK"

        status_counts[status] += 1
        rows.append(
            {
                "lesson_id": uid,
                "drive_name": d["name"] if d else "—",
                "drive_words": d["words"] if d else 0,
                "tex_title": t["title"] if t else "—",
                "tex_words": t["words"] if t else 0,
                "delta_pct": delta_pct,
                "status": status,
            }
        )

    return rows, status_counts


def write_report(baseline: dict) -> None:
    lessons = baseline["lezioni_gemini"]["files"]
    dispense_files = baseline["dispense_complete"]["files"]
    tex_info = baseline["dispense_complete"]["tex_analysis"]
    comparison = baseline["comparison"]["rows"]
    status_counts = baseline["comparison"]["status_counts"]
    excluded = baseline["excluded_files"]

    total_drive_lines = sum(x["lines"] for x in lessons)
    total_drive_chars = sum(x["chars"] for x in lessons)
    total_drive_words = sum(x["words"] for x in lessons)

    tex_words = tex_info["sections_word_sum"]
    overall_delta = ((tex_words - total_drive_words) / total_drive_words * 100.0) if total_drive_words else 0.0

    lines = [
        "# Audit Sorgenti Statistical Mechanics",
        "",
        "## Micro-chat 1 — Censimento Drive, Export e Baseline",
        "",
        f"- **Timestamp (UTC)**: `{baseline['timestamp_utc']}`",
        f"- **Repository Git**: `{REPO_ROOT}` (branch `wip/statmech`)",
        f"- **Cartella Drive 1 (`Lezioni Gemini`)**: ID `{LEZIONI_GEMINI_FOLDER_ID}` -> esportata in `statmech/sources_raw/lezioni_gemini/`",
        f"- **Cartella Drive 2 (`Nabladex - Dispense complete`)**: ID `{DISPENSE_COMPLETE_FOLDER_ID}` -> scaricata in `statmech/sources_raw/dispense_complete/`",
        f"- **Baseline JSON offline**: `statmech/scripts/drive_baseline.json`",
        "",
        "### 1. Inventario `Lezioni Gemini` (singole lezioni)",
        "",
        f"Totale file esportati: **{len(lessons)}** | Righe totali: **{total_drive_lines:,}** | Caratteri totali: **{total_drive_chars:,}** | Parole testo puro totali: **{total_drive_words:,}**",
        "",
        "| ID | Nome Drive | Formato | Righe | Caratteri | Parole (testo puro) | File locale |",
        "|---|---|---|---:|---:|---:|---|",
    ]

    for x in lessons:
        lines.append(
            f"| {x['lesson_id']} | {x['name']} | {x['format']} | {x['lines']:,} | {x['chars']:,} | {x['words']:,} | `{Path(x['local_path']).name}` |"
        )

    lines.extend(
        [
            "",
            "### 2. Inventario `Nabladex - Dispense complete`",
            "",
        ]
    )
    for f in dispense_files:
        lines.append(f"- `{f['name']}` (`{f['mimeType']}`, {f['local_size_bytes']:,} bytes, SHA-256: `{f['sha256'][:12]}...`) -> `{f['local_path']}`")

    lines.extend(
        [
            "",
            f"Analisi di `{tex_info['path']}`:",
            f"- **Capitoli rilevati ({len(tex_info['chapters'])})**: " + "; ".join(tex_info["chapters"]),
            f"- **Sezioni rilevate**: {tex_info['sections_count']}",
            f"- **Parole testo puro totali (file intero)**: {tex_info['full_stats']['words']:,} (righe: {tex_info['full_stats']['lines']:,}, caratteri: {tex_info['full_stats']['chars']:,})",
            f"- **Parole testo puro (somma sezioni)**: {tex_info['sections_word_sum']:,}",
            "",
            "### 3. Confronto Quantitativo: `Lezioni Gemini` vs `Dispense_StatMech_Complete_Ordinate.tex`",
            "",
            f"- **Parole pure `Lezioni Gemini` (29 file)**: **{total_drive_words:,}**",
            f"- **Parole pure `Dispense_StatMech_Complete_Ordinate.tex` ({tex_info['sections_count']} sezioni)**: **{tex_words:,}** ({overall_delta:+.2f}%)",
            f"- **Esito per stato**: " + ", ".join(f"{k}={v}" for k, v in status_counts.items()),
            "",
            "| ID | Titolo Drive | Parole Drive | Sezione `.tex` | Parole `.tex` | Scostamento | Stato |",
            "|---|---|---:|---|---:|---:|---|",
        ]
    )

    for r in comparison:
        delta_str = f"{r['delta_pct']:+.2f}%" if r["delta_pct"] is not None else "—"
        lines.append(
            f"| {r['lesson_id']} | {r['drive_name']} | {r['drive_words']:,} | {r['tex_title']} | {r['tex_words']:,} | {delta_str} | **{r['status']}** |"
        )

    lines.extend(
        [
            "",
            "### 4. File esclusi, immagini, esercizi e anomalie rilevate",
            "",
            f"- **File esclusi (altri corsi)**: {len(excluded)}" + ("" if not excluded else " (" + ", ".join(e["name"] for e in excluded) + ")"),
            f"- **Immagini/Figure in `.tex`**: `\\includegraphics` = {tex_info['anomalies']['includegraphics_calls']}, `\\begin{{figure}}` = {tex_info['anomalies']['figure_envs']}",
            f"- **Blocchi `verbatim` / `lstlisting` in `.tex`**: `verbatim` = {tex_info['anomalies']['verbatim_blocks']}, `lstlisting` = {tex_info['anomalies']['lstlisting_blocks']}",
            f"- **Marker `TODO`/`FIXME`/`XXX` in `.tex`**: {tex_info['anomalies']['todo_markers']}",
            f"- **Markdown export (`Lezioni Gemini`)**: code fences = {baseline['lezioni_gemini']['anomalies']['markdown_code_fences']}, immagini = {baseline['lezioni_gemini']['anomalies']['markdown_images']}, lezioni con numeri di citazione inline = {baseline['lezioni_gemini']['anomalies']['lessons_with_inline_numeric_citations']}/{len(lessons)}",
            "",
        ]
    )

    REPORT_PATH.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Export and audit Statistical Mechanics Drive sources.")
    parser.add_argument("--offline", action="store_true", help="Re-run audit using local raw files and baseline.")
    args = parser.parse_args()

    if args.offline:
        if not BASELINE_PATH.exists():
            raise FileNotFoundError(f"Offline mode requested but {BASELINE_PATH} does not exist.")
        baseline = json.loads(BASELINE_PATH.read_text(encoding="utf-8"))
        # Recompute local stats deterministically from disk
        for les in baseline["lezioni_gemini"]["files"]:
            p = REPO_ROOT / les["local_path"]
            if p.suffix.lower() in {".md", ".txt", ".tex"}:
                txt = p.read_text(encoding="utf-8", errors="replace")
                st = count_text_stats(txt, is_tex=(p.suffix.lower() == ".tex"))
                les.update(st)
            les["sha256"] = compute_sha256(p)
            les["local_size_bytes"] = p.stat().st_size
        tex_path = RAW_DISPENSE_DIR / "Dispense_StatMech_Complete_Ordinate.tex"
        baseline["dispense_complete"]["tex_analysis"] = parse_complete_tex(tex_path)
        baseline["lezioni_gemini"]["anomalies"] = scan_md_anomalies(baseline["lezioni_gemini"]["files"])
        rows, status_counts = build_comparison(
            baseline["lezioni_gemini"]["files"],
            baseline["dispense_complete"]["tex_analysis"]["sections"],
        )
        baseline["comparison"] = {"rows": rows, "status_counts": status_counts}
        BASELINE_PATH.write_text(json.dumps(baseline, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        write_report(baseline)
        print("Offline audit completed.")
        return

    excluded_files = []

    raw_lezioni_items = fetch_drive_listing(LEZIONI_GEMINI_FOLDER_ID)
    statmech_lezioni_items = []
    for it in raw_lezioni_items:
        if it.get("mimeType") == FOLDER_MIME:
            excluded_files.append({"folder": "Lezioni Gemini", "name": it["name"], "reason": "subfolder"})
        elif is_statmech_item(it["name"], "lezioni_gemini"):
            statmech_lezioni_items.append(it)
        else:
            excluded_files.append({"folder": "Lezioni Gemini", "name": it["name"], "reason": "other course"})

    raw_dispense_items = fetch_drive_listing(DISPENSE_COMPLETE_FOLDER_ID)
    statmech_dispense_items = []
    for it in raw_dispense_items:
        if it.get("mimeType") == FOLDER_MIME:
            excluded_files.append({"folder": "Dispense complete", "name": it["name"], "reason": "subfolder"})
        elif is_statmech_item(it["name"], "dispense_complete"):
            statmech_dispense_items.append(it)
        else:
            excluded_files.append({"folder": "Dispense complete", "name": it["name"], "reason": "other course"})

    lessons = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        futures = [pool.submit(export_or_download_lesson, it) for it in statmech_lezioni_items]
        for fut in concurrent.futures.as_completed(futures):
            lessons.append(fut.result())

    lessons.sort(key=lambda x: natural_lesson_key(x["lesson_id"]))

    dispense_files = [download_dispense_item(it) for it in statmech_dispense_items]
    dispense_files.sort(key=lambda x: x["name"])

    tex_path = RAW_DISPENSE_DIR / "Dispense_StatMech_Complete_Ordinate.tex"
    tex_analysis = parse_complete_tex(tex_path)
    md_anomalies = scan_md_anomalies(lessons)
    rows, status_counts = build_comparison(lessons, tex_analysis["sections"])

    baseline = {
        "timestamp_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "lezioni_gemini": {
            "folder_id": LEZIONI_GEMINI_FOLDER_ID,
            "file_count": len(lessons),
            "total_lines": sum(x["lines"] for x in lessons),
            "total_chars": sum(x["chars"] for x in lessons),
            "total_words": sum(x["words"] for x in lessons),
            "anomalies": md_anomalies,
            "files": lessons,
        },
        "dispense_complete": {
            "folder_id": DISPENSE_COMPLETE_FOLDER_ID,
            "files": dispense_files,
            "tex_analysis": tex_analysis,
        },
        "excluded_files": excluded_files,
        "comparison": {
            "rows": rows,
            "status_counts": status_counts,
        },
    }

    BASELINE_PATH.write_text(json.dumps(baseline, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    write_report(baseline)
    print(f"Exported {len(lessons)} lessons and {len(dispense_files)} dispense files. Report written to {REPORT_PATH}.")


if __name__ == "__main__":
    main()
