"""Quét từ ngữ vi phạm luật "không khẳng định khi chưa chứng minh" và các lỗi đã gặp.

Phạm vi: output/**/*.md, output/**/*.docx, README.md
Mỗi lần xuất hiện được liệt kê kèm ngữ cảnh; cờ "phủ định" cho biết trước từ đó có chữ không/chưa/cấm
(thường là câu nêu luật, vẫn cần người xem).
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORT_GLOBS = ["output/**/*.md", "output/**/*.docx", "README.md", "STATUS.md", "work/step_4_5/*.md", "work/step_4_6/*.md", "work/step_4_7/drafts/*.md"]
BANNED = {
    "khẳng định mạnh": r"chứng minh|chắc chắn|tuyệt đối|luôn luôn|hoàn toàn|ưu việt|vượt trội|100\s*%|\bprove[sd]?\b|\boutperform|\bsignificant(?:ly)?\b|\bsuperior\b|\bguarantee[sd]?\b|\bcertainly\b",
    "tính mới tuyệt đối": r"chưa từng|chưa có (?:bất kỳ )?công trình|lần đầu tiên|first time|novel",
    "tự khen": r"xuất sắc|tối thượng|chuẩn xác|hoàn hảo|đột phá",
    "lỗi đã gặp": r"\bPSO\b|\bCEC\b|bầy đàn|viễn thám thực địa|\bGANTT\b",
}
NEG = re.compile(r"(không|chưa|cấm|tránh|chớ)[^.\n]{0,40}$", re.I)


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


def main():
    rows, scanned = [], 0
    for g in REPORT_GLOBS:
        for p in sorted(ROOT.glob(g)):
            if not p.is_file():
                continue
            scanned += 1
            lines = read_docx(p) if p.suffix == ".docx" else p.read_text(encoding="utf-8", errors="ignore").splitlines()
            for ln, line in enumerate(lines, 1):
                for cat, rx in BANNED.items():
                    for m in re.finditer(rx, line, re.I):
                        neg = bool(NEG.search(line[:m.start()]))
                        rows.append((cat, str(p.relative_to(ROOT)), ln, m.group(0), neg, line.strip()[:150]))
    out = ROOT / "work" / "step_4_8" / "review_notes" / "VERIFY_wording.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    by_cat = {}
    for r in rows:
        by_cat[r[0]] = by_cat.get(r[0], 0) + 1
    lines = ["# VERIFY: quét từ ngữ", "", f"- File quét: {scanned}", f"- Tổng lượt xuất hiện: {len(rows)}"]
    lines += [f"  - {k}: {v}" for k, v in by_cat.items()]
    lines += [f"- LƯU Ý: {n}" for n in NOTES]
    lines += ["", "| Nhóm | File | Dòng | Từ | Phủ định? | Ngữ cảnh |", "| --- | --- | ---: | --- | --- | --- |"]
    for cat, f, ln, w, neg, ctx in rows:
        lines.append(f"| {cat} | {f} | {ln} | `{w}` | {'có' if neg else 'không'} | {ctx.replace('|', '/')} |")
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"scanned={scanned} hits={len(rows)} by_cat={by_cat} report={out}")
    return 1 if rows else 0


if __name__ == "__main__":
    sys.exit(main())
