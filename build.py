"""Rebuild the data-driven Fabric mod from the checked-in source bundle.

No Java classes or Java compilation are involved in these experimental builds.
Run: python3 build.py
"""
import base64
import hashlib
import json
import lzma
from pathlib import Path, PurePosixPath
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
DIST.mkdir(exist_ok=True)
payload = "".join((ROOT / "source.b64.txt").read_text(encoding="utf-8").split())
expected = "a92d9ddc4aff97e817d2ef784a1909723b31cc059b5cee2d643bbe19d8cbbf15"
if hashlib.sha256(payload.encode("ascii")).hexdigest() != expected:
    raise ValueError("Source bundle checksum mismatch")
files = json.loads(lzma.decompress(base64.b64decode(payload, validate=True)))
assert isinstance(files, dict) and len(files) == 272, "Unexpected file count"
for path, content in files.items():
    p = PurePosixPath(path)
    assert not p.is_absolute() and ".." not in p.parts and "\\" not in path
    assert isinstance(content, str), path
    if p.suffix in (".json", ".mcmeta"):
        json.loads(content)
meta = json.loads(files["fabric.mod.json"])
assert meta["id"] == "altar_fabric" and meta["version"] == "0.2.0"
assert meta["environment"] == "server"
assert meta["depends"]["minecraft"] == "26.3"
assert "pack.mcmeta" in files
assert any(k.endswith(".mcfunction") for k in files)
jar = DIST / "altar-arsenal-0.2.0-mc26.3-experimental.jar"
with ZipFile(jar, "w", compression=ZIP_DEFLATED, compresslevel=9) as z:
    for path, content in sorted(files.items()):
        z.writestr(path, content.encode("utf-8"))
with ZipFile(jar) as z:
    assert z.testzip() is None
    assert set(z.namelist()) == set(files)
    for path, content in files.items():
        assert z.read(path) == content.encode("utf-8")
source = DIST / "altar-arsenal-0.2.0-mc26.3-experimental-source.zip"
with ZipFile(source, "w", compression=ZIP_DEFLATED, compresslevel=9) as z:
    for path, content in sorted(files.items()):
        z.writestr("src/main/resources/" + path, content.encode("utf-8"))
    for path in ("README.md", "build.py", "source.b64.txt"):
        z.write(ROOT / path, path)
print(f"Packaged {len(files)} source files and checked every byte in {jar.name}")
print("Static checks only: no Minecraft server was started.")
