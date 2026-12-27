Released kernel 226 (commit d52cb02c7), tool c5 (C 8ab0279c55e10c36), the LM3 runner built from the same commit; the fixed case runner (the preparation gets the given tool). Run on 27 December 2026.

| program | expected | translator | verdict | interpreter | verdict |
|---|---|---|---|---|---|
| empty_actual | 7 | 7 | ok | 7 | ok |
| empty_control_space | 1 | 1 | ok | words: lm3: the run is not returned and known | no answer (words) |
| empty_datafield_join | 1 | refusal: a block needs its condition cells and a vertical body / at the name if / tool: ex | no answer (words) | words: lm3: the run is not returned and known | no answer (words) |
| empty_default_input | 1 | refusal: a block needs its condition cells and a vertical body / at the name if / tool: ex | no answer (words) | words: lm3: the run is not returned and known | no answer (words) |
