# apply_word223.py KERNEL_FOLDER: one method gives the text of a TYPE's word, in the Builder, and every reader of a head by its bytes goes through it:
# Builder\word\ats and Builder\arena_word\base read the bytes of whatever stood there. On a 32-bit build a literal in the place of a head was read as
# text at the address 25 (helper's ASan run of named_blocks, 26 December: array_size hands the value of the cell to classify).
# Over the kernel with typed-head/apply_typed.py laid (222 or later). python3 -I apply_word223.py lmx-dev/kernel-3/kernel
import io, re, sys
K = sys.argv[1]
def load(f):
    raw = io.open(K + "/" + f, encoding="utf-8", newline="").read()
    return raw.replace("\r\n", "\n"), ("\r\n" if "\r\n" in raw else "\n")
def save(f, s, nl):
    io.open(K + "/" + f, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
def once(s, old, new, what):
    assert s.count(old) == 1, (what, s.count(old), old[:100])
    return s.replace(old, new)

OLD_WALK_DOOR = """        arena_word_to_ref_char:
            arena :@KernelArena
            word :@KernelLmx
            return: @char
            # the text of a TYPE's word, for every reader of a head by its bytes: 0 where the head is no word. Builder head_known gives back a TYPE of
            # one Structure (a path) as that Structure, and a settled TYPE as its description: their storage is pointers, and their bytes are no name
            text:
                if: word = 0 || Records\\value\\type_of((cast: (@byte) word)) != Types\\arena_to_ref_lmx\\characters(arena)
                    return: 0
                return: (cast: (@char) word\\storage)
        ---
"""
OLD_ATS = """        word:
            word :@KernelLmx
            return: size_t
            # the number of @ a word starts with
            ats:
                if: word = 0
                    return: 0U
                bytes :@char (cast: (@char) word\\storage)
                i :size_t 0U
"""
NEW_ATS = """        arena_word_to_ref_char:
            arena :@KernelArena
            word :@KernelLmx
            return: @char
            # THE text of a word, for every reader of a head by its bytes: 0 where what stands there is no word. A head can be a TYPE of one Structure
            # (a path) as that Structure, a settled TYPE as its description, or the value of a cell that is no TYPE at all (a literal): their storage
            # is pointers or a value, and their bytes are no name
            text:
                if: word = 0 || Records\\value\\type_of((cast: (@byte) word)) != Types\\arena_to_ref_lmx\\characters(arena)
                    return: 0
                return: (cast: (@char) word\\storage)
        ---
        arena_word_to_size_t:
            arena :@KernelArena
            word :@KernelLmx
            return: size_t
            # the number of @ a word starts with; 0 for what is no word
            ats:
                bytes :@char Builder\\arena_word_to_ref_char\\text(arena word)
                if: bytes = 0
                    return: 0U
                i :size_t 0U
"""
OLD_BASE = """            base:
                if: word = 0
                    return: 0
                ats :size_t Builder\\word\\ats(word)
"""
NEW_BASE = """            base:
                if: Builder\\arena_word_to_ref_char\\text(arena word) = 0
                    return: 0
                ats :size_t Builder\\word\\ats(word)
"""

def scoped(f, s):
    lines = s.split("\n")
    out = 0
    for i, line in enumerate(lines):
        if "Builder\\word\\ats(" not in line:
            continue
        # what the method sees: its own lines, and the inputs and fields of its group before the group's first method
        m = i
        while not re.match(r"^            [A-Za-z_0-9]+:$", lines[m]):
            m -= 1
        j = m
        while not re.match(r"^        [A-Za-z_0-9]+:$", lines[j]):
            j -= 1
        first = j + 1
        while not re.match(r"^            [A-Za-z_0-9]+:$", lines[first]):
            first += 1
        head = lines[j:first] + lines[m:i + 1]
        if any(re.match(r"^\s+arena :@KernelArena(\s|$)", x) for x in head):
            arena = "arena"
        elif any(re.match(r"^\s+state :@(Walk|Interpreter)State(\s|$)", x) for x in head):
            arena = "state\\arena"
        else:
            raise AssertionError((f, i + 1, lines[j].strip(), line.strip()[:90]))
        out += line.count("Builder\\word\\ats(")
        lines[i] = line.replace("Builder\\word\\ats(", "Builder\\arena_word_to_size_t\\ats(" + arena + " ")
    return "\n".join(lines), out

b, bnl = load("builder.lm2")
b = once(b, OLD_BASE, NEW_BASE, "base")
b = once(b, OLD_ATS, NEW_ATS, "ats")
w, wnl = load("walk.lm2")
w = once(w, OLD_WALK_DOOR, "", "walk door")
n = w.count("Walk\\arena_word_to_ref_char\\text(")
w = w.replace("Walk\\arena_word_to_ref_char\\text(", "Builder\\arena_word_to_ref_char\\text(")
b, nb = scoped("builder.lm2", b)
w, nw = scoped("walk.lm2", w)
p, pnl = load("interpreter.lm2")
p, ni = scoped("interpreter.lm2", p)
assert not any("Builder\\word\\ats(" in x for x in (b, w, p))
save("builder.lm2", b, bnl)
save("walk.lm2", w, wnl)
save("interpreter.lm2", p, pnl)
print("ok: the walk's door moved (%d readers), ats callers %d builder, %d walk, %d interpreter" % (n, nb, nw, ni))
