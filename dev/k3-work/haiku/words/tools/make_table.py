# make_table.py (haiku, 25 December 2026): the results table of one batch, with the book column (from the repository's BOOK file)
# and the verdict of each row that differs from its twin. The verdicts are mine, from the kernel lines and the book lines quoted
# in README.md; a row that does not differ says "same".
# Usage: python -I -B make_table.py BATCHDIR BOOKFILE OUTFILE
import io
import sys

VERDICT = {
    ("Thread", "G"): ("find", "a kernel root group Thread (kernel/thread.lm2, under immutable:) sits at the program's root level; the duplicate rule (semantics:501) then refuses the program's own Thread; Thread is a concept, not a word (semantics:94)"),
    ("Message", "G"): ("find", "a kernel root group Message (kernel/message.lm2:2) sits at the same level, so the duplicate rule (semantics:501) refuses the program's own Message; Message is a concept, not a word (semantics:1694)"),
    ("layout", "G"): ("find", "the kernel group layout (kernel/layout.lm2:5) is the target of import: @layout; a program's own root group layout reaches the walk's frame_nogroup branch (walk.lm2:12453) and is refused as 'a form is not written yet'; layout is not a word (grammar:1087 names only a package); the interpreter runs it"),
    ("int", "M"): ("refusal right", "int is a built-in type name (grammar:345), so a method named int is refused; the sentence names the call (call_method, walk.lm2:17942), not the type word"),
    ("long", "M"): ("find", "long is not a word of the language (no type line in the grammar); the native translator refuses a call to a method named long (call_method, walk.lm2:17942); the interpreter runs it"),
    ("int", "S"): ("refusal right", "int is a built-in type name (grammar:345), so a Structure named int is the type itself; both sentences (conversion route, walk.lm2:21090; no Structure found) leave out the type word"),
    ("long", "S"): ("find", "long is not a word of the language; a Structure named long is refused on the conversion route (walk.lm2:21090) and not found by the interpreter, where a Structure named int gives the same route for a word that is a type"),
    ("context", "M"): ("find", "context is a modifier (semantics:985): the native translator accepts a method named context and runs it (exit 5); the interpreter refuses it with 'a method whose group describes no integer result', though the group has return: int; the refusal is right in outcome, wrong in its sentence, and the native acceptance is the divergence"),
}

SHAPE = {"F": "DATA field", "L": "local", "I": "input", "M": "method", "G": "group", "S": "Structure"}

# the tool's full first lines for the rows whose first line alone is not the refusal (the walk's own sentence comes last)
FULL_NATIVE = {
    ("int", "S"): "every method is walked, for: / the graph has no text to compare / a form is not written yet: an operation whose operands only a conversion joins (in Main\\run)",
}


def book_column(path):
    out = {}
    with io.open(path, encoding="utf-8") as h:
        next(h)
        for line in h:
            f = line.rstrip("\n").split("\t")
            if len(f) >= 2:
                out[f[0]] = f[1]
    return out


def main(argv):
    batch, book, out = argv[1], argv[2], argv[3]
    words_book = book_column(book)
    with io.open(batch + "/results.tsv", encoding="utf-8") as h:
        head = next(h).rstrip("\n").split("\t")
        rows = [line.rstrip("\n").split("\t") for line in h if line.strip()]
    with io.open(out, "w", encoding="utf-8", newline="\n") as h:
        h.write("word\tplace\tshape\ttwin_native\tnative\ttwin_interp\tinterp\ttool_sentence\tdiffers\tverdict\tbook_word_of_the_language\tkernel_places\treason\n")
        for r in rows:
            d = dict(zip(head, r))
            word = d["word"]
            shape = [k for k, v in SHAPE.items() if v == d["place"].split(" (")[0].split(" (")[0]]
            shape = shape[0] if shape else d["place"].split("(")[-1].rstrip(")")
            differs = d["differs"]
            if differs == "no":
                verdict, reason = "same", ""
            else:
                verdict, reason = VERDICT.get((word, shape), ("open", "not yet classified"))
            tool_sentence = ""
            if d["native"].startswith("REFUSED"):
                tool_sentence = d.get("sentence", "")
                # the tool's text has more than its first line: the walk's own refusal is the third line (tool.out of the case)
                if (word, shape) in FULL_NATIVE:
                    tool_sentence = FULL_NATIVE[(word, shape)]
            if d["interp"].startswith("refused:"):
                tool_sentence = (tool_sentence + " | interpreter: " + d["interp"]).strip(" |")
            if not tool_sentence and differs == "no":
                tool_sentence = ""
            h.write("\t".join([word, d["place"], shape, d["twin_native"], d["native"], d["twin_interp"], d["interp"],
                               tool_sentence, differs, verdict, words_book.get(word, "not checked"), d["finder_places"], reason]) + "\n")
    print("wrote", out)


if __name__ == "__main__":
    main(sys.argv)
