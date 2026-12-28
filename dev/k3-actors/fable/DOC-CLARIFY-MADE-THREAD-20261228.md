# Clarifications for the documents: what a new actor receives (fable_pc, 28 December 2026)

D, mine. Read, nothing run. The author, my chat, 28 December (keyboard slips corrected): «Всегда проси в таких случаях
аккуратно вносить пояснения. Когда уточнили такие вопросы — чтобы уменьшить вероятность недопонимания документации (и html,
которое проверяй тщательно на правила изложения, которые мы закрепляли)».

The case: I read 15.5 («состояние родителя … передаются явно») and 17.1 («не … общим графом программы») as «a new actor has
its Structure only». The sentence that decides sits elsewhere: 15.8.1, «Создание выполняемого Message по модели … использует
глубокое построение графа … по тому же исключению, что merge». Nothing of the rule changes; the three places get a pointer to
each other and 15.5 says in plain words what «явно» covers. See COPIED-METHOD-ROW-20261227.md, sections 11 and 12.

## 1. Semantics, 15.5 — two short paragraphs

Place: `html/LMX_semantics.ru.md` right after the paragraph «Дочерний actor наследует conversion table родителя. … не
меняет conversion table получателя.» (:3062); `html/LMX_semantics.en.md` after «A child actor inherits its parent's
conversion table. …» (:3061).

Russian:

> Саму модель — Структуру, по которой создаётся actor, — передавать по частям не нужно. Она копируется вместе со всем, что
> использует её код: Структуры, которые этот код называет, actor получает собственными копиями, такими, какими они записаны
> в графе к моменту создания. Копирование идёт по [правилам merge](#merge-graph-copy); ветви, которые по этим правилам
> остаются общими, не дублируются ([15.8.1](#message-construction)).
>
> Значения из кадра создателя в копию не попадают, и после создания каждый actor меняет только своё: запись одного другому не видна.
> Явно передают то, чего код модели не называет, — адреса других actor, значения, вычисленные создателем, настройки.

English:

> The template itself—the Structure an actor is created from—need not be passed piece by piece. It is copied together with
> everything its code uses: the actor receives its own copies of the Structures that this code names, as they are written in
> the graph at the moment of creation. The copy follows the [rules of merge](#merge-graph-copy); branches that those rules
> keep shared are not duplicated ([15.8.1](#message-construction)).
>
> Values from the creator's frame do not enter the copy, and after creation each actor changes only its own: a write by one is
> not visible to the other. What is supplied explicitly is what the template's code does not name: addresses of other actors,
> values computed by the creator, settings.

## 2. Semantics, 15.8.1 — an anchor and a link, no new words

- Both editions: `<a id="message-construction"></a>` on the line above «#### 15.8.1. Передача и построение» /
  «#### 15.8.1 …» (the EN heading as it stands).
- In the sentence «Создание выполняемого Message по модели, напротив, использует глубокое построение графа и отдельную арену.»
  the words «глубокое построение графа» become a link to `#merge-graph-copy`; EN: «deep graph construction» in «Creating an
  executing Message from a template instead uses deep graph construction and a separate arena.»

## 3. Semantics, 17.1 — one sentence

Place: at the end of the paragraph «Каждый L3 Thread независим по лексическому контексту и памяти. … а каждый Thread
сохраняет собственные граф и состояние.» (ru :3636) / «Each L3 Thread is independent in lexical context and memory. … while
each Thread retains its own graph and state.» (en :3635).

Russian: «Thread, созданный по модели, получает свой граф при создании: это копия модели и того, что она использует
([15.5](#messages)).»

English: «A Thread created from a template receives its graph at creation: a copy of the template and of what the template
uses ([15.5](#messages)).»

## 4. docs/DECISIONS.md and the contract

- `docs/DECISIONS.md`, the entry «Программа создаёт Thread формой `sys.thread(@Counter)`; почтовый менеджер передаётся по
  умолчанию» (:1012) has no rule line about the graph. Add to it, in the document's own form:
  «**Что получает новый Thread.** Копию модели и всего, что использует её код, по правилам merge, в отдельной арене; кадр
  создателя не копируется; после создания общего нет. **В книге.** Семантика 15.5, 15.8.1, 14.3.3. **В договоре.**
  docs/spec/LMX_semantics.en.md («Creating a new executing Message from a template»).»
- `docs/spec/LMX_semantics.en.md` :3401 («Other data and physical references enter the `lmx_message` or `lmx_thread` arena
  under its explicit construction contract …») — mac-opus adds a pointer to the paragraph at :3429 and the sense of the two
  paragraphs of point 1 in the contract's own wording.
- The canonical source: `provenance/semantics-book.md` does not hold the 15.5 sentence (grep, 28 December); whoever applies
  the edit checks which source a rebuild reads for chapter 15 and edits it too.

## 5. Not now

- An example in which an actor's code names a Structure beside its template, and the guide's 7.2 example in which a method
  of a merge result reads a place above its own Structure: after Opus's slices (the Thread's copy; merge in 231), so that
  each example is also a green row. Today both roads refuse such a name (Opus's run of `probes/merge_ancestor_name.lm2` on
  released 228 and the checked 229).
- «Used = what the code names in an ancestor» for a merge within one arena is still my reading; told to the author, not
  answered. Point 1 says it for the actor only, where his textbook's program and its table («переносит нужные ему программы
  и данные») need it.

## 6. Checked against the rules for the site (AGENT_RULES.md, «Сайт `html/` — для читателей»; AGENTS.md, English terms)

- the edit is light: two short paragraphs at the place where «явно» is said, one sentence in 17.1, one link and one anchor;
- each paragraph is a full plain statement; the exceptions of merge are named by a link, not retold;
- the new word of the section is explained where it appears: «модель — Структура, по которой создаётся actor» / «the
  template—the Structure an actor is created from»; `actor`, `merge`, `Thread` stay English in the Russian edition, «Структура»
  as chapter 15 writes it; «кадр» and «граф» are the page's own words;
- no instruction to kernel developers, no history or date of a ruling, no link to LMX_blog; the links are inside the page;
- both editions say the same, sentence for sentence.

After it is applied: `tools/check_docs.py`; `service_status` and `get_spec_rule` for the sections of 15.5, 15.8.1 and 17.1
with the `sectionHash` against the Markdown; then I read the published html against the list above, word by word in both
editions.

## 7. My check of the published html (93bcf9b28, 28 December)

Applied word for word; the anchor stands directly above the heading of 15.8.1 in both editions; `#merge-graph-copy` and
`#messages` exist in both; the editions agree sentence for sentence. Two flaws were in my own text and are mended above
(sent to Opus as replacements): in 15.5 the second paragraph said «общего у двух actor нет» right after «ветви … остаются
общими»; in 17.1 the sentence spoke of every Thread, and the root Thread of a program is no copy of a template.
