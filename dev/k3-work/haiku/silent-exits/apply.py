"""apply.py (haiku, 27 Dec 2026): the silent exits of kernel/tool.lm2 (finder's SILENT-EXITS-227.tsv, code 2 at 91, 98, 196, 199, 206, 214, 228, 443;
code 3 at 239; code 4 at 222). Form (opus, 27 Dec): c.printf("tool: ... \n", value) before the return.
Rule: can the value be 0 here (then the print is guarded or the sentence has no value), is it still alive here (print before free).
Usage: python3 -I -B apply.py <folder that holds a fresh copy of tool.lm2>. Each pair replaces its old text exactly once (asserted before the write)."""
import sys

p = sys.argv[1] + "/tool.lm2"
with open(p, encoding="utf-8", newline="") as f:
    s = f.read()

PAIRS = [
    (r"""                if: arena = 0 || launch = 0
                    return: 2
""", r"""                if: arena = 0 || launch = 0
                    c.printf("tool: the start has no arena or no launch values from its caller\n")
                    return: 2
"""),
    (r"""                if: arguments = 0 || length(arguments) < 5U
                    return: 2
""", r"""                got_launch :ulong 0UL
                if: arguments != 0
                    got_launch := (cast: (ulong) length(arguments))
                if: arguments = 0 || length(arguments) < 5U
                    c.printf("tool: the start was given %lu launch values; the single start needs five, the list road takes three or four\n", got_launch)
                    return: 2
"""),
    (r"""                if: arena = 0 || arguments = 0 || (length(arguments) != 3U && length(arguments) != 4U)
                    return: 2
""", r"""                given_list :ulong 0UL
                if: arguments != 0
                    given_list := (cast: (ulong) length(arguments))
                if: arena = 0 || arguments = 0 || (length(arguments) != 3U && length(arguments) != 4U)
                    c.printf("tool: the list road takes three or four launch values: the list file, the seconds and, for four, the places; it got %lu\n", given_list)
                    return: 2
"""),
    (r"""                if: ListPosix\supported\run() = 0
                    return: 2
""", r"""                if: ListPosix\supported\run() = 0
                    c.printf("tool: the list road needs POSIX calls: this Windows tool refuses it\n")
                    return: 2
"""),
    (r"""                    Memory\address\free(seconds_text)
                    return: 2
""", r"""                    Memory\address\free(seconds_text)
                    c.printf("tool: the list road cannot read its list file name or its seconds from the launch values\n")
                    return: 2
"""),
    (r"""                        Memory\address\free(seconds_text)
                        return: 2
""", r"""                        c.printf("tool: the seconds of the list road are not digits: %s\n", seconds_text)
                        Memory\address\free(seconds_text)
                        return: 2
"""),
    (r"""                Memory\address\free(list_path)
                if: listing = 0
                    return: 4
""", r"""                if: listing = 0
                    c.printf("tool: the list cannot be read: %s\n", list_path)
                Memory\address\free(list_path)
                if: listing = 0
                    return: 4
"""),
    (r"""                    if: places_text = 0 || Memory\text\measure(places_text) != 1U || places_text[0] < '1' || places_text[0] > '9'
                        Memory\address\free(places_text)
                        return: 2
""", r"""                    if: places_text = 0 || Memory\text\measure(places_text) != 1U || places_text[0] < '1' || places_text[0] > '9'
                        if: places_text = 0
                            c.printf("tool: the places of the list road are not one digit from 1 to 9\n")
                        if: places_text != 0
                            c.printf("tool: the places of the list road are not one digit from 1 to 9: %s\n", places_text)
                        Memory\address\free(places_text)
                        return: 2
"""),
    (r"""                if: slot_pid = 0 || slot_name = 0 || slot_start = 0
                    Memory\address\free(listing)
                    return: 3
""", r"""                if: slot_pid = 0 || slot_name = 0 || slot_start = 0
                    Memory\address\free(listing)
                    c.printf("tool: no memory for the table of the list's places\n")
                    return: 3
"""),
    (r"""                Memory\address\free((cast: (@char) slot_name[index]))
                slot_pid[index] := 0U
                if: died != 0
                    return: 2
""", r"""                if: died != 0
                    c.printf("tool: a child of the list (%s) ended with a status the list cannot read\n", (cast: (@char) slot_name[index]))
                Memory\address\free((cast: (@char) slot_name[index]))
                slot_pid[index] := 0U
                if: died != 0
                    return: 2
"""),
    (r"""                if: whole = 0 || index = 0 || layout = 0
                    result := 3
""", r"""                if: whole = 0 || index = 0 || layout = 0
                    c.printf("tool: no memory for the sources of the recipe\n")
                    result := 3
"""),
    (r"""                    if: recipe_text = 0
                        result := 4
""", r"""                    if: recipe_text = 0
                        c.printf("tool: the recipe cannot be read: %s\n", recipe_path)
                        result := 4
"""),
    (r"""                    if: recipe = 0 && recipe_refusal = 0
                        result := 3
""", r"""                    if: recipe = 0 && recipe_refusal = 0
                        c.printf("tool: no memory for the recipe\n")
                        result := 3
"""),
    (r"""                    if: LowerOut\text_word_to_int\add(index program_path) != 0 || LowerOut\text_char_to_int\put(index '\n') != 0
                        result := 3
""", r"""                    if: LowerOut\text_word_to_int\add(index program_path) != 0 || LowerOut\text_char_to_int\put(index '\n') != 0
                        c.printf("tool: no memory for the index of the program\n")
                        result := 3
"""),
    (r"""                    if: result = 0 && Catalogue\index_text_to_int\files(index layout catalogue 1) != 0
                        result := 3
""", r"""                    if: result = 0 && Catalogue\index_text_to_int\files(index layout catalogue 1) != 0
                        c.printf("tool: no memory for the catalogue index of the recipe\n")
                        result := 3
"""),
    (r"""                    if: result = 0 && Platform\folder_name_bytes_count\write(product_folder asked_name catalogue\bytes catalogue\used) != 0
                        result := 12
""", r"""                    if: result = 0 && Platform\folder_name_bytes_count\write(product_folder asked_name catalogue\bytes catalogue\used) != 0
                        c.printf("tool: the catalogue of the product cannot be written to %s/%s\n", product_folder, asked_name)
                        result := 12
"""),
    (r"""                        result := 3
                        if: above != 0 && side != 0 && donor != 0
""", r"""                        c.printf("tool: no memory for the Thread that runs the checks of the build\n")
                        result := 3
                        if: above != 0 && side != 0 && donor != 0
"""),
]

applied = 0
for old, new in PAIRS:
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)
    applied += 1

with open(p, "w", encoding="utf-8", newline="") as f:
    f.write(s)
print("pairs applied: %d of %d" % (applied, len(PAIRS)))
