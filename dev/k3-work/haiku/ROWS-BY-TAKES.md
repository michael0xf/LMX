# Native rows by `takes`: the count for fable_pc's judgement on fifth's share 1 (haiku, 24 December 2026)

Source: the ready C of the kernel's own product, `/home/mtk/k3-tool/lmx.c` in WSL (COMMIT 4bc257d23, join190; the shared tool). No run.
The table is the one line 8070 of that C: `static const lm_native_row lm_native_rows[2325] = {{entry, shape, "path", takes}, …}`
(struct `lm_native_row` at lmx.c:1751–1756). The last item is the terminator `{0, 0, 0, 0}`. Each row was taken with the last number
before its closing brace as `takes`, and the bits: bit 1 graph first (= 1), bit 2 hidden places of an outer owner (= 2), bit 4 declares
failures (= 4).

## 1. The kernel's own product

Rows in all: **2324**.

| class | rows | with bit 4 |
| --- | ---: | ---: |
| neither (`takes` 0) | 2123 | 0 |
| bit 1 only (`takes` 1) | 17 | 0 |
| bit 2 only (`takes` 2) | 163 | 0 |
| both bits 1 and 2 (`takes` 3) | 21 | 0 |

Bit 4 is set in **no row** of this table: no `takes` value above 3 occurs in it (the distribution is 0: 2124 with the terminator,
1: 17, 2: 163, 3: 21). Rows with bit 2 in all: 163 + 21 = 184.

## 2. Three acceptance programs and one book example

The C of each product carries the kernel's table (2324 rows, the same as the kernel's: the program's table does not add to it) and
its OWN rows in a second table, `lm_program_rows[N]`, on its own line. The counts are of the program's own rows only.

| program (product of j190) | own rows | neither | bit 1 only | bit 2 only | both | with bit 4 | modules of own rows |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `data_rows` (small) | 2 | 1 | 1 | 0 | 0 | 0 | DataRows 1, R0 1 |
| `post_form` (made Threads) | 10 | 7 | 3 | 0 | 0 | 0 | PostForm 4, Exchange 2, R0 1 (of 10: the other 3 not split) |
| `post_native_made` (made Threads, fifth's case) | 8 | 4 | 1 | 1 | 2 | 0 | NativeMade 4, sys 1, R0 1 (of 8: 2 not split) |
| `book_e087` (book example; e118 and e089 are not in the acceptance set, the nearest is e087) | 5 | 4 | 0 | 1 | 0 | 0 | lm 2, Arrays 2, R0 1 |

Own rows with bit 2 are few in each: 0 (data_rows), 0 (post_form), 3 (post_native_made: 1 bit-2-only and 2 both), 1 (book_e087).

## 3. The kernel: the ten modules that hold most rows with bit 2

| module | rows with bit 2 |
| --- | ---: |
| L1EmitExpr | 37 |
| L1EmitStmt | 31 |
| L1EmitDecl | 23 |
| L1EmitFn | 20 |
| L1EmitHeader | 17 |
| Collection | 13 |
| Types | 12 |
| L1Receivers | 8 |
| Reparent | 7 |
| L1CName | 6 |

Together 174 of the 184 rows with bit 2 (the module is the first name of the entry, `l_<Module>_…`).

## 4. Size of one existing general entry

A general entry is a method that computes `lm0_graph` by `l_Calls_lexical_graph_root_550780e4f4f15da7(lexical)` and then calls the
next function. Two exist in the kernel's C, both five lines long:

- `l_Thread_arena_lexical_result_lm_entry_let_f3068d30d47c322d` (lmx.c:11968–11972): **304 bytes** (the signature, the brace, the
  `lm0_graph` line, the call line, the closing brace, with newlines).
- `l_Interpreter_arena_lexical_result_lm_entr_31ff313bdca38033` (lmx.c:33669–33673): **307 bytes**.

So one more entry costs about 300 bytes of C, plus its row in the table (one item of about 60 bytes).

## What is not here

- No run was made. The counts are of the C as it stands in the product of 4bc257d23.
- `e118` and `e089` are not folders of the acceptance set at j190; `book_e087` was used.
- The kernel's native table has no bit 4 anywhere; if bit 4 is set in another table (the thunks of `native_thunks.lm2:136`), the
  count of that table is not made here.
- The programs' own tables were counted by the rows of `lm_program_rows`; the three modules and the sums of the programs were not
  split beyond the first three names in the table above.

## How to repeat

    sed -n 8070p /home/mtk/k3-tool/lmx.c | grep -o '{[^{}]*}' | grep -v '^{0, 0, 0, 0}$'
    # takes: the last number before the closing brace; bit k: takes / 2^(k-1) mod 2
    # module: the first name after `{l_`
