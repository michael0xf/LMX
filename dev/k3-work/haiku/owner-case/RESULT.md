# Owner case: what sys.translate gives (haiku, 24 December 2026)

Probes (this folder): `owner_one.lm2` (method one level under the root, `Outer\calc`), `owner_three.lm2` (method three levels deep, `Top\Mid\Low\calc`),
`owner_diag.lm2` (three texts: plain, with `import: @layout`, calling `Outer\calc`), `owner_diag2.lm2` (a group without `run`; the sljit form; the live graph).
Tables: `owner-table.tsv`, `diag-table.tsv`, `diag2-table.tsv`, `all-table.tsv`. Each program reads its text with `sys.fromLmx`, translates it with
`sys.translate`, and prints the length of the L1 it gets (`owner_one`, `owner_three` print the whole L1 text).

Trees and translators (each translator is product 2 of its tree, GENERATIONS EQUAL):

| tree | owner_one | owner_three | L1 bytes (diag, every text) | owner path in the L1 |
| --- | --- | --- | --- | --- |
| 361366a43 + fifth's five kernel files (owner tree) | PASS | PASS | 6432 | no |
| 195 (`/tmp/k3-haiku-base195`) | PASS | PASS | 6183 | no |
| 196 (0b91a3b0 + sonnet's four files) | not run | not run | 6203 | no |
| 198 (worktree e8f3dcb5b, 33 uncommitted paths included) | PASS | PASS | 6432 (identical to the owner tree's print) | no |

What the numbers say:
- No refusal and no error in any of them; exit 0 for the owner probes.
- For every text, the L1 is the same fixed text: it starts with the kernel's includes and ends with the `R0` block (the runtime root).
  The text's group (`Probe`), the method (`calc`) and the owner path (`Outer`, `Top\Mid\Low`) are not in it. `parent set` is 0 for every text.
- Translating the live graph (`Thread\item_to_ref_lmx\graph(Thread\ref_lmx\current())`) runs past the 2-minute job limit (exit 124) on the owner tree and on 195.
- Not the fifth overlay alone: the 195, 196 and 198 trees show the same pattern. Not yet run: the base 361366a43 without the overlay.
- Not known yet: why the translation of the graph returned by `sys.fromLmx` does not contain the text's group. `sljit_int` expects `Probe` in the re-read L1 of the same kind of call.

Notes on the trees:
- The join198 worktree has no `tools`, `seed` or `third_party` folders; these were taken from the main checkout, the kernel is the worktree's as it stands.
- The trial directory `/tmp/k3-coder-fast-t198` no longer exists; join198's translator was built here.
