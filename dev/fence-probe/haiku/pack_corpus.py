"""Pack the fence corpus (fNNNNNN.lm2 files and index.tsv) into one tar file, for a single unpack inside WSL.

Usage: python pack_corpus.py <corpus-dir> <tar-path>
The members keep their names at the top level, so unpacking into a directory gives the corpus layout back.
"""
import sys
import tarfile
from pathlib import Path


def main() -> int:
    corpus = Path(sys.argv[1]).resolve()
    tar_path = Path(sys.argv[2]).resolve()
    names = sorted(p.name for p in corpus.iterdir()
                   if (p.name.startswith("f") and p.suffix == ".lm2") or p.name == "index.tsv")
    with tarfile.open(tar_path, "w") as tar:
        for name in names:
            tar.add(corpus / name, arcname=name, recursive=False)
    print(f"packed {len(names)} members into {tar_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
