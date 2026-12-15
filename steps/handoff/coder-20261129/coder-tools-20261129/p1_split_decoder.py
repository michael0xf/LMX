# A working tool of coder for the slice П1.1: the decoder of a string literal is split into the common part (the bytes
# and their number) and the contract of a name on top of it; a zero byte stays data in the bytes. The body of the
# decoding loop is kept byte for byte, only the two refusals of a zero byte are removed from it.
#   python -I p1_split_decoder.py FILE
import io
import sys

HEAD_OLD_FIRST = "# The value of an ordinary string literal a word primitive holds"
HEAD_NEW = """# The bytes of an ordinary string literal a word primitive holds (the grammar §6, by the rules of C99): the bytes
# between its quotes with each escape decoded -- the simple escapes, up to three octal digits, `\\x` with the
# hexadecimal digits after it, `\\u` and `\\U` as the UTF-8 of the character, a backslash before a line break joining the
# lines --, and their number in count; a zero byte among them is data of the value (the prerequisite П1 of the names,
# Sol and Astra 2026-11-28). bytes takes a buffer the caller frees. 0 for a word that is no ordinary string literal
# (an identifier, a wide or a character literal), a malformed literal, or without memory.
fn: lmx_graph_string_bytes (c.LmxGraph@: g; @: value; char@@: bytes; size_t@: count) int
    char@: text c.lmx_graph_word_text(g, value)
    char@: buf 0
    size_t: n 0U
    size_t: i 1U
    size_t: o 0U
    size_t: k 0U
    size_t: width 0U
    int: ch 0
    int: d 0
    int: code 0
    int: bad 0
    if: text = 0 || bytes = 0 || count = 0
        return: 0
    while: text[n] != (cast: (char) 0)
        n := n + 1U
    ---
    if: n < 2U || text[0] != (cast: (char) 34) || text[n - 1U] != (cast: (char) 34)
        return: 0
    buf := (cast: (char@) c.calloc(n + 1U, sizeof(char)))
    if: buf = 0
        return: 0
"""
LOOP_FIRST = "    while: i < n - 1U && bad = 0"
TAIL_OLD_FIRST = "    if: bad = 0\n        canon := c.lmx_graph_intern((cast: (char@) buf), o)"
TAIL_NEW = """    if: bad = 0
        bytes[0] := buf
        count[0] := o
        return: 1
    c.free((cast: (@) buf))
    return: 0
end: lmx_graph_string_bytes

# The contract of a NAME (the name a written value gives a part of a receiver, lmx_graph_name_value): the bytes of
# the literal as one canonical spelling; the whole range holds no zero byte -- 0 for a literal with one, as before
# for a word that is no ordinary string literal or a malformed one.
fn: lmx_graph_string_value (c.LmxGraph@: g; @: value) char@
    char@: buf 0
    char@: canon 0
    size_t: count 0U
    size_t: i 0U
    if: lmx_graph_string_bytes(g, value, @ buf, @ count) = 0
        return: 0
    while: i < count && buf[i] != (cast: (char) 0)
        i := i + 1U
    ---
    if: i = count
        canon := c.lmx_graph_intern(buf, count)
    c.free((cast: (@) buf))
    return: canon
end: lmx_graph_string_value

# Is the word an ordinary string literal: its text begins and ends with the double quote (the P0 gives a word whole).
fn: lmx_graph_string_literal (c.LmxGraph@: g; @: value) int
    char@: text c.lmx_graph_word_text(g, value)
    size_t: n 0U
    if: text = 0
        return: 0
    while: text[n] != (cast: (char) 0)
        n := n + 1U
    ---
    return: (cast: (int) (n >= 2U && text[0] = (cast: (char) 34) && text[n - 1U] = (cast: (char) 34)))
end: lmx_graph_string_literal

# The VALUE of a written string literal (the prerequisite П1 of the names, Sol and Astra 2026-11-28): an Array<Char>
# holding the bytes of the ordinary reading of the literal, their number included -- a zero byte among them is data
# here; refusing it belongs to the contract of a name. An ordinary temporary of the execution: an owned array of the
# arena, as the int cell of a written number is (lmx_graph_int); nothing is interned and no table keeps it. 0 and the
# array in out; 4 without memory; 5 for a literal the reading refuses.
fn: lmx_graph_literal_chars (c.LmxGraph@: g; @: value; @@: out) int
    char@: bytes 0
    size_t: count 0U
    c.LmxArray@: text 0
    c.VoidArray@: fields 0
    char@: data 0
    if: out = 0
        return: 4
    if: lmx_graph_string_bytes(g, value, @ bytes, @ count) = 0
        return: 5
    text := c.lmx_array_new_owned(c.LMX_TYPE_ARRAY_OF_CHAR, count, (cast: (c.LmxArena@) g\arena))
    if: text = 0
        c.free((cast: (@) bytes))
        return: 4
    fields := (cast: (c.VoidArray@) (@ text\\array))
    data := (cast: (char@) (fields\\data))
    if: count != 0U
        c.memcpy((cast: (@) data), (cast: (const: @) bytes), count)
    c.free((cast: (@) bytes))
    out[0] := (cast: (@) text)
    return: 0
end: lmx_graph_literal_chars
"""
ZERO_UNICODE = "                if: code = 0\n                    bad := 1\n"
ZERO_GENERAL = "        if: code = 0\n            bad := 1\n"


def main():
    path = sys.argv[1]
    raw = io.open(path, encoding="utf-8", newline="").read()
    crlf = "\r\n" in raw
    lines = raw.replace("\r\n", "\n").split("\n")
    start = next(i for i, line in enumerate(lines) if line.startswith(HEAD_OLD_FIRST))
    end = lines.index("end: lmx_graph_string_value")
    old = lines[start:end + 1]
    text = "\n".join(old)
    loop_at = old.index(LOOP_FIRST)
    tail_at = next(i for i, line in enumerate(old) if line.startswith("    if: bad = 0") and "canon :=" in old[i + 1])
    loop = old[loop_at:tail_at]
    loop_text = "\n".join(loop)
    if loop_text.count(ZERO_UNICODE) != 1 or loop_text.count(ZERO_GENERAL) != 1:
        raise SystemExit("the two refusals of a zero byte are not found once each: %d %d" % (
            loop_text.count(ZERO_UNICODE), loop_text.count(ZERO_GENERAL)))
    loop_text = loop_text.replace(ZERO_UNICODE, "").replace(ZERO_GENERAL, "")
    new = HEAD_NEW.split("\n")[:-1] + loop_text.split("\n") + TAIL_NEW.split("\n")[:-1]
    lines[start:end + 1] = new
    io.open(path, "w", encoding="utf-8", newline="").write(("\r\n" if crlf else "\n").join(lines))
    print("replaced %d lines by %d: the loop kept %d lines, two refusals of a zero byte removed" % (
        len(old), len(new), len(loop)))


if __name__ == "__main__":
    main()
