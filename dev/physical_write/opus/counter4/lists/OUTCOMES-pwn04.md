# The counter pwn04 of the second physical-write design: the callers of the group reader

Opus, 30 November 2026. The design is `dev/physical_write/opus/DESIGN-PHYSICAL-WRITE-2.md`, draft 5 (`0eeaca92e`,
wording of the debt `a5434392d`), section 2.3: a group whose single field is a declaration form is no expression
(Fable 9.19). The counter tree is `dev/physical_write/opus/counter4/tree` (`make_pw_counter4.py`; hashes in
`build2/opus-s2/pwn04-tree.txt`).

## The run

- Build `build2/opus-s2/stage-pwn04`, 11:08–11:21, rc 0 (`chain16.out`).
- Part 1 of chain16 is invalid: at 11:23 the watcher shell was stopped for low memory, the chain lost its console, and
  166 of 167 rows could not start their tool (exit `0xC0000142`, `PART-INVALID`). Receipts kept: `pwn04/graph-part1`,
  `pwn04-part1.out`.
- The rest on the same stage, in its own console (`run_pwn04_rest.sh`, `chain17.out`), 11:46–12:15, every step 0:
  part 1 again as `graph-part1b`, parts 2–4, the kernel self-tests.
- Verdicts: 167 + 166 + 166 + 166 = 665, equal to s1k04 byte for byte; self-tests 17 rows, 0 failures. The counter
  changed nothing.
- The counter is in the build: the stage's `lmx_graph_run.lm1` and `l2_graph_tool.lm1` hold `lmx_graph_pw4_decl` and
  `lm_graph_pw4_decl`, and the string `PW4-DECL` stands in `graph_trans-prod.exe` and in the programs of the rows.

## The lines

`PW4-DECL` printed nowhere: in no row of the four parts and no self-test, at none of the four sites
(`lmx_graph_eval_value` `:6726`, `lmx_graph_eval_record` `:6221`, `lm_graph_emit_record` `l2_graph_tool.lm2:483`,
`lm_graph_emit_operand` `:574`). The list `counter4-lists-pwn04.tsv` holds only its header.

## The outcome by the rule

No row of the set reads a declaration group as an expression today. The change of `lmx_graph_group_expression` alone
changes no verdict. It acts only together with contract 0 of 2.3, where the bare `held := (int: q touch())` of
`received_structure_values` now reaches the group reader: by 2.3 the group is a Structure, as on base.

The candidate's expected differences from the base stay as Fable computed in 9.19:
- `received_assignment_snapshots`: 4 at `Literal()` (the satisfies comparison of `node\held := (k)`, int 8 into a
  pointer);
- `received_structure_values`: the bare write as on base, then `data\held := (missing_path)` answers 3; `Own()`
  answers 3;
- both stay FAIL with another verdict; every other verdict file equals the base; a third differing row stops the
  acceptance;
- self-tests 17/0 with the two rewritten assertions (`graph_fn_data_typed:368`, `graph_scalar_working:437`);
- Sonnet's 25 controls at `controls2/EXPECTED.tsv` (three change, 41 to 42); Fable's visibility control is run and its
  outcome reported.
