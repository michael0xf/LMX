# CONTEXT-CHAIN-20261223 against the author's sentences: the open point is not answered in so many words; one refusal goes against :3578 (mac-sonnet, 23 December 2026)

**B** = a fenced quote of his in `LMX_blog/`. **H** = `html/LMX_semantics.en.md` (lines at HEAD after the pull of today).
**R** = a quote of his in the journal **removed on 2 December** by his request as outdated
(`git show 3324c44b8^:LMX_blog/<file>`); it uses the word `dynamic`, not `context`.

About H: it is not verbatim speech of his. «caller's available namespace» (:3493) first appears in commit dd9d407fa
(«html», 3 December), the `context` wording in 57d36ea7a (Codex, 13 December). I found no quote of his with these words.

## The open point: only the places of the caller's activation?

No sentence says «activation» or says whether the caller's lexical graph places are in or out. The nearest:
- H:3493 «A namespace is the set of places available to an execution; it is not a second copy of the source graph.»
- H:3572 «the nearest available current caller place has priority, followed by available inherited caller context, then the lexical source.»
- H:3540 «A value in an already reached place of the active lexical DATA or CODE owner needs no `context` modifier. A value from another caller namespace requires `context` on the receiving declaration.»
- R 2026-11-17.md:269 «Динамическое связывание это когда вызываемый видит поля вызвающего вместо полей своего node. Но лексическое связывание у нас тоже есть, поэтому лексические поля никак не скрыть»
- R 2026-11-17.md:277 «динамическое связывание относится к той части скрытых аргументов которые подставляет вызывающий как свои поля которые ожидал вызываемый без явного их перечисления в своем data и без node»
- R 2026-11-08.md:43 «Под "namespace" транслятора и интерпретатора я подразумевал служебные таблицы обхода. Их делайте как хотите. Имя узнаётся из таблицы адрес->name.»

## Verdicts

| Sentence of the page | Verdict |
| --- | --- |
| 1-10 «The sentences that decide» | grounded in H; no B among them. Lines: :3546→3547, :3589→3590 |
| Own place: DATA = input, CODE = local, filled by value | grounded H:3502, :3538 |
| External place: reads, writes, `@x` go to the selected place | grounded H:3547, :3506 |
| Closure of needs where every direct call is known (D) | grounded as an optimization: B 2026-12-13-closed-calls.md:7 «если вы сможете доказать что других вызовов быть не может -- можно и собирать в целях оптимизации,  в других целях пока не надо закладывать потмоу что ихсодная моя идея -- все возможные не собрать»; H:3578 |
| Hidden formal; value and presence mark, or an address (D) | mine in its layout. Hidden arguments are his: R 2026-11-02.md:9 «у нас даже из области видимости (динам и лекс) переменные становятся локальными и мы их передаем скрытыми аргументами» |
| Order at a call: own activation, own hidden formal, «absent» (D) | mine; agrees with H:3572, :3576 |
| «A root … hands «absent»» (D) | mine, no quote. I found no exception for a root in H 17.3 |
| External place: `handed ? handed : lexical source` | grounded H:3572, :3574 |
| Own place with a declared value never takes from the caller | grounded H:3538 «With `context: x :int 7`, the own default takes priority; an explicit actual can replace it.» |
| Write to a non-`context` source is refused, no search farther | grounded H:3564. «at translation, naming both declarations» is mine |
| The mask and its third state | mine (implementation) |
| Call through a reference, taken address, Thread entry: refused (D) | mine. As a rule of the language it **contradicts** H:3578 «Without that proof, ordinary binding applies.» The page words it «not written yet» |
| Interpreter: caller's activation, chain, lexical source; kept in the frame; failure at use | grounded H:3572, :3580 |
| Open point, narrower reading (D) | mine; see above |

## The «contradiction» (ordinary binding against :1448 «no runtime name lookup»)

I found no sentence of his about a call whose callee is unknown. Neighbouring: R 2026-11-02.md:9 above, and
R 2026-11-15.md:12 «При трансляции Си-сигнатуры собираются из реальных вызовов, а не из полного описания аргументов функции, при этом сигнатура без тела code описывает именно такой вот вызов, а не какую-то конкретную полную fn-sub.»

## Older sentences against the external write (removed journal, listed so you know of them)

R 2026-11-11.md:151 «динамическое связывание тоже не даёт права менять источник (и для лексического это так --локальную копию можно менять в обоих случаях)».
R 2026-11-15.md:101 «… такое же универсальное правило у нас кстати для лексического и динамического связывания -- поля не меняются» (cut at the start).
H:3504 allows the write when the source declaration has `context` too. I found no B for that permission.
