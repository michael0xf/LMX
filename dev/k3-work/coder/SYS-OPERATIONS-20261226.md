# The operations of `sys`: of which kind each is, and by which sentence (coder, 26 December 2026)

The line (fable_pc, given by opus, 26 December): **an operation whose documented reading is the common call rule is an ordinary declaration of `sys.lm2`; one whose reading is not, stays a receiver the translator knows.** Lines below are of `html/LMX_semantics.en.md`; the list of names is that of `html/operators/sys.en.md`.

| Operation | Kind | By which sentence | Today |
| --- | --- | --- | --- |
| `sys.capacity(S)` | declaration | :3966, operators page: a value in, a number out | written, both roads (`apply_sys.py`) |
| `sys.resize(S, n)` | declaration | operators page §2: two values | written, both roads (`apply_sys.py`) |
| `sys.reserve(S, n)` | declaration | operators page §2: two values | written, both roads (`apply_sys.py`) |
| `sys.descriptor(S)` | declaration | :2346, a Structure of three addresses (`length(d)` is 3); :2209, a type description gives itself | not written. Its form without an argument («omission selects current DATA», :2346, :3606) is not the common call rule |
| `sys.storage(S)` | declaration | :2335 | not written |
| `sys.native(S)` | declaration | :3567, a reference in, the table is read | not written |
| `sys.changeParent(@S, @P)` | declaration | :2362, two references | the translator spells it itself and calls `Records\change_parent`; not yet a member of `sys.lm2` |
| `sys.priority(name)` | declaration | :729, `(name :[]char; return: int)` | a member of `sys.lm2` |
| `sys.translate(@S)`, `sys.compile(@S)` | declaration | :3957-3958 | members of `sys.lm2` |
| `sys.check(@S)`, `sys.checkL3(@S)` | declaration | :3955-3956 | not written |
| `sys.toLmx(@S)`, `sys.fromLmx(text)` | declaration | :2988, :3003 | members of `sys.lm2` |
| `sys.assert(condition)` | declaration | :1881, a value in | not written |
| `sys.endturn()` | declaration | :4012 | a member of `sys.lm2` |
| `sys.eval` | to be ruled | :595, :701: it evaluates retained material, so its argument is not computed before the call | not written |
| `sys.indexof(field parent)`, `sys.indexof(field index parent)` | receiver | :2355-2357 one operation that reads its own two or three fields; :1183 count and types do not choose among same-name targets | not written |
| `sys.name(identifier)` | receiver | :2385, it takes a written name, declared or not | the translator and the interpreter read it |
| `sys\alignof`, `sys\c\…` | receiver | the table of the receivers (`sys.lm2`, the head comment) | the translator reads them |

`type(x)` and `type@(p)` stand in the same table of the operators page and are not names under `sys`.

The general rule for the arena: a member of `sys.lm2` whose first input is `arena` is given the arena of the current Thread where the call does not write it. Both roads read that from the declaration; there is no list of names (`apply_sys.py`).
