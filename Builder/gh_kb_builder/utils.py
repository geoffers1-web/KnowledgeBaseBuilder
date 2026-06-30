import subprocess
import shutil
from pathlib import Path

def find_libreoffice():
    return shutil.which("soffice") or shutil.which("libreoffice")

def open_with_default(path: Path):
    subprocess.Popen(["xdg-open", str(Path(path).expanduser())])
