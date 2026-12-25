# Каталог функций ядра

[Пакет `mcp` в базовых операторах](../../../html/operators/basic.ru.md#mcp-api) связывает разбор сообщения, обращение к приложению и выдачу графа. [Методы пакета](../../../lmx-dev/libraries/mcp/mcp.lm2) собраны на L2 из действующих операций ядра. В описи примитивов их отдельно не учитывают.

**Редакция 2026-11-27:** [единый тензорный договор](../../spec/TENSOR_EXPRESSIONS.md) разделяет обычные поэлементные операции, матричные/индексные `[op …]`, `:=` и присваивание срезу с транслированием `.:`. Depth 0 означает максимум, положительное N — N внешних осей без повторного автоматического Map; rank остаётся числом осей Array. Каталог C-функций — источник будущих адаптеров, наличие записи не подтверждает их подключение. Production-интеграция новых профилей — **NOT_RUN**.

Исходная опись — [inventory.lmx](inventory.lmx); [JSON-проекция](inventory.json) удобна для инструментария и не вводит JSON в runtime языка.

`declaredInputs` сохраняет объявления в порядке DATA. В `computedTypeInputs` входят объявления с вычисляемым типом. Например, вызов `identity(arg)` автоматически получает тип в `T :lmx`; вход `arg :T` и результат `return: T` используют этот тип. Вызов сразу возвращает `arg`. Формы `arg :T` и `arg :type(sample)` сохраняют обычное лексическое связывание.

В `context: value :T` тип задаётся через `T :lmx`. Пометка `context` разрешает получить значение по имени у вызывающего. Для записи прямо во внешнее место нужны та же пометка у источника и обычные права записи. Собственный формал меняется в текущем кадре.

В исходном каноническом каталоге **216 имён и 228 семантических вариантов**. Предложенная группировка сохраняет все тела, роли аргументов, сигнатуры и declared failures. Самосборщик не использовался как замена действующей спецификации.

| Пакет | Канонических имён в пакете |
|---|---:|
| `call` | 36 |
| `graph` | 26 |
| `math` | 15 |
| `maybe` | 10 |
| `message` | 1 |
| `pattern` | 41 |
| `result` | 8 |
| `seq` | 70 |
| `text` | 15 |

Сумма по пакетам может превышать число имён в каталоге. Например, `bind` встречается в нескольких пакетах, поскольку для разных типов данных у него разные реализации.

[publication.lmx](publication.lmx) содержит ссылки на исходные CODE-occurrences и operand-формы. Он требует штатной публикации семейств из [PUBLICATION_CONTRACT](../../spec/patterns/LMX_Fn_Receivers/PUBLICATION_CONTRACT.md), не вызывает тела и не меняет их `parent`.

Отдельные реестры:

- [values.lmx](values.lmx) содержит значения, требования и именованные исходы (всего 24). В число функций они не входят.
- [kernel_bridges.lmx](kernel_bridges.lmx): 20 требуемых внутренних интерфейсов ядра; объявления не считаются реализованными C-функциями.
- [system_receivers.lmx](system_receivers.lmx): системные и базовые языковые receiver-контракты, сохраняющие текущие роли.
- [language_forms.lmx](language_forms.lmx): полная матрица классов ресиверов/операндов из OPERATION_FORMS; управляющие формы и объявления не превращены в обычные VALUE-callables.
- [profile_roles.lmx](profile_roles.lmx) описывает математические, тензорные, криптографические и отладочные операции за пределами основного каталога. Для них можно задать назначение до выбора точного имени и ABI.
- [selfbuild_index.lmx](selfbuild_index.lmx): структурные L2-сигнатуры `::` внутренних операций selfbuild с исходными путями и номерами строк. Тела не объявляются; prefix-типы актуальны, C ABI и исполнение требуют отдельной проверки. Это не дополнительный публичный L3 API.

## Карта операций

| Путь | Семейство | Сигнатура | Исходное тело |
|---|---|---|---|
| `graph.types` | `default` | `types(source)` | [RxTypes\types](../../../docs/spec/patterns/LMX_Fn_Receivers/src/reflection.lmx), строка 24 |
| `graph.names` | `default` | `names(source)` | [RxNames\names](../../../docs/spec/patterns/LMX_Fn_Receivers/src/reflection_bridges.lmx), строка 20 |
| `graph.signature` | `default` | `signature(operation)` | [RxSignature\signature](../../../docs/spec/patterns/LMX_Fn_Receivers/src/reflection_bridges.lmx), строка 8 |
| `call.->` | `default` | ``->`(inputTypes..., resultType)` | [FxToTokens\`->`](../../../docs/spec/patterns/LMX_Fn_Receivers/src/fn_operand.lmx), строка 30 |
| `call.curry` | `default` | `curry(operation)` | [FxLambda\lambda](../../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx), строка 337 |
| `call.apply` | `default` | `apply(operation args)` | [FxApply\apply](../../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_runtime.lmx), строка 62 |
| `call.partial` | `default` | `partial(operation prefix)` | [FxPartial\partial](../../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx), строка 263 |
| `call.uncurry` | `default` | `uncurry(operation contract failures)` | [FxUncurry\uncurry](../../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx), строка 410 |
| `call.flip` | `default` | `flip(operation)` | [FxFlip\flip](../../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx), строка 345 |
| `call.compose` | `default` | `compose(outer inner)` | [FxCompose\compose](../../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx), строка 23 |
| `call.identity` | `default` | `identity(arg)` | [FxIdentity\identity](../../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx), строка 42 |
| `seq.map` | `default` | `map(items transform)` | [FxMap\map](../../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx), строка 63 |
| `seq.filter` | `default` | `filter(items accepts)` | [FxFilter\filter](../../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx), строка 73 |
| `seq.foldl` | `default` | `foldl(items seed step)` | [FxFold\fold](../../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx), строка 99 |
| `seq.zip` | `default` | `zip(first second)` | [FxZip\zip](../../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx), строка 122 |
| `seq.zipWith` | `default` | `zipWith(first second combine)` | [FxZipWith\zipWith](../../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx), строка 142 |
| `seq.scanl` | `default` | `scanl(items seed step)` | [FxScan\scan](../../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx), строка 152 |
| `maybe.bind` | `Maybe` | `bind(input next)` | [FxBind\bind](../../../docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx), строка 28 |
| `result.bind` | `Result` | `bind(input next)` | [FxBindResult\bind](../../../docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx), строка 65 |
| `seq.bind` | `Array` | `bind(input next)` | [FxListBind\bind](../../../docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx), строка 91 |
| `seq.traverse` | `default` | `traverse(items next)` | [FxTraverse\traverse](../../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx), строка 176 |
| `call.memoize` | `default` | `memoize(operation, sameKey=0)` | [FxMemo\memo](../../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx), строка 114 |
| `call.fix` | `default` | `fix(operation)` | [FxFix\fix](../../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx), строка 147 |
| `graph.select` | `default` | `select(source indices)` | [RxSelect\select](../../../docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx), строка 8 |
| `graph.omit` | `default` | `omit(source indices)` | [RxOmit\omit](../../../docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx), строка 15 |
| `graph.rename` | `default` | `rename(source indices labels)` | [RxRename\rename](../../../docs/spec/patterns/LMX_Fn_Receivers/src/reflection_bridges.lmx), строка 31 |
| `graph.reorder` | `default` | `reorder(source permutation)` | [RxReorder\reorder](../../../docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx), строка 22 |
| `graph.project` | `default` | `project(source indices)` | [RxProject\project](../../../docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx), строка 29 |
| `graph.defaults` | `default` | `defaults(source fallback)` | [RxDefaults\defaults](../../../docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx), строка 39 |
| `graph.diff` | `default` | `diff(before after)` | [RxDiff\diff](../../../docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx), строка 71 |
| `graph.patch` | `default` | `patch(source change)` | [RxPatch\patch](../../../docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx), строка 118 |
| `graph.bindFields` | `default` | `bindFields(operation bindings)` | [RxBindFields\bindFields](../../../docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx), строка 202 |
| `graph.derive` | `default` | `derive(base extension)` | [RxDerive\derive](../../../docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx), строка 49 |
| `seq.transpose` | `default` | `transpose(rows)` | [FxTranspose\transpose](../../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx), строка 202 |
| `seq.groupBy` | `default` | `groupBy(items, keyOf=0, sameKey=0)` | [FxGroupBy\groupBy](../../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx), строка 243 |
| `call.lazy` | `default` | `lazy(operation)` | [FxLazy\lazy](../../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx), строка 53 |
| `call.force` | `default` | `force(thunk)` | [FxForce\force](../../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx), строка 63 |
| `call.once` | `default` | `once(operation)` | [FxOnce\once](../../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx), строка 39 |
| `call.repeat` | `default` | `repeat(operation, count, args=())` | [FxRepeat\repeat](../../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx), строка 72 |
| `call.runUntil` | `default` | `runUntil(step finished initial)` | [FxUntil\runUntil](../../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx), строка 91 |
| `call.retryCall` | `default` | `retryCall(operation, attempts, args=())` | [FxRetry\retryCall](../../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx), строка 112 |
| `call.bracket` | `default` | `bracket(acquire, release, action, arguments=())` | [FxAround\around](../../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx), строка 149 |
| `call.recover` | `default` | `recover(operation handler)` | [FxRecover\recover](../../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx), строка 192 |
| `call.adapter` | `default` | `adapter(operation before after contract)` | [FxAdapter\adapter](../../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx), строка 193 |
| `call.permute` | `default` | `permute(operation permutation)` | [FxPermute\permute](../../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx), строка 59 |
| `call.overload` | `default` | `overload(candidates accepts contract)` | [FxOverload\overload](../../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx), строка 326 |
| `call.predicate` | `default` | `predicate(operation)` | [FxPredicate\predicate](../../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx), строка 224 |
| `call.guard` | `default` | `guard(operation accepts)` | [FxGuard\guard](../../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx), строка 289 |
| `call.trace` | `default` | `trace(operation sink)` | [FxTrace\trace](../../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx), строка 252 |
| `call.contract` | `default` | `contract(operation pre post)` | [FxContract\contract](../../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx), строка 268 |
| `graph.composeData` | `default` | `composeData(code overlay)` | [RxComposeData\composeData](../../../docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx), строка 185 |
| `call.record` | `default` | `record(left)` | [FxRecordOperands\record](../../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx), строка 44 |
| `maybe.some` | `default` | `some(value)` | [FxSome\some](../../../docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx), строка 13 |
| `maybe.none` | `default` | `none()` | [FxNone\none](../../../docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx), строка 21 |
| `result.ok` | `default` | `ok(value)` | [FxOk\ok](../../../docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx), строка 47 |
| `result.err` | `default` | `err(reason)` | [FxErr\err](../../../docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx), строка 56 |
| `seq.list` | `default` | `list(values)` | [FxList\list](../../../docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx), строка 83 |
| `call.done` | `default` | `done(value)` | [FxDone\done](../../../docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx), строка 110 |
| `call.more` | `default` | `more(thunk)` | [FxMore\more](../../../docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx), строка 119 |
| `call.trampoline` | `default` | `trampoline(current)` | [FxTrampoline\trampoline](../../../docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx), строка 131 |
| `seq.range` | `default` | `range(start, stop, step=1) / range(start stop step profile)` | [FxSeqRange\range](../../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx), строка 7 |
| `seq.range` | `profile` | `range(start, stop, step=1) / range(start stop step profile)` | [FxProfileRange\range](../../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx), строка 13 |
| `seq.slice` | `default` | `slice(source begin end)` | [FxSeqSlice\slice](../../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx), строка 47 |
| `seq.reverse` | `default` | `reverse(source)` | [FxSeqReverse\reverse](../../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx), строка 63 |
| `seq.concat` | `default` | `concat(parts)` | [FxSeqConcat\concat](../../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx), строка 78 |
| `seq.compress` | `default` | `compress(source mask)` | [FxSeqCompress\compress](../../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx), строка 122 |
| `seq.any` | `default` | `any(items accepts)` | [FxSeqAny\any](../../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx), строка 153 |
| `seq.all` | `default` | `all(items accepts)` | [FxSeqAll\all](../../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx), строка 174 |
| `seq.index` | `default` | `index(items accepts)` | [FxSeqIndex\index](../../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx), строка 195 |
| `seq.count` | `default` | `count(items accepts)` | [FxSeqCount\count](../../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx), строка 216 |
| `seq.replaceRange` | `default` | `replaceRange(target begin end values)` | [FxSeqReplaceRange\replaceRange](../../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx), строка 12 |
| `seq.splice` | `default` | `splice(target begin end values)` | [FxSeqSplice\splice](../../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx), строка 75 |
| `seq.append` | `default` | `append(target values)` | [FxSeqAppend\append](../../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx), строка 90 |
| `seq.insert` | `default` | `insert(target position values)` | [FxSeqInsert\insert](../../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx), строка 101 |
| `seq.deleteAt` | `default` | `deleteAt(target begin end)` | [FxSeqDeleteAt\deleteAt](../../../docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx), строка 109 |
| `pattern.literal` | `default` | `literal(value)` | [RxLiteral\literal](../../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx), строка 58 |
| `pattern.oneOf` | `default` | `oneOf(values)` | [RxMembers\oneOf](../../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx), строка 99 |
| `pattern.noneOf` | `default` | `noneOf(values)` | [RxMembers\noneOf](../../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx), строка 101 |
| `pattern.within` | `default` | `within(first, last, order=0)` | [RxWithin\within](../../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx), строка 134 |
| `pattern.satisfy` | `default` | `satisfy(predicate)` | [RxSatisfy\satisfy](../../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx), строка 171 |
| `pattern.boundaryOf` | `default` | `boundaryOf(predicate)` | [RxBoundaryOf\boundaryOf](../../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx), строка 201 |
| `pattern.sameAs` | `default` | `sameAs(name)` | [RxSameAs\sameAs](../../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx), строка 231 |
| `pattern.then` | `Pattern` | `then(patterns...)` | [RxSequence\then](../../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx), строка 30 |
| `pattern.choice` | `default` | `choice(patterns)` | [RxChoice\choice](../../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx), строка 42 |
| `pattern.repeated` | `default` | `repeated(pattern, minimum=0, maximum=unbounded, order=extendFirst)` | [RxRepeated\repeated](../../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx), строка 162 |
| `pattern.atomic` | `default` | `atomic(pattern)` | [RxAtomic\atomic](../../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx), строка 260 |
| `pattern.capture` | `default` | `capture(name pattern)` | [RxCapture\capture](../../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx), строка 300 |
| `pattern.ahead` | `default` | `ahead(pattern)` | [RxAhead\ahead](../../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx), строка 387 |
| `pattern.notAhead` | `default` | `notAhead(pattern)` | [RxNotAhead\notAhead](../../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx), строка 398 |
| `pattern.behind` | `default` | `behind(pattern)` | [RxBehind\behind](../../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx), строка 409 |
| `pattern.notBehind` | `default` | `notBehind(pattern)` | [RxNotBehind\notBehind](../../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/combinators.lmx), строка 420 |
| `pattern.utf8Text` | `default` | `utf8Text(source)` | [RxUtf8Text\utf8Text](../../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx), строка 123 |
| `pattern.byteText` | `default` | `byteText(source)` | [RxByteText\byteText](../../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/text.lmx), строка 129 |
| `pattern.matchAt` | `default` | `matchAt(source pattern position)` | [RxMatchAt\matchAt](../../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx), строка 36 |
| `pattern.wholeMatch` | `default` | `wholeMatch(source pattern)` | [RxWholeMatch\wholeMatch](../../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx), строка 46 |
| `pattern.find` | `default` | `find(source pattern)` | [RxFind\find](../../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx), строка 103 |
| `pattern.eachMatch` | `default` | `eachMatch(source pattern)` | [RxEachMatch\eachMatch](../../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx), строка 127 |
| `pattern.contains` | `default` | `contains(source pattern)` | [RxContains\contains](../../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx), строка 141 |
| `pattern.hasPrefix` | `default` | `hasPrefix(source pattern)` | [RxHasPrefix\hasPrefix](../../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx), строка 149 |
| `pattern.hasSuffix` | `default` | `hasSuffix(source pattern)` | [RxHasSuffix\hasSuffix](../../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx), строка 157 |
| `pattern.matches` | `default` | `matches(source pattern)` | [RxMatches\matches](../../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx), строка 177 |
| `pattern.matchedSpan` | `default` | `matchedSpan(result)` | [RxMatchedSpan\matchedSpan](../../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx), строка 185 |
| `pattern.matchedValue` | `default` | `matchedValue(result)` | [RxMatchedValue\matchedValue](../../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx), строка 191 |
| `pattern.captureSpans` | `default` | `captureSpans(result name)` | [RxCaptureSpans\captureSpans](../../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx), строка 198 |
| `pattern.lastCapture` | `default` | `lastCapture(result name)` | [RxLastCapture\lastCapture](../../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx), строка 219 |
| `pattern.captureValue` | `default` | `captureValue(result name)` | [RxCaptureValue\captureValue](../../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx), строка 230 |
| `pattern.captureValues` | `default` | `captureValues(result name)` | [RxCaptureValues\captureValues](../../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx), строка 243 |
| `pattern.replaceFirst` | `default` | `replaceFirst(source pattern replacement)` | [RxReplaceFirst\replaceFirst](../../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx), строка 260 |
| `pattern.replace` | `default` | `replace(source pattern replacement)` | [RxReplace\replace](../../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx), строка 283 |
| `pattern.split` | `default` | `split(source pattern)` | [RxSplit\split](../../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operations.lmx), строка 308 |
| `pattern.times` | `default` | `times(left right)` | [RxRepeatOperands\times](../../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operands.lmx), строка 16 |
| `pattern.atLeast` | `default` | `atLeast(left right)` | [RxRepeatOperands\atLeast](../../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operands.lmx), строка 20 |
| `pattern.atMost` | `default` | `atMost(left right)` | [RxRepeatOperands\atMost](../../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operands.lmx), строка 24 |
| `pattern.optional` | `default` | `optional(left)` | [RxOptionalOperand\optional](../../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/operands.lmx), строка 34 |
| `seq.findFirst` | `default` | `findFirst(items accepts)` | [FxFindFirst\findFirst](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx), строка 8 |
| `call.allOf` | `default` | `allOf(predicates, contract=0)` | [FxAllOf\allOf](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx), строка 80 |
| `graph.equalFields` | `default` | `equalFields(first, second, same=0)` | [FxEqualFields\equalFields](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx), строка 33 |
| `message.retryPost` | `default` | `retryPost(request retryOn attempts delay firstDelay maxDelay timeoutMs complete)` | [FxRetryPost\retryPost](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx), строка 333 |
| `call.between` | `default` | `between(left right)` | [FxBetween\between](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonExamples.lmx), строка 10 |
| `call.iterateUntilStop` | `default` | `iterateUntilStop(iteration body)` | [FxIterateUntilStop\iterateUntilStop](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonExamples.lmx), строка 25 |
| `seq.sort` | `default` | `sort(items compare)` | [FxSort\sort](../../../docs/spec/patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx), строка 14 |
| `seq.unique` | `default` | `unique(items, same=0)` | [FxUnique\unique](../../../docs/spec/patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx), строка 76 |
| `seq.take` | `default` | `take(items count)` | [FxStdCut\take](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx), строка 35 |
| `seq.drop` | `default` | `drop(items count)` | [FxStdCut\drop](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx), строка 38 |
| `seq.splitAt` | `default` | `splitAt(items count)` | [FxStdCut\splitAt](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx), строка 41 |
| `seq.takeWhile` | `default` | `takeWhile(items accepts)` | [FxStdPrefix\takeWhile](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx), строка 69 |
| `seq.dropWhile` | `default` | `dropWhile(items accepts)` | [FxStdPrefix\dropWhile](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx), строка 73 |
| `seq.span` | `default` | `span(items accepts)` | [FxStdPrefix\span](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx), строка 77 |
| `seq.partition` | `default` | `partition(items accepts)` | [FxStdPartition\partition](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx), строка 85 |
| `seq.enumerate` | `default` | `enumerate(items, start=0)` | [FxStdEnumerate\enumerate](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx), строка 110 |
| `seq.windows` | `default` | `windows(items, width=2, step=1, partial=0)` | [FxStdWindows\windows](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx), строка 135 |
| `seq.chunks` | `default` | `chunks(items, size, strict=0)` | [FxStdChunks\chunks](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx), строка 159 |
| `seq.intersperse` | `default` | `intersperse(items separatorRecord)` | [FxStdIntersperse\intersperse](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx), строка 171 |
| `seq.join` | `Array` | `join(parts separator)` | [FxStdJoin\join](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx), строка 196 |
| `text.join` | `text` | `join(parts separator)` | [FxTextJoin\join](../../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx), строка 84 |
| `seq.unzip` | `default` | `unzip(pairs)` | [FxStdUnzip\unzip](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx), строка 208 |
| `seq.foldr` | `default` | `foldr(items seedRecord step)` | [FxStdRightFold\foldr](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx), строка 227 |
| `seq.scanr` | `default` | `scanr(items seedRecord step)` | [FxStdRightFold\scanr](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx), строка 230 |
| `seq.filterMap` | `default` | `filterMap(items transform)` | [FxStdMaybeMap\filterMap](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx), строка 267 |
| `seq.mapWhile` | `default` | `mapWhile(items transform)` | [FxStdMaybeMap\mapWhile](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx), строка 270 |
| `seq.findMap` | `default` | `findMap(items transform)` | [FxStdMaybeMap\findMap](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx), строка 273 |
| `seq.mapAccumL` | `default` | `mapAccumL(items seedRecord step)` | [FxStdMapAccum\mapAccumL](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx), строка 305 |
| `seq.mapAccumR` | `default` | `mapAccumR(items seedRecord step)` | [FxStdMapAccum\mapAccumR](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx), строка 308 |
| `seq.groupAdjacent` | `default` | `groupAdjacent(items, keyOf=0, sameKey=0)` | [FxStdGroupAdjacent\groupAdjacent](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx), строка 320 |
| `seq.replicate` | `default` | `replicate(valueRecord count)` | [FxStdReplicate\replicate](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx), строка 355 |
| `seq.cycle` | `default` | `cycle(items, count, rejectNegative=0)` | [FxStdCycle\cycle](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx), строка 371 |
| `text.cycle` | `text` | `cycle(items, count, rejectNegative=0)` | [FxTextCycle\cycle](../../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx), строка 92 |
| `seq.starmap` | `default` | `starmap(rows operation)` | [FxStdStarMap\starmap](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx), строка 385 |
| `seq.zipLongest` | `default` | `zipLongest(first second fillRecord)` | [FxStdZipLongest\zipLongest](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx), строка 403 |
| `seq.collect` | `default` | `collect(next, limit=-1)` | [FxStdCollect\collect](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx), строка 429 |
| `seq.includes` | `default` | `includes(items, valueRecord, same=0)` | [FxStdMembership\includes](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx), строка 452 |
| `seq.adjoin` | `default` | `adjoin(items, valueRecord, same=0)` | [FxStdAdjoin\adjoin](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx), строка 459 |
| `seq.union` | `default` | `union(first, second, same=0)` | [FxStdSets\union](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx), строка 486 |
| `seq.intersection` | `default` | `intersection(first, second, same=0)` | [FxStdSets\intersection](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx), строка 489 |
| `seq.difference` | `default` | `difference(first, second, same=0)` | [FxStdSets\difference](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx), строка 492 |
| `seq.symmetricDifference` | `default` | `symmetricDifference(first, second, same=0)` | [FxStdSets\symmetricDifference](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx), строка 495 |
| `seq.isSubset` | `default` | `isSubset(first, second, same=0)` | [FxStdSubset\isSubset](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx), строка 502 |
| `maybe.mapOption` | `default` | `mapOption(input transform)` | [FxMapOption\mapOption](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx), строка 11 |
| `maybe.filterOption` | `default` | `filterOption(input accepts)` | [FxFilterOption\filterOption](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx), строка 22 |
| `maybe.orElse` | `default` | `orElse(input fallback)` | [FxOrElse\orElse](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx), строка 38 |
| `maybe.orElseGet` | `default` | `orElseGet(input fallback)` | [FxOrElseGet\orElseGet](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx), строка 47 |
| `maybe.orElseOption` | `default` | `orElseOption(input fallback)` | [FxOrElseOption\orElseOption](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx), строка 59 |
| `maybe.foldOption` | `default` | `foldOption(input whenEmpty whenPresent)` | [FxFoldOption\foldOption](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx), строка 73 |
| `maybe.flattenOption` | `default` | `flattenOption(input)` | [FxFlattenOption\flattenOption](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx), строка 81 |
| `result.mapResult` | `default` | `mapResult(input transform)` | [FxMapResult\mapResult](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx), строка 91 |
| `result.mapErr` | `default` | `mapErr(input transform)` | [FxMapErr\mapErr](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx), строка 102 |
| `result.orElseResult` | `default` | `orElseResult(input fallback)` | [FxOrElseResult\orElseResult](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx), строка 115 |
| `result.foldResult` | `default` | `foldResult(input onError onSuccess)` | [FxFoldResult\foldResult](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx), строка 127 |
| `result.attempt` | `default` | `attempt(operation, args=())` | [FxAttemptResult\attempt](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx), строка 145 |
| `call.tap` | `default` | `tap(value action)` | [FxTap\tap](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx), строка 158 |
| `seq.findField` | `default` | `findField(source label occurrence)` | [FxFindField\findField](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx), строка 175 |
| `seq.hasField` | `default` | `hasField(source label occurrence)` | [FxHasField\hasField](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx), строка 195 |
| `seq.getField` | `default` | `getField(source label occurrence)` | [FxGetField\getField](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx), строка 203 |
| `graph.assoc` | `default` | `assoc(rows, key, same=0, keyIndex=0)` | [FxAssoc\assoc](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx), строка 56 |
| `graph.pairlis` | `default` | `pairlis(keys, values, tail=())` | [FxPairlis\pairlis](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx), строка 68 |
| `graph.getProperty` | `default` | `getProperty(properties, key, same=0)` | [FxGetProperty\getProperty](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx), строка 79 |
| `graph.setProperty` | `default` | `setProperty(properties, key, value, same=0)` | [FxSetProperty\setProperty](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx), строка 89 |
| `graph.removeProperty` | `default` | `removeProperty(properties, key, same=0)` | [FxRemoveProperty\removeProperty](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx), строка 100 |
| `graph.getProperties` | `default` | `getProperties(properties, indicators, same=0)` | [FxGetProperties\getProperties](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx), строка 116 |
| `graph.asOperand` | `default` | `asOperand(operation template)` | [FxAsOperand\asOperand](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx), строка 276 |
| `graph.mismatch` | `default` | `mismatch(first, second, same=0)` | [FxMismatch\mismatch](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx), строка 173 |
| `graph.searchSequence` | `default` | `searchSequence(items, pattern, same=0, start=0)` | [FxSearchSequence\searchSequence](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx), строка 191 |
| `graph.substitute` | `default` | `substitute(items, oldValue, newValue, same=0)` | [FxSubstitute\substitute](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx), строка 205 |
| `text.indexOf` | `default` | `indexOf(text, part, start=0, same=0)` | [FxIndexOf\indexOf](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx), строка 45 |
| `text.lastIndexOf` | `default` | `lastIndexOf(text, part, start=length(text), same=0)` | [FxLastIndexOf\lastIndexOf](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx), строка 54 |
| `text.compare` | `default` | `compare(first, second, order=0)` | [FxCompare\compare](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx), строка 83 |
| `text.trim` | `default` | `trim(text, chars, predicate=0, same=0) / text profile supplies whitespace` | [FxTrim\trim](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx), строка 146 |
| `text.trim` | `text` | `trim(text, chars, predicate=0, same=0) / text profile supplies whitespace` | [FxTextTrim\trim](../../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx), строка 58 |
| `text.trimStart` | `default` | `trimStart(text, chars, predicate=0, same=0) / text profile supplies whitespace` | [FxTrimStart\trim](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx), строка 152 |
| `text.trimStart` | `text` | `trimStart(text, chars, predicate=0, same=0) / text profile supplies whitespace` | [FxTextTrim\trimStart](../../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx), строка 61 |
| `text.trimEnd` | `default` | `trimEnd(text, chars, predicate=0, same=0) / text profile supplies whitespace` | [FxTrimEnd\trim](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx), строка 158 |
| `text.trimEnd` | `text` | `trimEnd(text, chars, predicate=0, same=0) / text profile supplies whitespace` | [FxTextTrim\trimEnd](../../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx), строка 64 |
| `text.padLeft` | `default` | `padLeft(text width fill) / text profile supplies space` | [FxPadLeft\pad](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx), строка 194 |
| `text.padLeft` | `text` | `padLeft(text width fill) / text profile supplies space` | [FxTextPad\padLeft](../../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx), строка 73 |
| `text.padRight` | `default` | `padRight(text width fill) / text profile supplies space` | [FxPadRight\pad](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx), строка 200 |
| `text.padRight` | `text` | `padRight(text width fill) / text profile supplies space` | [FxTextPad\padRight](../../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx), строка 76 |
| `text.translate` | `default` | `translate(text, from, to, same=0)` | [FxTranslate\translate](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx), строка 207 |
| `text.format` | `default` | `format(value, base=10) / format(value, profile, arguments=())` | [FxFormat\format](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx), строка 269 |
| `seq.format` | `profile` | `format(value, base=10) / format(value, profile, arguments=())` | [FxProfileFormat\format](../../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx), строка 41 |
| `text.parse` | `default` | `parse(text, base=10) / parse(source, profile, arguments=())` | [FxParse\parse](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx), строка 298 |
| `seq.parse` | `profile` | `parse(text, base=10) / parse(source, profile, arguments=())` | [FxProfileParse\parse](../../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx), строка 48 |
| `text.removePrefix` | `default` | `removePrefix(text, affix, same=0)` | [FxRemovePrefix\remove](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx), строка 253 |
| `text.removeSuffix` | `default` | `removeSuffix(text, affix, same=0)` | [FxRemoveSuffix\remove](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx), строка 259 |
| `math.sum` | `default` | `sum(items, initial=record(0))` | [FxSum\sum](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx), строка 27 |
| `math.product` | `default` | `product(items, initial=record(1))` | [FxProduct\product](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx), строка 34 |
| `math.minimum` | `default` | `minimum(items)` | [FxMinimum\minimum](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx), строка 62 |
| `math.maximum` | `default` | `maximum(items)` | [FxMaximum\maximum](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx), строка 70 |
| `math.argMin` | `default` | `argMin(items)` | [FxArgMin\argMin](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx), строка 78 |
| `math.argMax` | `default` | `argMax(items)` | [FxArgMax\argMax](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx), строка 86 |
| `math.extrema` | `default` | `extrema(items)` | [FxExtrema\extrema](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx), строка 94 |
| `math.min` | `default` | `min(first second)` | [FxMin\min](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx), строка 111 |
| `math.max` | `default` | `max(first second)` | [FxMax\max](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx), строка 117 |
| `math.minMax` | `default` | `minMax(first second)` | [FxMinMax\minMax](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx), строка 123 |
| `math.clamp` | `default` | `clamp(value lower upper)` | [FxClamp\clamp](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx), строка 131 |
| `math.sign` | `default` | `sign(value)` | [FxSign\sign](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx), строка 140 |
| `math.gcd` | `default` | `gcd(first second)` | [FxGcd\gcd](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx), строка 148 |
| `math.lcm` | `default` | `lcm(first second)` | [FxLcm\lcm](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx), строка 162 |
| `math.divMod` | `default` | `divMod(dividend divisor)` | [FxDivMod\divMod](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx), строка 174 |
| `graph.type` | `default` | `type(value)` | [FxValueType\type](../../../docs/spec/patterns/LMX_Fn_Receivers/src/operation_forms.lmx), строка 48 |
| `pattern.arrayView` | `default` | `arrayView(items)` | [RxArrayView\arrayView](../../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/source.lmx), строка 22 |
| `pattern.element` | `default` | `element(value)` | [RxElement\element](../../../docs/spec/patterns/LMX_Fn_Receivers/src/regex/primitives.lmx), строка 417 |
| `call.equals` | `default` | `equals(first, second, projection=0, same=0)` | [FxEquals\equals](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx), строка 21 |
| `call.pipe` | `default` | `pipe(value stages)` | [FxPipe\pipe](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx), строка 35 |
| `call.retry` | `default` | `retry(operation, retryOn, limit, delay=0, arguments=())` | [FxRetryValue\retry](../../../docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx), строка 93 |
| `seq.fill` | `default` | `fill(target valueRecord)` | [FxArrayFill\fill](../../../docs/spec/patterns/LMX_Fn_Receivers/src/fill.lmx), строка 4 |
| `seq.lowerBound` | `default` | `lowerBound(items needleRecord less)` | [FxLowerBound\lowerBound](../../../docs/spec/patterns/LMX_Fn_Receivers/src/lowerBound.lmx), строка 4 |
| `seq.last` | `default` | `last(items count)` | [FxSeqLast\last](../../../docs/spec/patterns/LMX_Fn_Receivers/src/last.lmx), строка 5 |
| `seq.mapMany` | `default` | `mapMany(sources transform)` | [FxMapMany\mapMany](../../../docs/spec/patterns/LMX_Fn_Receivers/src/collections.lmx), строка 50 |
