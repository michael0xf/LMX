# three programs of a few lines, the loop of each N turns. gen.py OUTFOLDER SUFFIX N
import sys
out, suffix, n = sys.argv[1], sys.argv[2], sys.argv[3]
def put(name, mod, body, head=""):
    open("%s/%s_%s.lm2" % (out, name, suffix), "w").write('include: "<stddef.h>"\n\n%s%s:\n    return: int\n    run:\n        i :size_t 0U\n        kept :int 0\n        while: i < %sU\n%s            i := i + 1U\n        if: kept < 0\n            return: 1\n        return: 0\nend: %s\n' % (head, mod, n, body, mod))
put("stepturn", "StepTurn", "")
put("stepstore", "StepStore", "            StepBox\\a := 1\n", "StepBox:\n    a :int 0\n")
put("stepcall", "StepCall", "            kept := StepGive\\of(1)\n", "StepGive:\n    x :int\n    return: int\n    of:\n        return: x\n")
