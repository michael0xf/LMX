#!/usr/bin/env python3
"""sys.endturn(), slice 1 (texts, 23 December 2026): laid over a kernel folder.
    apply.py <kernel folder to read> <kernel folder to write>
The landing point stands at the two entries of a turn: Thread\\item_entry\\landed around the dispatch, and the written `main` around the root's code.
The record of the Thread holds the address of the buffer while the turn runs; sys.endturn() leaps to it and ends the run by name where none is set."""
import os, sys
src, out = sys.argv[1:3]
def lay(name, prs):
    p = os.path.join(out, name)
    t = open(p if os.path.exists(p) else os.path.join(src, name), encoding='utf-8', newline='').read()
    for o, n in prs:
        assert t.count(o) == 1, (name, t.count(o), o[:90])
        t = t.replace(o, n)
    open(p, 'w', encoding='utf-8', newline='').write(t)
    print(name, len(prs))

lay('layout.lm2', [(
"            entered_from :@@\n",
"            entered_from :@@\n"
"            # the landing point of the turn that runs (a jmp_buf of the method that entered it), which sys.endturn leaps to; 0 between turns\n"
"            landing :@@\n")])
lay('message.lm2', [(
"                    thread\\entered_from := RuntimeRecords\\arena_value_to_ref_ref\\make(arena 0)\n",
"                    thread\\entered_from := RuntimeRecords\\arena_value_to_ref_ref\\make(arena 0)\n"
"                    thread\\landing := RuntimeRecords\\arena_value_to_ref_ref\\make(arena 0)\n")])
lay('thread.lm2', [
("immutable:\n    Thread:\n", 'include: "<setjmp.h>"\n\nimmutable:\n    Thread:\n'),
# leaving a turn takes its landing point away, whichever way the turn ended
("                (fields\\entered_from)@ := 0\n",
 "                (fields\\entered_from)@ := 0\n                (fields\\landing)@ := 0\n"),
("                body :int item_entry\\dispatch(current action)\n                (fields\\body_status)@ := body\n",
 "                body :int item_entry\\landed(current action)\n"),
("            dispatch:\n                fields :@ThreadFields item_to_ref_ThreadFields\\fields(item)\n",
"""            # the turn with its landing point: sys.endturn, from whatever depth of calls, comes back to the `if` here, and the turn ends as a turn that returned. What the turn answers is kept in
            # the record of the Thread: a local that is written after setjmp holds nothing certain after the leap (C99 7.13.2.1)
            landed:
                fields :@ThreadFields item_to_ref_ThreadFields\\fields(item)
                if: fields = 0
                    return: status\\invalid
                point :c.jmp_buf
                (fields\\body_status)@ := 0
                (fields\\landing)@ := (cast: (@) @point)
                if: c.setjmp((cast: (@) @point)) = 0
                    (fields\\body_status)@ := item_entry\\dispatch(item entry)
                (fields\\landing)@ := 0
                return: (fields\\body_status)@
            dispatch:
                fields :@ThreadFields item_to_ref_ThreadFields\\fields(item)
"""),
("        item_value_to_int:\n            item :@KernelLmx\n            value :int\n",
"""        item_landing_to_int:
            item :@KernelLmx
            landing :@
            return: int
            # the landing point of the turn of the Thread, a jmp_buf of the method that entered it
            set:
                fields :@ThreadFields item_to_ref_ThreadFields\\fields(item)
                if: fields = 0
                    return: status\\invalid
                (fields\\landing)@ := landing
                return: status\\ok
        turn_to_int:
            return: int
            # the turn of the current Thread ends here: a leap to its landing point, which passes every call between. It does not return. Where no turn runs there is nothing to end, and that is told by
            # name: a program that went on would answer as if it had ended
            end:
                fields :@ThreadFields item_to_ref_ThreadFields\\fields(Thread\\ref_lmx\\current())
                if: fields = 0 || (fields\\landing)@ = 0
                    Platform\\text\\abort("lmx: sys.endturn where no turn runs\\n")
                    return: status\\invalid
                point :@c.jmp_buf (cast: (@c.jmp_buf) (fields\\landing)@)
                c.longjmp(point@, 1)
                return: status\\ok
        item_value_to_int:
            item :@KernelLmx
            value :int
"""),
])
lay('sys.lm2', [(
"        # The L1 text of the unit of the entries and its diagnostics:",
"""        # The end of the current turn (html/LMX_semantics 17.7): exits to the ordinary boundary of the turn through every nested call; no `catch` meets it, and the call does not return to its site.
        endturn:
            Thread\\turn_to_int\\end()
            return: 0
        # The L1 text of the unit of the entries and its diagnostics:""")])
lay('stub.lm2', [(
"        finish:\n            thread :@KernelLmx\n            result :int\n",
"""        # the landing point of the turn of R0, set by the written `main` before it calls R0 (sys.endturn leaps to it); 0 where it is set
        landing:
            thread :@KernelLmx
            point :@
            return: int
            set:
                return: Thread\\item_landing_to_int\\set(thread point)
            ---
        finish:
            thread :@KernelLmx
            result :int
""")])
lay('unit.lm2', [
("                load :@KernelLmx 0\n                at :size_t 0U\n","                load :@KernelLmx 0\n                landing :@KernelLmx 0\n                at :size_t 0U\n"),
('                                if: Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena one) "finish") != 0\n',
 '                                if: Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena one) "landing") != 0\n'
 '                                    landing := Unit\\arena_state_slot_to_ref_lmx\\method_of(arena state one)\n'
 '                                if: Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena one) "finish") != 0\n'),
("                if: open = 0 || begin = 0 || finish = 0 || load = 0\n","                if: open = 0 || begin = 0 || finish = 0 || load = 0 || landing = 0\n"),
("the module Stub lacks a group open, load, begin or finish with","the module Stub lacks a group open, load, begin, landing or finish with"),
(
'(arena, lm0_graph, argc, argv)\\n        if: thread = 0\\n            return: 70\\n        result :int ")\n',
'(arena, lm0_graph, argc, argv)\\n        if: thread = 0\\n            return: 70\\n        point :c.jmp_buf\\n        if: ")\n'
'                # the turn of R0 has its landing point as the turn of every Thread: sys.endturn in it comes back to the `if`, and the program answers 0\n'
'                state\\callee := landing\n'
'                if: Walk\\state_slot_text_to_int\\named_path(state 0 out) != 0\n'
'                    return: 2\n'
'                LowerOut\\text_word_to_int\\add(out "(thread, (cast: (@) @point)) = 0\\n            if: c.setjmp((cast: (@) @point)) = 0\\n                return: ")\n'
'                state\\callee := finish\n'
'                if: Walk\\state_slot_text_to_int\\named_path(state 0 out) != 0\n'
'                    return: 2\n'
'                LowerOut\\text_word_to_int\\add(out "(thread, ")\n'),
('                LowerOut\\text_word_to_int\\add(out "(thread)\\n        return: ")\n','                LowerOut\\text_word_to_int\\add(out "(thread))\\n        return: ")\n'),
('                LowerOut\\text_word_to_int\\add(out "(thread, result)\\n")\n','                LowerOut\\text_word_to_int\\add(out "(thread, 0)\\n")\n'),
])
