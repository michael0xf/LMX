#!/usr/bin/env python3
"""The cursor of a box keeps the letter it showed (texts, 23 December 2026).
    apply.py <kernel folder to read where the other has no such file> <kernel folder to write>"""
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
"        PostCursorFields:\n            box :@@\n            index :@size_t\n",
"        PostCursorFields:\n            box :@@\n            index :@size_t\n"
"            # the letter shown last: its number in the queue moves when an earlier letter leaves the box while the cursor is open\n"
"            shown :@@\n")])

lay('post.lm2', [
("                fields\\index := RuntimeRecords\\arena_value_to_ref_size_t\\make(arena 0U)\n",
"                fields\\index := RuntimeRecords\\arena_value_to_ref_size_t\\make(arena 0U)\n"
"                fields\\shown := RuntimeRecords\\arena_value_to_ref_ref\\make(arena 0)\n"),
("        cursor_to_ref_lmx:\n            cursor :@KernelLmx\n",
"""        cursor_fields_to_int:
            current :@PostCursorFields
            fields :@PostFields
            return: int
            # the caller holds the lock of the box. Letters leave a box by its owner's hand alone and are added at its end, so the letter shown last can only have moved toward the head: its number is
            # looked for from the remembered one down. 1 where it stands in the box, and the cursor has its number again; 0 where it has left
            found:
                inbox :@KernelLmx (cast: (@KernelLmx) (fields\\inbox)@)
                if: inbox = 0 || length(inbox) = 0U
                    return: 0
                slots :@@ (cast: (@@) inbox\\storage)
                number :size_t (current\\index)@ + 1U
                while: number != 0U
                    number := number - 1U
                    if: number < (fields\\inbox_count)@
                        row :@KernelLmx (cast: (@KernelLmx) slots[((fields\\inbox_head)@ + number) % length(inbox)])
                        slot :@PostInboxSlotFields (cast: (@PostInboxSlotFields) row\\storage)
                        if: (slot\\target)@ = (current\\shown)@
                            (current\\index)@ := number
                            return: 1
                return: 0
            ---
        cursor_to_ref_lmx:
            cursor :@KernelLmx
"""),
("                if: (current\\has_current)@ != 0\n                    (current\\index)@ := (current\\index)@ + 1U\n",
"                # a letter that has left gave its number to the one behind it\n"
"                if: (current\\has_current)@ != 0 && cursor_fields_to_int\\found(current fields) != 0\n                    (current\\index)@ := (current\\index)@ + 1U\n"),
("                result :@KernelLmx (cast: (@KernelLmx) (slot\\target)@)\n                (current\\has_current)@ := 1\n",
"                result :@KernelLmx (cast: (@KernelLmx) (slot\\target)@)\n                (current\\shown)@ := result\n                (current\\has_current)@ := 1\n"),
("                if: inbox = 0 || length(inbox) = 0U || (current\\index)@ >= (fields\\inbox_count)@\n                    (current\\has_current)@ := 0\n                    box_to_int\\leave(box)\n                    return: 0\n                result :@KernelLmx",
"                # the letter that was shown is given wherever it stands now, and no other in its place\n"
"                if: inbox = 0 || length(inbox) = 0U || cursor_fields_to_int\\found(current fields) = 0\n                    (current\\has_current)@ := 0\n                    box_to_int\\leave(box)\n                    return: 0\n                result :@KernelLmx"),
])
