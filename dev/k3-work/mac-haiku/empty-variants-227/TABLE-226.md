Released kernel 226, an own copy of its kernel folder; tool c5 (C 8ab0279c55e10c36); the LM3 runner from the same commit. Two variants of empty_default_input (mac-opus, 27 December 2026): the separator input given the value a, and the separator input without a value. Expected 1 in both.

| program | expected | translator | verdict | interpreter | verdict |
|---|---|---|---|---|---|
| empty_no_sep | 1 | 1 | ok | words: lm3: the run is not returned and known | no answer (words) |
| empty_sep_a | 1 | 1 | ok | words: lm3: the run is not returned and known | no answer (words) |
