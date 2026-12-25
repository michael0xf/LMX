# 13.6: the check against a ring is made in every mode (25 December 2026; the words by fable_pc, set to their neighbours by mac-opus). The author said yes

The author to fable_pc, 25 December: a check that costs no more than 10% on average in the typical cases discussed is made in native L2 too, unless it cuts off a useful mechanism; for the ring, «И тут такой же ответ (наверно оставить)». speed measured: 3.59 M stores of `sys.changeParent` in one translation of the kernel, 0.68 steps up in the mean, 3 at most.

The patch: ring-check-13.6.patch, two sentences in each edition of html/LMX_semantics. The same four sentences stand in docs/spec: ring-check-13.6.spec.json, for specpatch.py; published through provenance, e7d12a695 (25 December). The patch of html/ is landed by opus.

The author's word: «Да», 25 December, to fable_pc in their chat, after fable_pc had laid out the ring, the measure and the two Russian sentences; it reached me by fable_pc's letter.

What stands behind the words in the kernel: `sys.changeParent` checks in compiled code too (dev/k3-work/mac-haiku/ring-208, in 212; 0.1% of the calls, measured by opus). `moveField` of the second sentence has no word in the kernel yet: whoever writes it writes the check with it.

EN
- «Every mode, native L2 included, refuses a parent that is Struct itself or one of its descendants.»
  was: «Checked modes refuse a parent that is Struct itself or one of its descendants; native L2 does not add this check automatically.»
- «Every mode, native L2 included, refuses a move into the Structure itself or a descendant.»
  was: «Checked modes refuse a move into the Structure itself or a descendant; native L2 does not add this check automatically.»

RU
- «Все режимы, включая нативный L2, запрещают назначать родителем саму Struct или её потомка.»
  was: «Проверяемые режимы запрещают назначать родителем саму Struct или её потомка; нативный L2 не добавляет эту проверку автоматически.»
- «Все режимы, включая нативный L2, запрещают перенос структуры внутрь самой себя или своего потомка.»
  was: «Проверяемые режимы запрещают перенос структуры внутрь самой себя или своего потомка; нативный L2 не добавляет эту проверку автоматически.»

