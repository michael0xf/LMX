# Why `analyze` and `validateEntry` are slow, and what to change

By fable_pc for Opus and Sonnet, 16 December 2026. No bootstrap code was changed, and the large entry was not run.

**Recorded** means a number from a commit message or a run report. **Counted** means a script over the source text.
**Ran** means a small program of mine. Everything else is read in the code. Line numbers without a file name are those
of `lmx-dev/bootstrap/flow.py`.

## Answer

1. Cycles are not the cause today. The direct call graph of the kernel has no cycle of two or more methods.
2. The work is (regions) × (calls and branches in a region) × (all live cells). A **region** is one method analysed for
   one entry state. The last factor does not have to be there.
3. `analyze` (138 s) is not the flow analysis. It is name analysis in `model.py` and `completion.py`, and it repeats its
   own work for other reasons.
4. A fixed point over components would save nothing now, and it would change verdicts. Section 3 gives smaller steps
   that keep them.
5. [flow_census.py](flow_census.py) measures in one run how much each step can save. I would run it before any step that
   changes the regions.

## 1. The numbers

| What | Number | Source |
| --- | --- | --- |
| Regions analysed for `LowerCaseCheck\run` | 25 558 | Recorded, `d6663fd08`, 13 December |
| Reused regions | 44 974; 44 745 of them met no recursion | Recorded, same run |
| Back edges | 1 426 | Recorded, same run |
| Methods reached from `lower_draft` by direct calls | 1 002 | Counted today |
| Call paths below that entry | 6.7 × 10¹² | Counted today |
| Cycles of two or more methods | 0 | Counted with `callgraph.py` |
| Methods that call themselves | 3, all in `RunningWork\item` | Counted |
| `if`, `while`, `&&` and `\|\|` in `kernel/` | 12 212, against 8 443 call sites | Counted |

The reuse of regions is what makes the analysis end at all. With about 25 regions for one method, the cost of a region
and the number of regions matter more than cycles.

Calls through a method reference are not edges for the two counting scripts. They are the likely source of the back
edges.

## 2. Where the work multiplies

### `validateEntry`

**Every call and every branch walks all live cells.** The state holds the places of every open frame, so it grows with
the depth of the stack.

| Place | When | Lines |
| --- | --- | --- |
| `call_state` | For every call that is no cached leaf, also when a ready result follows | 836, called at 1428 |
| `retire` | After every such call: several passes and a copy | 869–903, called at 1510 |
| `_memo_begin`, `_changed` | For every region: a copy, then a comparison of everything | 404, 92, 551 |
| `fork`, `meet` | For every `if`, `while`, `&&` and `\|\|` | 65, 1579–1597 |

**One method becomes many regions.** A ready region is found by the cells that it touched. Two things in that key differ
without need:

- **The address of a caller's local.** The key names the local and the number of its frame (`("raw", number)`,
  175–181). Every caller has its own local, and every activation has a new number. So nothing is reused below such a
  call. Counted: 255 call sites pass such an address, to 73 methods. Ran: a program of 84 methods that pass such
  addresses down gives 781 regions and no reuse at all.
- **Whether an owner is active** (368–372). A module root without fields counts too, although nothing can depend on it.

**Cycles multiply only if they exist.** A region that met a back edge is kept by the shape of the whole state, together
with the call states on the stack (584–592). Every region above it inherits the mark (384, 539). Then a cycle gives one
region for each path through it. This explains the run of 15 December that did not end.

**A call through an unknown reference** goes through all methods of the program each time (1303–1314).

`validateEntry` also contains the typing of the whole program (318). It was 6.7 s on 10 December (recorded).

### `analyze`

All of this is in `prepare_roles` (`completion.py`):

- **Rounds.** The loop at 429 runs until it finds no new method. In every round it reads the CODE of every method found
  so far again (440). This affects a run with one entry. The batch analyses without an entry, so its loop ends at once.
- **Calls.** For every call it reads the declarations of the called group again (200).
- **Names.** `field_fact` (125) looks up one name by reading all statements of a Structure, then of the next one
  outside. In a method this is the square of its length.

Ran: the program of 84 methods has 409 statements there, and they were read 39 128 times.

## 3. What to change

### Not the components

The analysis treats a recursive edge as a call that writes nothing (line 5 of the file). That is already the
pessimistic start of a fixed point, and one pass from it gives today's verdict. Going on from there would prove more
writes and accept more programs. So "to a fixed point" and "identical verdicts" exclude each other, except where the
second pass adds nothing.

If a cycle comes back, `callgraph.py` in the gate is the cheaper protection: it shows a new component before the run.

### Steps that keep every region and every verdict

1. **Compute `call_state` only if the target is on the stack already.** If `stack_counts` does not hold the target, no
   call state of it can be on the stack. So look in `free` first. The state for a later comparison is in the
   recorder's snapshot. An enclosing recursive region then needs the target's bit in `kept_off` instead of the key. It
   is also needed when `memo` holds regions of this target.
2. **`retire` only what the call made.** Store the effects of a region without its dead cells. After a call, drop the
   cells of its own frame. The full pass is needed only if an address of that frame went out, or if a pointer to a place
   was overwritten.
3. **Keep `State.cells` in layers.** Then `fork` and the snapshot are one reference, and `meet` and `_changed` look only
   at what changed.
4. **One list of targets for each signature**, made once.
5. **In `prepare_roles`, read a method again only after a change that concerns it**, and keep the last full round as the
   check. Make one table of declarations for each Structure and round, for `field_fact` and for the calls.

After steps 1 to 3 the last factor is the cells that a region touches, and no longer all live cells.

### Steps that reduce the regions

6. **Name a foreign place by the order in which the region meets it**, with its space and TYPE. The number alone is
   not enough, because each caller has its own local. The lookup must take the place that holds a pointer before the
   place it points to. A place without a cell keeps its name, because its first cell is made from its own declaration
   (908).
7. **Leave owners without fields out of the key.**

I would start with 1 and 5. They are the smallest, and they cannot change a result.

## 4. What proves the verdicts identical

1. **The guard has to work first.** The eight tests of `tests/test_flow_memo.py` compare the memo with the full
   analysis. They had failed since 14 December, because their examples used the former declaration form. Haiku has
   repaired them in commit `0cad06812`.
2. **Steps 1 to 5:** the same counters and the same output for every entry, as on 13 December. The counters are
   regions, stored, hits, free hits, refused, invalid, unrecorded and back edges. The output is the SHA-256 of each C
   file, each manifest and one exported catalogue. For step 5 also compare `program.methods` in order, `code_only`,
   `formed` and the keys of `code_calls`.
3. **Steps 6 and 7** change the counters by design. Their proof is `LMX_BOOTSTRAP_FLOW_MEMO_VERIFY=1`: each reuse is
   compared with a full analysis, and there must be no mismatch. On 10 December this covered about 495 000 reuses on
   seven small entries. The large entries do not end in that mode.
4. **Refusals need their own set.** Every kernel entry is accepted, so equal acceptance says nothing about refusals.
   Take small entries, remove one initial value at a time (`x :int 0` becomes `x :int`), and compare the verdict, the
   message and the place.

A wrong acceptance is the dangerous direction. The compiler also takes `frame_proof_entries` from this verdict
(`compiler.py:1395`).

## 5. The measurement

[flow_census.py](flow_census.py) runs the unchanged analysis with counters around it:

```
python -B dev/k3-frames/fable/flow_census.py ENTRY SOURCES... --output OUT.json
```

It prints the seconds of `prepare_roles`, typing and flow, the own time of each function in section 2, and the cells it
walked. It also prints how many regions would be left with step 6 (`places`), with step 7 (`owners`) and with both
(`all`). If `all` is close to `now`, steps 6 and 7 are not worth their risk.

I tested it on nine small programs and on the one with 84 methods. It needs the time and the memory of one translation
without the C, and some more for the comparison of the regions.
