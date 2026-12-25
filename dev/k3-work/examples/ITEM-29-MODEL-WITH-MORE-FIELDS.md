# Item 29, «a Structure with more fields than its model»: what examples learnt (25 December 2026, kernel 211)

1. e086 (`programs/e086.lm2`): `priorities_data :@PrioritiesTemplate @Priorities` at the root; `PrioritiesTemplate` has `name :[]char`, `return: int`; `Priorities` has those two and a method `lookup`. Refused 15 `a form is not written yet: name Priorities`.
2. First cause, `walk.lm2`, `state_data_to_ref_lmx\node`: a Structure that declares a result, or holds a method of its own, gives no address (`declares_result`, `holds_own_code`), so `@Priorities` falls to the word of a name (`word`, form `name`).
3. Tried: let `@` take a Structure with no statement of its own (fields, `return:` of a TYPE, methods). The refusal becomes 11 `the conversion table has no route from the TYPE of the initial value to the declared TYPE`; not kept.
4. Second cause, the place: `state_layout_to_int\differs` asks the same number of cells with the same names; `lookup` is one more. The same 11 came for a `P` with exactly the template's two fields, `return:` among them: why is not traced (suspect `state_model_to_ref_lmx\of_type`).
5. e093 (`programs/e093.lm2`), same family: 15 `a pointer place takes a target of its Model's own layout: this one is not told to be one view` (`walk.lm2`, the `copied` writer).
6. What works today: `selected :@PrioritySignature @(Priorities\lookup)` (e116), and `@M` of a Structure of fields alone into `:@Template` with the very same fields.
7. Book, LMX_semantics 7.5: «A `return` field or a name ending in Signature does not turn a model into a positional signature».
8. Book, same place: «The structural template requires no lookup field. When checking the full Priorities with a Consumer, the fields used by that Consumer are checked.»
9. So two things are owed: a model that declares `return:` is a data model at `:@Model`; and a target with more fields is admitted by the fields the Consumer uses.
10. Rows to make green: e086 (its row then joins `book-rows/`), e093; `p_e086` variants are in no file, the two texts above are enough.
