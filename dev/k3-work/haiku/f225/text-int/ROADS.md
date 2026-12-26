# text_int: the two roads (letter 14:23, FINDING 3)

Program `programs/text_int.lm2`: `M` is `return: int` with `get: return: "text"`; `Probe` is `return: int` with `run: return: M\get()`. Entry `Probe\run`.

## Translator road (expected, unchanged)

Exit 11: `the conversion table has no route from the TYPE of the value to the TYPE of the result in M\get`

- Refusal: `walk.lm2:8605`, the `return:` check (8600-8606) when `routed_into` answers 0.
- The rule that gives 0 for a text: `walk.lm2:5326`, `numeric(into) != 0 && given\family = characters` (a text is an Array of characters). The final `admitted` (`walk.lm2:5372`) is the admission the interpreter uses for pointers.

## Interpreter road (expected after the change: the rule sentence, no value)

Refusal: `the conversion table has no route from the TYPE of the value to the TYPE of the result`, raised at the `return:` of `M\get`. The suffix ` in M\get` is added by the translator's printer (`tool.lm2:790-815`). I found no interpreter printer that adds a location: the check printer (`interpreter.lm2:9690-9720`) prints the rule only. So the suffix is not confirmed on this road.

Rule lines (`LMX_semantics.en.md`):
- 1348: a reached `return: value` evaluates the value, follows the type-checking rules and ends the call.
- 247: a conversion without a permitted route from the actor's conversion table is rejected.
- 223 and section 9 (line 1406): the conversion table determines primitive compatibility.
- `conversion_table.lm2:77-78`: an address into an int has no row; an explicit cast says it.

Why the base kernel gives the letter's 185 (the number itself was not re-run):
1. A string is loaded as a pointer to its first character (`interpreter.lm2:2889-2896`, `value\type := of_one`). The text value therefore has a pointer TYPE.
2. `answered` (`interpreter.lm2:6591-6673`) never calls the route test on a `return:`; it stores the magnitude as an int (base 6671).
3. The route test used for an actual (7678, 7730, 7816) and for a place (2982) is `state_type_value_to_int_route\none` (7542-7552). For a pointer source into an int it answers 1: `admitted` gives `addressed(int)` = 0 (`admission.lm2:683`; `admits\allowed` is 0 because `arithmetic_kind` is -1 for a pointer, `conversion_table.lm2:116, 175`).

The change (`apply.py`: one anchored block in `answered`, inserted after base line 6637):
- (a) `Interpreter\state_type_value_to_int_route\none(state type result) != 0` refuses with the rule sentence. This is the test the actual and the place already use, and it refuses the decayed text.
- (b) `result\type != 0 && numeric(type) != 0 && family(result\type) = characters` refuses with the same sentence. It covers an Array that keeps its own TYPE (a call's answer). (a) misses that case because no pointer is involved; the translator refuses it by `walk.lm2:5326`.
- Unchanged: pointer result TYPEs (`none` is 0 for them), numeric values, a number as written (its TYPE is 0), and the earlier Array and `@(E)` branches (base 6609-6626).

## Side effects to check (not run)

- A pointer value (an address, `@x`, a pointer variable) returned into an int result is now refused, as the translator refuses it. The comment at `interpreter.lm2:6647-6648` ("an address goes into an integer result as into an integer place (stored)") no longer holds for int results. It is not edited; Opus to decide.
- The input path (7678, 7730, 7816) and the place path (2982) are not changed. By reading, they already refuse a decayed text.

## Not checked

- Nothing was run: no tool, no generation, no acceptance, no interpreter run. `apply.py` run 1 applied 1 of 1 blocks; run 2 changed nothing; the base is unchanged.
- Kernel 223 and 224 (Opus's question) cannot be checked here. Check them once 223 is out. If either changed `answered` or `state_type_value_to_int_route`, the anchor (base 6636-6638) will not match, and `apply.py` fails its assertion rather than changing the wrong text.
- The printed line of an interpreter refusal is not in the kernel or tools files I read (`нет ответа` is not there). The words above are the rule sentence.
