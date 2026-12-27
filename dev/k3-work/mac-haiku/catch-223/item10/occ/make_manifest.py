#!/usr/bin/env python3
# make_manifest.py (mac-haiku, 26 December 2026): the package of item 10 part 1 (the acceptance rows, their test files, the patch and the scripts
# that made and ran them, and the verdicts): one sha256 line per file, and one hash over those lines. Writes PACKAGE.sha256 beside the rows table
# and prints the one hash. Run it after RESULTS-a705.tsv exists.
import hashlib, pathlib
root = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
C = root / "dev/k3-work/mac-haiku/catch-223/item10"
OCC = C / "occ"
FILES = [OCC / "ACCEPTANCE-ROWS.tsv", OCC / "RESULTS-a705.tsv", OCC / "make_acceptance.py", OCC / "run_rows_a705.sh",
         OCC / "summarize_rows.py", OCC / "apply_occ2.py"] + sorted((OCC / "tests").glob("item10_p*.lm2"))
lines = [f"{hashlib.sha256(f.read_bytes()).hexdigest()}  {f.relative_to(C)}" for f in FILES]
manifest = "\n".join(lines) + "\n"
one = hashlib.sha256(manifest.encode("utf-8")).hexdigest()
(OCC / "PACKAGE.sha256").write_text(f"{one}  package (one hash over the manifest below)\n" + manifest, encoding="utf-8")
print("one hash:", one, "| files:", len(FILES))
