# Сборка в конце хода и scratch: что написано (пункт 58, для fable_pc)

Только поиск. Файлы не менялись. Цитаты короткие, номера строк — по текущему main.

## Ответ коротко
- Книга требует сборку на **конце каждого хода** (не после каждого возврата): `html/LMX_semantics.en.md:3119` и `html/LMX_semantics.ru.md:3120`.
- Книга говорит «eventually» для освобождения остатка Message (`html/LMX_semantics.en.md:3121`): срок не задан.
- Фразы «nothing freed stays with the process» в репозитории нет (поиск по `docs/`, `html/`, `LMX_blog/`, `work_plan.md`). В `html/LMX_semantics*` нет и якоря `#memory-limits`; якорь `memory-limits` есть в `docs/DECISIONS.md:494`, и он о пределе памяти процесса, не о сборке.

## 1. Семантика (книга)
| файл:строка | цитата |
|---|---|
| `html/LMX_semantics.en.md:3119` | «At the end of each turn, its outcome is determined first. … completed input and temporary roots are then released, followed by collection of the owner's arena.» |
| `html/LMX_semantics.en.md:3119` | «An ordinary return, loop transfer, retry or caught failure does not trigger separate collection.» |
| `html/LMX_semantics.en.md:3121` | «Destroying the Message eventually releases its remaining storage.» |
| `html/LMX_semantics.ru.md:3120` | «В конце каждого хода сначала определяется его исход.» (тот же порядок, что и в en) |
| `html/LMX_semantics.en.md:3174` | «Outgoing letters remain staged during a turn.» (про письма, не про сборку) |

## 2. docs/DECISIONS.md
| строка | цитата |
|---|---|
| `:1205–1208` (якорь `local-storage-is-collected`) | «Память под возвращаемое локальное значение выделяется сама; освобождает её сборщик по достижимости. **Правило.** Сборщик арены запускается на каждом `endturn` своего Thread.» (с 20 декабря 2026) |
| `:494` (якорь `memory-limits`) | «Пределы памяти, по которым проверяется каждый выпуск» — пределы процесса (25 МБ полный Commander), не сборка |
| `:972` | «Полное сохранение — на `endturn`» (про сохранение, не про сборку) |

## 3. Реализация (`docs/spec/kernel-implementation.en.md`, ru — то же)
| строка | цитата |
|---|---|
| `:379` (ru :368) | «The collector of an arena runs at every `endturn` of the L3 Thread that owns it» |
| `:379–381` | GC идёт по достижимости от живого графа, состояния Message/Thread, почты и живых корней выполнения |
| `:398` | «owning scratch storage is rewound or freed; scratch words are not assumed to be graph edges.» |
| `:1170` | «At the turn boundary the collector of the arena runs (§2.4).» |
| `:939` | «Neither phase introduces blanket rechecking after every primitive write or graph mutation.» (не про сборку, но про частоту проверок) |

## 4. Слова автора и план
- `LMX_blog/2026-12-20-returned-local-storage.md:12`: «в арене на endturn в любом случае должен запускаться сборщик мусора, а как иначе? Граф у вас есть -- все для сборщика есть».
- `LMX_blog/2026-12-20-returned-local-storage.md:19` (пересказ автора): «Сборщик мусора арены запускается на каждом `endturn` её L3 Thread.»
- `work_plan.md:243–246`: «Возврат адреса локального места или результата выражения: память даёт язык через одну дверь арены … Дверь строится вместе с `endturn` и сборщиком.»

## 5. Требует ли книга сборку после КАЖДОГО хода
Да, по тексту: `html/LMX_semantics.en.md:3119` и `docs/spec/kernel-implementation.en.md:379` говорят «at the end of each turn» / «at every endturn». Но **срок** не задан: книга не говорит, что сборка обязана пройти сразу, и не даёт порога (сколько ходов, сколько памяти). Не указано, что делать, если ход не заканчивается `endturn` (ход без завершения). Это записано как «неясно» — решение fable_pc.
