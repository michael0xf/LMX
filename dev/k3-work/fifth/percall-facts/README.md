# percall without a reading of our own text (fifth, 25 December; over join206 7961971ff; a change of form)
`graph_place` says it itself: asked (`address_wanted`) it writes the ADDRESS of the value and marks `address_given`; the TYPE is the caller's
`held_text`. The reading of the printed value and line (the beginning `((cast: (@`, the end `)@`, the TYPE between ` :` and the last space, counted
characters) is gone. Files: kernel/{walk,layout}.lm2. The seven kept fields around `library` stay: the walk has no one method that keeps and restores them.
Proof: the kernel's ready C of the same sources, translated by the tool without and with the change, is byte equal; the copy lines of the seven cases'
products are equal; the six percall cases and stale_interp PASS. The INTERPRETER gives the same 7, 0, 221, 41, 6, 14 (tests/stale_interp.lm2).
