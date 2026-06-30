from pathlib import Path

def builder_root() -> Path:
    return Path(__file__).resolve().parents[1]

def knowledge_base_root() -> Path:
    root = builder_root()
    if root.name == "Builder":
        return root.parent
    return root

def relative_href_from_index(target: str) -> str:
    clean = target.replace("\\", "/").lstrip("/")
    while clean.startswith("Index/"):
        clean = clean[len("Index/"):]
    return "../" + clean
