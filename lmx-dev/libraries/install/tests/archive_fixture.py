"""Generate inert archives and the exact catalogue bytes for local signing."""
import hashlib
import io
import random
import tarfile
import warnings
import zipfile
from pathlib import Path

import ringpack

folder = Path("archive files")
folder.mkdir()
reference = bytes(range(256)) * 12
Path("expected").write_bytes(reference)
# More than one inflator dictionary of incompressible data before the entry.
block = random.Random(225).getrandbits(8 * 70196).to_bytes(70196, "little")
catalogue = ['catalogue:', '    format: 1', '    serial: 1', '    date: "2026-12-27"']


def fixture(name, fmt, *extra, version="1", kind="tool", needs="-", platform="any", entry="runtime/bin/cc"):
    path = folder / (name + "-" + version + "." + fmt)
    records = [("runtime/lib/bulk", block), ("runtime/bin/cc", "../lib/cc"),
               ("runtime/lib/cc", reference), *extra]
    if fmt == "zip":
        with zipfile.ZipFile(path, "w") as z:
            for filename, data in records:
                tag = zipfile.ZipInfo(filename)
                tag.create_system = 3
                tag.compress_type = zipfile.ZIP_DEFLATED
                tag.external_attr = (0o120777 if isinstance(data, str) else 0o100755) << 16
                with warnings.catch_warnings():
                    warnings.filterwarnings("ignore", message="Duplicate name")
                    z.writestr(tag, data)
    else:
        mode = tarfile.GNU_FORMAT if name == "gnu" else tarfile.PAX_FORMAT
        with tarfile.open(path, "w:gz", format=mode) as tar:
            for filename, data in records:
                tag = tarfile.TarInfo(filename)
                tag.mode = 0o755
                if isinstance(data, str):
                    tag.type = tarfile.SYMTYPE
                    tag.linkname = data
                    tar.addfile(tag)
                else:
                    tag.size = len(data)
                    tar.addfile(tag, io.BytesIO(data))
    # Sign even malformed samples. A rejection must come from extraction.
    if name == "truncated":
        path.write_bytes(path.read_bytes()[:-4])
    if name == "badcrc":
        path.write_bytes(path.read_bytes()[:-8] + bytes(8))
    catalogue.append(f'''    module:
        name: "{name}"
        version: "{version}"
        kind: "{kind}"
        platform: "{platform}"
        needs: "{needs}"
        bytes: {path.stat().st_size}
        path: "{path.name}"
        primary: "https://example.invalid/{path.name}"
        mirror: "-"
        sha256: "{hashlib.sha256(path.read_bytes()).hexdigest()}"
        license: "MIT"
        lmx: 225
        archive: "{fmt}"
        entry: "{entry}"''')


long_name = "runtime/" + "a" * 96
fixture("wheel", "zip")
fixture("pax", "tar.gz", (long_name, b"long path"))
fixture("gnu", "tar.gz", (long_name, b"long path"))
fixture("badpath", "zip", ("../outside", b"no"))
fixture("drive", "tar.gz", ("C:/outside", b"no"))
fixture("alias", "zip", ("NUL.txt", b"no"))
fixture("repeat", "zip", ("runtime/lib/cc", b"second"))
fixture("badlink", "tar.gz", ("runtime/run", "../../outside"))
fixture("parentlink", "zip", ("runtime/alias", "lib"), ("runtime/alias/child", b"no"))
fixture("cycle", "tar.gz", ("one", "two"), ("two", "one"))
fixture("truncated", "zip")
fixture("badcrc", "tar.gz")
# The inert .exe entry also exercises Windows receipt validation. None
# of these bytes is ever executed, and the compiler payload is distinct.
fixture("gcc", "tar.gz", ("runtime/bin/gcc.exe", reference), entry="runtime/bin/gcc.exe")
fixture("lmx-tool", "zip", ("runtime/bin/lmx.exe", reference), kind="app", needs="gcc@1", entry="runtime/bin/lmx.exe")
fixture("lmx-tool", "zip", kind="app", version="elsewhere", needs="gcc@1", platform="different-platform")
fixture("gcc", "tar.gz", version="3")
fixture("gcc", "tar.gz", version="4")
fixture("lmx-tool", "zip", kind="app", version="A", needs="gcc@4")
fixture("lmx-tool", "zip", kind="app", version="B", needs="gcc@4")
fixture("lmx-tool", "zip", kind="app", version="2", needs="gcc@2")
fixture("lmx-tool", "zip", kind="app", version="legacy")
fixture("other", "zip", kind="app", needs="gcc@1")
sample = folder / "ringpack-1.zip"
for filename, data in ringpack.build(sample).items():
    (folder / filename).write_bytes(data)
example = Path(__file__).resolve().parents[1] / "EXAMPLE.md"
row = example.read_text(encoding="utf-8").split("```lmx\n", 1)[1].split("\n```", 1)[0]
size = sample.stat().st_size
digest = hashlib.sha256(sample.read_bytes()).hexdigest()
if f"bytes: {size}\n" not in row or f'sha256: "{digest}"' not in row:
    raise ValueError("ringpack-1.zip differs from EXAMPLE.md")
catalogue.append(row)
Path("body").write_bytes(("\n".join(catalogue) + "\n").encode("ascii"))
