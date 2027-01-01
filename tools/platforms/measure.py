"""Measure the published file and the sum of sizes after one extraction."""
import json
from pathlib import Path
import sys
from zipfile import ZipFile


def measure(path):
    with ZipFile(path) as archive:
        size = sum(item.file_size for item in archive.infolist() if not item.is_dir())
    return {"size": path.stat().st_size, "unpacked": size}


if __name__ == "__main__":
    for source in sys.argv[1:]:
        file = Path(source)
        print("MEASURED", json.dumps({file.name: measure(file)}, sort_keys=True))
