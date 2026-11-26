"""Đối chiếu số liệu: mọi con số trong báo cáo giao nộp phải truy vết được tới file log/cấu hình.

Phạm vi quét báo cáo : output/**/*.md, output/**/*.docx, README.md
Kho nguồn số liệu    : output/**/*.csv|json|yaml, work/**/*.csv|json|yaml|txt, src/configs/*
Quy tắc khớp         : số trong báo cáo có d chữ số thập phân khớp nếu một số trong nguồn làm tròn d chữ số cho cùng giá trị.
Đây là công cụ sàng lọc: "chưa truy vết được" nghĩa là người kiểm cần xem tay (có thể là số suy ra, số tài liệu tham khảo...).
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORT_GLOBS = ["output/**/*.md", "output/**/*.docx", "README.md"]
SOURCE_GLOBS = ["output/**/*.csv", "output/**/*.json", "output/**/*.yaml",
                "work/**/*.csv", "work/**/*.json", "work/**/*.yaml", "work/**/*.txt",
                "src/configs/*.yaml", "src/configs/*.json"]
SKIP_LINE = re.compile(r"doi|Ocean Eng|Neurocomputing|Intell|J\. Ocean|Journal|Renew|ISSN|http", re.I)
NUM = re.compile(r"(?<![\w.])(\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:[.,]\d+)?)(?![\w])")


NOTES = []


def read_docx(p):
    import io
    import subprocess
    import docx
    try:
        d = docx.Document(str(p))
    except Exception:
        rel = str(p.relative_to(ROOT)).replace("\\", "/")
        blob = subprocess.run(["git", "show", f"HEAD:{rel}"], cwd=ROOT, capture_output=True).stdout
        d = docx.Document(io.BytesIO(blob))
        NOTES.append(f"{rel}: file đang bị khoá hoặc không mở được; đã đọc bản commit HEAD, không phải bản đang sửa.")
    lines = [x.text for x in d.paragraphs]
    for t in d.tables:
        for r in t.rows:
            lines.append(" | ".join(c.text for c in r.cells))
    return lines


def to_float(tok):
    t = tok
    if re.fullmatch(r"\d{1,3}(,\d{3})+(\.\d+)?", t):
        t = t.replace(",", "")
    else:
        t = t.replace(",", ".")
    try:
        return float(t), (len(t.split(".")[1]) if "." in t else 0)
    except ValueError:
        return None, 0


def build_source_sets():
    sets = {d: set() for d in range(0, 8)}
    nfiles = 0
    for g in SOURCE_GLOBS:
        for p in ROOT.glob(g):
            if not p.is_file():
                continue
            nfiles += 1
            txt = p.read_text(encoding="utf-8", errors="ignore")
            for m in re.finditer(r"-?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?", txt):
                try:
                    x = float(m.group(0))
                except ValueError:
                    continue
                for d in range(0, 8):
                    sets[d].add(round(abs(x), d))
    return sets, nfiles


def interesting(tok, val, dec):
    if dec > 0:
        return True
    if 1900 <= val <= 2100:
        return False
    return val >= 100


def main():
    sets, nfiles = build_source_sets()
    findings, checked = [], 0
    for g in REPORT_GLOBS:
        for p in sorted(ROOT.glob(g)):
            if not p.is_file():
                continue
            lines = read_docx(p) if p.suffix == ".docx" else p.read_text(encoding="utf-8", errors="ignore").splitlines()
            for ln, line in enumerate(lines, 1):
                if SKIP_LINE.search(line):
                    continue
                for m in NUM.finditer(line):
                    val, dec = to_float(m.group(1))
                    if val is None or not interesting(m.group(1), val, dec):
                        continue
                    checked += 1
                    if round(abs(val), min(dec, 7)) not in sets[min(dec, 7)]:
                        findings.append((str(p.relative_to(ROOT)), ln, m.group(1), line.strip()[:140]))
    out = ROOT / "work" / "step_4_8" / "review_notes" / "VERIFY_numbers.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    lines = ["# VERIFY: đối chiếu số liệu", "",
             f"- File nguồn quét: {nfiles}", f"- Số liệu kiểm: {checked}",
             f"- Chưa truy vết được: {len(findings)} (cần người kiểm xem tay; có thể là số suy ra hoặc số tham khảo)"]
    lines += [f"- LƯU Ý: {n}" for n in NOTES]
    lines += ["", "| File | Dòng | Số | Ngữ cảnh |", "| --- | ---: | --- | --- |"]
    for f, ln, tok, ctx in findings:
        lines.append(f"| {f} | {ln} | `{tok}` | {ctx.replace('|', '/')} |")
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"checked={checked} untraced={len(findings)} report={out}")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
