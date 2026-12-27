Released kernel 226 (commit d52cb02c7), tool c5 (C 8ab0279c55e10c36), the LM3 runner built from the same commit; the fixed case runner (the preparation gets the given tool). Run on 27 December 2026.

| program | expected | translator | verdict | interpreter | verdict |
|---|---|---|---|---|---|
| A_fill_I | 27 | refusal: a field read through a bare pointer, whose Structure is not named at the place, i | no answer (words) | 27 | ok |
| A_fill_T | 27 | refusal: a value at the right of an Array fills it o / in Probe\run / tool: exit 15 /  | no answer (words) | 27 | ok |
| A_fill_Z | 27 | refusal: a step through a bare `@` with no written value of a known model: declare the pla | no answer (words) | 27 | ok |
| A_length_I | 3 | stop: a value read through a step by name is not written yet: arr | no answer (words) | 3 | ok |
| A_length_T | 3 | 3 | ok | 3 | ok |
| A_length_Z | 3 | error: member reference base type 'void' is not a structure or union | C не собрался | 3 | ok |
| A_read_I | 2 | refusal: a field read through a bare pointer, whose Structure is not named at the place, i | no answer (words) | 2 | ok |
| A_read_T | 2 | 2 | ok | 2 | ok |
| A_read_Z | 2 | refusal: An index of a member of a path is not written yet. arr[ / in Probe\run / tool: ex | no answer (words) | 2 | ok |
| A_whole_I | 46 | refusal: a field read through a bare pointer, whose Structure is not named at the place, i | no answer (words) | 46 | ok |
| A_whole_T | 46 | 46 | ok | 46 | ok |
| A_whole_Z | 46 | refusal: a step through a bare `@` with no written value of a known model: declare the pla | no answer (words) | 46 | ok |
| A_whole_src_I | 46 | refusal: a field read through a bare pointer, whose Structure is not named at the place, i | no answer (words) | 46 | ok |
| A_whole_src_T | 46 | 46 | ok | 46 | ok |
| A_whole_src_Z | 46 | refusal: a step through a bare `@` with no written value of a known model: declare the pla | no answer (words) | 46 | ok |
| A_write_elem_I | 193 | refusal: a field read through a bare pointer, whose Structure is not named at the place, i | no answer (words) | 193 | ok |
| A_write_elem_T | 193 | 193 | ok | 193 | ok |
| A_write_elem_Z | 193 | refusal: An index of a member of a path is not written yet. arr[ / in Probe\run / tool: ex | no answer (words) | 193 | ok |
