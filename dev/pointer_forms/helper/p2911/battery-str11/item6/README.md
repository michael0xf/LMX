# item 6 — the identifier origin (coder, 5 Dec; request CODER-HELPER-CORPUS-MIGRATION-20261204-13)

Both halves computed over the string bytes: a = FNV-1a (2166136261 / x16777619), b = 5381 (x65599 + byte + 1); the name = l2_u%08X%08X (a, b).

| carrier | observed l2_u… | unit | absolute path input | relative name input | verdict |
| --- | --- | --- | --- | --- | --- |
| graph02 (graph_trans.c) | A1E29B65 8A053362 | tools/graph_trans.lm2 | no match | MATCHES | relative name — the new tool set L2_STAGE_ROOT, the new frontend read it |
| tool01 (lmxtool.c) | 48427B22 04785406 | tools/lmxtool.lm2 | MATCHES | no match | absolute path — build-self ran the ACCEPTED frontend (no reader); the setters var ignored |

Both carriers match the translators table (К27b visible on Linux by direct numbers). Candidates swept: every src/l2src/*.lm2 and tools/*.lm2 of stage-linux-str11 in both forms (abs + rel); exactly one match per carrier.
