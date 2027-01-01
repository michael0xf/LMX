"""Measure the published file and the sum of sizes after one extraction."""
import hashlib
import json
from pathlib import Path
import sys
import tarfile
from zipfile import ZipFile


def measure(path):
    if path.name.endswith(".tar.gz"):
        with tarfile.open(path, "r|gz") as archive:
            size = sum(item.size for item in archive if item.isfile())
    else:
        with ZipFile(path) as archive:
            size = sum(item.file_size for item in archive.infolist() if not item.is_dir())
            for item in archive.infolist():
                leaf = Path(item.filename).name
                if leaf == "LIBS.TGZ" or leaf.startswith("LMX-Libraries-"):
                    with archive.open(item) as nested:
                        digest = hashlib.sha256()
                        for block in iter(lambda: nested.read(1024 * 1024), b""):
                            digest.update(block)
                    print("INCLUDED", path.name, item.filename, digest.hexdigest())
    return {"size": path.stat().st_size, "unpacked": size}


if __name__ == "__main__":
    for source in sys.argv[1:]:
        file = Path(source)
        print("MEASURED", json.dumps({file.name: measure(file)}, sort_keys=True))
