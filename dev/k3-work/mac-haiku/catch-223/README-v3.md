# Item 7, v3 (kernel 223, b194e2387), mac-haiku, 26 December 2026

- Cause of the regression in v1 (mac-opus's rule, mac-finder's verbatim lines of interpreter.lm2 9536–9592): at the end of `run`, a
  thrown failure first copies its name into `failure` (9555–9558) and `result\rule := failure` (9567) then hands it to the letter,
  which takes a name in value\rule as a declared failure («a Thread stops … nobody catches it»; exit 0). v1 only changed the flow
  after the copy, so the name still went back.
- v3 (`apply_raise3.py`, the v1 raise with this end of run replaced): an implicit failure (the name `interpreter`, its words in
  failure_rule) that nobody caught is `refuse(state failure_rule)`: no name is copied, and no payload block runs. A declared failure
  keeps the old branch unchanged (name copy, refusal text, payload).
- `prove223c.sh`: generations of v3, then base against v3 on the 14 twins, the post (n3) and the eight acceptance rows (each test
  copied outside tests first). Output `build/mac-haiku/proof223c`.
