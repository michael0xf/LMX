# make_list.py (helper, 29 December 2026; sonnet's question: which 42 unreached records at the start, and which 44 after the program text, and where each was allocated):
# the judge's patch with EVERY unreached record listed (not the first 20), and the return addresses of its allocation (lm_allocs, by the block start),
# printed relative to lm_report so that they can be named with nm. Written from judge-copy's patch; each replacement is asserted.
SRC = "/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/judge-copy/patch_arena.py"
DST = "/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/judge-list/patch_arena.py"


def rep(text, old, new, expect_min):
    n = text.count(old)
    assert n >= expect_min, (old, n)
    return text.replace(old, new)


s = open(SRC, encoding="utf-8").read()
s = rep(s, "unreacheds < 20", "unreacheds < 100000", 2)
s = rep(s, "unreacheds >= 20", "unreacheds >= 100000", 1)
ALLOC = ("KernelTypeFields * rf = (KernelTypeFields *) ty->storage;\n"
         "                    { uintptr_t bs_ = (uintptr_t) (base + first); for (size_t ai_ = 0; ai_ < lm_an; ai_++) if (lm_allocs[ai_].p == bs_) { printf(\" ALLOC n=%zu\", lm_allocs[ai_].n); for (int fi_ = 0; fi_ < 8; fi_++) printf(\" %lld\", (long long) ((uintptr_t) lm_allocs[ai_].from[fi_] - (uintptr_t) lm_report)); break; } }\n")
s = rep(s, "KernelTypeFields * rf = (KernelTypeFields *) ty->storage;\n", ALLOC, 1)
open(DST, "w", encoding="utf-8").write(s)
print("list patch written:", DST)
