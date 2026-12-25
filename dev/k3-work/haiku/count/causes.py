# causes.py — haiku, 24 December 2026 (pass 3, Opus's point 5): the rows of kind `note` of a classified count, grouped by the CAUSE in the
# interpreter (the place where it refuses, by what it refuses), not by the words. The interpreter stops at its first refusal of a row, so each row
# has one cause; `frees` = the rows whose first refusal is this cause: the most that fixing it alone could free (the next refusal may come after).
# Usage: python -I -B causes.py CLASSIFIED.tsv OUT_PREFIX      (writes OUT_PREFIX.md and OUT_PREFIX.tsv: row, cause, words)
import csv
import re
import sys
from collections import Counter, defaultdict

RULES = [
    # calls
    (r"^a call of what is not one method of the program is not interpreted yet: (c\.)", "a call of a C library function (c.*)"),
    (r"^a call of what is not one method of the program is not interpreted yet: (Platform[.\\])", "a call of a Platform function (Platform.*)"),
    (r"^a call of what is not one method of the program is not interpreted yet: (sys\.)", "a call of a sys.* operation (sys.alignof, sys.fromLmx, ...)"),
    (r"^a call of what is not one method of the program is not interpreted yet: [A-Za-z_0-9]+\\", "a call of a method of the program by a path (Structure\\method), not followed"),
    (r"^a call of what is not one method of the program is not interpreted yet: [A-Za-z_0-9.]+\.", "a call of another dotted kernel name (Thread.*, Memory.*, ...)"),
    (r"^a call of what is not one method of the program is not interpreted yet: [a-z_][A-Za-z_0-9]*$", "a call of a name that is no method (a pointer, a local or a choice)"),
    (r"^a call of what is not one method of the program is not interpreted yet", "a call of what is not one method (other or no name)"),
    # places
    (r"^a place of this TYPE is not interpreted yet: @KernelLmx", "a place of TYPE @KernelLmx (a pointer to a graph item)"),
    (r"^a place of this TYPE is not interpreted yet: @$", "a place of TYPE @ (an untyped pointer)"),
    (r"^a place of this TYPE is not interpreted yet: @", "a place of another pointer TYPE (@T, @@, @longlong, @Thread, ...)"),
    (r"^a place of this TYPE is not interpreted yet: c\.", "a place of a C type (c.decContext, c.pthread_mutex_t)"),
    (r"^a place of this TYPE is not interpreted yet: (int|double|0|X|Ge|Foo|Holder)$", "a place of a plain TYPE (int, double) named where the method has no such place"),
    (r"^a place of this TYPE is not interpreted yet$", "a place of a TYPE not named in the message"),
    (r"^a write into a place of this TYPE", "a write into a place of a TYPE not interpreted"),
    (r"^a write to what is no place of an activation", "a write to what is no place of an activation"),
    (r"^a read of a place that holds no value", "a read of a place that holds no value"),
    (r"^a name that no place of the method has", "a name that no place of the method has"),
    (r"^a path whose Structure is not found", "a path whose Structure is not found in the graph"),
    (r"^a path that names no one value", "a path that names a group or an Array, not one value"),
    (r"^a path through a pointer to no Structure", "a path through a pointer to no Structure"),
    (r"^a path of one step to what the graph does not declare", "a one-step path to a name the graph does not declare"),
    # values
    (r"^a value that is no number", "a value that is no number (a string, a record, a pointer)"),
    (r"^a value that is no integer", "a value that is no integer"),
    (r"^a value that is no Array", "a value that is no Array where an Array is wanted"),
    (r"^an assignment between Arrays", "an assignment between Arrays of different TYPEs"),
    (r"^a group of several expressions has no one value", "a group of several expressions with no one value"),
    (r"^an operation with no value", "an operation with no value"),
    (r"^an operation of this sign", "an operator of a sign not interpreted"),
    (r"^a pointer place takes a pointer of its TYPE or 0", "a pointer place takes a pointer of another TYPE"),
    (r"^a list of lists", "a list of lists as the value of an Array"),
    (r"^a sizeof of a division", "a sizeof of a division or a remainder"),
    # forms
    (r"^a statement of this form", "a statement of a form not interpreted"),
    (r"^an expression of this form", "an expression of a form not interpreted"),
    (r"^an assignment of this form", "an assignment of a form not interpreted"),
    (r"^an index of this form", "an index of a form not interpreted"),
    (r"^an address of this form", "an address of a form not interpreted"),
    (r"^a declaration of this form", "a declaration of a form not interpreted"),
    (r"^a return: of this form", "a return: of a form not interpreted"),
    (r"^a conditional whose other branch has no TYPE", "a conditional whose other branch has no TYPE to be told"),
    (r"^a declared value is named before it is computed", "a declared value named before it is computed at the call"),
    # methods, groups, machine code, failures, components
    (r"^a method whose group describes no integer result", "a method whose group describes no integer result"),
    (r"^a method that ends without return", "a method that ends without return"),
    (r"^the running program holds no machine code of a method whose address is taken", "an address of a method needs machine code of the running program"),
    (r"^a failure that no caller handles", "a failure that no caller handles left the method"),
    (r"^the library of this method is not among the components", "a library method whose component is not in the build"),
    (r"^more arguments than the method has inputs", "more arguments than the method has inputs"),
    (r"^no row of the conversion table", "a conversion between TYPEs with no row of the table"),
]
COMPILED = [(re.compile(p), name) for p, name in RULES]


def cause_of(words):
    text = words.strip()
    for pattern, name in COMPILED:
        if pattern.search(text):
            return name
    return "other: " + text[:70]


def main():
    source, out = sys.argv[1], sys.argv[2]
    rows = []
    with open(source, encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            if row.get("kind") == "note":
                rows.append((row["case"], row["entry"], row["words"], cause_of(row["words"])))
    counts = Counter(cause for _, _, _, cause in rows)
    examples = defaultdict(list)
    for case, entry, words, cause in rows:
        if len(examples[cause]) < 3:
            examples[cause].append(case)
    with open(out + ".tsv", "w", encoding="utf-8", newline="\n") as handle:
        handle.write("case\tentry\tcause\twords\n")
        for case, entry, words, cause in rows:
            handle.write(f"{case}\t{entry}\t{cause}\t{words}\n")
    lines = [f"# The {len(rows)} note rows by the cause of their first refusal", "",
             "Each row stops at its first refusal, so `frees` = the rows whose first refusal this is: the most that fixing it alone could free.", "",
             "| cause | frees | examples |", "| --- | ---: | --- |"]
    for cause, n in counts.most_common():
        lines.append(f"| {cause} | {n} | {', '.join(examples[cause])} |")
    with open(out + ".md", "w", encoding="utf-8", newline="\n") as handle:
        handle.write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
