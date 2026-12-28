# Объявления, берущие TYPE из переменной (не Array), docs/spec/patterns/LMX_Fn_Receivers/src

Эвристика: `имя :T` где T — имя, объявленное где-то в библиотеке как значение или группа, и T не системный тип (int, double, char, bool, byte, size_t, lmx …). Строки `[]…` (Array) не попадают: перед типом стоит `[`. Комментарии срезаны. Не проверено вручную: T могло быть группой (тогда это не «переменная»).

Всего: 1571 в 41 файлах.

## По файлам

| файл | число |
|---|---|
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 144 |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 87 |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 87 |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 83 |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 74 |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 71 |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 68 |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 67 |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 63 |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 62 |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 62 |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 61 |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 55 |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 47 |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 42 |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 40 |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx | 39 |
| docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx | 34 |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 34 |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx | 33 |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 32 |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 31 |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_core.lmx | 30 |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/values.lmx | 28 |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/support.lmx | 26 |
| docs/spec/patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx | 22 |
| docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx | 21 |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx | 20 |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx | 19 |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operands.lmx | 17 |
| docs/spec/patterns/LMX_Fn_Receivers/src/monadic_forms.lmx | 15 |
| docs/spec/patterns/LMX_Fn_Receivers/src/operation_forms.lmx | 11 |
| docs/spec/patterns/LMX_Fn_Receivers/src/fn_operand.lmx | 9 |
| docs/spec/patterns/LMX_Fn_Receivers/src/reflection_bridges.lmx | 8 |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonExamples.lmx | 8 |
| docs/spec/patterns/LMX_Fn_Receivers/src/lowerBound.lmx | 6 |
| docs/spec/patterns/LMX_Fn_Receivers/src/operator_registration.lmx | 4 |
| docs/spec/patterns/LMX_Fn_Receivers/src/reflection.lmx | 4 |
| docs/spec/patterns/LMX_Fn_Receivers/src/last.lmx | 3 |
| docs/spec/patterns/LMX_Fn_Receivers/src/fill.lmx | 3 |
| docs/spec/patterns/LMX_Fn_Receivers/src/kernel_contracts.lmx | 1 |

## Строки

| файл | строка | имя | T | текст |
|---|---|---|---|---|
| docs/spec/patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx | 15 | throws | `FxCallFailure` | `throws: FxCallFailure FxKernelFailure FxTypeToken ReceiverIndex SequenceElement SequenceSize` |
| docs/spec/patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx | 19 | if | `count` | `if: count < 2` |
| docs/spec/patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx | 20 | return | `current` | `return: current` |
| docs/spec/patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx | 23 | while | `width` | `while: width < count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx | 25 | while | `start` | `while: start < count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx | 27 | if | `width` | `if: width < count - start` |
| docs/spec/patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx | 30 | if | `width` | `if: width < count - middle` |
| docs/spec/patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx | 36 | while | `at` | `while: at < end` |
| docs/spec/patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx | 38 | if | `right` | `if: right = end` |
| docs/spec/patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx | 41 | if | `left` | `if: left < middle` |
| docs/spec/patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx | 50 | if | `takeLeft` | `if: takeLeft != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx | 63 | if | `width` | `if: width > count - width` |
| docs/spec/patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx | 68 | return | `current` | `return: current` |
| docs/spec/patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx | 77 | throws | `copy` | `throws: copy(@(FxThrows\predicate)) SequenceElement SequenceSize` |
| docs/spec/patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx | 81 | if | `count` | `if: count > 1` |
| docs/spec/patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx | 83 | int | `used` | `int: used := 0, i := 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx | 84 | while | `i` | `while: i < count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx | 86 | int | `duplicate` | `int: duplicate := 0, j := 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx | 87 | while | `j` | `while: j < used` |
| docs/spec/patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx | 89 | if | `FxValueSame` | `if: FxValueSame\test(previous item heldSame) != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx | 93 | if | `duplicate` | `if: duplicate = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx | 98 | return | `result` | `return: result` |
| docs/spec/patterns/LMX_Fn_Receivers/src/monadic_forms.lmx | 8 | return | `input` | `return: input\present` |
| docs/spec/patterns/LMX_Fn_Receivers/src/monadic_forms.lmx | 14 | return | `input` | `return: input\ok` |
| docs/spec/patterns/LMX_Fn_Receivers/src/monadic_forms.lmx | 22 | throws | `copy` | `throws: copy(@(FxThrows\call)) FxArity` |
| docs/spec/patterns/LMX_Fn_Receivers/src/monadic_forms.lmx | 26 | while | `i` | `while: i < length(steps)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/monadic_forms.lmx | 27 | if | `active` | `if: active(input := current) = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/monadic_forms.lmx | 28 | return | `current` | `return: current` |
| docs/spec/patterns/LMX_Fn_Receivers/src/monadic_forms.lmx | 31 | return | `current` | `return: current` |
| docs/spec/patterns/LMX_Fn_Receivers/src/monadic_forms.lmx | 35 | required | `left` | `required: left right` |
| docs/spec/patterns/LMX_Fn_Receivers/src/monadic_forms.lmx | 39 | copy | `FxBindOperandTail` | `copy: FxBindOperandTail` |
| docs/spec/patterns/LMX_Fn_Receivers/src/monadic_forms.lmx | 42 | throws | `copy` | `throws: copy(@(FxThrows\call)) FxArity` |
| docs/spec/patterns/LMX_Fn_Receivers/src/monadic_forms.lmx | 43 | return | `FxBind` | `return: FxBind\bind(input := left@, next := right@)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/monadic_forms.lmx | 47 | copy | `FxBindOperandTail` | `copy: FxBindOperandTail` |
| docs/spec/patterns/LMX_Fn_Receivers/src/monadic_forms.lmx | 50 | throws | `copy` | `throws: copy(@(FxThrows\call)) FxArity` |
| docs/spec/patterns/LMX_Fn_Receivers/src/monadic_forms.lmx | 51 | return | `FxBindResult` | `return: FxBindResult\bind(input := left@, next := right@)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/monadic_forms.lmx | 57 | const | `bind` | `const: bind :@ FxAsOperand\asOperand(@(FxListBind\bind), @(FxOperatorTemplates\binary))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/last.lmx | 6 | throws | `copy` | `throws: copy(@(FxStdCut\drop\throws))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/last.lmx | 8 | if | `count` | `if: count < 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/last.lmx | 10 | return | `FxStdCut` | `return: FxStdCut\drop(items, length(items) - count)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 7 | int | `start` | `int: start backwards` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 11 | throws | `copy` | `throws: copy(@(FxThrows\predicate))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 21 | if | `at` | `if: at < 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 26 | if | `at` | `if: at > last` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 30 | if | `at` | `if: at > last` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 34 | if | `FxSequenceDifference` | `if: FxSequenceDifference\find(text, part, same, at, length(part)) < 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 35 | return | `at` | `return: at` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 36 | if | `at` | `if: at = stop` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 46 | throws | `copy` | `throws: copy(@(FxThrows\predicate))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 47 | return | `FxSequenceSearch` | `return: FxSequenceSearch\search(text part start 0 same)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 55 | throws | `copy` | `throws: copy(@(FxThrows\predicate))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 56 | return | `FxSequenceSearch` | `return: FxSequenceSearch\search(text part start 1 same)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 62 | throws | `copy` | `throws: copy(@(FxThrows\call))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 63 | if | `order` | `if: order != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 70 | char | `first` | `char: first second` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 73 | int | `a` | `int: a := first, b := second` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 74 | if | `a` | `if: a < 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 76 | if | `b` | `if: b < 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 84 | throws | `copy` | `throws: copy(@(FxThrows\traversal))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 89 | if | `selected` | `if: selected = 0 && a\elementType = char && b\elementType = char` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 92 | while | `i` | `while: i < length(first) && i < length(second)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 94 | if | `compared` | `if: compared != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 95 | return | `compared` | `return: compared` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 107 | throws | `copy` | `throws: copy(@(FxThrows\predicate)) FxShape` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 108 | if | `predicate` | `if: predicate != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 109 | return | `FxSeqPredicate` | `return: FxSeqPredicate\truth(FxApply\apply(predicate, FxOne\make(item)))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 110 | return | `FxKeyIndex` | `return: FxKeyIndex\find(members item same) >= 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 118 | throws | `copy` | `throws: copy(@(FxThrows\predicate)) FxShape SequenceSize` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 121 | int | `begin` | `int: begin := 0, end := length(text)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 122 | if | `side` | `if: side != 2` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 123 | while | `begin` | `while: begin < end` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 124 | if | `FxTrimMember` | `if: FxTrimMember\test(FxSeqRead\read(text begin), members, predicate, same) = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 128 | if | `side` | `if: side != 1` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 129 | while | `end` | `while: end > begin` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 130 | if | `FxTrimMember` | `if: FxTrimMember\test(FxSeqRead\read(text, end - 1), members, predicate, same) = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 134 | return | `FxSeqSlice` | `return: FxSeqSlice\slice(text begin end)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 145 | copy | `FxTrimInputs` | `copy: FxTrimInputs` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 147 | throws | `copy` | `throws: copy(@(FxThrows\predicate)) FxShape SequenceSize` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 148 | return | `FxSequenceTrim` | `return: FxSequenceTrim\trim(text chars 0 predicate same)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 151 | copy | `FxTrimInputs` | `copy: FxTrimInputs` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 153 | throws | `copy` | `throws: copy(@(FxThrows\predicate)) FxShape SequenceSize` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 154 | return | `FxSequenceTrim` | `return: FxSequenceTrim\trim(text chars 1 predicate same)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 157 | copy | `FxTrimInputs` | `copy: FxTrimInputs` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 159 | throws | `copy` | `throws: copy(@(FxThrows\predicate)) FxShape SequenceSize` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 160 | return | `FxSequenceTrim` | `return: FxSequenceTrim\trim(text chars 2 predicate same)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 169 | throws | `copy` | `throws: copy(@(FxThrows\sequence))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 172 | if | `width` | `if: width <= length(text)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 173 | return | `FxSeqSlice` | `return: FxSeqSlice\slice(text, 0, length(text))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 177 | int | `count` | `int: count := missing / length(fill), rest := missing % length(fill)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 182 | if | `right` | `if: right != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 183 | return | `FxSeqConcat` | `return: FxSeqConcat\concat((text; extra))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 184 | return | `FxSeqConcat` | `return: FxSeqConcat\concat((extra; text))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 193 | copy | `FxPadInputs` | `copy: FxPadInputs` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 195 | throws | `copy` | `throws: copy(@(FxThrows\sequence))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 196 | return | `FxSequencePad` | `return: FxSequencePad\pad(text width fill 0)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 199 | copy | `FxPadInputs` | `copy: FxPadInputs` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 201 | throws | `copy` | `throws: copy(@(FxThrows\sequence))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 202 | return | `FxSequencePad` | `return: FxSequencePad\pad(text width fill 1)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 208 | throws | `copy` | `throws: copy(@(FxThrows\predicate)) FxShape SequenceElement SequenceSize` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 216 | while | `i` | `while: i < length(text)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 218 | if | `found` | `if: found >= 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 221 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 229 | throws | `copy` | `throws: copy(@(FxThrows\predicate)) SequenceSize` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 237 | if | `suffix` | `if: suffix != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 239 | if | `FxSequenceDifference` | `if: FxSequenceDifference\find(text, affix, same, at, length(affix)) < 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 240 | if | `suffix` | `if: suffix != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 245 | return | `FxSeqSlice` | `return: FxSeqSlice\slice(text begin end)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 252 | copy | `FxAffixInputs` | `copy: FxAffixInputs` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 254 | throws | `copy` | `throws: copy(@(FxThrows\predicate)) SequenceSize` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 255 | return | `FxRemoveAffix` | `return: FxRemoveAffix\remove(text affix 0 same)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 258 | copy | `FxAffixInputs` | `copy: FxAffixInputs` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 260 | throws | `copy` | `throws: copy(@(FxThrows\predicate)) SequenceSize` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 261 | return | `FxRemoveAffix` | `return: FxRemoveAffix\remove(text affix 1 same)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 270 | throws | `copy` | `throws: copy(@(FxThrows\selection))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 271 | if | `base` | `if: base < 2 \\|\\| base > 36` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 276 | if | `negative` | `if: negative != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 281 | int | `digit` | `int: digit := magnitude % base, at := length(out)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 285 | if | `magnitude` | `if: magnitude = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 288 | if | `negative` | `if: negative != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 300 | if | `base` | `if: base < 2 \\|\\| base > 36 \\|\\| length(text) = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 303 | int | `at` | `int: at := 0, negative := 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 307 | if | `at` | `if: at = length(text)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 310 | while | `at` | `while: at < length(text)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 312 | if | `value` | `if: value >= 'A' && value <= 'Z'` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 315 | if | `digit` | `if: digit < 0 \\|\\| digit >= base` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 319 | if | `negative` | `if: negative != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx | 321 | return | `result` | `return: result` |
| docs/spec/patterns/LMX_Fn_Receivers/src/fill.lmx | 5 | throws | `copy` | `throws: copy(@(FxSeqInfo\get\throws)) copy(@(FxSeqStore\write\throws))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/fill.lmx | 8 | while | `i` | `while: i < length(target)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/fill.lmx | 11 | return | `target` | `return: target` |
| docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx | 17 | return | `result` | `return: result` |
| docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx | 29 | throws | `copy` | `throws: copy(@(FxThrows\call))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx | 30 | if | `input` | `if: input\present = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx | 31 | return | `input` | `return: input` |
| docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx | 34 | return | `result` | `return: result` |
| docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx | 51 | return | `result` | `return: result` |
| docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx | 59 | return | `result` | `return: result` |
| docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx | 66 | throws | `copy` | `throws: copy(@(FxThrows\call))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx | 67 | if | `input` | `if: input\ok = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx | 68 | return | `input` | `return: input` |
| docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx | 71 | return | `result` | `return: result` |
| docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx | 84 | throws | `copy` | `throws: copy(@(FxThrows\sequence))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx | 85 | return | `FxSeqList` | `return: FxSeqList\list(values)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx | 92 | throws | `copy` | `throws: copy(@(FxThrows\traversal))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx | 94 | return | `result` | `return: result@` |
| docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx | 114 | return | `result` | `return: result` |
| docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx | 122 | if | `shape` | `if: shape\explicitArity != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx | 126 | return | `result` | `return: result` |
| docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx | 132 | throws | `copy` | `throws: copy(@(FxThrows\call))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx | 134 | while | `current` | `while: current\done = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx | 137 | return | `current` | `return: current\value` |
| docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx | 9 | throws | `copy` | `throws: copy(@(FxThrows\sequence))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx | 10 | return | `FxSeqSelect` | `return: FxSeqSelect\select(source indices)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx | 16 | throws | `copy` | `throws: copy(@(FxThrows\sequence))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx | 17 | return | `FxSeqOmit` | `return: FxSeqOmit\omit(source indices)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx | 23 | throws | `copy` | `throws: copy(@(FxThrows\reorder))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx | 24 | return | `FxSeqReorder` | `return: FxSeqReorder\reorder(source permutation)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx | 30 | throws | `copy` | `throws: copy(@(FxThrows\sequence))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx | 31 | return | `FxSeqProject` | `return: FxSeqProject\project(source indices)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx | 56 | independent | `RxSlotPatch` | `independent: RxSlotPatch:` |
| docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx | 77 | int | `oldSize` | `int: oldSize := length(before), newSize := length(after)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx | 80 | while | `i` | `while: i < oldSize` |
| docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx | 87 | while | `i` | `while: i < newSize` |
| docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx | 89 | if | `i` | `if: i < oldSize` |
| docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx | 90 | if | `before` | `if: before[i] = after[i]` |
| docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx | 93 | if | `different` | `if: different` |
| docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx | 107 | return | `patch` | `return: patch` |
| docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx | 125 | if | `oldSize` | `if: oldSize < 0 \\|\\| newSize < 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx | 135 | while | `i` | `while: i < oldSize` |
| docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx | 136 | if | `source` | `if: source[i] != old[i]` |
| docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx | 140 | while | `i` | `while: i < count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx | 142 | if | `at` | `if: at < 0 \\|\\| at >= newSize` |
| docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx | 145 | while | `j` | `while: j < i` |
| docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx | 146 | if | `positions` | `if: positions[j]@ = at` |
| docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx | 151 | while | `i` | `while: i < newSize` |
| docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx | 152 | int | `found` | `int: found := 0, j := 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx | 153 | while | `j` | `while: j < count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx | 154 | if | `positions` | `if: positions[j]@ = i` |
| docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx | 158 | if | `found` | `if: found = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx | 164 | while | `i` | `while: i < oldSize && i < newSize` |
| docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx | 168 | while | `i` | `while: i < count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx | 172 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx | 188 | if | `data` | `if: data = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx | 192 | return | `composed` | `return: composed[bodyIndex]` |
| docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx | 204 | return | `RxComposeData` | `return: RxComposeData\composeData(operation bindings)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx | 9 | int | `begin` | `int: begin end` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx | 13 | throws | `copy` | `throws: copy(@(FxThrows\mutation))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx | 28 | while | `i` | `while: i < added` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx | 38 | if | `newSize` | `if: newSize != oldSize` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx | 40 | if | `newSize` | `if: newSize > oldSize` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx | 45 | while | `i` | `while: i > end` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx | 55 | while | `i` | `while: i < oldSize` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx | 60 | if | `newSize` | `if: newSize < oldSize` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx | 64 | while | `i` | `while: i < added` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx | 68 | return | `target` | `return: target` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx | 72 | int | `begin` | `int: begin end` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx | 76 | throws | `copy` | `throws: copy(@(FxThrows\mutation))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx | 85 | return | `removed` | `return: removed` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx | 91 | throws | `copy` | `throws: copy(@(FxThrows\mutation))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx | 94 | return | `FxSeqReplaceRange` | `return: FxSeqReplaceRange\replaceRange(target end end values)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx | 102 | throws | `copy` | `throws: copy(@(FxThrows\mutation))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx | 103 | return | `FxSeqReplaceRange` | `return: FxSeqReplaceRange\replaceRange(target position position values)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx | 107 | int | `begin` | `int: begin end` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx | 110 | throws | `copy` | `throws: copy(@(FxThrows\mutation))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx | 112 | return | `FxSeqReplaceRange` | `return: FxSeqReplaceRange\replaceRange(target begin end empty)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/operator_registration.lmx | 25 | required | `operation` | `required: operation template` |
| docs/spec/patterns/LMX_Fn_Receivers/src/operator_registration.lmx | 29 | if | `template` | `if: template\left < 0 \\|\\| template\left > 1 \\|\\| template\right < 0 \\|\\| template\right > 1` |
| docs/spec/patterns/LMX_Fn_Receivers/src/operator_registration.lmx | 31 | if | `template` | `if: template\left + template\right = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/operator_registration.lmx | 39 | return | `operation` | `return: operation` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 20 | int | `count` | `int: count store := 1` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 25 | throws | `copy` | `throws: copy(@(FxThrows\sequencefixture))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 30 | int | `heldCount` | `int: heldCount := count, heldStore := store` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 33 | if | `heldStore` | `if: heldStore != 0 && heldValidate != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 36 | while | `i` | `while: i < heldCount` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 38 | if | `heldStore` | `if: heldStore != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 41 | return | `heldTarget` | `return: heldTarget` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 52 | throws | `copy` | `throws: copy(@(FxThrows\sequencefixture))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 53 | return | `FxApply` | `return: FxApply\apply(operation := context\allocate, args := (context; layout))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 59 | throws | `copy` | `throws: copy(@(FxArrayResultTree\make\throws))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 64 | return | `FxArrayExpressionFill` | `return: FxArrayExpressionFill\fill(context := heldContext, target := out, cell := heldCell, count := heldContext\count, writer := heldContext\write, validate :=` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 75 | throws | `copy` | `throws: copy(@(FxThrows\sequencefixture))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 82 | while | `j` | `while: j < length(heldContext\inputs)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 84 | if | `input` | `if: input\iterate != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 88 | return | `values` | `return: values` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 95 | throws | `copy` | `throws: copy(@(FxArrayInputsAt\at\throws))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 96 | return | `FxApply` | `return: FxApply\apply(context\kernel, FxArrayInputsAt\at(context, index, reader := context\read))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 102 | throws | `copy` | `throws: copy(@(FxArrayElementCell\at\throws))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 103 | if | `context` | `if: context\singleResult != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 104 | return | `FxArrayElementCell` | `return: FxArrayElementCell\at(context 0)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 105 | return | `FxArrayBuild` | `return: FxArrayBuild\build(context, @(FxArrayElementCell\at))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 117 | throws | `copy` | `throws: copy(@(FxThrows\sequencefixture))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 119 | if | `heldContext` | `if: heldContext\hasResult = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 121 | return | `heldContext` | `return: heldContext` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 122 | return | `FxApply` | `return: FxApply\apply(heldContext\base heldInputs)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 129 | throws | `copy` | `throws: copy(@(FxThrows\sequencefixture))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 133 | return | `FxArrayDepthBase` | `return: FxArrayDepthBase\apply(heldContext\root inputs)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 141 | throws | `copy` | `throws: copy(@(FxThrows\sequencefixture))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 147 | if | `frame` | `if: frame\singleResult != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 148 | return | `FxArrayDepthBase` | `return: FxArrayDepthBase\apply(heldContext, FxArrayInputsAt\at(frame, 0, reader := frame\read))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 150 | if | `heldContext` | `if: heldContext\hasResult = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 151 | return | `FxArrayExpressionFill` | `return: FxArrayExpressionFill\fill(frame, heldContext, @(FxArrayDepthCell\at), frame\count, 0)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 152 | return | `FxArrayBuild` | `return: FxArrayBuild\build(frame, @(FxArrayDepthCell\at))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 171 | throws | `copy` | `throws: copy(@(FxThrows\sequencefixture))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 174 | if | `heldContext` | `if: heldContext\hasReduction = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 175 | return | `FxApply` | `return: FxApply\apply(operation := heldContext\term, args := (heldContext; (record(heldIndex)); (record(0))))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 178 | while | `k` | `while: k < heldContext\reductionCount` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 179 | if | `heldContext` | `if: heldContext\hasStop != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 181 | if | `stopped` | `if: stopped@ != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 185 | if | `state` | `if: state\present = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 191 | if | `state` | `if: state\present = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 192 | return | `FxApply` | `return: FxApply\apply(heldContext\empty, FxOne\make(state))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 193 | return | `FxApply` | `return: FxApply\apply(heldContext\finish, FxOne\make(state\value))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 199 | throws | `copy` | `throws: copy(@(FxArrayIndexedCell\at\throws))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 200 | if | `context` | `if: context\singleResult != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 201 | return | `FxArrayIndexedCell` | `return: FxArrayIndexedCell\at(context 0)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 202 | return | `FxArrayBuild` | `return: FxArrayBuild\build(context, @(FxArrayIndexedCell\at))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 210 | throws | `copy` | `throws: copy(@(FxArrayIndexed\apply\throws))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 211 | return | `FxArrayIndexed` | `return: FxArrayIndexed\apply(context)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 229 | throws | `copy` | `throws: copy(@(FxThrows\sequencefixture))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 233 | return | `state` | `return: state` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 278 | throws | `copy` | `throws: copy(@(FxThrows\sequencefixture))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 282 | while | `i` | `while: i < length(source)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 286 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 298 | throws | `copy` | `throws: copy(@(FxArraySnapshot\capture\throws))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 305 | while | `i` | `while: i < heldContext\count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 310 | while | `i` | `while: i < heldContext\count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 313 | return | `heldContext` | `return: heldContext\target` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 327 | throws | `copy` | `throws: copy(@(FxThrows\sequencefixture))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 328 | if | `context` | `if: context\singleResult != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 329 | return | `FxApply` | `return: FxApply\apply(context\cell, FxTwo\make(context, (record(0))))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 330 | return | `FxArrayBuild` | `return: FxArrayBuild\build(context context\cell)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 352 | throws | `copy` | `throws: copy(@(FxApply\apply\throws))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 355 | if | `heldExponent` | `if: heldExponent = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 356 | return | `FxApply` | `return: FxApply\apply(operation := heldContext\identity, args := (heldContext; heldMatrix))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 357 | if | `heldExponent` | `if: heldExponent = 1` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 358 | return | `FxApply` | `return: FxApply\apply(operation := heldContext\copyValue, args := (heldContext; heldMatrix))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 360 | if | `heldExponent` | `if: heldExponent < 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 363 | int | `q` | `int: q := heldExponent, present := 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 365 | while | `q` | `while: q != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 366 | if | `q` | `if: q % 2 != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 367 | if | `present` | `if: present = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 374 | if | `q` | `if: q != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx | 377 | return | `result` | `return: result` |
| docs/spec/patterns/LMX_Fn_Receivers/src/fn_operand.lmx | 9 | throws | `copy` | `throws: copy(@(FxThrows\selection))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/fn_operand.lmx | 14 | while | `i` | `while: i < length(inputs)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/fn_operand.lmx | 17 | return | `FxSignatures` | `return: FxSignatures\make(inputs := inputTypes, result := resultType)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/fn_operand.lmx | 24 | throws | `copy` | `throws: copy(@(FxThrows\selection))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/fn_operand.lmx | 25 | return | `FxSignatureOperand` | `return: FxSignatureOperand\make(result := result, inputs := inputs)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/fn_operand.lmx | 36 | return | `FxToTypes` | `return: FxToTypes\`->`(inputs := inputs, result := tokens[last])` |
| docs/spec/patterns/LMX_Fn_Receivers/src/fn_operand.lmx | 46 | copy | `FxPreparedOperands` | `copy: FxPreparedOperands` |
| docs/spec/patterns/LMX_Fn_Receivers/src/fn_operand.lmx | 57 | while | `i` | `while: i < length(tail)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/fn_operand.lmx | 60 | return | `FxToTokens` | `return: FxToTokens\`->`(tokens := tokens)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/kernel_contracts.lmx | 42 | int | `index` | `FxKernelFrameSlotAPI :: (frame :@; int: index demand; return: @)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 5 | int | `start` | `int: start stop step := 1` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 8 | throws | `FxKernelFailure` | `throws: FxKernelFailure FxTypeToken SequenceSize SequenceStep` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 9 | if | `step` | `if: step = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 12 | if | `step` | `if: step > 0 && start >= stop` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 13 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 14 | if | `step` | `if: step < 0 && start <= stop` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 15 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 24 | if | `stride` | `if: stride < 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 29 | if | `wideCount` | `if: wideCount > info\maxLength` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 33 | int | `current` | `int: current := start, i := 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 34 | while | `i` | `while: i < count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 38 | if | `i` | `if: i < count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 41 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 45 | int | `begin` | `int: begin end` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 48 | throws | `copy` | `throws: copy(@(FxThrows\sequence))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 54 | while | `i` | `while: i < count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 58 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 62 | int | `begin` | `int: begin end` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 65 | throws | `copy` | `throws: copy(@(FxSeqSlice\slice\throws)) SequenceStep` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 66 | return | `FxSeqSlice` | `return: FxSeqSlice\slice(source begin end)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 72 | throws | `copy` | `throws: copy(@(FxThrows\sequence))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 77 | while | `i` | `while: i < count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 81 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 87 | throws | `copy` | `throws: copy(@(FxThrows\sequence))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 93 | int | `allDense` | `int: allDense := 1, i := 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 96 | while | `i` | `while: i < count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 98 | if | `i` | `if: i = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 101 | if | `info` | `if: info\dense = 0 \\|\\| info\elementType != elementType` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 104 | if | `count` | `if: count = 0 \\|\\| allDense = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 109 | while | `i` | `while: i < count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 116 | while | `i` | `while: i < count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 118 | int | `partSize` | `int: partSize := length(part), j := 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 119 | while | `j` | `while: j < partSize` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 125 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 131 | throws | `FxKernelFailure` | `throws: FxKernelFailure FxShape FxTypeToken ReceiverIndex SequenceElement SequenceSize` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 138 | int | `accepted` | `int: accepted := 0, i := 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 140 | while | `i` | `while: i < count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 144 | if | `flag` | `if: flag != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 150 | while | `i` | `while: i < count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 151 | if | `flags` | `if: flags[i] != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 156 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 162 | throws | `copy` | `throws: copy(@(FxThrows\predicate))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 166 | if | `count` | `if: count = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 170 | while | `i` | `while: i < count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 174 | if | `FxSeqPredicate` | `if: FxSeqPredicate\truth(value) != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 183 | throws | `copy` | `throws: copy(@(FxThrows\predicate))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 187 | if | `count` | `if: count = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 191 | while | `i` | `while: i < count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 195 | if | `FxSeqPredicate` | `if: FxSeqPredicate\truth(value) = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 204 | throws | `FxCallFailure` | `throws: FxCallFailure FxKernelFailure FxPredicate FxRecordArity FxTypeToken ReceiverIndex` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 208 | if | `count` | `if: count = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 209 | return | `FxNone` | `return: FxNone\none()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 212 | while | `i` | `while: i < count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 216 | if | `FxSeqPredicate` | `if: FxSeqPredicate\truth(value) != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 217 | return | `FxSome` | `return: FxSome\some(value := (FxRecordOperands\record(i)))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 219 | return | `FxNone` | `return: FxNone\none()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 225 | throws | `copy` | `throws: copy(@(FxThrows\predicate))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 228 | int | `count` | `int: count := length(sourceItems), matched := 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 229 | if | `count` | `if: count = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 233 | while | `i` | `while: i < count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 237 | if | `FxSeqPredicate` | `if: FxSeqPredicate\truth(value) != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx | 240 | return | `matched` | `return: matched` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 12 | throws | `copy` | `throws: copy(@(FxThrows\call))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 13 | if | `input` | `if: input\present = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 14 | return | `input` | `return: input` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 16 | return | `FxSome` | `return: FxSome\some(value := value)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 23 | throws | `copy` | `throws: copy(@(FxThrows\predicate))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 25 | if | `heldInput` | `if: heldInput\present = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 26 | return | `heldInput` | `return: heldInput` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 28 | if | `FxSeqPredicate` | `if: FxSeqPredicate\truth(accepted) = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 29 | return | `FxNone` | `return: FxNone\none()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 30 | return | `heldInput` | `return: heldInput` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 39 | if | `input` | `if: input\present != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 40 | return | `input` | `return: input\value` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 41 | return | `fallback` | `return: fallback` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 48 | throws | `copy` | `throws: copy(@(FxThrows\call))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 49 | if | `input` | `if: input\present != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 50 | return | `input` | `return: input\value` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 51 | return | `FxApply` | `return: FxApply\apply(fallback, ())` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 60 | throws | `copy` | `throws: copy(@(FxThrows\call))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 61 | if | `input` | `if: input\present != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 62 | return | `input` | `return: input` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 65 | return | `result` | `return: result` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 74 | throws | `copy` | `throws: copy(@(FxThrows\call))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 76 | return | `FxOrElseGet` | `return: FxOrElseGet\orElseGet(mapped whenEmpty)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 82 | if | `input` | `if: input\present = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 83 | return | `input` | `return: input` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 85 | return | `result` | `return: result` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 92 | throws | `copy` | `throws: copy(@(FxThrows\call))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 93 | if | `input` | `if: input\ok = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 94 | return | `input` | `return: input` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 96 | return | `FxOk` | `return: FxOk\ok(value := value)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 103 | throws | `copy` | `throws: copy(@(FxThrows\call))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 104 | if | `input` | `if: input\ok != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 105 | return | `input` | `return: input` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 107 | return | `FxErr` | `return: FxErr\err(reason := reason)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 116 | throws | `copy` | `throws: copy(@(FxThrows\call))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 117 | if | `input` | `if: input\ok != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 118 | return | `input` | `return: input` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 121 | return | `result` | `return: result` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 128 | throws | `copy` | `throws: copy(@(FxThrows\call))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 130 | if | `input` | `if: input\ok != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 136 | return | `FxApply` | `return: FxApply\apply(operation, FxOne\make(value))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 146 | throws | `copy` | `throws: copy(@(FxThrows\kernel)) FxRecordArity` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 148 | if | `outcome` | `if: outcome\ok != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 149 | return | `FxOk` | `return: FxOk\ok(value := outcome\value)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 151 | return | `FxErr` | `return: FxErr\err(reason := reason)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 159 | throws | `copy` | `throws: copy(@(FxThrows\call))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 162 | return | `heldValue` | `return: heldValue` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 176 | throws | `copy` | `throws: copy(@(FxThrows\sequence)) FxIndex` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 177 | if | `occurrence` | `if: occurrence < 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 180 | int | `i` | `int: i := 0, matched := 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 181 | while | `i` | `while: i < length(labels)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 183 | if | `candidate` | `if: candidate != nil` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 184 | if | `FxEqualFields` | `if: FxEqualFields\equalFields(candidate label) != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 185 | if | `matched` | `if: matched = occurrence` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 186 | return | `FxSome` | `return: FxSome\some(FxSeqRead\read(source i))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 190 | return | `FxNone` | `return: FxNone\none()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 196 | throws | `copy` | `throws: copy(@(FxThrows\sequence)) FxIndex` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 198 | return | `found` | `return: found\present` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 204 | throws | `copy` | `throws: copy(@(FxThrows\sequence)) FxIndex` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 206 | if | `found` | `if: found\present = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx | 208 | return | `found` | `return: found\value` |
| docs/spec/patterns/LMX_Fn_Receivers/src/reflection_bridges.lmx | 9 | throws | `copy` | `throws: copy(@(FxThrows\selection))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/reflection_bridges.lmx | 11 | return | `FxSignatures` | `return: FxSignatures\make(inputs := info\inputTypes, result := info\resultType)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/reflection_bridges.lmx | 21 | throws | `copy` | `throws: copy(@(FxThrows\kernel))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/reflection_bridges.lmx | 36 | while | `i` | `while: i < length(indices)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/reflection_bridges.lmx | 38 | if | `at` | `if: at < 0 \\|\\| at >= length(source)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/reflection_bridges.lmx | 41 | while | `j` | `while: j < i` |
| docs/spec/patterns/LMX_Fn_Receivers/src/reflection_bridges.lmx | 42 | if | `indices` | `if: indices[j]@ = at` |
| docs/spec/patterns/LMX_Fn_Receivers/src/reflection_bridges.lmx | 48 | return | `result` | `return: result` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 16 | return | `pair` | `return: pair` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 23 | throws | `copy` | `throws: copy(@(FxThrows\kernel))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 25 | if | `count` | `if: count < 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 27 | if | `count` | `if: count > length(items)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 29 | return | `count` | `return: count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 36 | throws | `copy` | `throws: copy(@(FxThrows\sequence))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 37 | return | `FxSeqSlice` | `return: FxSeqSlice\slice(items, 0, FxStdCutIndex\get(items count))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 39 | throws | `copy` | `throws: copy(@(FxThrows\sequence))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 40 | return | `FxSeqSlice` | `return: FxSeqSlice\slice(items, FxStdCutIndex\get(items count), length(items))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 42 | throws | `copy` | `throws: copy(@(FxThrows\sequence))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 43 | return | `FxStdPair` | `return: FxStdPair\make(take(), drop())` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 50 | throws | `copy` | `throws: copy(@(FxThrows\predicate))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 57 | while | `i` | `while: i < length(heldItems)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 61 | if | `FxSeqPredicate` | `if: FxSeqPredicate\truth(flag) = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 64 | return | `i` | `return: i` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 70 | throws | `copy` | `throws: copy(@(FxThrows\predicate)) SequenceSize` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 72 | return | `FxStdCut` | `return: FxStdCut\take(sourceItems, FxStdPrefixIndex\get(sourceItems accepts))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 74 | throws | `copy` | `throws: copy(@(FxThrows\predicate)) SequenceSize` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 76 | return | `FxStdCut` | `return: FxStdCut\drop(sourceItems, FxStdPrefixIndex\get(sourceItems accepts))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 78 | throws | `copy` | `throws: copy(@(FxThrows\predicate)) SequenceSize` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 80 | return | `FxStdCut` | `return: FxStdCut\splitAt(sourceItems, FxStdPrefixIndex\get(sourceItems accepts))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 86 | throws | `copy` | `throws: copy(@(FxThrows\sequencefixture))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 92 | return | `FxStdPair` | `return: FxStdPair\make(yes no)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 95 | while | `i` | `while: i < length(heldItems)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 100 | if | `FxSeqPredicate` | `if: FxSeqPredicate\truth(flag) != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 104 | return | `FxStdPair` | `return: FxStdPair\make(yes no)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 111 | throws | `copy` | `throws: copy(@(FxThrows\sequencefixture))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 116 | while | `i` | `while: i < length(items)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 121 | if | `i` | `if: i < length(items)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 124 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 136 | throws | `copy` | `throws: copy(@(FxThrows\mutation)) SequenceStep` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 138 | if | `width` | `if: width <= 0 \\|\\| step <= 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 142 | while | `at` | `while: at < length(items)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 143 | int | `remaining` | `int: remaining := length(items) - at, count := width` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 144 | if | `count` | `if: count > remaining` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 145 | if | `partial` | `if: partial = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 150 | if | `count` | `if: count = remaining \\|\\| step >= remaining` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 153 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 157 | int | `size` | `int: size strict := 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 160 | throws | `copy` | `throws: copy(@(FxThrows\mutation)) SequenceStep FxShape` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 162 | if | `size` | `if: size <= 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 164 | if | `strict` | `if: strict != 0 && length(items) % size != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 166 | return | `FxStdWindows` | `return: FxStdWindows\windows(items size size 1)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 172 | throws | `copy` | `throws: copy(@(FxThrows\mutation))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 176 | if | `count` | `if: count = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 177 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 178 | if | `count` | `if: count = 1` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 179 | return | `FxSeqSlice` | `return: FxSeqSlice\slice(items 0 1)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 183 | int | `i` | `int: i := 0, at := 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 184 | while | `i` | `while: i < count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 185 | if | `i` | `if: i != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 191 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 197 | throws | `copy` | `throws: copy(@(FxThrows\mutation))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 201 | return | `FxSeqEmpty` | `return: FxSeqEmpty\make(separator)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 202 | return | `FxSeqConcat` | `return: FxSeqConcat\concat(FxStdIntersperse\intersperse(FxSeqRecords\make(parts), separator))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 209 | throws | `copy` | `throws: copy(@(FxThrows\sequence))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 215 | while | `i` | `while: i < length(pairs)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 220 | return | `FxStdPair` | `return: FxStdPair\make(first second)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 228 | throws | `copy` | `throws: copy(@(FxThrows\sequencefixture))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 229 | return | `FxFold` | `return: FxFold\fold(FxSeqReverse\reverse(items), seed, FxFlip\flip(step))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 231 | throws | `copy` | `throws: copy(@(FxThrows\sequencefixture))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 232 | return | `FxSeqReverse` | `return: FxSeqReverse\reverse(FxScan\scan(FxSeqReverse\reverse(items), seed, FxFlip\flip(step)))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 242 | throws | `copy` | `throws: copy(@(FxThrows\traversal)) SequenceElement` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 244 | int | `stopMissing` | `int: stopMissing := stopOnNone, firstResult := firstOnly` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 248 | while | `i` | `while: i < length(sourceItems)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 251 | if | `answer` | `if: answer\present != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 252 | if | `firstResult` | `if: firstResult != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 253 | return | `answer` | `return: answer` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 256 | if | `stopMissing` | `if: stopMissing != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 260 | if | `firstResult` | `if: firstResult != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 261 | return | `FxNone` | `return: FxNone\none()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 262 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 268 | throws | `copy` | `throws: copy(@(FxThrows\traversal)) SequenceElement` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 269 | return | `FxStdMaybeMapEngine` | `return: FxStdMaybeMapEngine\run(items transform 0 0)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 271 | throws | `copy` | `throws: copy(@(FxThrows\traversal)) SequenceElement` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 272 | return | `FxStdMaybeMapEngine` | `return: FxStdMaybeMapEngine\run(items transform 1 0)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 274 | throws | `copy` | `throws: copy(@(FxThrows\traversal)) SequenceElement` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 275 | return | `FxStdMaybeMapEngine` | `return: FxStdMaybeMapEngine\run(items transform 0 1)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 284 | throws | `copy` | `throws: copy(@(FxThrows\traversal))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 291 | while | `i` | `while: i < count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 293 | if | `reverseOrder` | `if: reverseOrder != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 300 | return | `FxStdPair` | `return: FxStdPair\make(accumulator out)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 306 | throws | `copy` | `throws: copy(@(FxThrows\traversal))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 307 | return | `FxStdMapAccumEngine` | `return: FxStdMapAccumEngine\run(items seed step 0)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 309 | throws | `copy` | `throws: copy(@(FxThrows\traversal))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 310 | return | `FxStdMapAccumEngine` | `return: FxStdMapAccumEngine\run(items seed step 1)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 321 | throws | `copy` | `throws: copy(@(FxThrows\sequencefixture))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 326 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 331 | int | `begin` | `int: begin := 0, i := 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 332 | while | `i` | `while: i < length(heldItems)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 335 | if | `starts` | `if: starts = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 337 | if | `starts` | `if: starts != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 338 | if | `i` | `if: i != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 347 | if | `i` | `if: i != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 349 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 356 | throws | `FxKernelFailure` | `throws: FxKernelFailure FxTypeToken SequenceSize` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 358 | if | `size` | `if: size < 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 362 | while | `i` | `while: i < size` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 365 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 369 | int | `count` | `int: count rejectNegative := 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 372 | throws | `copy` | `throws: copy(@(FxThrows\sequence))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 373 | if | `rejectNegative` | `if: rejectNegative != 0 && count < 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 376 | if | `count` | `if: count <= 0 \\|\\| length(items) = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 377 | return | `FxSeqEmpty` | `return: FxSeqEmpty\make(items)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 378 | if | `count` | `if: count > info\maxLength / length(items)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 380 | return | `FxSeqConcat` | `return: FxSeqConcat\concat(FxStdReplicate\replicate(items count))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 386 | throws | `copy` | `throws: copy(@(FxThrows\traversal))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 391 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 394 | while | `i` | `while: i < length(heldRows)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 398 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 404 | throws | `copy` | `throws: copy(@(FxThrows\sequence))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 412 | while | `i` | `while: i < count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 414 | if | `i` | `if: i < length(first)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 416 | if | `i` | `if: i < length(second)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 420 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 430 | throws | `copy` | `throws: copy(@(FxThrows\mutation)) FxCallFailure` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 432 | if | `heldLimit` | `if: heldLimit < -1` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 435 | if | `heldLimit` | `if: heldLimit = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 436 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 438 | while | `heldLimit` | `while: heldLimit = -1 \\|\\| length(out) < heldLimit` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 440 | if | `outcome` | `if: outcome\ok = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 441 | if | `FxEqualFields` | `if: FxEqualFields\equalFields(outcome\failure, sys.name(Stop)) != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 442 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 443 | throw | `FxCallFailure` | `throw: FxCallFailure(outcome)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 445 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 453 | throws | `copy` | `throws: copy(@(FxThrows\predicate)) FxShape` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 454 | return | `FxKeyIndex` | `return: FxKeyIndex\find(items value same) >= 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 460 | throws | `copy` | `throws: copy(@(FxThrows\sequencefixture))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 461 | if | `FxStdMembership` | `if: FxStdMembership\includes(items value same) != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 462 | return | `items` | `return: items` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 465 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 472 | throws | `copy` | `throws: copy(@(FxThrows\sequencefixture))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 476 | while | `i` | `while: i < length(values)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 478 | if | `FxStdMembership` | `if: FxStdMembership\includes(other value same) = keepPresent` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 481 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 487 | throws | `copy` | `throws: copy(@(FxThrows\sequencefixture))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 488 | return | `FxUnique` | `return: FxUnique\unique(FxSeqConcat\concat((first; second)), same)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 490 | throws | `copy` | `throws: copy(@(FxThrows\sequencefixture))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 491 | return | `FxStdSetSelect` | `return: FxStdSetSelect\select(first second same 1)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 493 | throws | `copy` | `throws: copy(@(FxThrows\sequencefixture))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 494 | return | `FxStdSetSelect` | `return: FxStdSetSelect\select(first second same 0)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 496 | throws | `copy` | `throws: copy(@(FxThrows\sequencefixture))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 497 | return | `FxSeqConcat` | `return: FxSeqConcat\concat((difference(first second same); difference(second first same)))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx | 503 | throws | `copy` | `throws: copy(@(FxThrows\sequencefixture))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 10 | throws | `copy` | `throws: copy(@(FxThrows\sequence)) FxRecordArity` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 15 | while | `i` | `while: i < length(heldItems)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 17 | if | `product` | `if: product != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 22 | return | `total` | `return: total` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 28 | throws | `copy` | `throws: copy(@(FxThrows\sequence)) FxRecordArity` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 29 | return | `FxNumericFold` | `return: FxNumericFold\fold(items initial 0)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 35 | throws | `copy` | `throws: copy(@(FxThrows\sequence)) FxRecordArity` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 36 | return | `FxNumericFold` | `return: FxNumericFold\fold(items initial 1)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 43 | throws | `copy` | `throws: copy(@(FxThrows\sequence)) FxRecordArity` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 48 | int | `at` | `int: at := 0, i := 1` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 49 | while | `i` | `while: i < length(items)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 53 | if | `selected` | `if: selected != value` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 57 | return | `FxTwo` | `return: FxTwo\make(value, (record(at)))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 63 | throws | `copy` | `throws: copy(@(FxThrows\sequence)) FxRecordArity` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 65 | return | `result` | `return: result[0]` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 71 | throws | `copy` | `throws: copy(@(FxThrows\sequence)) FxRecordArity` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 73 | return | `result` | `return: result[0]` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 79 | throws | `copy` | `throws: copy(@(FxThrows\sequence)) FxRecordArity` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 81 | return | `result` | `return: result[1]@` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 87 | throws | `copy` | `throws: copy(@(FxThrows\sequence)) FxRecordArity` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 89 | return | `result` | `return: result[1]@` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 95 | throws | `copy` | `throws: copy(@(FxThrows\sequence)) FxRecordArity` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 96 | return | `FxTwo` | `return: FxTwo\make(FxMinimum\minimum(items), FxMaximum\maximum(items))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 105 | return | `second` | `return: second` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 106 | return | `first` | `return: first` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 112 | return | `FxNumericPair` | `return: FxNumericPair\choose(first second 0)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 118 | return | `FxNumericPair` | `return: FxNumericPair\choose(first second 1)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 124 | if | `second` | `if: second@ < first@` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 125 | return | `FxTwo` | `return: FxTwo\make(second first)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 126 | return | `FxTwo` | `return: FxTwo\make(first second)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 135 | return | `FxMin` | `return: FxMin\min(FxMax\max(value lower), upper)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 146 | bigint | `first` | `bigint: first second` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 149 | if | `first` | `if: first < 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 151 | if | `second` | `if: second < 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 153 | while | `second` | `while: second != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 157 | return | `first` | `return: first` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 160 | bigint | `first` | `bigint: first second` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 163 | if | `first` | `if: first = 0 \\|\\| second = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 166 | if | `result` | `if: result < 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 168 | return | `result` | `return: result` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 178 | bigint | `quotient` | `bigint: quotient := dividend / divisor, remainder := dividend % divisor` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx | 179 | if | `remainder` | `if: remainder != 0 && ((remainder < 0) != (divisor < 0))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 15 | throws | `copy` | `throws: copy(@(FxThrows\sequence))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 16 | int | `count` | `int: count := 0, j := 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 17 | while | `j` | `while: j < length(columns)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 21 | if | `j` | `if: j = 0 \\|\\| available < count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 24 | return | `FxSeqAllocate` | `return: FxSeqAllocate\make([]@, count)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 31 | throws | `copy` | `throws: copy(@(FxThrows\traversal))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 36 | int | `width` | `int: width := length(inputs), i := 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 37 | while | `i` | `while: i < length(result)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 40 | while | `j` | `while: j < width` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 45 | return | `result` | `return: result` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 51 | throws | `copy` | `throws: copy(@(FxThrows\traversal)) FxArity` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 57 | return | `result` | `return: result` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 58 | return | `FxMapRows` | `return: FxMapRows\fill(columns result transform)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 64 | throws | `copy` | `throws: copy(@(FxThrows\traversal))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 67 | return | `result` | `return: result` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 68 | return | `FxMapRows` | `return: FxMapRows\fill(columns result transform)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 74 | throws | `copy` | `throws: copy(@(FxThrows\traversal))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 79 | if | `count` | `if: count = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 80 | return | `result` | `return: result` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 83 | while | `i` | `while: i < count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 89 | if | `flag` | `if: flag != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 94 | return | `result` | `return: result` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 100 | throws | `FxCallFailure` | `throws: FxCallFailure FxKernelFailure FxTypeToken ReceiverIndex` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 105 | if | `count` | `if: count = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 106 | return | `accumulator` | `return: accumulator` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 109 | while | `i` | `while: i < count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 113 | return | `accumulator` | `return: accumulator` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 123 | throws | `copy` | `throws: copy(@(FxThrows\sequence))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 131 | while | `i` | `while: i < count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 137 | return | `result` | `return: result` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 143 | throws | `copy` | `throws: copy(@(FxThrows\traversal))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 146 | return | `result` | `return: result` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 147 | return | `FxMapRows` | `return: FxMapRows\fill(columns result combine)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 153 | throws | `copy` | `throws: copy(@(FxThrows\traversal))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 162 | if | `count` | `if: count = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 163 | return | `result` | `return: result` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 166 | while | `i` | `while: i < count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 171 | return | `result` | `return: result` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 177 | throws | `copy` | `throws: copy(@(FxThrows\traversal))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 182 | if | `count` | `if: count = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 183 | return | `FxSome` | `return: FxSome\some(value := result)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 186 | while | `i` | `while: i < count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 191 | if | `answer` | `if: answer\present = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 192 | return | `answer` | `return: answer` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 195 | return | `FxSome` | `return: FxSome\some(value := result)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 203 | throws | `FxKernelFailure` | `throws: FxKernelFailure FxShape FxTypeToken ReceiverIndex SequenceSize` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 207 | if | `height` | `if: height = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 208 | return | `result` | `return: result` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 211 | int | `width` | `int: width := length(first), i := 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 212 | while | `i` | `while: i < height` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 222 | while | `j` | `while: j < width` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 225 | while | `i` | `while: i < height` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 231 | return | `result` | `return: result` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 244 | throws | `copy` | `throws: copy(@(FxThrows\predicate)) SequenceElement SequenceSize` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 249 | if | `count` | `if: count = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 250 | return | `result` | `return: result` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 252 | if | `count` | `if: count > 1` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 255 | while | `i` | `while: i < count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 261 | while | `j` | `while: j < length(result)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 264 | if | `flag` | `if: flag != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 268 | if | `group` | `if: group = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx | 276 | return | `result` | `return: result` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 16 | int | `start` | `int: start count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 20 | if | `start` | `if: start < 0 \\|\\| count < 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 25 | while | `i` | `while: i < count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 28 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 48 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 59 | throws | `copy` | `throws: copy(@(FxThrows\adapter))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 67 | while | `i` | `while: i < n` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 72 | while | `group` | `while: group < length(groups)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 75 | while | `j` | `while: j < length(values)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 77 | if | `at` | `if: at < 0 \\|\\| at >= n` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 79 | if | `covered` | `if: covered[at]@ != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 85 | while | `i` | `while: i < n` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 86 | if | `covered` | `if: covered[i]@ = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 96 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 102 | throws | `copy` | `throws: copy(@(FxThrows\adapter))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 104 | return | `FxSourcePolicy` | `return: FxSourcePolicy\make(operation, FxIndices\make(0, length(info\inputTypes)), empty, empty, empty)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 110 | throws | `copy` | `throws: copy(@(FxThrows\adapter))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 112 | int | `n` | `int: n := length(info\inputTypes), k := length(captured)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 113 | if | `k` | `if: k > n` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 115 | return | `FxSourcePolicy` | `return: FxSourcePolicy\make(operation, FxIndices\make(k, n - k), FxIndices\make(0 k), captured, (copy(())))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 146 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 159 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 174 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 183 | while | `i` | `while: i < length(out)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 186 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 193 | throws | `FxCallFailure` | `throws: FxCallFailure FxIndex FxKernelFailure FxTypeToken` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 195 | return | `slot` | `return: slot\value` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 201 | throws | `copy` | `throws: copy(@(FxThrows\kernel))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 208 | throws | `copy` | `throws: copy(@(FxThrows\call))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 210 | if | `outcome` | `if: outcome\ok = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 211 | throw | `FxCallFailure` | `throw: FxCallFailure(outcome)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 212 | return | `outcome` | `return: outcome\value` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 221 | throws | `copy` | `throws: copy(@(FxThrows\kernel))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 231 | throws | `copy` | `throws: copy(@(FxThrows\call))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 235 | if | `outcome` | `if: outcome\ok = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 236 | throw | `FxCallFailure` | `throw: FxCallFailure(outcome)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 237 | return | `outcome` | `return: outcome\value` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 243 | throws | `copy` | `throws: copy(@(FxThrows\call))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 244 | return | `FxApplyEntries` | `return: FxApplyEntries\apply(operation, FxFrameEntries\make(frame))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 253 | throws | `copy` | `throws: copy(@(FxThrows\snapshot))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 257 | while | `i` | `while: i < length(out)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 261 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 285 | while | `i` | `while: i < length(out)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 298 | if | `slot` | `if: slot\ready != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 302 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 308 | throws | `copy` | `throws: copy(@(FxThrows\call))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/adapter_frames.lmx | 309 | return | `FxFrameApply` | `return: FxFrameApply\apply(frame)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_core.lmx | 17 | throws | `copy` | `throws: copy(@(FxThrows\kernel))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_core.lmx | 25 | throws | `FxKernelFailure` | `throws: FxKernelFailure FxTypeToken ReceiverIndex` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_core.lmx | 37 | throws | `FxKernelFailure` | `throws: FxKernelFailure FxTypeToken SequenceSize` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_core.lmx | 38 | if | `count` | `if: count < 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_core.lmx | 41 | if | `count` | `if: count > info\maxLength` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_core.lmx | 44 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_core.lmx | 50 | throws | `FxKernelFailure` | `throws: FxKernelFailure FxTypeToken SequenceSize` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_core.lmx | 52 | return | `FxSeqAllocate` | `return: FxSeqAllocate\make(info\arrayType 0)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_core.lmx | 57 | int | `base` | `int: base extra limit` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_core.lmx | 61 | if | `base` | `if: base < 0 \\|\\| extra < 0 \\|\\| base > limit` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_core.lmx | 63 | if | `extra` | `if: extra > limit - base` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_core.lmx | 65 | return | `base` | `return: base + extra` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_core.lmx | 69 | int | `begin` | `int: begin end` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_core.lmx | 72 | throws | `FxKernelFailure` | `throws: FxKernelFailure FxTypeToken ReceiverIndex` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_core.lmx | 74 | if | `begin` | `if: begin < 0 \\|\\| end < begin \\|\\| end > length(source)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_core.lmx | 75 | throw | `ReceiverIndex` | `throw: ReceiverIndex()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_core.lmx | 76 | return | `end` | `return: end - begin` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_core.lmx | 86 | throws | `FxKernelFailure` | `throws: FxKernelFailure FxTypeToken SequenceElement` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_core.lmx | 94 | throws | `FxKernelFailure` | `throws: FxKernelFailure FxTypeToken ReceiverIndex SequenceElement` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_core.lmx | 102 | throws | `copy` | `throws: copy(@(FxThrows\mutation))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_core.lmx | 109 | return | `target` | `return: target` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_core.lmx | 117 | throws | `copy` | `throws: copy(@(FxThrows\sequence))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_core.lmx | 122 | while | `i` | `while: i < count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_core.lmx | 125 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_core.lmx | 135 | if | `type` | `if: type(value) != type(@sample)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_core.lmx | 137 | return | `value` | `return: value@` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_core.lmx | 143 | throws | `FxPredicate` | `throws: FxPredicate` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_core.lmx | 145 | if | `type` | `if: type(value) != type(@sample)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_core.lmx | 146 | throw | `FxPredicate` | `throw: FxPredicate()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_core.lmx | 148 | return | `flag` | `return: flag != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 12 | throws | `FxKernelFailure` | `throws: FxKernelFailure FxShape FxTypeToken` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 14 | if | `stride` | `if: stride < 1` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 17 | if | `size` | `if: size % stride != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 19 | return | `size` | `return: size` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 25 | int | `stride` | `int: stride := 1, field := -1` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 28 | throws | `copy` | `throws: copy(@(FxThrows\predicate)) FxShape` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 30 | int | `heldStride` | `int: heldStride := stride, size := FxKeyShape\count(heldSource heldStride)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 31 | if | `size` | `if: size = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 34 | int | `heldField` | `int: heldField := field, i := 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 35 | while | `i` | `while: i < size` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 38 | if | `heldField` | `if: heldField >= 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 45 | if | `usable` | `if: usable != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 46 | if | `FxValueSame` | `if: FxValueSame\test(heldKey candidate heldSame) != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 47 | return | `i` | `return: i` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 57 | throws | `copy` | `throws: copy(@(FxThrows\predicate)) FxShape` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 58 | if | `keyIndex` | `if: keyIndex < 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 59 | throw | `ReceiverIndex` | `throw: ReceiverIndex()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 61 | if | `i` | `if: i < 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 62 | return | `FxNone` | `return: FxNone\none()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 63 | return | `FxSome` | `return: FxSome\some(value := FxSeqRead\read(rows i))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 69 | throws | `copy` | `throws: copy(@(FxThrows\sequence)) FxShape` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 71 | if | `FxKeyShape` | `if: FxKeyShape\count(values) != count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 74 | return | `FxSeqConcat` | `return: FxSeqConcat\concat(parts := (pairs; tail))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 80 | throws | `copy` | `throws: copy(@(FxThrows\predicate)) FxShape` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 82 | if | `i` | `if: i < 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 83 | return | `FxNone` | `return: FxNone\none()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 84 | return | `FxSome` | `return: FxSome\some(value := FxSeqRead\read(properties, i + 1))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 90 | throws | `copy` | `throws: copy(@(FxThrows\predicate)) FxShape SequenceElement SequenceSize` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 92 | if | `i` | `if: i < 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 94 | return | `FxSeqReplaceRange` | `return: FxSeqReplaceRange\replaceRange(properties, end, end, FxTwo\make(key value))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 95 | return | `FxSeqReplaceRange` | `return: FxSeqReplaceRange\replaceRange(properties, i + 1, i + 2, FxOne\make(value))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 101 | throws | `copy` | `throws: copy(@(FxThrows\predicate)) FxShape SequenceElement SequenceSize` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 103 | if | `i` | `if: i < 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 117 | throws | `copy` | `throws: copy(@(FxThrows\predicate)) FxShape` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 121 | while | `i` | `while: i < size` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 123 | if | `FxKeyIndex` | `if: FxKeyIndex\find(indicators key same) >= 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 128 | return | `FxSome` | `return: FxSome\some(value := match)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 130 | return | `FxNone` | `return: FxNone\none()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 142 | throws | `copy` | `throws: copy(@(FxThrows\predicate))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 150 | if | `heldFirstStart` | `if: heldFirstStart < 0 \\|\\| heldSecondStart < 0 \\|\\| heldCount < 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 151 | throw | `ReceiverIndex` | `throw: ReceiverIndex()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 152 | if | `heldFirstStart` | `if: heldFirstStart > length(heldFirst) \\|\\| heldSecondStart > length(heldSecond)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 153 | throw | `ReceiverIndex` | `throw: ReceiverIndex()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 154 | if | `heldCount` | `if: heldCount > length(heldFirst) - heldFirstStart \\|\\| heldCount > length(heldSecond) - heldSecondStart` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 155 | throw | `ReceiverIndex` | `throw: ReceiverIndex()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 156 | if | `heldCount` | `if: heldCount = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 160 | while | `i` | `while: i < heldCount` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 161 | if | `FxValueSame` | `if: FxValueSame\test(` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 166 | return | `i` | `return: i` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 174 | throws | `copy` | `throws: copy(@(FxThrows\predicate)) FxRecordArity` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 181 | if | `i` | `if: i < 0 && length(first) != length(second)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 183 | if | `i` | `if: i < 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 184 | return | `FxNone` | `return: FxNone\none()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 185 | return | `FxSome` | `return: FxSome\some(value := (FxRecordOperands\record(i)))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 192 | throws | `copy` | `throws: copy(@(FxThrows\predicate)) FxRecordArity` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 195 | if | `start` | `if: start < 0 \\|\\| start > size` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 196 | throw | `ReceiverIndex` | `throw: ReceiverIndex()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 198 | if | `i` | `if: i < 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 199 | return | `FxNone` | `return: FxNone\none()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 200 | return | `FxSome` | `return: FxSome\some(value := (FxRecordOperands\record(i)))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 206 | throws | `copy` | `throws: copy(@(FxThrows\predicate)) SequenceElement SequenceSize` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 210 | if | `count` | `if: count = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 211 | return | `result` | `return: result` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 217 | while | `i` | `while: i < count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 219 | if | `FxValueSame` | `if: FxValueSame\test(heldOldValue value heldSame)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 223 | return | `result` | `return: result` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 242 | throws | `copy` | `throws: copy(@(FxThrows\sequencefixture))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 247 | if | `heldState` | `if: heldState\sides = 1` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 248 | if | `heldState` | `if: heldState\count = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 253 | if | `heldState` | `if: heldState\count = 1` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 259 | if | `heldState` | `if: heldState\count = 2` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 265 | if | `depthSlot` | `if: depthSlot\supplied = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 266 | return | `FxApply` | `return: FxApply\apply(heldState\target args)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 269 | return | `FxArrayDepth` | `return: FxArrayDepth\apply(context depth args)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 274 | required | `operation` | `required: operation template` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 279 | int | `count` | `int: count := source\explicitArity, sides := template\left + template\right` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 280 | if | `template` | `if: template\left < 0 \\|\\| template\left > 1 \\|\\| template\right < 0 \\|\\| template\right > 1 \\|\\| sides = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 282 | if | `sides` | `if: sides = 2 && count < 2` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 285 | if | `template` | `if: template\left != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 286 | required | `left` | `inputs := (copy(inputs); left :@; required: left)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 287 | if | `template` | `if: template\right != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 288 | required | `right` | `inputs := (copy(inputs); right :@; required: right)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx | 298 | return | `FxRegisterOperator` | `return: FxRegisterOperator\register(operand template)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 9 | throws | `copy` | `throws: copy(@(FxThrows\call))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 10 | if | `projection` | `if: projection = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 11 | return | `value` | `return: value` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 12 | return | `FxApply` | `return: FxApply\apply(projection, FxOne\make(value))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 22 | throws | `copy` | `throws: copy(@(FxThrows\predicate))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 30 | return | `FxValueSame` | `return: FxValueSame\test(a b heldSame)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 36 | throws | `copy` | `throws: copy(@(FxThrows\call)) FxArity ReceiverIndex` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 41 | while | `i` | `while: i < length(heldStages)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 43 | if | `shape` | `if: shape\explicitArity != 1 \\|\\| shape\hasResult = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 47 | return | `current` | `return: current` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 58 | throws | `copy` | `throws: copy(@(FxThrows\call)) FxArity ReceiverIndex` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 63 | return | `FxPipe` | `return: FxPipe\pipe(slot\value heldState\stages)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 69 | throws | `copy` | `throws: copy(@(FxThrows\adapter))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 72 | while | `i` | `while: i < length(stages)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 76 | if | `shape` | `if: shape\explicitArity != 1 \\|\\| shape\hasResult = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 86 | return | `FxWrap` | `return: FxWrap\make(contract, @(FxPipeEngine\run), state, failures)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 94 | throws | `copy` | `throws: copy(@(FxThrows\call)) FxArity FxPredicate FxRecordArity ReceiverIndex` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 96 | if | `heldLimit` | `if: heldLimit < 1` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 103 | if | `heldLimit` | `if: heldLimit > 1` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 109 | if | `attempt` | `if: attempt = heldLimit` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 110 | return | `result` | `return: result` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 112 | if | `FxSeqPredicate` | `if: FxSeqPredicate\truth(FxApply\apply(heldRetryOn retryArgs)) = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 113 | return | `result` | `return: result` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 114 | if | `heldDelay` | `if: heldDelay != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 132 | throws | `copy` | `throws: copy(@(FxThrows\call)) FxArity FxPredicate FxRecordArity ReceiverIndex` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 133 | return | `FxRetryValue` | `return: FxRetryValue\retry(` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 147 | throws | `copy` | `throws: copy(@(FxThrows\adapter))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 149 | if | `shape` | `if: shape\hasResult = 0 \\|\\| limit < 1` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 152 | if | `selected` | `if: selected\explicitArity != 2` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 155 | if | `delay` | `if: delay != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 157 | if | `delayShape` | `if: delayShape\explicitArity != 1` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx | 168 | return | `FxWrap` | `return: FxWrap\make(contract, @(FxRetryValueEngine\run), state, failures)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 9 | throws | `copy` | `throws: copy(@(FxThrows\predicate))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 13 | if | `count` | `if: count = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 14 | return | `FxNone` | `return: FxNone\none()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 17 | while | `i` | `while: i < count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 21 | if | `FxSeqPredicate` | `if: FxSeqPredicate\truth(accepted) != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 22 | return | `FxSome` | `return: FxSome\some(value := value)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 24 | return | `FxNone` | `return: FxNone\none()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 34 | throws | `copy` | `throws: copy(@(FxThrows\predicate))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 39 | return | `FxSequenceDifference` | `return: FxSequenceDifference\find(` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 57 | throws | `FxCallFailure` | `throws: FxCallFailure FxKernelFailure FxPredicate FxRecordArity FxTypeToken ReceiverIndex` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 60 | while | `i` | `while: i < length(activeState\predicates)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 64 | if | `FxSeqPredicate` | `if: FxSeqPredicate\truth(flag) = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 81 | throws | `copy` | `throws: copy(@(FxThrows\adapter))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 87 | if | `selected` | `if: selected = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 96 | if | `shape` | `if: shape\hasResult = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 97 | throw | `FxTypeToken` | `throw: FxTypeToken()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 99 | throw | `FxTypeToken` | `throw: FxTypeToken()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 102 | while | `i` | `while: i < length(values)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 104 | if | `info` | `if: info\hasResult = 0 \\|\\| length(info\inputTypes) != length(shape\inputTypes)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 105 | throw | `FxTypeToken` | `throw: FxTypeToken()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 107 | throw | `FxTypeToken` | `throw: FxTypeToken()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 109 | while | `position` | `while: position < length(shape\inputTypes)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 111 | throw | `FxTypeToken` | `throw: FxTypeToken()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 117 | return | `FxWrap` | `return: FxWrap\make(selected, @(FxAllOfEngine\run), state, failures, policy)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 143 | return | `outcome` | `return: outcome` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 208 | return | `accepted` | `return: accepted` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 212 | return | `job` | `return: job\pending = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 218 | return | `job` | `return: job\finalResult` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 222 | return | `job` | `return: job\finalResult` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 229 | if | `job` | `if: job\completed != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 250 | if | `job` | `if: job\completed != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 252 | if | `job` | `if: job\attempts >= job\limit` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 256 | if | `FxSeqPredicate` | `if: FxSeqPredicate\truth(accepted) = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 259 | int | `duration` | `int: duration := job\pause, maximum := job\maxPause` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 260 | if | `duration` | `if: duration > maximum - duration` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 264 | if | `duration` | `if: duration = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 310 | if | `job` | `if: job\completed != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 312 | if | `acknowledgement` | `if: acknowledgement != 1` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 334 | if | `attempts` | `if: attempts < 1 \\|\\| firstDelay < 0 \\|\\| maxDelay < firstDelay \\|\\| timeoutMs <= maxDelay` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 348 | return | `job` | `return: job` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 358 | throws | `copy` | `throws: copy(@(FxThrows\kernel))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 359 | return | `FxTry` | `return: FxTry\attempt(operation arguments)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 375 | copy | `FxPreparedOperands` | `copy: FxPreparedOperands` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 379 | return | `stage` | `return: stage(left@)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 382 | copy | `FxPreparedOperands` | `copy: FxPreparedOperands` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 387 | int | `id` | `int: id := right@, i := 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 388 | while | `i` | `while: i < length(rows)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 390 | if | `row` | `if: row\id = id` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 391 | return | `row` | `return: row` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 394 | return | `missing` | `return: missing` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 397 | independent | `AndData` | `independent: AndData:` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 406 | copy | `FxPreparedOperands` | `copy: FxPreparedOperands` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 411 | return | `instance` | `return: instance\inputs\accepts` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 414 | immutable | `Money` | `immutable: Money:` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 417 | copy | `FxPreparedOperands` | `copy: FxPreparedOperands` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 422 | return | `a` | `return: a\cents = b\cents && a\currency = b\currency` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 425 | copy | `FxPreparedOperands` | `copy: FxPreparedOperands` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 433 | if | `limit` | `if: limit < 1 \\|\\| limit > 31` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 436 | int | `attempt` | `int: attempt := 0, pause := 1` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 437 | while | `attempt` | `while: attempt < limit` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 439 | if | `status` | `if: status != 503` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 440 | return | `status` | `return: status` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 442 | if | `attempt` | `if: attempt < limit && length(options) = 2` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 31 | required | `left` | `required: left right` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 42 | required | `left` | `required: left` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 45 | return | `left` | `return: left` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 60 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 72 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 81 | throws | `copy` | `throws: copy(@(FxThrows\sequence))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 83 | return | `out` | `return: out@` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 89 | throws | `copy` | `throws: copy(@(FxThrows\selection))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 90 | if | `number` | `if: number < 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 92 | return | `FxFormat` | `return: FxFormat\format(number)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 102 | int | `extra` | `int: extra := 0, i := 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 103 | while | `i` | `while: i < length(name)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 104 | if | `name` | `if: name[i] = '`'` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 111 | while | `i` | `while: i < length(name)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 114 | if | `name` | `if: name[i] = '`'` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 119 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 125 | throws | `copy` | `throws: copy(@(FxThrows\selection))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 126 | if | `count` | `if: count < 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 131 | while | `i` | `while: i < count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 134 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 140 | int | `start` | `int: start count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 143 | throws | `copy` | `throws: copy(@(FxThrows\selection))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 144 | if | `start` | `if: start < 0 \\|\\| count < 0 \\|\\| start > length(values)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 146 | if | `count` | `if: count > length(values) - start` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 148 | return | `FxSeqSlice` | `return: FxSeqSlice\slice(source := values, begin := start, end := start + count)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 158 | throws | `copy` | `throws: copy(@(FxThrows\selection))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 176 | if | `selectedPolicy` | `if: selectedPolicy = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 193 | throws | `copy` | `throws: copy(@(FxThrows\selection))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 211 | if | `constructor` | `if: constructor != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 222 | return | `FxBuild` | `return: FxBuild\make(Captured, body@, state, failures)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 227 | arg | `T` | `arg :T` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 230 | throws | `FxRecordArity` | `throws: FxRecordArity` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 237 | throws | `copy` | `throws: copy(@(FxThrows\selection)) FxRecordArity` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 239 | return | `FxCaptureValue` | `return: FxCaptureValue\capture(T sourceRecord@)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 245 | throws | `copy` | `throws: copy(@(FxThrows\capture))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 252 | while | `i` | `while: i < length(sourcePrefix)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 255 | return | `captured` | `return: captured` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 264 | throws | `copy` | `throws: copy(@(FxThrows\capture))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 266 | int | `n` | `int: n := length(info\inputTypes), k := length(prefix)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 267 | if | `k` | `if: k > n` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 275 | return | `FxWrap` | `return: FxWrap\make(contract, @(FxForwardEngine\run), emptyPayload, info\throws, policy)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 290 | throws | `copy` | `throws: copy(@(FxThrows\retry))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 297 | return | `activeState` | `return: activeState\stageBuilder(operation := activeState\target, info := activeState\info, prefix := next)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 303 | throws | `copy` | `throws: copy(@(FxThrows\adapter))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 305 | int | `n` | `int: n := length(inputs), k := length(prefix)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 306 | if | `k` | `if: k > n` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 309 | if | `k` | `if: k < n` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 316 | if | `k` | `if: k + 1 < n` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 328 | return | `FxWrap` | `return: FxWrap\make(contract engine state failures policy)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 338 | throws | `copy` | `throws: copy(@(FxThrows\adapter))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 340 | return | `FxLambdaStages` | `return: FxLambdaStages\build(operation info emptyPrefix)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 346 | throws | `copy` | `throws: copy(@(FxThrows\permutation))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 349 | if | `n` | `if: n < 2` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 354 | return | `FxPermute` | `return: FxPermute\permute(operation positions)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 375 | int | `n` | `int: n := activeState\count, i := 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 379 | if | `n` | `if: n = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 383 | if | `n` | `if: n = 0 \\|\\| i + 1 = n` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 384 | if | `stageInfo` | `if: stageInfo\hasResult != activeState\hasResult` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 385 | throw | `FxTypeToken` | `throw: FxTypeToken()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 388 | if | `n` | `if: n != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 390 | if | `supplied` | `if: supplied\supplied != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 394 | if | `outcome` | `if: outcome\ok = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 395 | throw | `FxCallFailure` | `throw: FxCallFailure(outcome)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 396 | if | `n` | `if: n = 0 \\|\\| i + 1 = n` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 397 | return | `outcome` | `return: outcome\value` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 398 | if | `stageInfo` | `if: stageInfo\hasResult = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 411 | throws | `copy` | `throws: copy(@(FxThrows\selection))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx | 421 | return | `FxWrap` | `return: FxWrap\make(flatContract, @(FxUncurryEngine\run), state, failures, FxOwnPolicy\make(flatContract))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 9 | throws | `copy` | `throws: copy(@(FxThrows\sequence))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 12 | int | `total` | `int: total := length(source), count := length(indices)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 15 | while | `i` | `while: i < count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 18 | if | `at` | `if: at < 0 \\|\\| at >= total` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 19 | throw | `ReceiverIndex` | `throw: ReceiverIndex()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 22 | return | `checked` | `return: checked` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 31 | throws | `copy` | `throws: copy(@(FxThrows\sequence))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 36 | while | `i` | `while: i < count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 40 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 46 | throws | `copy` | `throws: copy(@(FxThrows\sequence))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 48 | return | `FxSeqSelection` | `return: FxSeqSelection\copySelected(source positions)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 54 | throws | `copy` | `throws: copy(@(FxThrows\sequence))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 59 | while | `i` | `while: i < count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 63 | while | `i` | `while: i < length(positions)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 69 | while | `i` | `while: i < count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 70 | if | `excluded` | `if: excluded[i] = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 76 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 82 | throws | `copy` | `throws: copy(@(FxThrows\reorder))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 92 | while | `i` | `while: i < count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 96 | while | `i` | `while: i < count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 98 | if | `seen` | `if: seen[at] != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 102 | return | `FxSeqSelection` | `return: FxSeqSelection\copySelected(source positions)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 108 | throws | `copy` | `throws: copy(@(FxThrows\sequence))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 118 | throws | `copy` | `throws: copy(@(FxThrows\sequence))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 119 | return | `FxSeqRecords` | `return: FxSeqRecords\make(values)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 125 | throws | `copy` | `throws: copy(@(FxThrows\traversal))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 130 | if | `count` | `if: count = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 131 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 134 | while | `i` | `while: i < count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 145 | while | `j` | `while: j < added` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequences_selection.lmx | 149 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 15 | throws | `FxCallFailure` | `throws: FxCallFailure FxKernelFailure FxLazyCycle FxTypeToken` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 17 | if | `activeState` | `if: activeState\status = 2` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 18 | return | `activeState` | `return: activeState\value` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 19 | if | `activeState` | `if: activeState\status = 1` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 23 | if | `completed` | `if: completed = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 31 | return | `result` | `return: result` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 40 | throws | `copy` | `throws: copy(@(FxThrows\adapter))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 47 | return | `FxWrap` | `return: FxWrap\make(contract, @(FxLazyEngine\run), state, failures, FxFullPolicy\make(operation))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 54 | throws | `copy` | `throws: copy(@(FxThrows\adapter))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 56 | if | `info` | `if: info\explicitArity != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 58 | return | `FxOnce` | `return: FxOnce\once(operation := operation)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 64 | throws | `copy` | `throws: copy(@(FxThrows\call))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 65 | return | `FxApply` | `return: FxApply\apply(thunk, (copy(())))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 73 | throws | `copy` | `throws: copy(@(FxThrows\retry))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 75 | if | `repeatCount` | `if: repeatCount < 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 83 | while | `i` | `while: i < repeatCount` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 86 | return | `result` | `return: result` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 92 | throws | `copy` | `throws: copy(@(FxThrows\call))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 101 | if | `flag` | `if: flag != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 102 | return | `current` | `return: current` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 113 | throws | `copy` | `throws: copy(@(FxThrows\retry))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 115 | if | `attemptCount` | `if: attemptCount < 1` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 122 | while | `i` | `while: i < attemptCount` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 124 | if | `last` | `if: last\ok != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 125 | return | `last` | `return: last\value` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 127 | throw | `FxCallFailure` | `throw: FxCallFailure(last)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 150 | throws | `copy` | `throws: copy(@(FxThrows\traversal))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 161 | return | `FxApply` | `return: FxApply\apply(useResource, FxAppend\append(resourceArgs callArguments))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 171 | throws | `copy` | `throws: copy(@(FxThrows\snapshot))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 176 | if | `outcome` | `if: outcome\ok != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 177 | return | `outcome` | `return: outcome\value` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 182 | return | `FxApply` | `return: FxApply\apply(activeState\handler actuals)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 193 | throws | `copy` | `throws: copy(@(FxThrows\adapter))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 201 | return | `FxWrap` | `return: FxWrap\make(contract, @(FxRecoverEngine\run), state, handlerInfo\throws, FxFullPolicy\make(operation))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 219 | throws | `copy` | `throws: copy(@(FxThrows\recordcall))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 232 | throws | `FxCallFailure` | `throws: FxCallFailure FxIndex FxKernelFailure FxRecordArity FxTypeToken` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 237 | if | `succeeded` | `if: succeeded = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 245 | return | `value` | `return: value` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 253 | throws | `copy` | `throws: copy(@(FxThrows\adapter))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx | 262 | return | `FxWrap` | `return: FxWrap\make(contract, @(FxTraceEngine\run), state, failures, FxFullPolicy\make(operation))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx | 14 | throws | `copy` | `throws: copy(@(FxThrows\traversal)) FxPredicate SequenceElement SequenceStep` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx | 15 | if | `profile` | `if: profile\direction != 1 && profile\direction != -1` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx | 19 | while | `FxValueOrder` | `while: FxValueOrder\compare(current stop profile\order) * profile\direction < 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx | 22 | if | `FxValueOrder` | `if: FxValueOrder\compare(following current profile\order) != profile\direction` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx | 25 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx | 35 | throws | `copy` | `throws: copy(@(FxThrows\traversal))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx | 36 | return | `FxApply` | `return: FxApply\apply(operation, FxSeqConcat\concat((FxOne\make(value); arguments)))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx | 42 | throws | `copy` | `throws: copy(@(FxThrows\traversal))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx | 43 | return | `FxCodecApply` | `return: FxCodecApply\apply(value profile arguments)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx | 49 | throws | `copy` | `throws: copy(@(FxThrows\traversal))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx | 50 | return | `FxCodecApply` | `return: FxCodecApply\apply(source profile arguments)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx | 59 | throws | `copy` | `throws: copy(@(FxThrows\predicate)) FxShape SequenceSize` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx | 62 | throws | `copy` | `throws: copy(@(FxThrows\predicate)) FxShape SequenceSize` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx | 65 | throws | `copy` | `throws: copy(@(FxThrows\predicate)) FxShape SequenceSize` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx | 74 | throws | `copy` | `throws: copy(@(FxThrows\sequence))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx | 77 | throws | `copy` | `throws: copy(@(FxThrows\sequence))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx | 85 | throws | `copy` | `throws: copy(@(FxThrows\mutation))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx | 90 | int | `count` | `int: count rejectNegative := 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx | 93 | throws | `copy` | `throws: copy(@(FxThrows\sequence))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/reflection.lmx | 14 | while | `i` | `while: i < length(source)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/reflection.lmx | 17 | return | `output` | `return: output@` |
| docs/spec/patterns/LMX_Fn_Receivers/src/reflection.lmx | 26 | return | `RxTypesInto` | `return: RxTypesInto\types(source, @output)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/reflection.lmx | 34 | return | `RxTypes` | `return: RxTypes\types(source)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/operation_forms.lmx | 17 | return | `forms` | `return: forms` |
| docs/spec/patterns/LMX_Fn_Receivers/src/operation_forms.lmx | 27 | throws | `copy` | `throws: copy(@(FxPipeBuild\make\throws)) copy(@(FxForms\make\throws))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/operation_forms.lmx | 29 | return | `FxForms` | `return: FxForms\make(prepared, @(FxOperatorTemplates\prefix))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/operation_forms.lmx | 37 | throws | `copy` | `throws: copy(@(FxRetryBuild\make\throws)) copy(@(FxForms\make\throws))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/operation_forms.lmx | 39 | return | `FxForms` | `return: FxForms\make(prepared, @(FxOperatorTemplates\prefix))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/operation_forms.lmx | 45 | value | `T` | `value :T` |
| docs/spec/patterns/LMX_Fn_Receivers/src/operation_forms.lmx | 46 | required | `T` | `required: T value` |
| docs/spec/patterns/LMX_Fn_Receivers/src/operation_forms.lmx | 49 | return | `type` | `return: type(value)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/operation_forms.lmx | 53 | value | `T` | `value :T` |
| docs/spec/patterns/LMX_Fn_Receivers/src/operation_forms.lmx | 54 | required | `T` | `required: T value` |
| docs/spec/patterns/LMX_Fn_Receivers/src/operation_forms.lmx | 57 | return | `FxTypeOf` | `return: FxTypeOf\descriptor(value)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 13 | throws | `copy` | `throws: copy(@(FxThrows\call))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 18 | return | `FxApply` | `return: FxApply\apply(activeState\outer, FxOne\make(middle))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 24 | throws | `copy` | `throws: copy(@(FxThrows\adapter))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 28 | if | `a` | `if: a\explicitArity != 1 \\|\\| b\hasResult = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 36 | return | `FxWrap` | `return: FxWrap\make(contract, @(FxCompositionEngine\run), state, failures, FxFullPolicy\make(inner))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 40 | arg | `T` | `arg :T` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 41 | return | `T` | `return: T` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 43 | return | `arg` | `return: arg` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 53 | throws | `copy` | `throws: copy(@(FxThrows\call))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 54 | return | `FxFrameApply` | `return: FxFrameApply\apply(frame)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 60 | throws | `copy` | `throws: copy(@(FxThrows\permutation))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 71 | return | `FxWrap` | `return: FxWrap\make(contract, @(FxPermutationEngine\run), state, info\throws, policy)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 86 | throws | `copy` | `throws: copy(@(FxThrows\snapshot)) FxPredicate` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 92 | while | `i` | `while: i < length(activeState\entries)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 94 | if | `FxValueSame` | `if: FxValueSame\test(entry\key key activeState\sameKey) != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 95 | return | `entry` | `return: entry\value` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 103 | return | `value` | `return: value` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 115 | throws | `copy` | `throws: copy(@(FxThrows\adapter))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 126 | if | `sameKey` | `if: sameKey != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 129 | return | `FxWrap` | `return: FxWrap\make(contract, @(FxMemoEngine\run), state, failures, FxFullPolicy\make(operation))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 139 | throws | `copy` | `throws: copy(@(FxThrows\recordcall))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 140 | return | `FxFrameApply` | `return: FxFrameApply\apply(frame)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 148 | throws | `copy` | `throws: copy(@(FxThrows\capture))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 163 | return | `result` | `return: result` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 174 | throws | `copy` | `throws: copy(@(FxThrows\call))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 183 | if | `info` | `if: info\hasResult != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 185 | return | `FxApply` | `return: FxApply\apply(activeState\after afterArgs)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 194 | throws | `copy` | `throws: copy(@(FxThrows\adapter))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 204 | return | `FxWrap` | `return: FxWrap\make(contract, @(FxAdapterEngine\run), state, failures, FxFullPolicy\make(before))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 213 | throws | `copy` | `throws: copy(@(FxThrows\recordcall))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 225 | throws | `copy` | `throws: copy(@(FxThrows\adapter))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 232 | return | `FxWrap` | `return: FxWrap\make(contract, @(FxPredicateEngine\run), state, info\throws, FxFullPolicy\make(operation))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 243 | throws | `FxCallFailure` | `throws: FxCallFailure FxKernelFailure FxPredicate FxTypeToken ReceiverIndex SequenceSize` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 245 | if | `activeState` | `if: activeState\pre != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 248 | if | `flag` | `if: flag = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 249 | throw | `FxPredicate` | `throw: FxPredicate()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 252 | if | `activeState` | `if: activeState\post != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 256 | if | `info` | `if: info\hasResult != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 260 | if | `flag` | `if: flag = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 261 | throw | `FxPredicate` | `throw: FxPredicate()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 263 | return | `value` | `return: value` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 269 | throws | `copy` | `throws: copy(@(FxThrows\adapter))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 273 | if | `pre` | `if: pre != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 276 | if | `post` | `if: post != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 284 | return | `FxWrap` | `return: FxWrap\make(contract, @(FxContractEngine\run), state, failures, FxFullPolicy\make(operation))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 290 | throws | `copy` | `throws: copy(@(FxThrows\adapter))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 291 | return | `FxContract` | `return: FxContract\contract(operation accepts 0)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 307 | while | `i` | `while: i < length(activeState\candidates)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 312 | if | `flag` | `if: flag != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 313 | if | `selected` | `if: selected != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 317 | if | `selected` | `if: selected = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 319 | return | `FxApplyPlaces` | `return: FxApplyPlaces\apply(selected activeFrame)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 327 | throws | `copy` | `throws: copy(@(FxThrows\adapter))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 332 | while | `i` | `while: i < length(candidates)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx | 343 | return | `FxWrap` | `return: FxWrap\make(contract, @(FxOverloadEngine\run), state, failures, FxOwnPolicy\make(contract))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/lowerBound.lmx | 5 | throws | `copy` | `throws: copy(@(FxSeqInfo\get\throws)) copy(@(FxSeqRead\read\throws)) copy(@(FxApply\apply\throws)) copy(@(FxSeqPredicate\truth\throws))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/lowerBound.lmx | 8 | int | `low` | `int: low := 0, high := length(sourceItems)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/lowerBound.lmx | 9 | if | `high` | `if: high = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/lowerBound.lmx | 12 | while | `low` | `while: low < high` |
| docs/spec/patterns/LMX_Fn_Receivers/src/lowerBound.lmx | 17 | if | `FxSeqPredicate` | `if: FxSeqPredicate\truth(flag) != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/lowerBound.lmx | 22 | return | `low` | `return: low` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 13 | throws | `FxRecordArity` | `throws: FxRecordArity` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 23 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 33 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 42 | throws | `copy` | `throws: copy(@(FxThrows\sequence))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 44 | return | `FxSeqConcat` | `return: FxSeqConcat\concat(parts := (empty; first; second))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 53 | throws | `copy` | `throws: copy(@(FxThrows\capture))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 57 | return | `FxCapturePrefix` | `return: FxCapturePrefix\capture(info\inputTypes args)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 63 | throws | `copy` | `throws: copy(@(FxThrows\call))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 65 | if | `outcome` | `if: outcome\ok = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 66 | throw | `FxCallFailure` | `throw: FxCallFailure(outcome)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 67 | return | `outcome` | `return: outcome\value` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 80 | throws | `copy` | `throws: copy(@(FxThrows\selection))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 88 | if | `info` | `if: info\hasResult != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 99 | return | `FxBuild` | `return: FxBuild\make(contract text state allFailures policy)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 111 | throws | `copy` | `throws: copy(@(FxThrows\kernel))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 119 | throws | `copy` | `throws: copy(@(FxThrows\sequence))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 121 | return | `FxAppend` | `return: FxAppend\append(first second)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 135 | int | `used` | `int: used := 0, i := 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 136 | while | `i` | `while: i < length(names)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 138 | if | `FxEqualFields` | `if: FxEqualFields\equalFields(name excluded) = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 143 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 154 | throws | `copy` | `throws: copy(@(FxThrows\predicate))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 155 | if | `same` | `if: same != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 156 | return | `FxSeqPredicate` | `return: FxSeqPredicate\truth(FxApply\apply(same, FxTwo\make(first second)))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 165 | if | `firstArray` | `if: firstArray != secondArray` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 167 | if | `firstArray` | `if: firstArray != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 168 | return | `FxEqualFields` | `return: FxEqualFields\equalFields(first second)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 169 | return | `first` | `return: first@ = second@` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 176 | throws | `copy` | `throws: copy(@(FxThrows\selection)) FxArity` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 178 | if | `shape` | `if: shape\explicitArity != 1` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 180 | if | `shape` | `if: shape\hasResult = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 181 | throw | `FxTypeToken` | `throw: FxTypeToken()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 186 | throw | `FxTypeToken` | `throw: FxTypeToken()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/generic_runtime.lmx | 187 | return | `operation` | `return: operation` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonExamples.lmx | 8 | required | `left` | `required: left right` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonExamples.lmx | 15 | return | `bounds` | `return: bounds[0]@ <= left@ && left@ <= bounds[1]@` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonExamples.lmx | 26 | throws | `copy` | `throws: copy(@(FxThrows\call))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonExamples.lmx | 30 | if | `step` | `if: step\ok = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonExamples.lmx | 31 | if | `FxEqualFields` | `if: FxEqualFields\equalFields(step\failure "Stop")` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonExamples.lmx | 33 | throw | `FxCallFailure` | `throw: FxCallFailure(step)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonExamples.lmx | 35 | if | `result` | `if: result\ok = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonExamples.lmx | 36 | throw | `FxCallFailure` | `throw: FxCallFailure(result)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 20 | while | `next` | `while: next\present != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 23 | if | `heldWhole` | `if: heldWhole != 0 && candidate\position != length(heldSource\units)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 25 | if | `heldNonEmpty` | `if: heldNonEmpty != 0 && candidate\position = heldPosition` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 27 | if | `accepted` | `if: accepted != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 28 | return | `FxSome` | `return: FxSome\some(value := RxMatchMake\make(heldSource heldPosition candidate))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 30 | return | `FxNone` | `return: FxNone\none()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 37 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 41 | return | `RxSelectAt` | `return: RxSelectAt\select(source := prepared, pattern := ready, position := position)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 47 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 51 | return | `RxSelectAt` | `return: RxSelectAt\select(source := prepared, pattern := ready, position := 0, whole := 1)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 68 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 75 | if | `heldState` | `if: heldState\finished != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 76 | return | `FxNone` | `return: FxNone\none()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 78 | while | `heldState` | `while: heldState\position <= end` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 80 | if | `selected` | `if: selected\present != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 82 | if | `matched` | `if: matched\end > matched\begin` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 86 | if | `matched` | `if: matched\end = end` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 91 | return | `selected` | `return: selected` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 93 | if | `heldState` | `if: heldState\position = end` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 95 | return | `FxNone` | `return: FxNone\none()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 98 | return | `FxNone` | `return: FxNone\none()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 104 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 109 | return | `RxFindNext` | `return: RxFindNext\step(state := state)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 120 | if | `selected` | `if: selected\present = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 122 | yield | `selected` | `yield: selected\value` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 128 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 142 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 144 | return | `found` | `return: found\present` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 150 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 152 | return | `found` | `return: found\present` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 158 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 162 | int | `position` | `int: position := 0, end := length(prepared\units)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 165 | while | `position` | `while: position <= end` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 167 | if | `found` | `if: found\present != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 169 | if | `position` | `if: position = end` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 178 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 180 | return | `found` | `return: found\present` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 186 | return | `RxSpanMake` | `return: RxSpanMake\make(result\prepared result\begin result\end)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 192 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 193 | return | `RxSourceSlice` | `return: RxSourceSlice\copyValue(result\prepared result\begin result\end)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 200 | throws | `copy` | `throws: copy(@(FxThrows\predicate))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 203 | while | `cursor` | `while: cursor != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 204 | if | `FxEqualFields` | `if: FxEqualFields\equalFields(cursor\name name) != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 210 | while | `cursor` | `while: cursor != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 211 | if | `FxEqualFields` | `if: FxEqualFields\equalFields(cursor\name name) != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 215 | return | `spans` | `return: spans` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 222 | throws | `copy` | `throws: copy(@(FxThrows\predicate))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 224 | if | `latest` | `if: latest\present = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 225 | return | `latest` | `return: latest` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 227 | return | `FxSome` | `return: FxSome\some(value := RxSpanMake\make(result\prepared entry\begin entry\end))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 234 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 236 | if | `latest` | `if: latest\present = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 237 | return | `latest` | `return: latest` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 241 | return | `FxSome` | `return: FxSome\some(value := text)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 248 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 253 | while | `i` | `while: i < length(spans)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 259 | return | `texts` | `return: texts` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 266 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 273 | if | `selected` | `if: selected\present = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 274 | return | `RxSourceSlice` | `return: RxSourceSlice\copyValue(prepared, 0, length(prepared\units))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 282 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 289 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 298 | while | `selected` | `while: selected\present != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 308 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 314 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 322 | while | `selected` | `while: selected\present != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx | 331 | return | `parts` | `return: parts` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operands.lmx | 6 | required | `left` | `required: left right` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operands.lmx | 9 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operands.lmx | 10 | return | `RxSequence` | `return: RxSequence\then(patterns := FxTwo\make(left right))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operands.lmx | 14 | required | `left` | `required: left right` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operands.lmx | 17 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operands.lmx | 19 | return | `RxRepeated` | `return: RxRepeated\repeated(pattern := left, minimum := count, maximum := right)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operands.lmx | 21 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operands.lmx | 23 | return | `RxRepeated` | `return: RxRepeated\repeated(pattern := left, minimum := count)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operands.lmx | 25 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operands.lmx | 27 | return | `RxRepeated` | `return: RxRepeated\repeated(pattern := left, maximum := right)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operands.lmx | 32 | required | `left` | `required: left` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operands.lmx | 35 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operands.lmx | 36 | return | `RxRepeated` | `return: RxRepeated\repeated(pattern := left, maximum := 1)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operands.lmx | 48 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operands.lmx | 50 | if | `RxIsPattern` | `if: RxIsPattern\test(value := left) = 0 && RxIsPattern\test(value := right) = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operands.lmx | 51 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/operands.lmx | 54 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 12 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 17 | while | `i` | `while: i < length(patterns)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 25 | return | `config` | `return: config` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 31 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 34 | return | `emptyPattern` | `return: emptyPattern` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 36 | return | `config` | `return: config\parts[0]` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 37 | return | `RxPatternFactory` | `return: RxPatternFactory\make(@(RxSequenceOpen\open), config)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 43 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 46 | return | `neverPattern` | `return: neverPattern` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 48 | return | `config` | `return: config\parts[0]` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 49 | return | `RxPatternFactory` | `return: RxPatternFactory\make(@(RxChoiceOpen\open), config)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 77 | return | `frame` | `return: frame` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 90 | return | `RxCursorFactory` | `return: RxCursorFactory\make(@(RxSequenceStep\step), state)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 97 | while | `heldState` | `while: heldState\top != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 102 | if | `next` | `if: next\present = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 106 | if | `frame` | `if: frame\index + 1 = length(heldState\parts)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 107 | return | `next` | `return: next` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 110 | return | `FxNone` | `return: FxNone\none()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 132 | return | `RxCursorFactory` | `return: RxCursorFactory\make(@(RxChoiceStep\step), state)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 139 | while | `heldState` | `while: heldState\index < length(heldState\parts)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 140 | if | `heldState` | `if: heldState\cursor = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 143 | if | `next` | `if: next\present != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 144 | return | `next` | `return: next` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 147 | return | `FxNone` | `return: FxNone\none()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 163 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 164 | if | `minimum` | `if: minimum < 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 165 | throw | `PatternArgument` | `throw: PatternArgument()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 166 | if | `order` | `if: order != extendFirst && order != stopFirst` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 167 | throw | `PatternArgument` | `throw: PatternArgument()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 175 | if | `bound` | `if: bound < minimum \\|\\| bound < 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 176 | throw | `PatternArgument` | `throw: PatternArgument()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 179 | return | `RxPatternFactory` | `return: RxPatternFactory\make(@(RxRepeatOpen\open), config)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 197 | int | `count` | `int: count lastWasEmpty` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 205 | return | `frame` | `return: frame` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 218 | return | `RxCursorFactory` | `return: RxCursorFactory\make(@(RxRepeatStep\step), state)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 225 | while | `heldState` | `while: heldState\top != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 228 | if | `config` | `if: config\order = stopFirst && mayStop && frame\stopReturned = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 230 | return | `FxSome` | `return: FxSome\some(value := frame\candidate)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 232 | if | `config` | `if: config\bounded != 0 && frame\count >= config\maximum` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 236 | if | `frame` | `if: frame\lastWasEmpty != 0 && mayStop` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 238 | if | `mayExtend` | `if: mayExtend != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 239 | if | `frame` | `if: frame\cursor = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 242 | if | `next` | `if: next\present != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 248 | if | `config` | `if: config\order = extendFirst && mayStop && frame\stopReturned = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 250 | return | `FxSome` | `return: FxSome\some(value := frame\candidate)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 252 | return | `FxNone` | `return: FxNone\none()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 261 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 264 | return | `RxPatternFactory` | `return: RxPatternFactory\make(@(RxAtomicOpen\open), config)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 279 | return | `RxCursorFactory` | `return: RxCursorFactory\make(@(RxAtomicStep\step), state)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 286 | if | `heldState` | `if: heldState\finished != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 287 | return | `FxNone` | `return: FxNone\none()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 290 | return | `cursor` | `return: cursor()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 301 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 306 | return | `RxPatternFactory` | `return: RxPatternFactory\make(@(RxCaptureOpen\open), config)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 325 | return | `RxCursorFactory` | `return: RxCursorFactory\make(@(RxCaptureStep\step), state)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 335 | if | `next` | `if: next\present = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 336 | return | `next` | `return: next` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 340 | return | `FxSome` | `return: FxSome\some(value := RxCandidateMake\make(candidate\position captures))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 358 | if | `heldPayload` | `if: heldPayload\backward = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 367 | while | `start` | `while: start <= heldPosition && found = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 371 | while | `next` | `while: next\present != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 372 | if | `next` | `if: next\value\position = heldPosition` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 381 | return | `heldPosition` | `return: heldPosition` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 388 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 393 | return | `RxPrimitiveMake` | `return: RxPrimitiveMake\make(@(RxLookProbe\probe), config)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 399 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 404 | return | `RxPrimitiveMake` | `return: RxPrimitiveMake\make(@(RxLookProbe\probe), config)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 410 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 415 | return | `RxPrimitiveMake` | `return: RxPrimitiveMake\make(@(RxLookProbe\probe), config)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 421 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx | 426 | return | `RxPrimitiveMake` | `return: RxPrimitiveMake\make(@(RxLookProbe\probe), config)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx | 17 | if | `value` | `if: value < 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx | 19 | return | `value` | `return: value` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx | 26 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx | 28 | if | `info` | `if: info\elementBits != 8` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx | 29 | throw | `PatternEncoding` | `throw: PatternEncoding()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx | 30 | if | `profile` | `if: profile != 0 && profile != 1` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx | 31 | throw | `PatternArgument` | `throw: PatternArgument()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx | 40 | int | `byteAt` | `int: byteAt := 0, used := 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx | 41 | while | `byteAt` | `while: byteAt < length(source)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx | 48 | if | `profile` | `if: profile = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx | 49 | if | `first` | `if: first < 128` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx | 52 | if | `first` | `if: first >= 194 && first <= 223` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx | 57 | if | `first` | `if: first >= 224 && first <= 239` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx | 62 | if | `first` | `if: first >= 240 && first <= 244` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx | 67 | throw | `PatternEncoding` | `throw: PatternEncoding()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx | 69 | if | `width` | `if: width > length(source) - byteAt` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx | 70 | throw | `PatternEncoding` | `throw: PatternEncoding()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx | 72 | while | `tail` | `while: tail < width` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx | 74 | if | `nextByte` | `if: nextByte < 128 \\|\\| nextByte > 191` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx | 75 | throw | `PatternEncoding` | `throw: PatternEncoding()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx | 78 | if | `code` | `if: code < lower \\|\\| code > 1114111` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx | 79 | throw | `PatternEncoding` | `throw: PatternEncoding()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx | 80 | if | `code` | `if: code >= 55296 && code <= 57343` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx | 81 | throw | `PatternEncoding` | `throw: PatternEncoding()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx | 96 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx | 110 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx | 118 | return | `prepared` | `return: prepared` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx | 124 | return | `RxTextViewMake` | `return: RxTextViewMake\make(source := source, profile := 0)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx | 130 | return | `RxTextViewMake` | `return: RxTextViewMake\make(source := source, profile := 1)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx | 134 | int | `begin` | `int: begin end` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx | 137 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx | 138 | if | `begin` | `if: begin < 0 \\|\\| end < begin \\|\\| end > length(source\units)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx | 139 | throw | `PatternPosition` | `throw: PatternPosition()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx | 23 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx | 27 | return | `view` | `return: view` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx | 40 | return | `source` | `return: source` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx | 46 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx | 48 | return | `value` | `return: value` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx | 55 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx | 58 | return | `prepared` | `return: prepared\units` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx | 72 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx | 74 | return | `RxSourceMake` | `return: RxSourceMake\make(` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx | 85 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx | 87 | return | `RxSourceMake` | `return: RxSourceMake\make(source, text\units, @RxTextDomain, text)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx | 95 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx | 97 | return | `prepare` | `return: prepare(source := source)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx | 103 | return | `value` | `return: value` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx | 110 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx | 113 | throw | `PatternArgument` | `throw: PatternArgument()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx | 114 | return | `FxSeqRead` | `return: FxSeqRead\read(units 0)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx | 118 | int | `begin` | `int: begin end` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx | 121 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx | 122 | return | `FxSeqSlice` | `return: FxSeqSlice\slice(source\units begin end)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx | 126 | int | `begin` | `int: begin end` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx | 129 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx | 131 | if | `begin` | `if: begin < 0 \\|\\| end < begin \\|\\| end > length(text\units)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx | 132 | throw | `PatternPosition` | `throw: PatternPosition()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx | 133 | return | `FxSeqSlice` | `return: FxSeqSlice\slice(text\source, text\byteOffsets[begin], text\byteOffsets[end])` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx | 137 | int | `begin` | `int: begin end` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx | 140 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx | 142 | return | `slice` | `return: slice(source := source, begin := begin, end := end)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx | 148 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx | 156 | int | `begin` | `int: begin end` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx | 158 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx | 171 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx | 175 | return | `result` | `return: result` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx | 181 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx | 183 | if | `shape` | `if: shape\explicitArity != 1 \\|\\| shape\hasResult = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx | 187 | return | `result` | `return: result` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx | 194 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx | 196 | if | `replacement` | `if: replacement\operation != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx | 201 | return | `result` | `return: result` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/values.lmx | 14 | return | `RxPrimitiveOpen` | `return: RxPrimitiveOpen\open(config := @RxReadyEmptyPatternConfig, source := source, position := position, captures := captures)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/values.lmx | 16 | const | `emptyPattern` | `const: emptyPattern :@ RxReadyEmptyPattern\Call\open` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/values.lmx | 29 | return | `RxPrimitiveOpen` | `return: RxPrimitiveOpen\open(config := @RxReadyNeverPatternConfig, source := source, position := position, captures := captures)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/values.lmx | 31 | const | `neverPattern` | `const: neverPattern :@ RxReadyNeverPattern\Call\open` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/values.lmx | 44 | return | `RxPrimitiveOpen` | `return: RxPrimitiveOpen\open(config := @RxReadyAnyElementConfig, source := source, position := position, captures := captures)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/values.lmx | 46 | const | `anyElement` | `const: anyElement :@ RxReadyAnyElement\Call\open` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/values.lmx | 59 | return | `RxPrimitiveOpen` | `return: RxPrimitiveOpen\open(config := @RxReadyLineCharConfig, source := source, position := position, captures := captures)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/values.lmx | 61 | const | `lineChar` | `const: lineChar :@ RxReadyLineChar\Call\open` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/values.lmx | 74 | return | `RxPrimitiveOpen` | `return: RxPrimitiveOpen\open(config := @RxReadyLineBreakConfig, source := source, position := position, captures := captures)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/values.lmx | 76 | const | `lineBreak` | `const: lineBreak :@ RxReadyLineBreak\Call\open` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/values.lmx | 89 | return | `RxPrimitiveOpen` | `return: RxPrimitiveOpen\open(config := @RxReadyStartConfig, source := source, position := position, captures := captures)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/values.lmx | 91 | const | `start` | `const: start :@ RxReadyStart\Call\open` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/values.lmx | 104 | return | `RxPrimitiveOpen` | `return: RxPrimitiveOpen\open(config := @RxReadyEndConfig, source := source, position := position, captures := captures)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/values.lmx | 106 | const | `end` | `const: end :@ RxReadyEnd\Call\open` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/values.lmx | 119 | return | `RxPrimitiveOpen` | `return: RxPrimitiveOpen\open(config := @RxReadyLineStartConfig, source := source, position := position, captures := captures)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/values.lmx | 121 | const | `lineStart` | `const: lineStart :@ RxReadyLineStart\Call\open` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/values.lmx | 134 | return | `RxPrimitiveOpen` | `return: RxPrimitiveOpen\open(config := @RxReadyLineEndConfig, source := source, position := position, captures := captures)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/values.lmx | 136 | const | `lineEnd` | `const: lineEnd :@ RxReadyLineEnd\Call\open` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/values.lmx | 148 | return | `RxPrimitiveOpen` | `return: RxPrimitiveOpen\open(config := @RxReadyAsciiDigitConfig, source := source, position := position, captures := captures)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/values.lmx | 150 | const | `asciiDigit` | `const: asciiDigit :@ RxReadyAsciiDigit\Call\open` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/values.lmx | 162 | return | `RxPrimitiveOpen` | `return: RxPrimitiveOpen\open(config := @RxReadyAsciiLetterConfig, source := source, position := position, captures := captures)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/values.lmx | 164 | const | `asciiLetter` | `const: asciiLetter :@ RxReadyAsciiLetter\Call\open` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/values.lmx | 176 | return | `RxPrimitiveOpen` | `return: RxPrimitiveOpen\open(config := @RxReadyAsciiWordConfig, source := source, position := position, captures := captures)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/values.lmx | 178 | const | `asciiWord` | `const: asciiWord :@ RxReadyAsciiWord\Call\open` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/values.lmx | 190 | return | `RxPrimitiveOpen` | `return: RxPrimitiveOpen\open(config := @RxReadyAsciiSpaceConfig, source := source, position := position, captures := captures)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/values.lmx | 192 | const | `asciiSpace` | `const: asciiSpace :@ RxReadyAsciiSpace\Call\open` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/values.lmx | 204 | return | `RxPrimitiveOpen` | `return: RxPrimitiveOpen\open(config := @RxReadyWordBoundaryConfig, source := source, position := position, captures := captures)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/values.lmx | 206 | const | `wordBoundary` | `const: wordBoundary :@ RxReadyWordBoundary\Call\open` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/support.lmx | 52 | const | `upperBoundAbsent` | `const: upperBoundAbsent :int 1` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/support.lmx | 54 | const | `extendFirst` | `const: extendFirst :int 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/support.lmx | 56 | const | `stopFirst` | `const: stopFirst :int 1` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/support.lmx | 58 | const | `unbounded` | `const: unbounded :@ @RxUnbounded` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/support.lmx | 72 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/support.lmx | 85 | int | `begin` | `int: begin end` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/support.lmx | 94 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/support.lmx | 101 | throws | `copy` | `throws: copy(@(FxThrows\predicate))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/support.lmx | 103 | while | `cursor` | `while: cursor != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/support.lmx | 104 | if | `FxEqualFields` | `if: FxEqualFields\equalFields(cursor\name name) != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/support.lmx | 105 | return | `FxSome` | `return: FxSome\some(value := cursor)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/support.lmx | 107 | return | `FxNone` | `return: FxNone\none()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/support.lmx | 127 | return | `engine` | `return: engine(config := owner\config, source := source, position := position, captures := captures)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/support.lmx | 149 | return | `engine` | `return: engine(state := owner\state)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/support.lmx | 165 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/support.lmx | 174 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/support.lmx | 175 | if | `RxIsPattern` | `if: RxIsPattern\test(value := value) != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/support.lmx | 176 | return | `value` | `return: value` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/support.lmx | 177 | return | `RxLiteral` | `return: RxLiteral\literal(value := value)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/support.lmx | 186 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/support.lmx | 187 | if | `position` | `if: position < 0 \\|\\| position > length(source\units)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/support.lmx | 188 | throw | `PatternPosition` | `throw: PatternPosition()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/support.lmx | 190 | return | `pattern` | `return: pattern(source := source, position := position, captures := captures)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/support.lmx | 194 | int | `begin` | `int: begin end` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/support.lmx | 202 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/support.lmx | 216 | return | `out` | `return: out` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 24 | return | `RxPatternFactory` | `return: RxPatternFactory\make(@(RxPrimitiveOpen\open), config)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 39 | return | `RxCursorFactory` | `return: RxCursorFactory\make(@(RxPrimitiveStep\step), state)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 46 | if | `heldState` | `if: heldState\finished != 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 47 | return | `FxNone` | `return: FxNone\none()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 51 | if | `end` | `if: end < 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 52 | return | `FxNone` | `return: FxNone\none()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 53 | return | `FxSome` | `return: FxSome\some(value := RxCandidateMake\make(end heldState\captures))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 59 | return | `RxPrimitiveMake` | `return: RxPrimitiveMake\make(@(RxLiteralProbe\probe), value)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 68 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 76 | if | `count` | `if: count > length(heldSource\units) - heldPosition` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 78 | if | `FxSequenceDifference` | `if: FxSequenceDifference\find(heldSource\units part 0 heldPosition count) >= 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 80 | return | `heldPosition` | `return: heldPosition + count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 94 | return | `RxPrimitiveMake` | `return: RxPrimitiveMake\make(@(RxClassProbe\probe), config)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 100 | return | `RxClassMake` | `return: RxClassMake\make(values 0)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 102 | return | `RxClassMake` | `return: RxClassMake\make(values 1)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 111 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 118 | if | `heldPosition` | `if: heldPosition = length(heldSource\units)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 122 | if | `found` | `if: found = heldPayload\inverted` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 124 | return | `heldPosition` | `return: heldPosition + 1` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 139 | return | `RxPrimitiveMake` | `return: RxPrimitiveMake\make(@(RxWithinProbe\probe), payload)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 148 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 156 | if | `FxValueOrder` | `if: FxValueOrder\compare(first last heldPayload\order) > 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 157 | throw | `PatternArgument` | `throw: PatternArgument()` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 158 | if | `heldPosition` | `if: heldPosition = length(heldSource\units)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 161 | if | `FxValueOrder` | `if: FxValueOrder\compare(item first heldPayload\order) < 0 \\|\\| FxValueOrder\compare(item last heldPayload\order) > 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 163 | return | `heldPosition` | `return: heldPosition + 1` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 172 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 173 | return | `RxPrimitiveMake` | `return: RxPrimitiveMake\make(` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 185 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 189 | if | `heldPosition` | `if: heldPosition = length(heldSource\units)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 194 | if | `FxSeqPredicate` | `if: FxSeqPredicate\truth(accepted) = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 196 | return | `heldPosition` | `return: heldPosition + 1` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 202 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 203 | return | `RxPrimitiveMake` | `return: RxPrimitiveMake\make(@(RxBoundaryProbe\probe), FxUnaryPredicate\check(predicate))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 212 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 216 | int | `before` | `int: before := 0, after := 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 217 | if | `heldPosition` | `if: heldPosition > 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 219 | if | `heldPosition` | `if: heldPosition < length(heldSource\units)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 221 | if | `before` | `if: before != after` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 222 | return | `heldPosition` | `return: heldPosition` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 235 | return | `RxPrimitiveMake` | `return: RxPrimitiveMake\make(@(RxSameAsProbe\probe), payload)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 244 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 246 | if | `found` | `if: found\present = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 250 | if | `count` | `if: count > length(source\units) - position` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 252 | if | `FxSequenceDifference` | `if: FxSequenceDifference\find(source\units source\units 0 position count capture\begin) >= 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 254 | return | `position` | `return: position + count` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 263 | return | `position` | `return: position` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 281 | if | `position` | `if: position < length(source\units)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 282 | return | `position` | `return: position + 1` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 293 | if | `position` | `if: position = length(source\units)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 298 | return | `position` | `return: position + 1` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 308 | if | `position` | `if: position = length(source\units)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 312 | if | `position` | `if: position + 1 < length(source\units)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 313 | if | `source` | `if: source\units[position + 1] = 10` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 314 | return | `position` | `return: position + 2` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 316 | return | `position` | `return: position + 1` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 318 | if | `position` | `if: position > 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 319 | if | `source` | `if: source\units[position - 1] = 13` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 322 | return | `position` | `return: position + 1` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 332 | if | `position` | `if: position = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 333 | return | `position` | `return: position` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 343 | if | `position` | `if: position = length(source\units)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 344 | return | `position` | `return: position` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 355 | if | `position` | `if: position = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 356 | return | `position` | `return: position` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 358 | if | `before` | `if: before = 10` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 359 | return | `position` | `return: position` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 360 | if | `before` | `if: before = 13` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 361 | if | `position` | `if: position = length(source\units)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 362 | return | `position` | `return: position` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 363 | if | `source` | `if: source\units[position] != 10` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 364 | return | `position` | `return: position` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 376 | if | `position` | `if: position = length(source\units)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 377 | return | `position` | `return: position` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 379 | if | `after` | `if: after = 13` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 380 | return | `position` | `return: position` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 381 | if | `after` | `if: after = 10` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 382 | if | `position` | `if: position = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 383 | return | `position` | `return: position` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 384 | if | `source` | `if: source\units[position - 1] != 13` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 385 | return | `position` | `return: position` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 405 | return | `RxAsciiLetter` | `return: RxAsciiLetter\test(unit) \\|\\| RxAsciiDigit\test(unit) \\|\\| unit = 95` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 418 | return | `RxPrimitiveMake` | `return: RxPrimitiveMake\make(@(RxElementProbe\probe), value)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 427 | throws | `copy` | `throws: copy(@(FxThrows\pattern))` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 431 | if | `heldPosition` | `if: heldPosition = length(heldSource\units)` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 433 | if | `FxValueSame` | `if: FxValueSame\test(FxSeqRead\read(heldSource\units heldPosition), heldPayload) = 0` |
| docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx | 435 | return | `heldPosition` | `return: heldPosition + 1` |
