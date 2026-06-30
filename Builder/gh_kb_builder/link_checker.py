from pathlib import Path
from datetime import datetime
import re

REL_RE = re.compile(r"\.\./[^\s<>\"]+")

def generate_link_report(base_path: Path):
    txt = base_path / "Index" / "Master Index.txt"
    results = []
    if txt.exists():
        text = txt.read_text(encoding="utf-8", errors="replace")
        for m in REL_RE.finditer(text):
            href = m.group(0).rstrip(".,)")
            path = (base_path / "Index" / href).resolve()
            results.append((href, path, path.exists()))

    report_dir = base_path / "Reports"
    report_dir.mkdir(parents=True, exist_ok=True)
    report = report_dir / f"link_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"

    lines = ["GH Knowledge Base V3 Link Report", "=" * 33, ""]
    lines.append(f"Total links: {len(results)}")
    lines.append(f"Missing: {sum(1 for _, _, ok in results if not ok)}")
    lines.append("")
    for href, path, ok in results:
        lines.append(f"[{'OK' if ok else 'MISSING'}] {href} -> {path}")

    report.write_text("\n".join(lines), encoding="utf-8")
    return {"report_path": report, "total": len(results), "missing": sum(1 for _, _, ok in results if not ok)}
