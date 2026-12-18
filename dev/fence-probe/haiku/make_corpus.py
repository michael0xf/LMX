"""Write every LMX fence of the tracked Markdown as its own file, with an index.

Usage: python make_corpus.py <repo-root> <out-dir>
The fences are the ones documentation_backend.check_examples reads, in the same order.
Output: <out-dir>/fNNNNNN.lm2 (one fence each) and <out-dir>/index.tsv
(columns: n, source (file#Lline), line, intentional, bytes).
"""
import subprocess
import sys
from pathlib import Path


def main() -> int:
    root = Path(sys.argv[1]).resolve()
    out = Path(sys.argv[2]).resolve()
    sys.path.insert(0, str(root))
    from tools.astra_mcp import documentation_backend as db

    listed = subprocess.run(["git", "-C", str(root), "ls-files", "-z", "*.md"],
                            capture_output=True, check=True).stdout.decode("utf-8").split("\0")
    out.mkdir(parents=True, exist_ok=True)
    rows = ["n\tsource\tline\tintentional\tbytes"]
    count = 0
    for name in (item for item in listed if item):
        text = (root / name).read_text(encoding="utf-8")
        for fence in db.fences(text, name):
            label = f"f{count:06d}"
            data = fence["text"].encode("utf-8")
            (out / f"{label}.lm2").write_bytes(data)
            rows.append(f"{label}\t{fence['source']}\t{fence['line']}\t"
                        f"{int(fence['intentionalInvalidExample'])}\t{len(data)}")
            count += 1
    (out / "index.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")
    print(f"fences written: {count} to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
