# P5 lowering: status of the work (Sonnet; a development note, not a norm)

The design is `design/stage-3-translator/P5-LOWERING.md` (approved by Opus, 10 Dec 2026). This file says where the code stands and what comes
next, so that a new window can go on.

## Steps P5a to P5c so far (60 cases, `kernel lower: PASS`; 18 end-to-end probes; census 1971 of 1991 methods; `base` lowered, printed, compiled and run: `kernel base: PASS`)

Files: `lmx-dev/kernel-draft/kernel/lower_text.lm2` (the text writer, module `LowerOut`, record `LowerText`), `kernel/lower.lm2` (`Lower`), the records `LowerText` and
`LowerJob` in `kernel/layout.lm2`, `tests/lower.lm2` (`LowerCheck`), the generator `lmx-dev/redesign/sonnet/lowering/lower_samples.py`
(writes `tests/lower-reference.txt`; every expected text is written by hand from the design, never taken from a run), the case `lower`
in `lmx-dev/bootstrap/check_kernel_draft.py` and `tests/acceptance.lm2`.

Run: `bash $S/s9/affected_wt.sh OUTDIR lower` (the scratch runner of the worktree: HEAD exported plus the changed files; translate, gcc, run).

Facts the slice showed (also in the design note, section 6): assignments end with a comma (a group the printers take for a statement); the lines of
a block under `if: cond` are an anonymous group after the condition, read as a block of the same indent; the DATA word is `f\name`; the deref of a place
is written `\ (f\p)`, and an assignment through it is refused by P2 (H5).

The unit (11 Dec 2026, second increment): `LowerPlan\to_ref_unit\new(roots)` makes a unit (record `LowerUnit`); for each method the walk of Binding
bound and Expression grouped and typed, `Lower\unit_grouping_to_int\method(unit grouping)` lowers it into the unit; `LowerPlan\unit_arena_to_int\finish(unit arena)`
writes the two texts, `unit\declarations` and `unit\methods_text`. What the unit holds: the owners (a group whose methods were lowered: its DATA, the positions of
its places, the number of its frame, the header of its group, the fields of its frame record, the lines of its defaults), the methods (the Structure and where
its block stands in the bodies text) and the bodies text. The declarations text: the includes (`<string.h>` for the memset of the init functions, then those of the modules that hold a method of the
unit: the `include:` items at the root of a module and those of the branch of its `os:` Structure that the target takes, each once), the registries the draft declares in its
roots (the records of every `layout:` registry as `struct:` forms with their fields typed as the places of a method are, the foreign records left to their include; every `tls:` registry as it
was written), `struct: Ctx` (`@@: cells 0`), and `struct: Frame_n` for each group with places, a field `T: name 0` for each place. The methods text: first `init_Frame_n` for each frame (zero
bytes by `c.memset`, then the literal each place was written with), then the groups above the methods in the order of the program, each once: its name, its
header (`@Ctx: e`, `@Frame_n: f` where it has places, `return: T`), the blocks of its methods and the groups below. Lines of a method: declarations, assignments `:=` (a
comma at the end), `return`, `break`, `continue`, `if` and `while` with their blocks (a stack of open lists, no recursion). Expressions: operands (a place of the DATA
is `f\name`, a local its name, a literal as toLmx writes it, a group that wraps one expression keeps its brackets), infix, prefix, suffix with brackets by priority
(strength: operand 1000, suffix/step 150, prefix 140, infix its priority). Everything else is refused by a rule that names the form: `statement`,
`expression_form`, `operand_form`, `operand_word`, `lexical_place`, `group_fields`, `place_form`, `place_type`, `method_name`, `frame_head` (a call: P5b),
`frame_list`, `return_values`, `condition`, `declaration_form`, `declaration_name`, `block_group`, `code_list`, `deref_head` (an assignment through a dereferenced
place: P2 does not print it yet, H5; it is refused and not written through a temporary).

Check: `tests/lower.lm2` drives a whole unit (the entries are the methods run of the root groups; each method of the work list is bound by its own walk, grouped,
typed and lowered), compares both texts byte for byte, reads them with L1Graph, binds them among the roots (methods and declarations) and prints the unit with
L1Unit (calls := the walk, work := the list). A case named refuse_* expects the refusal and its rule.

Calls (`kernel/lower_call.lm2`, module `LowerCall`): a statement that holds a call of a method is written as lines before its own line: the walk of the
statement marks the nodes that hold a call (`flags`), collects the units of the evaluation in order (`units`: 8 * node + 0 a part with no call, 1 the frame of
a call, 2 the rest of a call, 3 the variable of a circuit, 4 its test, 5 its end), keeps a value that reads memory when a call begins before the value is consumed
(`lm_s<k>`: each unit knows the scope it stands in, a call, the left side of a circuit or its right side, and the unit that closes it; a part is consumed where its scope
closes, at the end of the statement where it stands in none), and writes the calls (`lm_f<k>`, `lm_m<k>`, `lm_t<k>_<i>`,
`lm_r<k>`); the node stands in its line as the name (`subs`). A `&&` or `||` whose right side calls is written as a variable `lm_s<k>` and an `if`/`else` block, so that the right
side runs only where the left lets it. A call in the head of an assignment is written out before the line, as the value's calls are; calls in both are refused
(`call_in_head_and_value`). The frames the function creates are declared at its top (`prefix`). `while` with a call in its
condition tests inside the loop (`while: 1`, `if: ! (cond)`, `break`). Frames that are no call of a method: `cast`, `sizeof`, doors, `length`, `parent`. Steps are
written glued.

Cases named `text_*` compare text only: they wait for the printers (now only `text_length_step`: H4, the record `lmx`). The driver names the declarations root to
the walk that binds the L1 text (`walk\declarations := declarations`), so that a `struct: Frame_n` item names a record TYPE there (P3-BINDING 11). To read what the grouping
of a form is: `tests/lower_dump.lm2` with `lower_dump.py` (a probe, never committed, registered locally by `scratchpad/dump_registration.py on`).

## End-to-end probes (11 Dec 2026)

Case `lower_run` (`tests/lower_run.lm2`, probes in `lower_run.py` -> `tests/lower-run-reference.txt`): each probe is an L2 program that runs; the case lowers it as a unit, adds
the entry the driver will write (an exported `lmx_probe` in L1: the cells of the context, the context, the frame of the group of the entry method, the call, the memory given
back) and prints the unit as C after a `=== c` line. `run_probes.py LOWER_RUN_OUT WORKDIR` compiles each with gcc (`-std=c99 -Wall -Wextra`), runs it and compares what it
returns with the value the norm gives (worked out by hand in `lower_run.py`). Run by hand: `bash $S/s9/affected_wt.sh OUT lower_run`, then `python run_probes.py OUT/lower_run.out WORK`.
Result (the first six of 18; the later ones are listed below): 6/6 agree with the norm: `pair\sum(1 2)` = 3; `pair\sum(1 pair\sum(10 20))` = 31; `pair\sum(5 doubled\sum(1 2))` = 11; `a\fill()` = 17 (siblings share the frame, `read(7)` writes the
place); `n\check()` = 1201 (recursion with a copy; the place ends as 1); `n\shared(5)` = 1 (recursion on the shared place). The only gcc warning left is an unused
parameter `e` of a method that calls nothing. Not yet probed (of places.lm2): `x\check()` = 399 (pointers to places, the path `PlacesCheck\x\x`, a group in a group that names a
place of the group above).
The two probes of the references (`ref_` prefix: `run_probes.py` puts a table of two rows and the record Lmx before the unit, the stubs of the library `Lowered` are L2 in the probe):
`ref_call_through_a_reference` = 82 (the loader `sys\bindNatives(arena)` puts the rows of two methods, a call through each reference finds the bridge of its method) and
`ref_default_address` = 82 (a DATA place whose default is `@Pair\sum`: the function of defaults takes the context; the frame is made after the loader has run).

## Census (11 Dec 2026, `lower_draft`)

`bash $S/s9/affected_wt.sh OUT lower_draft`: **1970 of 1991 methods lowered**; 21 refused: `statement_sign` 4 (declarations of a typed path `@Calls\Entry: …`), `frame_operand` 6, `saved_type` 1 and `frame_head`
1 (a call through a variable or through `@method`: typed references and the descriptor, P6, Opus's decision 4), `subscript_parts` 5 and `place_type` 3 (language Arrays: decision Q6, `Types\start`
by Haiku, the rest as library calls with an `arena` field of `Ctx`), `call_in_head_and_value` 0. The census compares rule names by length first: the first version read the bytes of a longer rule from a
shorter literal, which AddressSanitizer found on WSL (a global-buffer-overflow in `Memory\compare`) and Windows does not show.

## The case run (`lower_case`, 10 Dec 2026)

`tests/lower_case.lm2` (`LowerCaseCheck`, registered as case `lower_case`) lowers one case: the modules of the draft are built (`LMX_KERNEL_TEST_ROOT`, `LMX_KERNEL_TEST_MODULES`), the entry named in
`LMX_LOWER_ENTRY` (the path of the manifest, `DraftChecks\run`) and its call tree are bound, grouped, typed and lowered into one unit for the target `LMX_LOWER_TARGET` (win or linux), the entry
(`LowerPlan\unit_arena_lmx_char_to_int\entry`: an exported `main` that makes the context and the frame of the entry's group, calls the method, gives the memory back and returns what it returned) is
added, the unit is printed as C and written to `LMX_LOWER_OUT` (its two L1 texts next to it as `.l1`). With no entry it exits 0; with an entry and no out file it lowers and counts. It prints the time of
each phase (modules built, lowered, the L1 read by the parser service, bound, printed) and every 20 methods bound. Its parser service has a turn limit of an hour: the 1 s of the checks made a read of the
400 KB of L1 fail once on a loaded machine. Run by hand: `LMX_LOWER_ENTRY='DraftChecks\run' LMX_LOWER_OUT=$S/x/base.c bash $S/s9/affected_wt.sh OUT lower_case`.

The manifest runs it as the first step of `check_kernel_draft.py --lowered NAME` (several allowed; Windows needs `--target-os win --data-model llp64`): the case `lower_case` is built by the bootstrap and
run as a case, then once for each NAME with its entry; the C it writes is compiled with the flags of the manifest and run with the exit the case has when the bootstrap translates it. The report holds
`lowered`: the lowering, the compilation, the execution of each. Tried 10 Dec on `base`: step 1 runs (PASSED for `lower_case`, the lowering ends refused by the printers), steps 2 and 3 are not tried.

Survey of the 51 manifest cases (lowering only): 16 lower fully (base, conversions, lexer, parser_stream, binding, binding_draft, expression, expression_draft, typing, static, graph_tables, arrays, memory,
deadline_expiry, c_call_one_actual, l1_platform), 2 stop at language Arrays (physical, parser_output), 33 at typed references only (`Calls` call and invoke, `Manager` round, `RunningWork` begin, `ThreadMail` select,
`Callback` enter, `Thread` within, `@Calls\Entry` declarations): the thread machinery. Base: 111 methods lower and bind (54 s); printed 1 and 3 methods entries are written; the whole stops at the printers: H8 (floating
literals), H4b (`struct: lmx` must print as `Lmx`), H9 (a cast to the bare `@` or `@@`: 202 of the 1608 casts of the draft).

## Done since (10 Dec 2026)

- **`base` end to end (10 Dec, 16:40):** the draft's own translator lowers the call tree of `DraftChecks\run` (200 methods), the printers write 379 KB of C, gcc compiles it with no error and it prints `kernel base: PASS`, exit 0; the only thing
  added by hand is a stub of `lmx_callback_release`, the carrier that Haiku writes. `LMX_LOWER_ENTRY='DraftChecks\run' LMX_LOWER_OUT=$S/x/base.c bash $S/s9/affected_wt.sh OUT lower_case`, then `gcc -std=c99 -Wall -Wextra`.
- Printers (mine since the order of Opus): H8 floating literals with the fewest digits that read back in their TYPE; H9 casts to `@`; H4b `struct: lmx` as `struct Lmx`; H10 `fnptr:` TYPEs (parameters separated by `;`), a cast to one by value and
  the address of a method as its function; H11 the null pointer of a typed local; H12 numbers of the TYPEs narrower than int written plain (a char holds the number of its byte; short, unsigned char and bool by numeric class); H13 `@names[i]` is
  `&names[i]`; H14 the head of an assignment `c.name :=` without the door. 31 cases of `forms`.
- Binding (P3): `sys\X` is an ordinary step where the program holds a module `sys` (the graph is searched before the word `sys` is taken for the receiver of the language); `binding_draft` binds 2013 methods, none refused.
- Arrays (P5, section 7.2): a local `[]T: x [...]` is the Array `Lowered\text_count_to_ref_lmx\array(element count)` makes in the arena of the current Thread with the description of its TYPE (the way of the type system, dense storage);
  elements are stored through a pointer to the storage of their TYPE and read and written as `\((cast: (@T) x\storage) + (i))`. Refusals: `array_library`, `array_element`, `array_element_type`, `array_form`.
- Constants (section 4, a limitation of the stage until P6): a path to a place of a group whose fields are all records with values is the literal that place was written with; a write to it or its address are refused (`constant_written`,
  `constant_address`).
- A text as the value of a local or of an actual is written `cast: (@char) "text"` (section 7.3, a known deviation from the author's ruling of 9 Dec).
- The loader receiver `sys\bindNatives(arena)` is in the bootstrap as a no-op (two tests); the library `Lowered` has the methods for the records of the references (`arena_to_ref_lmx\record`), the rows of the arena table
  (`arena_key_pointer_to_int\row`) and the bridge lookup (`reference_to_ref\bridge`), which the references below call.

- References (section 7.1, items 1 to 9), 10 Dec: `@M` is `e\methods[k]` (`LowerRef\job_lmx_to_int\index`); the bridge `LmBridge_k`, the row function `LmRow_k` and the installer `LmInstall\run` are written at the end of the method
  that met the reference (`LowerRef\job_to_int_pending\written`: a group of its own, because the groups of the bootstrap keep one frame and `synthesize` releases a job of `job_to_int`); a call through a reference fills the record of the
  description's frame through a pointer, finds the bridge by `Lowered\reference_to_ref\bridge` and calls it as the type `Bridge_n`; `sys\bindNatives(arena)` is `LmInstall\run(e, arena)`; the place of a reference is spelled `@lmx`.
- DATA defaults that are `@Group\method` (item 7): P3 names the method (`Binding\walk_slot_to_lmx\referred`), the default line is `f\x := e\methods[k],` and `init_Frame_n` of that owner takes `@Ctx: e` (the four places that call it pass `e`).
- Binding: an unknown `sys\X` is refused B2 (`walk_list_slot_to_int\sys_step`: the words the language tells, at the first level and under `c`, `resize`, `reserve`); a TYPE written as a path is read by `shape`; the L1 text binder knows
  `fnptr:` items as TYPE names and a variable of one can be called (case of `l1_unit`).
- Cases: `lower` 60 (`ref_place_word`, `ref_place_path`, `ref_cast`, `ref_unit`, `ref_natives`, `ref_default`), `binding` (`sys_unknown_step`, `sys_unknown_member`, `sys_unknown_second_step`, `signature_path_place`), `l1_unit` (function pointer),
  `lower_run` 18 probes.

## Next

- `reference_signature` (section 7.1, item 1): a place with a description that receives `@M` (a typed local, a default) is refused where the places and the result of M do not equal the description's; three by-hand cases.
- The carrier (section 7.4): `lm_ctx_child`, `lm_ctx_reset`, `lm_ctx_free` and the trampolines `lm_callback_maker_make`, `lm_callback_packet_enter`, `lm_callback_packet_read` as `external:` groups, written when the lowering meets `sys\c\callback`;
  the drivers add every member of the `external:` groups to the work. Until Haiku prints the carrier, `base` links only with a stub of `lmx_callback_release` in my scratch run.
- The call of the loader at the end of both `start` methods of `Types` in the draft, then the 16 clean cases of the census, one at a time, through `lower_case` (`--lowered NAME` of `check_kernel_draft.py`, written, waits for the carrier).
- Later, measured: the constant tables of the printers rebuilt at each call (the Arrays of `digits\write`), and the rows of the loader for each letter.
