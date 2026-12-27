# The probes on 225 with index-entry laid (and examples' writer-view, hidden-callee, library patches), 27 December 2026

| probe | expects | compiled road | interpreter road |
|---|---|---|---|
| read_structure (`@Record`) | 3 | 3 | 3 |
| read_pointer (`[]@`) | 9 | 9 | refused: «an index of what is no Array of a system TYPE or of pointers is not interpreted yet» |
| read_int (`[]int`) | 6 | refused 11: «no route from the TYPE of the value to the TYPE of the result» (the element is read as an address) | refused |
| write_int (`[]int`) | 40 | **runs and gives 6: silently wrong** (warning only: «a number that is no literal comes to a pointer place») | refused |
| write_double (`[]double`) | 2 | **runs and gives 0: silently wrong** (the same warning) | refused |
| no_address (`Get\\read(a 1)`, no `@`) | a refusal for the missing `@` | the same as read_int: the missing `@` is not named | refused, the same words |

Before index-entry (clean 225) all five refused: compiled 15, interpreter «arithmetic on a pointer».
