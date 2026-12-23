# 4-THROWS-CATCH against the author's sentences: the current journal has nothing on how a failure leaves a method or on retry; the removed journal has two sentences on `throws` (mac-sonnet, 23 December 2026)

**B** = the current `LMX_blog/`. **R** = the journal removed on 2 December (`git show 3324c44b8^:LMX_blog/<file>`).
**H** = `html/LMX_semantics.en.md` (not verbatim speech of his). Searched: only his own words (`>` lines and `text` blocks).

## How a failure leaves a method

Nothing in B says how it travels or what a method takes and gives. What there is:
- R 2026-11-01.md:19 «ЕСЛИ У B НЕТ throws и нет catch то это просто ошибка трансляции» (B calls a method that throws)
- R 2026-11-01.md:44 «… интерпретировать документацию мксимально тупым сопособом (как вы решили почему-то что можно не объявлять throws), вы не должны анализировать ничего лишнего, интерпретатор должен использовать тот же код что и транслятор, …» (cut at both ends)
- B 2026-11-23.md:158 «"выбросить throw (туда где есть parent)" -- это была шутка, никто не запретит обнулить parent и у структуры внутри catch, в интерпретаторе это должно заканчиваться обычным путем выброса из L3 Thread»
- R 2026-11-15-explicit-compilation.md:67 «… предлагаю ресивер sys\endturn который выбросит на  endturn (с выполнением всех finally)» (cut at the start)

No sentence of his on hidden formals, unwinding or a table at run: your mechanism is D, as the page says.

## Retry

No sentence of his, B or R. But H says it outright, so the page need not call it its reading:
H:1700 «A handler before a call continues into the following region, so that call can be reached again as a new activation.»

## A call that can fail inside a larger expression

- R 2026-11-10.md:159 «… ещё один одноарументный ресивер принимает сам примитив "int: 54554878477838734" возвращает число в выражении или кидает catch» (cut at the start). The nearest thing he said: a receiver that gives a value inside an expression or fails.
- H:1641, H:1657: the book's own example has the failing call in an arm of `?:`; «Changing the condition to 0 would call `fail()` and propagate its declared `NotChosen` failure to the caller.»
- No sentence of his on the rest of the expression after a failure, or on `&&` / `||` there (on order in general, see below).

## Your «not written yet»

On the order of operands, which your lifting of a call rests on, he said (it does not speak of failures):
B 2026-12-20-no-evaluation-order-beyond-c.md:6 «я не знаю кто это придумал, я ничего такого не требовал. Если Си такого порядка не знает то требовать зачем-то такой порядок -- жестокая архитектурная ошибка»
