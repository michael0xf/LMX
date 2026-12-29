# The starts of the rows in the acceptance by the tool (haiku, 28 December 2026)

For opus's order (126 ordinary programs turned from a compact start to a whole one; the mend is at tables.lm2:76).

## What the change does

- `OUT/starts.tsv`: one line a row that has a product: `row<TAB>whole|compact`. The rule is the one the acceptance already uses for its
  count of products ("products of the table: N start whole, M start compact"): a product whose C holds `(arena->kernel_end) = N` with N
  positive starts whole; otherwise compact.
- `--starts FILE`: compares OUT/starts.tsv with FILE (the last release's, beside the table: `tools/lmx_dev/acceptance_starts.tsv`, laid
  by 232, not made here). The summary gets one line of its own:
  `=== starts against FILE: turned compact to whole: N rows [names]; turned whole to compact: M rows [names]`.
  A missing FILE gives `=== starts: no file FILE to compare with`. Lines of FILE that start with `#` are skipped.

## Where it is

- `acceptance_by_tool_wsl.sh` here is the shared tool with that change only (the patch is `starts.patch`, against the tool on main).
- The usage line gets `[--starts FILE]`; the option is parsed beside `--table` and `--list`.

## The test

The block was run alone (`sh -n` of the file: ok) on three synthetic products (one with `kernel_end = 5U`, one without the line, one with
`kernel_end = 0U`) and a release file that says `a compact`, `b whole`, `c whole`:

    === starts of the rows: 1 whole, 2 compact
    === starts against …/release.tsv: turned compact to whole: 1 rows [a ]; turned whole to compact: 2 rows [b c ]

The full acceptance was not run here (it is the lead's run on WSL).

## Share

The tool goes to main by k3_share_paths with the explicit paths: this folder's `acceptance_by_tool_wsl.sh`, `starts.patch` and this README.
The lead lays it into `tools/lmx_dev/` with the 232 parts.
