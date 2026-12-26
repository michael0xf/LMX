# `return: "{}"` (mac, 25 December 2026): a Mix mark of a string is no second value. apply.py KERNELFOLDER, over ../words218 and ../shape219
import sys
p = sys.argv[1] + '/walk.lm2'
s = open(p, encoding='utf-8', newline='').read()
old = 'if: length(body) > 1U\n'
new = 'if: Walk\\arena_list_to_size_t\\operands(arena body) > 1U\n'
need = 'return: Walk\\state_rule_to_int\\refuse(state "return: takes one value; several are written as a group")'
lines = s.split('\n')
done = 0
for i, l in enumerate(lines):
    if need in l:
        assert lines[i - 1].strip() == 'if: length(body) > 1U', lines[i - 1]
        lines[i - 1] = lines[i - 1].replace('length(body) > 1U', 'Walk\\arena_list_to_size_t\\operands(arena body) > 1U')
        done += 1
assert done == 2, done
s = '\n'.join(lines)
def every(old, new, expected):
    global s
    assert s.count(old) == expected, (old[:90], s.count(old))
    s = s.replace(old, new)

count = 'Walk\\arena_list_to_size_t\\operands(arena body)'
every('if: said = Builder\\cells\\word_return && length(body) = 1U && state\\list = state\\method', 'if: said = Builder\\cells\\word_return && ' + count + ' = 1U && state\\list = state\\method', 1)
every('if: length(body) = 1U && state\\group != 0\n                        stepped_result', 'if: ' + count + ' = 1U && state\\group != 0\n                        stepped_result', 1)
every('if: length(body) = 0U && state\\group != 0 && state\\method != 0', 'if: ' + count + ' = 0U && state\\group != 0 && state\\method != 0', 1)
every('if: length(body) = 1U\n                        LowerOut\\text_word_to_int\\add(text ": ")', 'if: ' + count + ' = 1U\n                        LowerOut\\text_word_to_int\\add(text ": ")', 1)
every('if: length(body) = 1U\n                        if: state\\piece_value_type = 0', 'if: ' + count + ' = 1U\n                        if: state\\piece_value_type = 0', 1)
# every other count of the return branch counts the operands too
head = 'return: Walk\\state_rule_to_int\\refuse(state "return: takes one value; several are written as a group")'
start = s.index(head)
stop = s.index('if: said = Builder\\cells\\word_else', start)
s = s[:start] + s[start:stop].replace('length(body) = ', count + ' = ') + s[stop:]
anchor = '        state_copy_source_to_int:\n            state :@WalkState\n'
assert s.count(anchor) == 1
s = s.replace(anchor, '''        # how many operands a list holds: a Mix mark of a string and a comment are superstructures, which the base passes over
        arena_list_to_size_t:
            arena :@KernelArena
            list :@KernelLmx
            return: size_t
            operands:
                cells :@@ (cast: (@@) list\\storage)
                count :size_t 0U
                at :size_t 0U
                while: at < length(list)
                    kind :int Printer\\arena_place\\field(arena cells + at)
                    if: kind != Printer\\field\\string_mark && kind != Printer\\field\\comment
                        count := count + 1U
                    at := at + 1U
                return: count
        ---
''' + anchor)
open(p, 'w', encoding='utf-8', newline='').write(s)
