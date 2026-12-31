"""Restore the two signed 229 inputs required by the Windows CI jobs."""
from pathlib import Path
import hashlib
import sys
import tarfile
import tempfile
import urllib.request

EXPECTED = {
    "229-r3": "5df0be43cc56c7032b97d07f64810443a4b2978fd4a99a7406aba1b19bc02b44",
    "229-abi1-preview1": "57fa359f33d589c5717beccd19b5dbe33ce70a73aa056ba0a0f92ccecde28457",
}
version = sys.argv[1]
digest = EXPECTED[version]
url = "https://github.com/michael0xf/LMX/releases/download/lmx-downloads/"
with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / f"ci-{version}.tar"
    urllib.request.urlretrieve(url + path.name, path)
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        sys.exit("Unexpected Windows fixture checksum")
    with tarfile.open(path) as archive:
        archive.extractall("html/downloads", filter="data")
