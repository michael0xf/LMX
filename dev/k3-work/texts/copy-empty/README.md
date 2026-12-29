# copy-empty (232): `copy(())`, the TYPE of a merge with an empty group, `sys.resize` of a Structure

Asked by opus for the library of operations (`FxTwo\make`, foldl). Rule: LMX_semantics 14.3, «one empty Structure is still one source for copy»; «`sys.resize` can change a variable Structure's
length/storage while preserving its descriptor» (edit-api-placement). Draft: dev/k3-actors/fable/INSTANCE-IN-ONE-PIECE-20261226.md, point 2: the table of fields moves whole, the header and the values stay.

`python3 apply.py KERNEL`, over the final 231 (C 4428bd932a7302d9). Both roads:
1. `copy(())` and a merge of empty groups alone give an empty Structure of their own, with no parent.
2. `copy(f())` is no empty group: a call without inputs has a head.
3. The TYPE of `merge((), @S)` is that of the first source that supplies something; of empty groups alone, `lmx`.
4. `sys.resize(S, n)` of a Structure: an added field is empty; the room beyond the length is kept in the table of reserves.

State: points 1 and 2 answered by one generation on both roads (43, 77, 43); points 3 and 4 NOT BUILT yet. Three generations and neighbours: not yet.
Owed: `copy((4 5 6))`, a group with values written in code (refused by both roads); `sys.reserve` and `sys.capacity` of a Structure.
Open (asked of fable_pc): which Structures are fixed for `sys.resize`; today every one of the Thread's own arena may be resized.
