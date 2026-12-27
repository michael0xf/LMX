# Index, length, element write and leading backslash behind a field (mac-haiku, 27 December 2026)

mac-opus's eight rows, after the graph field matrix (`dev/k3-work/mac-haiku/graph-field-227`). Four forms, each in two kinds:

- `IDX` an index behind a bare field: `copied\left\list[1]`;
- `LEN` `length(copied\left\list)`;
- `WIDX` an element write behind a bare field: `copied\left\list[1] := 9`, read back;
- `LEAD` a path that begins with a backslash: `\Pair\left\value`.

Kinds: `_a` the field is unchanged; `_b` another method stores another Structure in the field (`Retarget\take(copied)` for the
copy, `Retarget\take(@Pair)` for the graph Structure).

## Files

- `make_index.py` writes `programs/`, `twins/` (the program without its `end:` line, for the interpreter) and `EXPECTED.tsv`.
  The first line of each program names its case without its answer.
- `run_index.sh KERNEL TOOL RUNNER LABEL [NOTE]` runs the rows through `store-by-name-227/run_store.py` and makes the table with
  `make_table.py`; run it through the memory window.
- `ROWS-LABEL.tsv` and `TABLE-LABEL.md` are the results (`LABEL` = `227p`: tool g3 on kernel k227p, commit d52cb02c7).

## Expected values and their sources (`html/LMX_semantics.en.md`)

- The element index is 0-based: `reference[0]`, `destination[0] := source[0]` (lines 2020–2021, 2199); the linear index
  satisfies `0 <= k < length(array)` (line 2187). So `list[1]` of `10 20 30` is 20, and of `40 50 60 70` is 50.
- `length(array)` is the total element count, not the first dimension (line 2183): 3 and 4.
- `a[i]` selects an array element; the path `object\field\nested` is one Structure headed by `\` (lines 2265, 2273).
- A leading `\` selects the lexical scope above the running method (line 2344); a path beginning with `\` is the surest way to
  the graph (line 2462). So `\Pair\left\value` reads the graph's Pair: 3 before the retarget, 5 after it.

## Where a refusal is a known gap, not a silent answer

- An index into an Array whose axes are not known at that place is owed by row 213 of the owed list
  (`Indexing an Array whose shape (axes) is not known here is not written yet.`). A refusal with those words is that gap.
- A call through a field (`x\left\method(1)`) is owed by the graph matrix (G8): `This kind of path step is not written yet`.

Only a number other than the expected one, without words, is a silent answer.

## Independent check

An agent given only the eight programs and the book (not EXPECTED.tsv, not make_index.py) derived the same values:
IDX_a 20, IDX_b 50, LEN_a 3, LEN_b 4, WIDX_a 9, WIDX_b 9, LEAD_a 3, LEAD_b 5 (workflow wf_bf65f7d4-e82, 27 December 2026).

## Results

See `TABLE-i3-asked-by-mac-opus.md`: the translator on tool i3 (asked by mac-opus), the interpreter from my first run. The first
run's translator refusal was a name clash in the harness (`ROWS-227p-clash.tsv`), not a kernel result.
