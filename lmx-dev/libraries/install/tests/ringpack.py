"""Produce the unpublished ringpack-1.zip example without consulting main."""
import hashlib
import subprocess
import sys
import zipfile
from pathlib import Path


# Git blobs at ee2b924f41d9d508acedf1a3aa3aed4e9b4c3740. A shallow checkout
# with those same files already has the objects even without the old commit.
BLOBS = {
    "LICENSE": "ddd2bb12374b6290dbd9fb612d2ef8eaab6cfc06",
    "left.lm2": "69dddbfa3da7d1b7accbe4f4992ef70aa127da7a",
    "right.lm2": "c1a9b3eb331e34808e2e43d46936655dd2248b86",
    "ringpack.lm2": "cff8bb6ec42da3c8d1cd9254ff26fb0fadac10c8",
}


def build(path):
    tree = Path(__file__).resolve().parents[4]
    files = {}
    for name, oid in sorted(BLOBS.items()):
        files[name] = subprocess.check_output(["git", "cat-file", "blob", oid], cwd=tree)
    with zipfile.ZipFile(path, "x") as z:
        for name, original in files.items():
            item = zipfile.ZipInfo("ringpack/" + name, (1980, 1, 1, 0, 0, 0))
            item.create_system = 3
            item.external_attr = 0o100644 << 16
            z.writestr(item, original, compress_type=zipfile.ZIP_STORED)
    return files


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: ringpack.py NEW_ZIP")
    archive = Path(sys.argv[1])
    build(archive)
    print(archive.stat().st_size, hashlib.sha256(archive.read_bytes()).hexdigest(), archive)
