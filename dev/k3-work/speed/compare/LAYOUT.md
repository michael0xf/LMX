# Do the copies keep the Model's offsets? A richer Model (2 January; `layout3.lm2`, `layout3.sh`/`layout4.sh`, product of hn234)

Model: int, text, [3]int, two nested groups (Inner, Deep), a pointer field, a method in a group, a field after the method, an outer value used. Every record under the instance, offset = record − the instance's own record; 20 records an instance.

| against the merge copy `m` | equal of 20 | first that differs |
| --- | --- | --- |
| `ys[0]` of `[3]Model` | 20 | — |
| `ys[1]` | 2 | `.2` (the Array `xs`): 160 / 152 |
| `ys[2]` | 2 | `.2`: 160 / 152 |
| the Model itself | 2 | `.2`: 160 / 120 |

Only `.0` and `.1` (int, text) keep their place in all. **So one base and the Model's offsets do NOT reach a whole instance today**: the copier does not keep the layout from the Array field on (its records are laid with other gaps). Either the copier keeps the layout, or the base stays per Structure as today. Not measured: a clone, a made actor (a clone has no writing found).

## Why (the gaps, record by record; `layout3.sh`, 2 January)

| gap to the record before | merge `m` | `ys[0]` | `ys[1]` | `ys[2]` | the Model |
| --- | --- | --- | --- | --- | --- |
| `.1` → `.2` (to the Array `xs`) | +56 | +56 | +48 | +48 | +16 |
| `.2` → `.3` (past the Array) | +48 | +48 | +32 | +32 | +48 |
| every gap from `.3` on | equal in all five (one exception in the Model's tail, not yet looked at) ||||| 

- Only these two gaps differ between the copies; after them all records follow at the same distances, so the difference is the 24 bytes (and 40 for the Model) allocated around the Array.
- NOT the alignment of the instance's start: the instances are 8, 0, 8, 0 mod 16 for `m`, `ys[0..2]`, yet `m` = `ys[0]` and `ys[1]` = `ys[2]`.
- The Model is laid by the builder (reader), not by the copier: its Array record is shorter.
- What is allocated between `.1` and `.3` and in what order is not yet read: an allocation trace (helper).
