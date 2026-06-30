from pathlib import Path
from datetime import datetime
import html
import subprocess

from .config import FOLDER_DESCRIPTIONS, STARTER_DOCUMENTS
from .portable import relative_href_from_index
from .utils import find_libreoffice

ROOT_README = """GH Knowledge Base

This is your portable personal documentation and project library.

Start from:
  Index/Master Index.odt
  Index/Master Index.pdf

This V3 runnable starter uses relative links so the whole Knowledge Base folder can be moved.
"""

def ensure_structure(base_path: Path):
    base_path.mkdir(parents=True, exist_ok=True)
    (base_path / "Builder").mkdir(parents=True, exist_ok=True)
    for folder in FOLDER_DESCRIPTIONS:
        (base_path / folder).mkdir(parents=True, exist_ok=True)

def safe_write_text(path: Path, text: str, overwrite=False):
    if path.exists() and not overwrite:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return True

def create_readmes(base_path: Path, overwrite=False):
    safe_write_text(base_path / "README.txt", ROOT_README, overwrite)
    for folder, desc in FOLDER_DESCRIPTIONS.items():
        p = base_path / folder / "README.txt"
        safe_write_text(
            p,
            f"""{folder}

Purpose:
{desc}

Created:
{datetime.now().strftime('%Y-%m-%d %H:%M')}
""",
            overwrite,
        )

def create_master_index_txt(base_path: Path):
    p = base_path / "Index" / "Master Index.txt"
    lines = [
        "GH Knowledge Base - Master Index",
        "=" * 34,
        "",
        "Main Documentation",
        "------------------",
    ]
    for title, source, pdf in STARTER_DOCUMENTS:
        lines += ["", title, f"  Source: {relative_href_from_index(source)}", f"  PDF:    {relative_href_from_index(pdf)}"]
    lines += ["", "Folder Guide", "------------"]
    for folder, desc in FOLDER_DESCRIPTIONS.items():
        lines += ["", folder, f"  {desc}", f"  Link: {relative_href_from_index(folder)}"]
    p.write_text("\n".join(lines), encoding="utf-8")
    return p

def create_temp_html(base_path: Path):
    p = base_path / "Index" / "_Master_Index_Temp_For_ODT.html"

    doc_rows = []
    for title, source, pdf in STARTER_DOCUMENTS:
        doc_rows.append(f"""
<tr>
<td><strong>{html.escape(title)}</strong></td>
<td><a href="{html.escape(relative_href_from_index(source))}">Open editable source document</a></td>
<td><a href="{html.escape(relative_href_from_index(pdf))}">Open finished PDF</a></td>
</tr>""")

    folder_rows = []
    for folder, desc in FOLDER_DESCRIPTIONS.items():
        folder_rows.append(f"""
<tr>
<td><a href="{html.escape(relative_href_from_index(folder))}">{html.escape(folder)}</a></td>
<td>{html.escape(desc)}</td>
</tr>""")

    html_text = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>GH Knowledge Base - Master Index</title>
<style>
body {{ font-family: Arial, sans-serif; font-size: 11pt; }}
h1 {{ color: #1f4e79; }}
h2 {{ color: #2f5597; border-bottom: 1px solid #cccccc; }}
table {{ border-collapse: collapse; width: 100%; margin-bottom: 20px; }}
th, td {{ border: 1px solid #cccccc; padding: 8px; vertical-align: top; }}
th {{ background-color: #e8f0fa; }}
a {{ color: #0563c1; }}
</style>
</head>
<body>
<h1>GH Knowledge Base - Master Index</h1>
<p>Portable V3 runnable starter. Links are relative so the full folder can be moved.</p>
<p>In LibreOffice Writer, use <strong>Ctrl + Click</strong> to open links.</p>

<h2>Main Documentation</h2>
<table>
<tr><th>Section</th><th>Editable Source</th><th>Finished PDF</th></tr>
{''.join(doc_rows)}
</table>

<h2>Folder Guide</h2>
<table>
<tr><th>Folder</th><th>What it should contain</th></tr>
{''.join(folder_rows)}
</table>
</body>
</html>
"""
    p.write_text(html_text, encoding="utf-8")
    return p

def convert_with_libreoffice(input_path: Path, output_format: str, outdir: Path):
    soffice = find_libreoffice()
    if not soffice:
        return False, "LibreOffice command not found"

    try:
        result = subprocess.run(
            [soffice, "--headless", "--convert-to", output_format, "--outdir", str(outdir), str(input_path)],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            timeout=120,
        )
        if result.returncode != 0:
            return False, result.stderr.strip() or result.stdout.strip()
        return True, result.stdout.strip()
    except Exception as exc:
        return False, str(exc)

def rebuild_master_index(base_path: Path):
    index = base_path / "Index"
    index.mkdir(parents=True, exist_ok=True)
    txt = create_master_index_txt(base_path)
    html_path = create_temp_html(base_path)
    odt = index / "Master Index.odt"
    pdf = index / "Master Index.pdf"

    if odt.exists():
        odt.unlink()
    if pdf.exists():
        pdf.unlink()

    ok, msg = convert_with_libreoffice(html_path, "odt", index)
    if not ok:
        return {"ok": False, "message": f"Could not create ODT: {msg}", "txt": txt, "html": html_path, "odt": None, "pdf": None}

    generated = index / "_Master_Index_Temp_For_ODT.odt"
    if generated.exists():
        generated.rename(odt)

    if odt.exists():
        convert_with_libreoffice(odt, "pdf", index)

    return {"ok": True, "message": "V3 Master Index rebuilt.", "txt": txt, "html": html_path, "odt": odt if odt.exists() else None, "pdf": pdf if pdf.exists() else None}

def create_everything(base_path: Path, overwrite_readmes=False):
    ensure_structure(base_path)
    create_readmes(base_path, overwrite_readmes)
    return rebuild_master_index(base_path)
