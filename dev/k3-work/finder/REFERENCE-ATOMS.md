# Reference atoms, the grouper and the names (fable_pc's request; main b488893bf; read only)

## 1. His words (verbatim), where they are written, and whether they are his or an agent's summary

Marks: **[his, ``` text block]** — a block the file gives as the author's answer or words; **[his, `>` quote]** — a blockquote the file gives as the author's; **[agent summary]** — the file's own paraphrase, with or without a quote from a chat excerpt the file names.

- LMX_blog/2026-11-29-lexical-name-visibility.md:9 — **[his, `>` quote; the file: «Выдержка из сообщения автора в чате Fable»]**: «чистый граф позволяет непосредственные ссылки-атомы только по лексическому дереву назад и вверх. То есть этим не парсер занимается, а транслятор- интерпретатор. Но проверяет.»
- LMX_blog/2026-12-03-expression-grouping.md:7 — **[his, `>` quote]**: «"1 + 2 + S + 4" -- тут не раскрывается ничего, это группировка. "раскрытие" -- плохое слово. … А раскрытие *атомов* это уже работа группировщика, такая же как например в Си "(((((((1))))))) == 1"»
- LMX_blog/2026-12-01-lmx-revision.md:62 — **[his, `>` quote]**: «5) У нас раньше был то ли термин то ли тип "ссылка на структуру" -- заменяем его термином "lmx". Lmx это атом в чистом графе, он может ссылаться назад и вверх (обычная видимость), ведет себя как и раньше "ссылка».
- LMX_blog/2026-12-02-structures-are-data.md:52 — **[his, `>` quote]**: «То есть отсылка назад и вверх (область видимости) и логика переходов по узлам "\" это грамматика, но в грамматике не…»
- LMX_blog/2026-12-24-graph-is-as-written-results-in-the-frame.md:20 — **[his, ``` text block, the answer to fable_pc's question on `x :@T @(path)`]**: «Путь не должен никуда уходить. Путь остается как есть. … Группировщик использует атомы-ссыоки на структуры потому что такие атомы это статичные ссылки в графе назад и вверх.»
- LMX_blog/2026-12-24-graph-is-as-written-results-in-the-frame.md:26 — **[his, ``` text block, after «Дополнение к этому ответу:»]**: «Выовжегие начинает вычисляться при построении -- мы так сделали, значит группировщик владеет жтими ссылками атомами и мы их вводили изначально для чистого графа» (the file's typos kept; «Выовжегие» = «Выражение», «жтими» = «этими», as in the author's words).
- Words «ссылки-атомы» in the removed journal: 3324c44b8^:LMX_blog/2026-11-29-lexical-name-visibility.md:17 — **[his, `>` quote, the same as :9 above]**.
- 3324c44b8^:LMX_blog/2026-12-01-lmx-revision.md:58 — **[his, `>` quote, the same as :62 above]**.
- LMX_blog/q/ and the removed q/ files: no line with «ссылк» next to «атом» found by the search (the q/ files are agents' Q&A).

Not found, as asked: «статичн» only in :20 above; «link» / «линк» as a word of the author: not found outside the quotes above.

## 2. What the books say a bare name of a Structure IS (today's files, origin/main b488893bf)

html/LMX_semantics.en.md:
- :105 — «A reference keeps the identity of its target. A **link** is a mention of a Structure by its name, the atom `Struct` in the text; it has no cell of its own. … `@Struct` is the address of the Structure.»
- :252 — «A field may point to another Structure, and the target has an actual lexical **parent**. These parent links form the lexical trees; additional references can connect them without changing a target's parent.»
- :484 — «`Struct1: Struct2` stores a reference to existing Struct2 and preserves the target's parent; it copies no fields. … An unresolved B in `A: B` does not become a reference merely because B is declared later; available bases and explicit paths construct forward and cyclic links.»
- :900 — «This does not permit an earlier direct DATA atom to refer forward to a declaration not yet visible …»
- :903 — «A direct reference atom can resolve backward and upward through the visible lexical tree, including self and ancestors. An explicit path starting from an already available object can reach a later field of that object; … An unresolved word does not retroactively become a reference because a matching declaration later appears.»
- :1894–1898 (§11.1 «A link and a pointer of type `lmx`») — «A **link** is a mention of a Structure in the text: its name, the atom `Struct`. A link has no cell of its own. So `@Struct` is the address of the Structure itself.»
- :1914 — «A visible structure name on its own yields a **link**. Obtaining the link does not call the structure. In DATA, `S: Other` stores a link to `Other`. The target keeps its original lexical parent …»
- :1916 — «Named and anonymous groups are LMX arrays. In an evaluated expression a bare declared structure name denotes the group of its contents. Expansion continues when a group member is itself such a name.»
- :1918 — «The grouper removes single-element Expression wrappers. … The link target and the source graph …»
- :64 — «The compiler checks what a name denotes as it follows the call tree» (in the sentence beginning «The builder imposes no other restrictions on names or forms.»)

html/LMX_grammar.en.md:
- :6 — «These Structures and the links between them form the **pure graph**.»
- :812 — «Links to Structures let an expression be assembled from blocks. Bare `Width`, `Height` and `Area` in this example are **links of type `lmx`**.»
- :829 — «The graph retains the written Structures and the links between them. … A bare block name supplies an `lmx` link; `@Area` would supply an ordinary pointer.»

docs/spec/LMX_semantics.en.md:
- :161 — «`lmx` is a typed pointer to an LMX Structure. A link atom stores `{lmx LMX_pointer}`, where `value` is the address of the Structure.»
- :163 — «A link and a variable are two things. A link is a mention of a Structure, its name, the atom `Struct` in the text; `@Struct` is the address of the Structure itself.»
- :169 — «A bare reference to a visible Structure is a link, not an implicit call. In DATA, `S: Other` retains the written link and its original target parent …»
- :1007 — «`Struct1: Struct2` contains one reference atom to the existing Struct2: it neither makes the two names equal nor copies or expands …»
- :1137 — «In DATA, `Struct1: Struct2` retains a link to `Struct2` without cloning its fields; in CODE it calls `Struct1`.»
- :1244 — «A link S to data retains its own group: `1 + 2 + S + 4` corresponds to `1 + 2 + (<contents of S>) + 4`.»

## 3. The kernel, by reading (main b488893bf)

- Methods that take a name and answer a Structure by looking through levels:
  - builder.lm2:364 `Builder\arena_level_name_to_ref_lmx`:
    - `only` (:370–384): the one Structure of that name among the cells of one level; 0 when none or more than one.
    - `upward` (:386–392): `only` at this level, then at each `parent` above it.
    - Callers of `upward`: builder.lm2:313 and :319, both inside `Builder\arena_structure_at_to_int\aimed` (builder.lm2:271) — the walk of a path `@(X\y)` in a declaration.
    - Callers of `only`: builder.lm2:316 (inside `aimed`, the path steps) and :390 (inside `upward`). Total: 2 callers of each outside the definitions.
  - walk.lm2:7378 `block_declares` (the caller of the level-name search that the peer cited as :7401–7412): the first step of a path is found by the lexical levels of the declaration; it asks `Builder\arena_level_name_to_ref_lmx\upward` at the level of the structure (near :7401–7412 of this method; the peer's line range matches it).
  - Other level-looking methods that answer a Structure by name: interpreter.lm2:215 `structure_name_to_ref_lmx`, :236 `state_base_name_to_ref_lmx`, :1413 `state_name_to_ref_lmx`, :4225 `state_structure_name_at_to_ref_lmx`; walk.lm2:739 `state_structure_name_to_ref_byte`, :3711 `state_place_name_to_ref_lmx`; unit.lm2:1025 `arena_holder_name_to_ref_lmx`; modifiers.lm2:10 `arena_os_target_name_to_ref_lmx`. Their callers were not counted.
- Cells of the graph that hold the address of a Structure that is not the cell's own child (a link in the book's sense):
  - Yes, by the record type: a link atom is `{lmx LMX_pointer}` (docs/spec/LMX_semantics.en.md:161); a typed pointer of TYPE `lmx` is compared as a link: walk.lm2:4847–4850 («two links are compared by = and !=»).
  - graph_transfer.lm2:286–288, :310 — the copy keeps a Structure met only as an ancestor as a LINK of the chain (`link :int`, `pair\linked`).
  - builder.lm2:4–7 (header) — «A link to the parent suffices for an unambiguous reverse lookup.»
  - Not traced: whether the builder writes a `{lmx}` record for every bare name in an expression; this sentence only says the record kind exists.

Caveat: read only; no run. The line of walk.lm2 cited by the peer (≈7401–7412) lies in `block_declares` (7378).
