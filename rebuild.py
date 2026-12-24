"""Replace the portable snapshot with the edited application, retaining the bundled dependencies."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

root = Path(__file__).resolve().parent
current = root / "Zeeshan_Portfolio.pyz"
updated = root / "Zeeshan_Portfolio_new.pyz"
if not current.is_file() or not (root / "source" / "run.py").is_file():
    raise SystemExit("Run this from the complete extracted project.")
if updated.exists():
    raise SystemExit("A previous temporary build exists. Move it before rebuilding.")
with updated.open("xb") as stream:
    stream.write(b"#!/usr/bin/env python3\n")
with ZipFile(current) as old, ZipFile(updated,"a",ZIP_DEFLATED) as new:
    for n in old.namelist():
        if not n.startswith("source/"):
            new.writestr(n,old.read(n))
    for f in sorted((root / "source").rglob("*")):
        rel = f.relative_to(root)
        if "__pycache__" in rel.parts or any(p.startswith(".") for p in rel.parts):
            continue
        if f.is_file() and not f.is_symlink() and f.suffix.lower() in {
            ".py", ".html", ".css", ".js", ".txt", ".png", ".svg", ".woff2", ".pdf"
        }:
            new.write(f,rel.as_posix())
with ZipFile(updated) as test:
    if test.testzip() is not None:
        raise SystemExit("Archive failed verification. Previous version kept.")
updated.chmod(0o755)
updated.replace(current)
print("Updated",current.name)

