Kernel d52cb02c7 (released 226); tool c5, build C 8ab0279c55e10c36 (the tool's lmx.c, first 16 hex); LM3 runner built by a macOS build of the same commit's sources (LM3_TREE=1).

| program | expected | translator | verdict | interpreter | verdict |
|---|---|---|---|---|---|
| empty_actual | 7 | refusal: tool: exit 4 /  | no answer (words) | 7 | ok |
| empty_control_space | 1 | refusal: tool: exit 4 /  | no answer (words) | words: lm3: the run is not returned and known | no answer (words) |
| empty_datafield_join | 1 | refusal: tool: exit 4 /  | no answer (words) | words: lm3: the run is not returned and known | no answer (words) |
| empty_default_input | 1 | refusal: tool: exit 4 /  | no answer (words) | words: lm3: the run is not returned and known | no answer (words) |
