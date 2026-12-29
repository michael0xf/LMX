#!/usr/bin/env python3
# patch_hidden_taken.py SRC DST  (haiku, 29 December 2026; for speed's rootowner/COUNTS.md; counting copy of one function, no other change)
#
# Makes a copy of lmx.c in which the function l_Walk_state_owner_to_int_hidden_taken_ab6aeec2115f54b1 is wrapped: the original body
# becomes ..._inner, and the wrapper counts every call, the distinct (group, owner) pairs asked, and the answers (0, 1, other) per pair.
# The report is printed to stderr at exit as one line starting with HIDDEN-TAKEN.
# The anchors are checked: the definition line must occur exactly once and its end is the first line "}" after it.
import sys

NAME = "l_Walk_state_owner_to_int_hidden_taken_ab6aeec2115f54b1"
SIG = "static int " + NAME + "(WalkState * state, KernelLmx * owner, KernelLmx * group, KernelLmx * place)"

HELPER = r'''/* counting copy (haiku, 29 Dec 2026): calls, distinct (group, owner) pairs, answers per pair; see HIDDEN-TAKEN at exit */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
struct hc_slot { void *group; void *owner; unsigned int used; unsigned int mask; unsigned long asked; };
static struct hc_slot *hc_tab = 0;
static size_t hc_cap = 0, hc_n = 0;
static unsigned long hc_calls = 0, hc_ans[3] = {0, 0, 0};
static int hc_registered = 0;
static size_t hc_index(void *group, void *owner, size_t cap) {
    uintptr_t a = (uintptr_t)group, b = (uintptr_t)owner;
    uintptr_t h = a * 2654435761u + b * 40503u;
    h ^= h >> 13;
    return (size_t)(h & (cap - 1));
}
static void hc_place(struct hc_slot *tab, size_t cap, struct hc_slot *s) {
    size_t i = hc_index(s->group, s->owner, cap);
    while (tab[i].used) i = (i + 1) & (cap - 1);
    tab[i] = *s;
}
static void hc_grow(void) {
    size_t ncap = hc_cap ? hc_cap * 2 : 1024, k;
    struct hc_slot *nt = (struct hc_slot *)calloc(ncap, sizeof *nt);
    if (!nt) { fprintf(stderr, "HIDDEN-TAKEN out of memory\n"); exit(3); }
    for (k = 0; k < hc_cap; k++) if (hc_tab[k].used) hc_place(nt, ncap, &hc_tab[k]);
    free(hc_tab);
    hc_tab = nt;
    hc_cap = ncap;
}
static void hc_report(void) {
    size_t k, one = 0, two = 0, three = 0, maxasked = 0, answers = 0;
    for (k = 0; k < hc_cap; k++) {
        unsigned int m;
        if (!hc_tab[k].used) continue;
        m = hc_tab[k].mask;
        answers += (m & 1u) + ((m >> 1) & 1u) + ((m >> 2) & 1u);
        if (hc_tab[k].asked > maxasked) maxasked = (size_t)hc_tab[k].asked;
        if (m == 1u || m == 2u || m == 4u) one++;
        else if (m == 3u || m == 5u || m == 6u) two++;
        else three++;
    }
    fprintf(stderr, "HIDDEN-TAKEN calls %lu distinct-pairs %lu pairs-one-answer %lu pairs-two-answers %lu pairs-three-answers %lu distinct-pair-answers %lu max-asked-per-pair %lu answers0 %lu answers1 %lu answersother %lu\n",
            hc_calls, (unsigned long)hc_n, (unsigned long)one, (unsigned long)two, (unsigned long)three, (unsigned long)answers,
            (unsigned long)maxasked, hc_ans[0], hc_ans[1], hc_ans[2]);
}
static void hc_add(void *group, void *owner, int ans) {
    size_t i;
    struct hc_slot *s;
    if (!hc_registered) { hc_registered = 1; atexit(hc_report); }
    hc_calls++;
    hc_ans[ans == 0 ? 0 : (ans == 1 ? 1 : 2)]++;
    if (hc_n * 2 >= hc_cap) hc_grow();
    i = hc_index(group, owner, hc_cap);
    while (hc_tab[i].used && !(hc_tab[i].group == group && hc_tab[i].owner == owner)) i = (i + 1) & (hc_cap - 1);
    s = &hc_tab[i];
    if (!s->used) { s->used = 1; s->group = group; s->owner = owner; hc_n++; }
    s->asked++;
    s->mask |= (ans == 0) ? 1u : (ans == 1 ? 2u : 4u);
}
'''


def main(argv):
    if len(argv) != 3:
        print("usage: python patch_hidden_taken.py SRC DST")
        return 2
    with open(argv[1], encoding="utf-8", newline="") as f:
        raw = f.read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    lines = raw.split(nl)
    hits = [i for i, l in enumerate(lines) if l == SIG]
    if len(hits) != 1:
        print("definition line found %d times; stop" % len(hits))
        return 1
    start = hits[0]
    if lines[start + 1] != "{":
        print("the line after the definition is not '{'; stop:", repr(lines[start + 1]))
        return 1
    end = next((i for i in range(start + 1, len(lines)) if lines[i] == "}"), None)
    if end is None:
        print("no closing brace; stop")
        return 1
    inner_sig = SIG.replace(NAME, NAME + "_inner")
    wrapper = [
        "static int " + NAME + "(WalkState * state, KernelLmx * owner, KernelLmx * group, KernelLmx * place)",
        "{",
        "    int r = " + NAME + "_inner(state, owner, group, place);",
        "    hc_add((void *)group, (void *)owner, r);",
        "    return r;",
        "}",
    ]
    helper = HELPER.split("\n")
    if helper and helper[-1] == "":
        helper = helper[:-1]
    out = lines[:start] + helper + [inner_sig] + lines[start + 1:end + 1] + wrapper + lines[end + 1:]
    text = nl.join(out)
    with open(argv[2], "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print("patched: definition at line %d, body ends at line %d, helper %d lines, wrapper 6 lines" % (start + 1, end + 1, len(helper)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
