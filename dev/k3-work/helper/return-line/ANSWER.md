# The exit 24: `return: int` inside a method body (helper, 24 December 2026)

## 1. The sentence first

AGENTS.md (the root rules, "Indentation, return and end"): "`return` stays at its written position: result description in DATA, return action in CODE, with no trailer role."

The book, the same rule in the language text: html/LMX_semantics.en.md:1265 says `return: int` in DATA describes the requirement for an int result, and `return: value` executes in CODE; html/LMX_semantics.en.md:1363 says a reached return evaluates a value; html/LMX_semantics.en.md:1415 and docs/spec/REVIEW_NOTES.md:116 say result descriptions are defined only in DATA.

## 2. Which rule

Reading (a), "a declaration out of its place", fails: result descriptions exist only in DATA. Reading (b) holds: in CODE, `return:` is a return action, and `int` there is the TYPE word where a value is required. So the rule the translator should have applied is: a return action evaluates a value; a TYPE is no value. The translator refuses it by name; it does not translate it.

## 3. What the translator did (measured in the generated C)

The debugging copy of the ai case (ai-case/ai_message_debug_exit24.lm2) had `return: int` as the first statement of `run`. Its generated C (product/lmx.c of that run) begins the run function with:

    return (((int)(((uintptr_t)l_Types_arena_to_ref_lmx_integer_...(...

So the translator wrote the address of the TYPE record `int`, cast to int, as the return value. The process status is the low byte of that address. That is why the status was 24, why it differs from build to build, and why nothing printed: the first statement returned.

## 4. Who should refuse

The translator, at translation time, by name, with exit 11 (a refusal by a rule; translator.lm2:551-554, sys.lm2:42). Not the interpreter at start, and not exit 15 (that is "not written yet"; this is a rule).

Insertion point: walk.lm2, the frame return branch of state_slot_indent_text_to_int (line 5951; the return case at 6988). The check at 6989-6990 counts the operands; the group check at 6994 asks whether the DATA group holds a result. Neither asks whether the operand is a value. A rule refusal belongs after 6990 and before 6994, and its mirror in the piece leave at walk.lm2:11146-11161. The interpreter (interpreter.lm2:4169-4173) has the same gap and needs no change if the translator refuses first.

The walk's route predicate answers 1 for a TYPE it does not know (walk.lm2:3969-3970, 3989-3990), so the conversion-route refusal does not catch a bare TYPE word. The L1 writer (l1_emit_stmt.lm2:798-799) writes a bare return for a non-Structure operand with no refusal.

I did not write this check. It needs the lead's decision about the refusal text and which walk helper tells a TYPE word from a value.

## 5. Evidence in the repository

- Finder's search (dev/k3-work/finder/return-types/, main 4290adac1): rule A, a `return: TYPE` at a method body's depth: 0 hits in 875 files. Every return TYPE in kernel, tests and programs sits on its signature's depth. So this form is not used anywhere, and the translator never tested it.
- Expected result of the case proposed here (refused_return_type.lm2, row `refused:11`): red on join204 today (exit 24), green once the rule refuses it.
