# coder: the wording about the former records of the replaced S3 rows, by the decision of Sol + Astra
# (CODER-K2-S3-RESUME-20261126-01-SOL-ASTRA, A): a record with two positionals still fits the outer form [args, code];
# what S3 removed is the substitution of DATA; only the former named `data :=` and the triple are outside the forms.
# Each replacement must find its old text exactly once; nothing else changes.
#   python -I s3fix_comments.py TREE_TESTS_GRAPH
import io
import sys

graph = sys.argv[1].rstrip('/')

EDITS = []


def edit(name, old, new, count=1):
    EDITS.append((name, old, new, count))


edit('given_data_structure',
     "# (step 21.7 K2, S3: no form of call supplies a data; the former record `call: D Code` is no form). The write\n",
     "# (step 21.7 K2, S3: no form of call substitutes a data; the former tail record `call: D Code` still has the two\n"
     "# positionals of [args, code] and answers 5 here). The write\n")
edit('var_copy_nesting',
     "# K2, S3: the former record `call: data\\Box\\Code data\\Box\\Code` is no form). probe returns the r of that copy: 9.\n",
     "# K2, S3: the former tail record `call: data\\Box\\Code data\\Box\\Code` still has the two positionals of [args, code]\n"
     "# and answers 5 here). probe returns the r of that copy: 9.\n")
for mark in ('const', 'immutable', 'independent', 'private', 'required'):
    edit('marks_%s_supplied' % mark,
         "(step 21.7 K2, S3: no form of call supplies a data): Code\n",
         "(step 21.7 K2, S3: no form of call substitutes a data): Code\n")
    edit('marks_%s_supplied' % mark,
         "# `call: Data Code` is no form.\n",
         "# `call: Data Code` still has the two positionals of [args, code] and answers 5 here.\n")
edit('declaration_site_projection',
     "# The bodies over that data are given by the structural link (step 21.7 K2, S3: no form of call supplies a data):\n"
     "# Code and Inline are written inside D and launched by the paths `D\\Code()` and `D\\Inline()`, over their parent;\n"
     "# the write of Inline goes to its own slot by the record path `Inline\\seen := x`. The former records\n"
     "# `call(D Code)` and `call(Inline)` are no form.\n",
     "# The bodies over that data are given by the structural link (step 21.7 K2, S3: no form of call substitutes a data):\n"
     "# Code and Inline are written inside D and launched by the paths `D\\Code()` and `D\\Inline()`, over their parent;\n"
     "# the write of Inline goes to its own slot by the record path `Inline\\seen := x`. The former records\n"
     "# `call(D Code)` and `call(Inline)` keep the positionals of [args, code] (D, or Inline alone, is the args actual);\n"
     "# the substitution of DATA is removed, and they answer 5 on this scene.\n")
edit('frame_computed_description',
     "# new source (total 18) and the root read gives 9. The former records `call(source; body)` are no form.\n",
     "# new source (total 18) and the root read gives 9. The former records `call(source; body)` still have the two\n"
     "# positionals of [args, code]; the substitution of DATA is removed, and they answer 5 on this scene.\n")
edit('physical_reference_int_refused',
     "# not written. The launch answers 4. The former record `call(Bad; Types\\code)` is no form.\n",
     "# not written. The launch answers 4. The former record `call(Bad; Types\\code)` still has the two positionals of\n"
     "# [args, code]; the substitution of DATA is removed, and it answers 5 on this scene.\n")
edit('physical_reference_type_only',
     "# their lines against the places of Build (p is a reference to int, s is a reference to A), and nothing is executed\n"
     "# or stored. Build keeps its prepared places: p stays the reference to i (3), s stays A (v 7). The former record\n"
     "# `call(data; Types\\data)` is no form.\n",
     "# their lines against the places of Build (p is a reference to int, s is a reference to A). No payload is read into\n"
     "# the filled data and nothing is stored into it: Build keeps its prepared places -- p stays the reference to i\n"
     "# (its dereference gives p_after 3), s stays A (s_after 7). Whether a local write took place is not concluded\n"
     "# from the graph. The former record `call(data; Types\\data)` still has the two positionals of [args, code]; the\n"
     "# substitution of DATA is removed, and it answers 5 on this scene.\n")
edit('struct_launch_given',
     "# The former records `Step(Inner)` and `Step(data := Inner)` are record launches with an actual; with Step written\n"
     "# inside Inner they are one chosen entry. The self-launch of Twice, a record accumulating into its own place when\n"
     "# launched over itself, has no form under the norm (a call executes the chosen record over its parent); the own place\n"
     "# and the parent's place are told apart by `call_point_own_and_parent` and `call_own_place_not_published`.\n",
     "# The former records `Step(Inner)` and `Step(data := Inner)` launched Step with an actual; the named `data` is no\n"
     "# formal now, and with Step written inside Inner the launch is `Inner\\Step()`. The former Twice, launched over\n"
     "# itself, accumulated into its own place (twice 2 in the former expectation): that launch is removed -- a launch of a\n"
     "# record over itself has no form under the norm (a call executes the chosen record over its parent); the own place\n"
     "# and the parent's place are told apart by `call_point_own_and_parent` and `call_own_place_not_published`.\n")


def main():
    files = {}
    for name, old, new, count in EDITS:
        path = '%s/%s.lm3' % (graph, name)
        if path not in files:
            files[path] = io.open(path, encoding='utf-8', newline='').read()
        text = files[path]
        assert text.count(old) == count, '%s: the old text is found %d times' % (name, text.count(old))
        files[path] = text.replace(old, new)
    for path, text in files.items():
        assert '\r' not in text
        io.open(path, 'w', encoding='utf-8', newline='').write(text)
    print('%d files changed, %d replacements' % (len(files), len(EDITS)))
    for path, text in sorted(files.items()):
        longest = max(len(line) for line in text.split('\n') if line.startswith('#'))
        print('  %-40s longest comment line %d' % (path.split('/')[-1], longest))


main()
