# apply_escape.py KERNEL_FOLDER (slice 2 of LAUNCH-AND-EXIT-ARE-MESSAGES-20261227.md; LMX_grammar: ordinary quotes follow C99): an escape that C99 does not define is refused
# by the reader with its column, on the one-line road and on the road of a spliced text. `\{` stays: a mark candidate the Reader does not write refuses no string (2.8.3)
import io, sys
K = sys.argv[1]
p = K + "/reader.lm2"
raw = io.open(p, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
def sub(old, new):
    global s
    assert s.count(old) == 1, (old[:80], s.count(old))
    s = s.replace(old, new)
WORDS = '"an escape that C99 does not define (a backslash itself is written twice, or the text in three quotes)"'
# a quoted text that closes on its line
sub(r"""                    past := Scan\text_end_index_quote_index\scan_c_quoted_token(text stop open)
                    if: past <= open + 1U
                        return: continued()
                i :size_t open + 1U
""", r"""                    past := Scan\text_end_index_quote_index\scan_c_quoted_token(text stop open)
                    if: past <= open + 1U
                        return: continued()
                    unknown :size_t Reader\text_from_to_to_size_t\bad_escape(text open + 1U past - 1U)
                    if: unknown < past - 1U
                        return: Reader\state_code_at_message\refuse(state 35 unknown """ + WORDS + r""")
                i :size_t open + 1U
""")
# a text spliced over several lines
sub(r"""                end :size_t state\end
                state\text := whole
                state\end := token
                made :int Reader\state_at_past_to_int\word(state 0U token)
""", r"""                broken :size_t Reader\text_from_to_to_size_t\bad_escape(whole open - at + 1U token - 1U)
                if: broken < token - 1U
                    # where the backslash stands in the source, the splices passed over
                    counted :size_t 0U
                    place :size_t at
                    while: counted < broken
                        if: text[place] = '\\' && place + 1U < limit
                            spliced_here :size_t Text\source_byte_count_index\line_break_width_at(text state\end place + 1U)
                            if: spliced_here != 0U
                                place := place + 1U + spliced_here
                                continue
                        counted := counted + 1U
                        place := place + 1U
                    return: Reader\state_code_at_message\refuse(state 35 place """ + WORDS + r""")
                end :size_t state\end
                state\text := whole
                state\end := token
                made :int Reader\state_at_past_to_int\word(state 0U token)
""")
# the method both roads ask, a group of its own in Reader
assert s.count("\n        state_code_at_message:\n") == 1
m = s.index("\n        state_code_at_message:\n")
group = r"""        text_from_to_to_size_t:
            text :@char
            from :size_t
            to :size_t
            return: size_t
            # the place of the first escape C99 does not define between from and to (the closing quote); `to` where there is none. `\{` stays (2.8.3)
            bad_escape:
                at :size_t from
                while: at < to
                    if: text[at] != '\\'
                        at := at + 1U
                        continue
                    past :size_t at
                    wide_name :int 0
                    value :long Literal\text_end_index_universal\escape(text to @past @wide_name)
                    if: value = -1 && (at + 1U >= to || text[at + 1U] != '{')
                        return: at
                    if: past <= at
                        past := at + 2U
                    at := past
                return: to
        ---
"""
s = s[:m + 1] + group + s[m + 1:]
io.open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
print("ok an escape C99 does not define is refused")
