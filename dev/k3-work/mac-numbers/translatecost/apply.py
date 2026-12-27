#!/usr/bin/env python3
# A third line of tools/lmx_dev/translate_cost.sh (opus, 27 December): the EMPTY program, its instructions and the bytes of its C.   python3 -B apply.py TREE
import pathlib, sys

tree = pathlib.Path(sys.argv[1])
P = tree / "tools/lmx_dev/translate_cost.sh"
t = P.read_bytes().decode("utf-8")
ends = "\r\n" if "\r\n" in t else "\n"
t = t.replace("\r\n", "\n")


def edit(old, new):
    global t
    assert t.count(old) == 1, old[:80]
    t = t.replace(old, new)


edit("# What the translation of two large programs costs a new tool, against the tool of the last release.", "# What the translation of two large programs and of an empty one costs a new tool, against the tool of the last release.")
edit("# One line a program: name, unit, old, new, ratio, ok or SLOW.", "# One line a program: name, unit, old, new, ratio, ok or SLOW; the empty program's line has `bytes`, old, new and ratio of its lmx.c before the last word.")
edit("# Why: kernel 224 was released with every row green and took ten times as long as 223 over the services.\n",
     "# Why: kernel 224 was released with every row green and took ten times as long as 223 over the services. The empty program (`return: 0`) is translated by each tool with its OWN\n"
     "# kernel (its recipe names no `components`): its instructions are held to LIMIT and the bytes of its C to 1.05, so that no share makes every small product larger in silence\n"
     "# (223 to 225: 6288977 to 6805734 bytes, 1.08, which no other line shows).\n")
edit("    [ $got = 0 ] || result=1\ndone\nexit $result\n",
     "    [ $got = 0 ] || result=1\ndone\n\n"
     "STAGE=$WORK/empty; export STAGE; mkdir \"$STAGE\" \"$STAGE/src\" || exit 2\n"
     "printf 'recipe:\\n    product: \"lmx.c\"\\n    checks:\\n' > \"$STAGE/recipe.lm2\"\n"
     "printf 'E:\\n    return: int\\n    run:\\n        return: 0\\nE\\\\run()\\n' > \"$STAGE/program.lm2\"\n"
     "for side in old new; do\n"
     "    tool=$OLD; [ $side = old ] || tool=$NEW\n"
     "    measured \"$tool\" \"$STAGE\" \"$STAGE/$side\" || { echo \"empty: not translated by the $side tool\" >&2; tail -n 3 \"$STAGE/$side.err\" >&2; exit 2; }\n"
     "done\n"
     "{ cat \"$STAGE/old.figure\" \"$STAGE/new.figure\"; wc -c < \"$STAGE/old/lmx.c\"; wc -c < \"$STAGE/new/lmx.c\"; } | awk -v limit=\"$LIMIT\" '\n"
     "    NR==1{unit=$1; old=$2} NR==2{new=$2; if ($1 != unit) exit 2} NR==3{was=$1} NR==4{is=$1}\n"
     "    END{if (old <= 0 || was <= 0) exit 2; r=new/old; b=is/was; slow=(r > limit || b > 1.05)\n"
     "        printf \"empty\\t%s\\t%s\\t%s\\t%.2f\\tbytes\\t%d\\t%d\\t%.2f\\t%s\\n\", unit, old, new, r, was, is, b, (slow ? \"SLOW\" : \"ok\"); exit slow}'\n"
     "got=$?\n"
     "[ $got -le 1 ] || { echo \"empty: no figure\" >&2; exit 2; }\n"
     "[ $got = 0 ] || result=1\n"
     "exit $result\n")
P.write_bytes(t.replace("\n", ends).encode("utf-8"))
print("applied: the empty program's line in translate_cost.sh")
