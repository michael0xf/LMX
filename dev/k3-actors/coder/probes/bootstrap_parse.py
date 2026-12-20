"""The Python bootstrap's own parser on LMX files (a light probe: seconds, a few MB): what IT refuses in the syntax of a file.
Not the kernel's reader and not an admission: the bootstrap is the producer of generation 1, so its parse is what generation 1
needs. Usage: bootstrap_parse.py <repo root> <file> [<file> ...]"""
import sys
from pathlib import Path

root = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(root / "lmx-dev/bootstrap"))
from syntax import BootstrapError, parse_source  # noqa: E402

for name in sys.argv[2:]:
    path = (root / name).resolve()
    text = path.read_bytes().decode("utf-8-sig").replace("\r\n", "\n").replace("\r", "\n")
    try:
        statements = parse_source(text, path.name)
        print("%-34s parsed, %d statements" % (path.name, len(statements)))
    except BootstrapError as error:
        print("%-34s REFUSED line %s column %s: %s" % (path.name, getattr(error, "line", "?"), getattr(error, "column", "?"),
                                                        getattr(error, "message", str(error))))
