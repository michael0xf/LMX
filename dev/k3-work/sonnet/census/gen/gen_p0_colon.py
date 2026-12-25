"""Generate tests/p0_colon.lm2 (checked graphs) and tests/p0-colon-before.txt (the former readings) from the diagnostic runs.
Usage: gen_p0_colon.py DIAG_SOURCE BEFORE_RUN AFTER_RUN OUT_LM2 OUT_BEFORE"""
import re, sys
diag, before_run, after_run, out_lm2, out_before = sys.argv[1:6]
diag_text = open(diag, encoding="utf-8").read()
cases = re.findall(r'shown\(arena "((?:[^"\\]|\\.)*)" "((?:[^"\\]|\\.)*)"\)', diag_text)
assert len(cases) == 35, len(cases)
def blocks(path):
    text = open(path, "rb").read().replace(b"\r\n", b"\n").decode("utf-8")
    out, at = {}, 0
    for i, (label, _) in enumerate(cases):
        raw = label.replace("\\\\", "\\")
        start = text.index(raw + "\n", at) + len(raw) + 1
        end = text.index("\n\n", start) + 1 if i + 1 == len(cases) or True else 0
        out[label] = text[start:end]; at = end
    return out
before, after = blocks(before_run), blocks(after_run)
def literal(s): return '"' + s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n") + '"'
def wanted(dump):
    m = re.match(r"REFUSED (\d+) (\d+:\d+)", dump)
    return "REFUSED %s %s\n" % (m.group(1), m.group(2)) if m else dump
head = '''# The leading colon of a single declaration in the reader P0 (work_plan, kernel 3, queue item 1: `x :ldouble 0.1`). The rule, and why
# it is read here: grammar 5.5.1 («a colon with no head on its left, after a number, after another colon or at the start of the
# region, is an atom») leaves a colon that follows a field of its region and touches the word after it; it is the head of the single
# declaration `name :TYPE value`, so P0 reads it as a head, as it reads `head:` -- a Frame whose name keeps the colon (`:int`, `:@Model`,
# `:[][3]int`, `:T`), whose body is the tail: ONE expression, which the end of its line, a lower level, a ; or --- and a comma end
# (unlike the list a `head:` takes). The colon is the first piece of the name as a @ is of `@Model`. Settle, Binding and the Printer
# read the pair afterwards (slices b to d); nothing here types a value. Kept as they were: `head:`, `:=`, `::`, the colon of `c ? a : b`,
# every colon of a slice (`[1:3]`, `[:n]`, `[1:]`, `[::-1]`, `values[-1:]`), and `#x :int 5`, which stays refused at the `#`. Not
# decided here: `x :type(sample) 5` (a call head), which P0 gives as its general rules do. Every source is read whole and in every
# split of parts (ParserSetCheck), and its graph is compared exactly; a refusal by its code and place. The readings before the rule are in
# p0-colon-before.txt, each under its label.
P0ColonCheck:
    return: int
    run:
        arena :@KernelArena Arena\\chunk_size\\create(4096U)
        if: arena = 0 || Types\\arena_to_int\\start(arena) != 0
            return: 1
        failed :int 0
'''
body = ""
for label, source in cases:
    after_dump = after[label]
    body += "        failed := failed + P0ColonCheck\\arena_label_source_wanted\\differs(arena %s %s %s)\n" % (literal(label.replace("\\\\", "\\")), '"' + source + '"', literal(wanted(after_dump)))
tail = '''        Arena\\arena\\release(arena)
        if: failed != 0
            Platform\\text_code\\line("differing sources:" failed)
            return: 2
        return: 0
    arena_label_source_wanted:
        arena :@KernelArena
        @char: label source wanted
        return: int
        # 1 where the graph of source, read whole or in parts, is not wanted; the label and the graph read are written then
        differs:
            bytes :size_t Memory\\text\\measure(source)
            if: ParserSetCheck\\source_size_expected_bytes_splits\\read(source, bytes, wanted, Memory\\text\\measure(wanted), 1) != 0
                return: 0
            Platform\\text\\line(label)
            printed :@char ParserSetCheck\\source_size_first_each_to_ref_char\\printed(source bytes bytes 0U)
            if: printed != 0
                Platform\\text\\line(printed)
                Memory\\address\\free(printed)
            return: 1
'''
open(out_lm2, "wb").write((head + body + tail).encode("utf-8"))
with open(out_before, "wb") as f:
    f.write(("# The readings of P0 before the leading colon (the diagnostic dump of main 4e1cc018d, Windows llp64); the checked ones are in p0_colon.lm2.\n"
             "# A label, the source it names, then the graph; a source whose graph did not change is marked =.\n").encode("utf-8"))
    for label, source in cases:
        label_text = label.replace("\\\\", "\\"); src_text = source.replace("\\\\", "\x00").replace("\\n", "\n").replace("\x00", "\\")
        same = before[label] == after[label]
        f.write(("== %s\n%s\n" % (label_text, src_text.rstrip("\n"))).encode("utf-8"))
        f.write(("= same graph\n\n" if same else "--\n" + before[label] + "\n").encode("utf-8"))
print("generated", len(cases), "cases;", sum(1 for l, _ in cases if before[l] != after[l]), "changed")
