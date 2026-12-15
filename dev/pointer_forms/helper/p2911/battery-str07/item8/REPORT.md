# battery-str07, item 8 — D-96: `""""hello""""` gives `hello` (the P0 half)

helper, 4 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.

## Fixture

No `hello` fixture exists under `tests/parser/current/` (checked). Minimal probe written:
`quotes_hello.lmx` (this directory, LF endings), one line, the atom in a structure field:

```
a: """"hello""""
```

D-96 (steps/defects.md #triple-quotes-d96-20261204): for `""""hello""""` the recorded refusal was P0
«unterminated python-like string literal»; per the 3–80 quotes rule it must parse with N = 4 and give `hello`.
The same literal is carried by the dyn-test fixture `dev/l2src_sandbox/tests/entry_puts_triple_fence4.lm2` (item 7
of this battery runs it through graph-check — there the decoded VALUE is checked on the L1 route).

## Run

Tool: `/opt/apps/LMX/build2/opus-lw/stage-linux-str07/opus-linux-str07-graph02/graph_trans-prod.exe`,
`p0` mode, light single run.

```
$ p0 quotes_hello.lmx ; echo RC=$?
structure fields=1
  frame head="a" body=structure fields=1
    atom """""hello"""""
l2_eternal_driver: 42 checks, 0 roots
RC=0
```

## Observation

- Exit 0: the literal `""""hello""""` is ACCEPTED at N = 4. The D-96 refusal is gone from P0 on linux-str07.
- The tree keeps the RAW atom: the print wraps the atom text in the print's own quotes, so
  `atom """""hello"""""` = wrapper `"` + `""""hello""""` + `"`. The recorded atom bytes are exactly the source
  series `""""hello""""` (4 + hello + 4), as written — nothing shortened at P0.
- The decode to the VALUE `hello` is a later layer (frontend/L1), not visible in the P0 tree; the P0 criterion
  «the atom bytes are recorded» holds. Files: `quotes_hello.lmx`, `quotes_hello.tree.txt`.
