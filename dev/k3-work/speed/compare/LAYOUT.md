# Do the copies keep the Model's offsets? A richer Model (2 January; `layout3.lm2`, `layout3.sh`/`layout4.sh`, product of hn234)

Model: int, text, [3]int, two nested groups (Inner, Deep), a pointer field, a method in a group, a field after the method, an outer value used. Every record under the instance, offset = record − the instance's own record; 20 records an instance.

| against the merge copy `m` | equal of 20 | first that differs |
| --- | --- | --- |
| `ys[0]` of `[3]Model` | 20 | — |
| `ys[1]` | 2 | `.2` (the Array `xs`): 160 / 152 |
| `ys[2]` | 2 | `.2`: 160 / 152 |
| the Model itself | 2 | `.2`: 160 / 120 |

Only `.0` and `.1` (int, text) keep their place in all. **So one base and the Model's offsets do NOT reach a whole instance today**: the copier does not keep the layout from the Array field on (its records are laid with other gaps). Either the copier keeps the layout, or the base stays per Structure as today. Not measured: a clone, a made actor (a clone has no writing found).
