"""Lead's change of the local lmx-dev configuration: the syntax check accepts `.lmx` sources too.

    python config_syntax_lmx.py [--write]

The P0 producer itself reads any file; the service refused `.lmx` by its default suffix list (".lm2", ".lm3").
Without --write only reports. The file is local and ignored by git.
"""
import hashlib
import io
import json
import sys
from pathlib import Path

CONFIG = Path("C:/Nyasha_Planet/LMX/build2/lmx_dev/config.json")


def main():
    raw = CONFIG.read_bytes()
    data = json.loads(raw.decode("utf-8"))
    operation = data["operations"]["check:syntax"]
    print("before:", operation.get("suffixes", "default .lm2 .lm3"), "| config sha256", hashlib.sha256(raw).hexdigest()[:16])
    if "--write" not in sys.argv:
        return
    operation["suffixes"] = [".lm2", ".lm3", ".lmx"]
    indent = 2 if raw.lstrip().startswith(b"{\n  ") else 4
    text = json.dumps(data, ensure_ascii=False, indent=indent) + "\n"
    CONFIG.write_bytes(text.encode("utf-8"))
    print("after:", operation["suffixes"], "| config sha256", hashlib.sha256(text.encode("utf-8")).hexdigest()[:16])


if __name__ == "__main__":
    main()
