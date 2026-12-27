# empty-text-227 (mac-haiku, 27 December 2026)

The mend for 227 of the empty text default in `walk.lm2` (`array_local`, the default block of an input).

- Problem: the default block opened for any literal text (`chars_text != 0`). The empty literal `""` has no characters, so the block
  had no body, and the L1 reader refused it (`block_form`: one slot where two are needed).
- v2 (`apply.py`, current): one predicate `default_body` says whether a body writer writes into the block (the elements, the copy of a
  source, the characters of a text with `chars_count != 0U`, or the zero filling of a fixed extent). The block opens on `default_body`.
  The filling asks its question once, through `fill_wanted`, which both the block and the filling use.
- v1 (`apply_v1.py`, superseded): tested only the text. It dropped the block of `buf :[4]char ""`, whose body is the zero filling, so the
  filling ran also when the caller gave the text. Kept as evidence; do not apply it.

Apply, to a copy of the kernel folder (not the pristine folder): `python3 -B apply.py KERNEL_FOLDER`.
No base hash is asked: on 227 about fifteen shares lie one over another in `walk.lm2`. It refuses when an old text does not occur exactly
once, or when the mend is already laid (its new text is in place); it writes nothing on a refusal.

Checks (27 December 2026):
- generations: equal on the 225 base (walk.lm2 sha256 15375ff08dda103f after the mend, on a fresh 677f60eed) and on the 226 base
  (677f60eed with the silent14 mend);
- rows: `ROWS.tsv`: the library groups first, then the empty default by both roads, the interpreter gap last;
- measure: `measure_empty.py` (plain 225 and the mended tool, both roads); `rows-measure-227.tsv` is the rows of the last measure run;
- forty neighbours on the mended tool: `neighbours227.py`, table `neighbours-227.tsv` (exit and words equal in 40 of 40);
- eight library paths on the 226 base: `../hunt14/eight-227p.tsv` (codes 11, 11, 11, 15, 11, 15, 15, 15, as the patched 225 table).

Files: `run227.sh` (the v1 rows; superseded), `run227b.sh` (a v1 chain, cancelled), `run227c.sh` (the v2 chain of the checks above),
`rows-empty-227.tsv` (the v1 rows, evidence), `empty_rows.py`, `measure_empty.py`, `neighbours227.py`.
