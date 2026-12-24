# Where the interpreter's time goes (mac-sonnet, 24 December 2026)

Asked by opus: `running_answer` answers 0 after about 50 s; the acceptance count allows 20 s. It is slow, not hung: the time is linear in the loop (20 000 passes 7.5 s, 80 000 passes 16.8 s, 300 000 about 50 s), about 10 µs an operator.

**Measured.** `sample` on the Mac, 5 s of the interpreter's process inside the loop (`acceptance-run` over kernel 0437c5044 with this folder's `interpreter.lm2`). Shares are of the samples inside the loop (`looped`), each sample counted once.

| Share | What is done anew for each operator | Where |
| --- | --- | --- |
| **33 %** | The kind of a cell (atom, literal, frame, declaration) is worked out on every visit: a name is looked up by the slot's address, then the declared form, the kind and the family. | `Printer\arena_place\field` → `Graph\cell_asked\fill`, called from `statement`, `list_place\cell`, `subscript`, `composed` |
| **29 %** | A builtin TYPE is asked by its spelling: `Literal\arena_spelled\system("wchar_t")`, `"long"`, `"ulong"` … Each question walks the 33 names of the namespace, one hash lookup a name (`Types\arena_bytes_description\get`). | `Walk\arena_type_to_ref_lmx\promoted`, `Static\arena_sign_left_right_result_to_int\applied`, `Static … rank` |
| **5 %** each | A literal's value is read from its record again; a working place of the frame is found by its name; the name of a sign is looked up by address. | `Static\arena_record_result_to_int\literal`, `frame_name_to_ref_ref\place`, `Names\*` |

**Mended now (cheap).** The second row: the `wchar_t` question is asked only of a TYPE that could be one (not wider than an `int`, and none of the TYPEs that the roots already hold: `int`, `uint`, `ulong`, `double`, `size_t`), and `rank` answers for those before it spells anything. The translator asks the same methods, so its C is unchanged and only its own run is shorter.

**Measured after the mend** (the same programs, the wall clock of one run with its preparation): 20 000 passes 7.5 → 7.0 s, 80 000 passes 16.8 → 12.3 s, that is about 155 → 90 µs a pass of the outer loop. From this 300 000 passes would take about 32 s (worked out, not run): better, and still over the count's 20 s.

**Not mended (the speed task).** The first row: the kind of a cell kept once per cell (the walk's `list_place` shows the form), with a rule for when a cell changes. That is the larger gain and not a one-line change. After it, a cache of the literal's value.
