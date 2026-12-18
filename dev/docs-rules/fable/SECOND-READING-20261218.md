# Second reading of Haiku's edits on the interpreter rule (fable_pc, 18 December 2026)

Read: `git diff 3b9b0d68d 2a23147d0`, every changed sentence of the prose in both editions (the generated
`docs/spec/LMX_semantics.*` and the archive manifest follow their sources and were not read apart), against the
author's four sentences and my first check (`CHECK-OLD-RULE-PROPOSALS-20261218.md`). About 220 new sentences;
only the ones below still need a change. The rest is right.

## 1. Lines to change

| # | Place (in the worktree at 2a23147d0) | What is wrong | Wording |
| --- | --- | --- | --- |
| 1 | `docs/spec/BRACKET_SUBPARSER.en.md:191`, `.ru.md:191` | The sentence "Native code also runs without the interpreter." / «Нативный код исполняется и без интерпретатора.» was my explanation to the lead, not text for the document. | Delete that second sentence in both editions; the first stays. |
| 2 | `docs/spec/INTERPRETER_AND_NATIVE.md:257` | «Вызов интерпретируемого вложенного тела через обычную границу вызова внутри одного Thread — отдельный, уже предусмотренный случай.» This is native code calling an interpreted body: the direction that is gone. "Inside one Thread" keeps it alive. | «Вызов интерпретатором нативного метода через обычную границу вызова — другой, уже предусмотренный случай.» |
| 3 | `docs/spec/L2_spec_en.md:639` and `:658`; `docs/spec/L1_spec_en.md:283` and `:302` | Not edited: the heading "Native code, the walker and the bridge" and "the existing native/walker choice". | Heading: "Native code, the interpreter and the bridge". Sentence: "Explicit compilation, the choice of a Thread's mode at `endturn` and the endturn boundary are kept; the absence of a native entry does not start hidden compilation;". |
| 4 | `docs/spec/L2_spec_ru.md:642` and `:660`; `docs/spec/L1_spec_ru.md:276` and `:295` | The Russian twins of row 3, not edited. | Заголовок: «Нативный код, интерпретатор и мост». Фраза: «Явная компиляция, выбор режима Thread на `endturn` и граница endturn сохраняются; отсутствие native-входа не запускает скрытую компиляцию;». |
| 5 | `docs/spec/L2_spec_ru.md:957`, `:968`; `docs/spec/L1_spec_ru.md:76` | «исполнение обходчиком», «условие работы обходчика», «граф для обходчика»: the English twins were changed to "interpreted execution" and "the interpreter" (L2_spec_en 945, 949), the Russian were not. | «интерпретируемое исполнение»; «условие работы интерпретатора: тот исполняет текущий граф…»; «граф для интерпретатора». |
| 6 | `docs/spec/L2_L3_CODING_INSTRUCTION.md:877`, the first cell | The row label is still "Native/walker". | "Native/interpreter". |
| 7 | `provenance/semantics-book.md:4763` (en), `:4306` (ru) | "follows the interpreter timing": the word "native" was removed. The sentence is about when a free name is bound, in both kinds of execution; it chooses no mode. | Restore: "…follows the interpreter and native timing stated in [fallback](#binding-fallback)." / «…следует временному порядку интерпретатора и нативного исполнения, указанному в [прежнем связывании](#binding-fallback).» |
| 8 | `provenance/semantics-book.md:4827` (en), `:4370` (ru) | The two editions say different things, and neither names the native Thread and the interpreter's call together. | "A prepared call in a native Thread uses an applicable variant of its target. In an interpreted Thread the interpreter executes an admitted body or calls that variant." / «Готовый вызов в нативном Thread использует подходящий вариант цели. В интерпретируемом Thread интерпретатор выполняет допустимое тело или вызывает этот вариант.» |
| 9 | `docs/spec/kernel-implementation.ru.md:117` | «между интерпретатором и native-кодом каждого Thread»; the English says "between interpreted and native execution". | «…должны согласовываться между интерпретируемым и нативным исполнением.» |
| 10 | `docs/tasks/threadMessageAPI_migration.en.md:38` | "…no-result, native and interpreted Thread modes." lost "and supported Thread modes" (dedicated or shared), which the Russian kept. | "…no-result, native and interpreted execution, and supported Thread modes." Russian, the same shape: «…no-result, нативное и интерпретируемое исполнение и доступные режимы Thread.» |
| 11 | `provenance/semantics-book.md:3430` (en), `:2839` (ru) | "…as language rules" / «как правила языка» adds words and no meaning. | "Other execution rules remain shared by the interpreter and native code." / «Остальные правила исполнения общие для интерпретатора и native-кода.» |

## 2. The two JSON case rows

`docs/spec/patterns/LMX_Fn_Receivers/tests/uploaded_spec_acceptance.json`, case G04 (lines 1236–1237).

- `"case"`: replace only its first sentence. Old: «Выбранный исполняемый фрагмент не имеет подходящего native entry.»
  New: «В интерпретируемом Thread выбранный исполняемый фрагмент не имеет native entry.» The rest of the string stays
  («Изменить его, заново выбрать из текущего графа и интерпретировать без compile/endturn. Отдельно нарушить
  требование достигнутого приёма.»).
- `"expected"`: no change. «Используется текущий фрагмент; интерпретатор выполняет обычные проверки и сообщает
  нарушение обычным каналом.» is true as it stands.

## 3. Not prose, and not in the list: the fourth direction as a key in test data

Every case of these files still carries the key of the direction that is gone, with the value `NOT_RUN`:

| File | Occurrences of `native_interpreter` |
| --- | --- |
| `docs/spec/patterns/LMX_Fn_Receivers/tests/generic_operations_acceptance.json` | 328 |
| `docs/spec/patterns/LMX_Fn_Receivers/tests/uploaded_spec_acceptance.json` | 184 |
| `docs/spec/patterns/LMX_Fn_Receivers/tests/adapter_acceptance.json` | 32 |
| `docs/spec/patterns/LMX_Fn_Receivers/tests/reentry_cases.json` | 8 |
| `docs/spec/patterns/LMX_Fn_Receivers/tools/rebuild_acceptance.py`, `rebuild_generic_acceptance.py` | 1 each (they write the key) |
| `design/astra/redesign.md` | 1 |

The files are generated by the two tools, so the change is one line in each tool and a rebuild, not 552 hand edits.
It is a change of data, so I name it and leave the decision to the lead.

## 4. One remark of style, optional

`html/LMX_semantics.en.md` and `.ru.md` now carry the same three sentences (W2) at lines 86, 2854 and 3347. They are
right in each place. If the repetition is unwanted, line 86 (§1.2) can keep them and the other two can keep only
their own sentence about the choice with a link to §1.2. No rule requires it.
