"""Render build step: unpack the application bundle (code + live SQLite database) into ./app."""
import shutil
import zipfile
from pathlib import Path

here = Path(__file__).resolve().parent
target = here / "app"
if target.exists():
    shutil.rmtree(target)
with zipfile.ZipFile(here / "wakilni_app.zip") as z:
    z.extractall(target)
print("unpacked", sum(1 for _ in target.rglob("*")), "files into", target)
