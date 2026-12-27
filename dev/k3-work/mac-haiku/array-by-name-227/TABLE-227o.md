Stack: commit d52cb02c7 with the k227o kernel tree; tool d3 (C 29975a229c6dd077); LM3 runner from the same sources; the fixed case runner. The eighteen field-array rows by name (the form 228 is to write). A translator refusal in words is expected here; a wrong answer or C that does not compile is the finding (mac-opus, 27 December 2026).

| program | expected | translator | verdict | interpreter | verdict |
|---|---|---|---|---|---|
| A_fill_I | 27 | refusal: a field read through a bare pointer, whose Structure is not named at the place, i | no answer (words) | 27 | ok |
| A_fill_T | 27 | refusal: a value at the right of an Array fills it o / in Probe\run / tool: exit 15 /  | no answer (words) | 27 | ok |
| A_fill_Z | 27 | refusal: a field read through a bare pointer, whose Structure is not named at the place, i | no answer (words) | 27 | ok |
| A_length_I | 3 | stop: a value read through a step by name is not written yet: arr | no answer (words) | 3 | ok |
| A_length_T | 3 | 3 | ok | 3 | ok |
| A_length_Z | 3 | stop: a value read through a step by name is not written yet: arr | no answer (words) | 3 | ok |
| A_read_I | 2 | refusal: a field read through a bare pointer, whose Structure is not named at the place, i | no answer (words) | 2 | ok |
| A_read_T | 2 | 2 | ok | 2 | ok |
| A_read_Z | 2 | refusal: a field read through a bare pointer, whose Structure is not named at the place, i | no answer (words) | 2 | ok |
| A_whole_I | 46 | refusal: a value whose TYPE is not told goes to a field found by name: take it into a decl | no answer (words) | 46 | ok |
| A_whole_T | 46 | 46 | ok | 46 | ok |
| A_whole_Z | 46 | refusal: a value whose TYPE is not told goes to a field found by name: take it into a decl | no answer (words) | 46 | ok |
| A_whole_src_I | 46 | refusal: a value whose TYPE is not told goes to a field found by name: take it into a decl | no answer (words) | 46 | ok |
| A_whole_src_T | 46 | 46 | ok | 46 | ok |
| A_whole_src_Z | 46 | refusal: a value whose TYPE is not told goes to a field found by name: take it into a decl | no answer (words) | 46 | ok |
| A_write_elem_I | 193 | refusal: a field read through a bare pointer, whose Structure is not named at the place, i | no answer (words) | 193 | ok |
| A_write_elem_T | 193 | 193 | ok | 193 | ok |
| A_write_elem_Z | 193 | refusal: a field read through a bare pointer, whose Structure is not named at the place, i | no answer (words) | 193 | ok |
