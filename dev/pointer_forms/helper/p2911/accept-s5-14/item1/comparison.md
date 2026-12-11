# item1 — parser-suite on linux-s5-14 (the s5-14 tool itself)

Request CODER-HELPER-CORPUS-MIGRATION-20261204-13. Helper, 5 Dec 2026. Light direct runs, no lock,
no build, no commit. Work dir `/home/mtk/bat14/item1/`.

Binaries: graph `stage-linux-s5-14/opus-linux-s5-14-graph02/graph_trans-prod.exe` (sha256
`f66f5e455c3a…`), tool `opus-linux-s5-14-tool01/lmxtool-tool.exe` (sha256 `1d98e52e6b03…`).

Corpus: `str08-battery/repo` snapshot, with `expectations.json` and `quotes_field_and_nested.lmx`
re-synced from `/mnt/c/Nyasha_Planet/LMX/tests/parser/current/` first (the provenance lines lost the
word «pending»; the quotes fixture was already byte-identical — both diffs empty after the copy).

Command (direct call, no lock):

```
lmxtool-tool.exe 0 entry 0 -- parser-suite REPO GRAPH expectations.json /home/mtk/bat14/item1/suite
```

Log: `suite-s514tool-s514graph.log`. Rows: `report.tsv`. Case dirs: `/home/mtk/bat14/item1/suite/`.

**Result: PARSER-SUITE 556 cases, 9 failed — exactly the nine known failures, and this time the
s5-14 tool itself ran the whole suite to completion (the D-104 segfault is gone; on s5-12 the same
op died on its first case and the verdict needed the str08-lineage tool).**

The nine failing cases by name (case indices as in the str08/s5-12 records):

```
t236_c04_cast_bare               (247)
t236_i03_sizeof_bare             (259)
t236_i04_const_bare              (260)
prefix_type_pointer_lowering     (286)
prefix_type_pointer_cast         (289)
prefix_type_literal_count_lowering (294)
resume_escaped_crlf ×3           (488, 504, 505)
```

547 PASS / 9 FAIL case lines (the tenth `FAIL` line in the log is the tool's own per-suite summary
line, not a case). Everything else the task names is GREEN:

- `quotes_nul.lmx` — PASS (D-104 fixed in this tool; on s5-12 this case was red only in the old
  NUL-cutting reader).
- the whole quotes family — 24 cases named `quotes*`, all PASS.
- imported — 5 cases under `tests/parser/imported/`, all PASS.
