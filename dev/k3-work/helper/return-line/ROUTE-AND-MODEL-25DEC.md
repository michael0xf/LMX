# Return route and model find (helper, 25 December 2026)

Base: origin/main, read with git show; line numbers below are origin/main's, found by content. Nothing was changed on main, in the joins, or in the sljit file. The three cases were run on a scratch tree of origin/main with its generations (GENERATIONS EQUAL); no kernel change.

## 1. A TYPE word returned into a non-pointer result: measured today on origin/main

| case | expected (Opus, 25 Dec) | today |
| --- | --- | --- |
| lawful_return_type: a method whose result is a reference to a TYPE returns int | lawful, 0 | PASS (exit 0) |
| refused_return_structure: a method whose result is int returns a Structure's name | refused by the route, exit 11 | the tool exits 15, "a form is not written yet": refused, but with the wrong name and exit |
| refused_return_type: a method whose result is int returns the word int | refused by the route, exit 11 | the tool exits 0: translated silently; the product exits 24 (the TYPE record's address as the status) |

## 2. Why the route does not refuse the TYPE word

- The check that should refuse is at walk.lm2 about line 7283-7298: `if: pointer_answer = 0 && described != 0 && Walk\state_route_into_to_int\routed_into(state described inner) = 0` then refuse "the conversion table has no route from the TYPE of the value to the TYPE of the result". So the table is asked.
- The operand word `int` has a known TYPE: a pointer to its shared description (walk.lm2, the word branch about lines 10586-10656). shared_type (about 13609-13623) names only int, uint, long, char and double.
- routed_into then asks admission (admission.lm2 about 623-690, `addressed` at 675-690 asks ConversionTable admits allowed with the bare pointer).
- conversion_table.lm2 about 224-226 registers an address row into int and into size_t. So a pointer, and so a reference to a TYPE, is admitted into int. The table answers yes.
- Consequence: the fix is not "let the table ask" (it asks). The answer for a reference to a TYPE or a Structure into int or size_t has to be no, which means the address row must not admit a TYPE reference. That touches the table for every program, so it is a decision for the lead (Opus), not a local edit.
- The Structure name (refused_return_structure) does not reach the same path: it is refused earlier with "not written yet" (exit 15). It should be exit 11 by the same rule.

## 3. Model find (tests/sljit_emit.lm2, find at lines 1846-1885, identical on main)

- The cap `while: owner != 0 && up < 64U` refuses lawful depths: rule 7 (docs/spec/CORE.md): fields, formals, methods, paths and depths have no fixed limit.
- Cycles: a parent chain can form a cycle by reading. sys.changeParent (interpreter.lm2 about 2566-2588) checks the first operand only as a Structure pointer, not as a non-descendant. The book (docs/spec/LMX_semantics.en.md:372) says lexical nesting forms a forest. Nothing enforces it. So a bare removal of the cap can loop forever.
- Replacement with no number: remove the cap and add a two-pointer (tortoise and hare) cycle check, as kernel/l1_graph.lm2:585-601 does. A detected cycle must be refused by words, not silently.
- The same kind of cap is in SljitSignatures' reference read: `while: owner != 0 && level < 64` (about line 3035). Lifting only find leaves a @Name model 65 levels up refused there. Both must move together.
- Case host: tests/sljit_int.lm2, the Probe group (case row sljit_int, tools/lmx_dev/acceptance_cases.tsv:382). A Structure Deep 65 levels above Probe is the one-past-64 case.

## 4. Not done in this round

- No change to walk.lm2 (the route decision is Opus's, section 2).
- No change to sljit_emit.lm2 (1852 needs the cycle check first; section 3).
- The other silent limits (1348, 1754, 2073, 2451, 2478, 1212, 1459, 2883) are not started.
- The three cases are in programs/ and the table, and show today's behaviour (section 1); they are not yet red-then-green on any change.
