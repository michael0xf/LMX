Kernel d52cb02c7 (released 226); tool c5, build C 8ab0279c55e10c36 (the tool's lmx.c, first 16 hex); LM3 runner built by a macOS build of the same commit's sources (LM3_TREE=1).

| program | expected | translator | verdict | interpreter | verdict |
|---|---|---|---|---|---|
| A_fill_I | 27 | refusal: tool: exit 4 /  | no answer (words) | 27 | ok |
| A_fill_T | 27 | refusal: tool: exit 4 /  | no answer (words) | 27 | ok |
| A_fill_Z | 27 | refusal: tool: exit 4 /  | no answer (words) | 27 | ok |
| A_length_I | 3 | refusal: tool: exit 4 /  | no answer (words) | 3 | ok |
| A_length_T | 3 | refusal: tool: exit 4 /  | no answer (words) | 3 | ok |
| A_length_Z | 3 | refusal: tool: exit 4 /  | no answer (words) | 3 | ok |
| A_read_I | 2 | refusal: tool: exit 4 /  | no answer (words) | 2 | ok |
| A_read_T | 2 | refusal: tool: exit 4 /  | no answer (words) | 2 | ok |
| A_read_Z | 2 | refusal: tool: exit 4 /  | no answer (words) | 2 | ok |
| A_whole_I | 46 | refusal: tool: exit 4 /  | no answer (words) | 46 | ok |
| A_whole_T | 46 | refusal: tool: exit 4 /  | no answer (words) | 46 | ok |
| A_whole_Z | 46 | refusal: tool: exit 4 /  | no answer (words) | 46 | ok |
| A_whole_src_I | 46 | refusal: tool: exit 4 /  | no answer (words) | 46 | ok |
| A_whole_src_T | 46 | refusal: tool: exit 4 /  | no answer (words) | 46 | ok |
| A_whole_src_Z | 46 | refusal: tool: exit 4 /  | no answer (words) | 46 | ok |
| A_write_elem_I | 193 | refusal: tool: exit 4 /  | no answer (words) | 193 | ok |
| A_write_elem_T | 193 | refusal: tool: exit 4 /  | no answer (words) | 193 | ok |
| A_write_elem_Z | 193 | refusal: tool: exit 4 /  | no answer (words) | 193 | ok |
