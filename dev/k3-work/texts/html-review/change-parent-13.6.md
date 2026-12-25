# Proposal for the book, 13.6, the first paragraph (LMX_semantics, both editions). For fable_pc to read, and through them for the author. Not laid in html/

WHY. The paragraph on `moveField` says the refusal («Checked modes refuse a move into the Structure itself or a descendant; native L2 does not add this check automatically»); the paragraph on `sys.changeParent` is silent. The interpreter refuses since 25 December (dev/k3-work/texts/forest), by the ruling from the «lexical forest».

WHERE. At the end of the paragraph that begins «`sys.changeParent(@Struct, @Parent)` receives references…» / «`sys.changeParent(@Struct, @Parent)` получает ссылки…».

EN: Checked modes refuse a parent that is Struct itself or one of its descendants; native L2 does not add this check automatically.

RU: Проверяемые режимы отказывают, если новым родителем указана сама Struct или её потомок; нативный L2 не добавляет эту проверку автоматически.

The second half repeats the words of the `moveField` paragraph on purpose: it is the same rule. If the repetition is unwanted, one sentence after both paragraphs would do, and the last sentence of the `moveField` paragraph goes:

EN: In checked modes neither operation can make a Structure its own ancestor; native L2 does not add this check automatically.

RU: В проверяемых режимах ни одна из этих операций не может сделать структуру собственным предком; нативный L2 не добавляет эту проверку автоматически.
