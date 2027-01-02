# apply_libname.py TREE (over hn234; for 234): in Tool\arena_root_folder_name_to_int\framed (kernel/tool.lm2) what is needed of the package's name is taken before the
# turn boundary. `word` points into the text of `name`, which for the library by name is interned in R0 and held by no field (mac-haiku, r0-arena/R0-TRIAGE.md):
# Tool\path_total\preview ends the turn of R0 and collects, and the head `<name>:` was made from `word` after it. The head is now made before, released on each way
# out, and nothing reads `word` or `name` after the boundary.
import io, os, sys

tree = sys.argv[1]
path = os.path.join(tree, "lmx-dev", "kernel-3", "kernel", "tool.lm2")
raw = io.open(path, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
t = raw.replace("\r\n", "\n")


def one(text, old, new, what):
    assert text.count(old) == 1, (what, text.count(old))
    return text.replace(old, new)


a = t.index("        arena_root_folder_name_to_int:\n")
b = t.index("        arena_root_include_to_int:\n", a)
m = t[a:b]
head = ("                head :@LowerText LowerOut\\to_ref_text\\new()\n"
        "                if: head = 0 || LowerOut\\text_bytes_count_to_int\\add(head word + last short) != 0 || LowerOut\\text_word_to_int\\add(head \":\\n\") != 0\n"
        "                    return: 3\n")
m = one(m, head, "", "the head after the boundary")
m = one(m, "                short :size_t length(name) - last\n",
        "                short :size_t length(name) - last\n"
        "                # THE HEAD `name:` IS MADE HERE, before the boundary below: Tool\\path_total\\preview ends the turn of R0 and collects, and nothing holds the name's text\n"
        "                # past it (the library by name is interned in R0). Nothing reads `word` or `name` after that call\n" + head, "the short name")
release = "LowerOut\\text_to_int\\release(head)\n"
path_line = [l for l in m.split("\n") if l.strip().startswith("if: path = 0 || LowerOut\\text_word_to_int\\add(path sources_folder)")]
assert len(path_line) == 1, path_line
m = one(m, path_line[0] + "\n                    return: 3\n", path_line[0] + "\n                    " + release + "                    return: 3\n", "the path's way out")
m = one(m, "                    if: leads <= 0\n                        LowerOut\\text_to_int\\release(path)\n",
        "                    if: leads <= 0\n                        LowerOut\\text_to_int\\release(path)\n                        " + release, "the preview's way out")
m = one(m, "                if: bytes = 0\n                    return: 8\n",
        "                if: bytes = 0\n                    " + release + "                    return: 8\n", "the read's way out")
m = one(m, "continued(arena root head\\bytes head\\used @refusal @settled) != 0 || length(root) != old + 1U\n                    return: 3\n",
        "continued(arena root head\\bytes head\\used @refusal @settled) != 0 || length(root) != old + 1U\n                    " + release + "                    return: 3\n",
        "the reading's way out")
t = t[:a] + m + t[b:]
io.open(path, "w", encoding="utf-8", newline="").write(t.replace("\n", nl))
print("applied libname: the head of the package is made before the boundary")
