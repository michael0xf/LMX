# apply_marks.py KERNELFOLDER (over 230): a Mix mark after the value of a declaration goes beside the declaration, as a trailing comment and a surplus value do (WALK-NOTES
# section 84: a declaration takes one value, what follows is the next value of the same list; LMX_grammar: an ordinary consumer may skip Mix nodes). Inside the
# declaration it made `name :T v {mark}` no record at all, so that no consumer read its value (s3215/01a). Before a sign of an operation a mark stays where it was
import io, sys
p = sys.argv[1] + "/reader.lm2"
raw = io.open(p, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
def sub(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old)
    s = s.replace(old, new)
sub('''                if: list\\kind != Reader\\kind\\body || list\\declared = 0 || list\\line != state\\line || at = 0U || list\\ops\\last = 0 || list\\ops\\waiting != 0
                    return: 0
                if: Text\\value\\is_horizontal_space(state\\text[at - 1U]) = 0
                    return: 0
                c :char state\\text[at]
''', '''                if: list\\kind != Reader\\kind\\body || list\\declared = 0 || list\\line != state\\line || at = 0U || list\\ops\\last = 0 || list\\ops\\waiting != 0
                    return: 0
                # a Mix mark is no value: what stands behind the marks says whether the declaration has ended. With nothing after them on the line, or with another value,
                # it has: they go beside it; before a sign of an operation they stay where they are
                next :size_t at
                if: state\\text[at] = '{'
                    while: next < stop && (Text\\value\\is_horizontal_space(state\\text[next]) != 0 || state\\text[next] = '{')
                        if: state\\text[next] = '{'
                            closed :size_t Scan\\text_end_index_start_to_size_t\\mark_end(state\\text stop next)
                            if: closed = 0U
                                return: 1
                            next := closed
                        else:
                            next := next + 1U
                    if: next >= stop || Text\\value\\is_line_break(state\\text[next]) != 0 || Scan\\text_end_index_start_to_int\\comment_at(state\\text stop next) != 0
                        return: 1
                else:
                    if: Text\\value\\is_horizontal_space(state\\text[at - 1U]) = 0
                        return: 0
                c :char state\\text[next]
''')
sub('''                if: c = '-' && at + 1U < stop && Text\\value\\is_decimal_digit(state\\text[at + 1U]) != 0
                    return: 1
                if: Scan\\character\\is_word_start_byte(c) = 0
                    return: 0
                past :size_t Scan\\text_end_index_start_to_size_t\\scan_compact_atom_piece(state\\text stop at)
                if: past <= at
                    return: 0
                key :@KernelLmx Names\\arena_bytes_count\\intern(state\\arena state\\text + at past - at)
''', '''                if: c = '-' && next + 1U < stop && Text\\value\\is_decimal_digit(state\\text[next + 1U]) != 0
                    return: 1
                if: Scan\\character\\is_word_start_byte(c) = 0
                    return: 0
                past :size_t Scan\\text_end_index_start_to_size_t\\scan_compact_atom_piece(state\\text stop next)
                if: past <= next
                    return: 0
                key :@KernelLmx Names\\arena_bytes_count\\intern(state\\arena state\\text + next past - next)
''')
io.open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
print("ok a mark after the value of a declaration goes beside it")
