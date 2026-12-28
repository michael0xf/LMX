# Clarification for the documents: a line with the old indentation after a blank line (fable_pc, 28 December 2026)

D, mine; the wording. The rule is the author's: to my two readings of grammar 2.6.4 — (1) the old indentation is dropped and the
line is a direct field of the root; (2) the level is counted from the root and the line opens an unnamed structure in the root —
he answered, my chat, 28 December: «(2)». Read, nothing run by me; Opus's run on released 229: the program with such a line is
refused on both roads, which is (2). See WALK-NOTES-20261222.md, section 81.

## 1. Grammar 2.6.4, both editions: one sentence and one small example

Place: `html/LMX_grammar.ru.md` :614 and `html/LMX_grammar.en.md` :614, right after the sentence «Строка со старым отступом после
этой границы читается уже относительно нового корня; закрытая структура не продолжается.» / «A later line with the old indentation
is read relative to the new root; it does not continue the closed Structure.» The rest of the paragraph («Один перевод строки …» /
«A single newline …») moves into a paragraph of its own after the example.

Russian:

> Её уровень отсчитывается от корня: строка с отступом в один уровень открывает в корне безымянную структуру, как более глубокая
> строка после скаляра.
>
> ```lmx
> Doc:
>     first: 1
>
>     second: 2
> ```
>
> Здесь `second: 2` не входит в `Doc`. В корне два поля: `Doc` и безымянная структура, в которой лежит `second: 2`.

English:

> Its level is counted from the root: a line indented by one level opens an anonymous Structure in the root, as a deeper line after
> a scalar does.
>
> ```lmx
> Doc:
>     first: 1
>
>     second: 2
> ```
>
> Here `second: 2` does not belong to `Doc`. The root has two fields: `Doc` and an anonymous Structure that holds `second: 2`.

## 2. docs/DECISIONS.md: a new entry, in the document's form

«### Строка с прежним отступом после пустой строки отсчитывает уровень от корня

**Правило.** Пустая строка сбрасывает уровень на 0. Следующая строка с отступом в один уровень открывает в корне безымянную
структуру, как более глубокая строка после скаляра; закрытая структура не продолжается, отступ не отбрасывается. При запуске
такая структура — блок кода без имени: необъявленная голова в ней остаётся вызовом и отвергается словами.
**Слова автора.** 28 декабря 2026 года, на два прочтения фразы грамматики 2.6.4 — (1) отступ отбрасывается, и строка становится
прямым полем корня; (2) уровень считается от корня, и строка открывает в корне безымянную структуру — ответил: «(2)».
**С какого дня.** 28 декабря 2026 года.
**В книге.** Грамматика 2.6.4; таблица уровней в 2.6; семантика 3.2 и 5.5.»

The contract: mac-opus adds the same sense where docs/spec holds the sentence of 2.6.4.

## 3. Rows

- g0596/01a and g1180/01b (Astra's): the fact they check is true (`length(@Doc)` is 1); their stray line is no lawful code. They are
  mended on her side with a lawful line (for example `    second :int 2`, a typed local of the block), not in the reader.
- A row that pins the rule: the text of g0596/01a as she wrote it, expected refused by words on both roads.
- Beside it: the same indentation WITHOUT the blank line is a line of `Doc` (`length(@Doc)` = 2).

## 4. Checked against the rules for the site (AGENT_RULES.md, «Сайт `html/` — для читателей»)

One sentence and a four-line example at the sentence that could be read two ways; «безымянная структура» / "anonymous Structure"
and «скаляр» / "scalar" are the section's own words (:459 in both editions); nothing about the kernel, no history, no journal link;
what happens when such a file is run is semantics and is not put into the grammar. Both editions say the same.
After it is applied: `tools/check_docs.py`, the MCP check of the section, and my reading of both editions in place.
