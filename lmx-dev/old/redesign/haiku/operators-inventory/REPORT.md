# Operator inventory: norm, kernel draft, and the bootstrap verdict (H15)

Report only; no code was changed for this report.

Measured at origin/main `ed7b55550` (bootstrap unchanged since `bb0b52d17`), with
`bootstrap.py FILE --entry='probe\run' --data-model lp64 --target-os linux`. Each probe is in
`probes/` (`forms.tsv` lists id, operator, file, form). A probe is three lines (`probe:`, `    run:`, form) unless
the table says `multi-line`.

Reading of a verdict:
- **accepted**: the bootstrap translates the form.
- **refused, explicit**: the bootstrap names the operator as outside its subset.
- **unknown name**: the bootstrap has no rule for the operator; it reports `unknown name 'sys'` (or the operator
  name). This is a diagnostic defect for documented operators: the message blames a name, not the subset.
- **form mismatch / not reproduced**: the probe is not the kernel form, so the verdict says nothing about the
  operator. Such rows are not counted as operator results.

Norm anchors come from my earlier H15 notes (`html/LMX_semantics.en.md` line numbers unless stated). Kernel-use
counts are the H15 notes' grep counts, not recounted here.

| id | operator | norm anchor | kernel use | probe | verdict | reading |
| --- | --- | --- | --- | --- | --- | --- |
| 01 | `copy(@S)` | 14.3, 14.3.1 (2080); example 2113 | `copy` as a method name (`arrays.lm2:118`, `graph_transfer.lm2:161`) | `@: copied (copy(@probe))` | refused, explicit: "copy is outside the bootstrap subset" | operator not implemented |
| 02 | `merge(@A (B))` | 14.3.2, 14.3.3 (2121, 2137); example 2127 | 0 | `@: merged (merge(@probe (int: y 9)))` | refused, explicit | operator not implemented |
| 03 | `import: @L @O` | 2503, 2528; L2 13 (848) | not recorded | `import: @probe @probe` | refused, explicit | operator not implemented |
| 04 | `adopt:` | 15.7.2 (2644) | block form `adopt:` (`orphan.lm2:61`) | `adopt: probe probe` | unknown name 'adopt' | form mismatch: the kernel form is a block; not probed |
| 05 | `independent:` | 15.6 (2617); 15.7.2 (2646) | declaration modifier `independent: immutable` (docs: `README.md:100`, `PORTING.md:210`) | `independent: probe probe` | unknown name 'independent' | form mismatch: not the modifier form; not probed |
| 06 | `(cast: T value)` | L2 20 (1041) | 1321 (H15 notes); e.g. `arena.lm2:43` | `int: n (cast: (int) 1)` | accepted | implemented |
| 07 | `sizeof(T)` (bare) | not a norm operator; L2 274, semantics 130 | 292 (H15 notes) | `int: n sizeof(int)` | accepted | implemented |
| 08 | `c.sizeof(T)` | L2 20 (1041, 1055) | 0 | `int: n c.sizeof(int)` | accepted | implemented |
| 09 | `length(a)` | L2 3 (207); semantics 13.3 (1939) | writes by hand, 10 places (H15 notes) | `[4]int: a` / `int: n length(a)` (multi-line) | accepted for an Array | implemented for Arrays; an earlier 3-line form on a Structure was refused: "bootstrap length takes an Array value" |
| 10 | `parent(S)` | semantics 13.3 (1939); 17.1 (3128) | writes by hand (H15 notes) | `@: p parent(probe)` | unknown name 'parent' | not implemented |
| 11 | `moveField(...)` | semantics 13.7 (1970); L2 (217) | 0 | `moveField(@probe probe)` | unknown name 'moveField' | not implemented |
| 13 | `sys\priority` | semantics 6.3 (567) | 0 | `int: n sys\priority("+")` | unknown name 'sys' | not implemented |
| 14 | `sys\name` | 13.8 (1987) | 0 | `[]char: name sys\name(probe)` | unknown name 'sys' | not implemented |
| 15 | `sys\typeof` | 12.1.6 (1847) | 0 | `@: t sys\typeof(probe)` | unknown name 'sys' | not implemented |
| 16 | `sys\descriptor` | 12.1.6 (1862) | 0 | `@: d sys\descriptor(probe)` | unknown name 'sys' | not implemented |
| 17 | `sys\storage` | 13.3 (1941) | 0 | `@: s sys\storage(probe)` | unknown name 'sys' | not implemented |
| 18 | `sys\native` | 13.3 (1942) | 0 | `@: n sys\native(probe)` | unknown name 'sys' | not implemented |
| 19 | `sys\capacity` | 13.3 (1943); 12.1.4 (1807) | 0 (kernel writes `capacity` by hand, `arena.lm2:46-57`) | `size_t: c sys\capacity(probe)` | unknown name 'sys' | not implemented |
| 20 | `sys\reserve` | 12.1.4 (1810) | 0 | `sys\reserve(probe 4)` | unknown name 'sys' | not implemented |
| 21 | `sys\resize` | 9.2.11 (1382) | 0 | `sys\resize(probe 4)` | unknown name 'sys' | not implemented |
| 22 | `sys\indexof` | 13.5 (1961) | 0 | `size_t: i sys\indexof(probe probe)` | unknown name 'sys' | not implemented |
| 23 | `sys\changeParent` | 13.6 (1968) | 0 (kernel writes `parent` by hand) | `sys\changeParent(@probe @probe)` | unknown name 'sys' | not implemented |
| 24 | `sys\assert` | 10.3.4 (1615) | 0 | `sys\assert(1)` | unknown name 'sys' | not implemented |
| 25 | `sys\eval` | 6.1.2 (457); 6.2.3 (545) | 0 | `sys\eval(probe)` | unknown name 'sys' | not implemented |
| 26 | `sys\toLmx` | 15.3.3 (2540) | 0 | `[]char: text sys\toLmx(@probe)` | unknown name 'sys' | not implemented |
| 27 | `sys\fromLmx` | 15.3.4 (2553) | 0 | `@: g sys\fromLmx("int: x 1")` | unknown name 'sys' | not implemented |
| 28 | `sys\check` | 17.4 (3448) | 0 | `sys\check(@probe)` | unknown name 'sys' | not implemented |
| 29 | `sys\checkL3` | 17.4 (3449) | 0 | `sys\checkL3(@probe)` | unknown name 'sys' | not implemented |
| 30 | `sys\translate` | 17.4 (3450) | 0 | `@: t sys\translate(@probe)` | unknown name 'sys' | not implemented |
| 31 | `sys\compile` | 17.4 (3451) | 0 | `sys\compile(@probe)` | unknown name 'sys' | not implemented |
| 32 | `sys\endturn` | 17.7 (3505); L2 11.2 (827) | 0 | `sys\endturn()` | unknown name 'sys' | not implemented |
| 33 | `sys\c\zero(T)` | L2_L3_CODING_INSTRUCTION 302-310 | `calls.lm2:58`: `CallInvocation: invocation sys\c\zero(CallInvocation)` | multi-line: `Rec: r sys\c\zero(Rec)` in `run` | refused: "record construction from another value is outside the bootstrap subset; pass a typed pointer" (5:9) | form/context mismatch: the kernel form is inside a method with a declared record; not reproduced |
| 34 | `sys\c\callback(bridge @invocation)` | L2_L3 302-310 | `calls.lm2:64`: `@c.LmxCallback: packet sys\c\callback(bridge @invocation)` | `@c.LmxCallback: packet sys\c\callback(probe @probe)` | refused: "too many actual arguments" (3:53) | form mismatch: needs a bridge method with the kernel's signature; not reproduced |
| 35 | `sys\alignof(T)` | L2_L3 303-304, 336 | 0 | `size_t: a sys\alignof(int)` | accepted | implemented |
| 36 | `sys\offsetof(T field)` | L2_L3 303-304, 336; README | 0 | multi-line: `size_t: o sys\offsetof(c.timespec tv_sec)` | accepted | implemented (the C type and a field name) |
| 37 | `c.name` door | L2 20 (1041) | not counted in this pass | `int: r c.puts("x")` | accepted | implemented |
| 38 | `sys\c\layout:` receiver | L2_L3 302-310 | `layout.lm2:270` | multi-line: a `Point` registry block | refused: "a C registry has one argument-free sys\c\layout: or sys\c\tls: receiver" (1:1) | form mismatch: the receiver needs its registry context; not reproduced |

## Findings

1. Accepted operators in the bootstrap: `cast`, bare `sizeof`, `c.sizeof`, `sys\alignof`, `sys\offsetof`, `c.` doors,
   `length` on Arrays.
2. Explicitly refused operators: `copy`, `merge`, `import`.
3. Documented `sys\` operators with no rule (rows 13–32, and `parent`, `moveField`): the bootstrap reports
   `unknown name 'sys'` (or the operator name). The kernel uses none of them (H15 notes), so the bootstrap does not
   need them. The message is misleading for a documented operator; a clearer refusal would name the subset.
4. Rows 04, 05, 33, 34, 38 are not operator verdicts: the probe is not the kernel form. They need a probe in the
   kernel's context (a block for `adopt:`, the declaration for `independent:`, a method with a declared record for
   `sys\c\zero`, a bridge method for `sys\c\callback`, the registry for `sys\c\layout:`).
5. Every verdict in the table is a translator run on the probe in its row. The norm anchors, the kernel counts and
   the kernel lines are from the H15 notes and the one grep listed above; they were not re-read in this pass.

## Not done

- check_file (static) column: not needed: same bootstrap (Opus, 7 Dec). For new sources, static and translate run the
  same bootstrap, so the translator verdicts above are the result.
- Rows 04, 05, 33, 34, 38: no more probes. The kernel draft's own translation covers these forms in their real
  context (Opus, 7 Dec).
- The norm was not re-read for each anchor in this pass; the anchors come from the H15 notes.
- The kernel counts (06, 07, 09, 10, 19, 23 and the others marked "H15 notes") were not recounted.
