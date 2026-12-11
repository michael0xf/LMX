# item2 — p0_same, linux-s5-05 graph vs linux-s5-12 graph

Request CODER-HELPER-CORPUS-MIGRATION-20261204-13. Helper, 5 Dec 2026.

Command (the coder's tool, direct calls, no lock):

```
python3 -I -B steps/handoff/coder-20261129/coder-tools-20261129/p0_same.py \
  /opt/apps/LMX/build2/opus-lw/stage-linux-s5-05/opus-linux-s5-05-graph02/graph_trans-prod.exe \
  /opt/apps/LMX/build2/opus-lw/stage-linux-s5-12/opus-linux-s5-12-graph02/graph_trans-prod.exe \
  /opt/apps/LMX/build2/opus-lw/str08-battery/repo/tests/parser/current \
  /opt/apps/LMX/build2/opus-lw/str08-battery/repo/tests/parser/current/expectations.json
```

Full log: `p0_same.log`.

**Result: SAME 1460, DIFFERENT 19 — as the str08 battery.**

The 19 DIFFERENT rows are the same seven string files, the same modes, the same exit pairs as the
str08 battery's run (battery-str08 item3 log, diff of the two logs is empty):

```
quotes_81_double_refused.lmx  plain/flags/nodes   1 1
quotes_81_single_refused.lmx  plain/flags/nodes   1 1
quotes_inner_n4.lmx           plain/flags/nodes   1 0
quotes_inner_n80.lmx          plain/flags/nodes   1 0
quotes_n4.lmx                 plain/flags/nodes   1 0
quotes_n80.lmx                plain/flags/nodes   1 0
quotes_nul.lmx                plain               0 0
```
