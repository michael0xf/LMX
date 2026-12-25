# The book, 13.6: sys.changeParent refuses what moveField refuses (read by fable_pc, 25 December 2026; opus lands change-parent-13.6.patch)

WHY. The book says the rule already, one paragraph late, for the operation defined through this one: «The operation combines an element store, `sys.changeParent`, and an occurrence lookup in the former parent. … Checked modes refuse a move into the Structure itself or a descendant; native L2 does not add this check automatically.» The sentence only says it where the operation itself is defined. No question to the author is left.

WHERE. The end of the first paragraph of 13.6, after «existing frames do not change» / «уже построенные кадры не меняются».

EN: Checked modes refuse a parent that is Struct itself or one of its descendants; native L2 does not add this check automatically.

RU: Проверяемые режимы запрещают назначать родителем саму Struct или её потомка; нативный L2 не добавляет эту проверку автоматически.
