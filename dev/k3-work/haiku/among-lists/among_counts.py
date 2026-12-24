#!/usr/bin/env python3
"""among_counts.py (haiku, 24 December 2026): a COUNTING build of the shared tool's C, for one measurement: how often each word list
of `Walk\\lmx_text_to_int\\among` is asked in one translation, and how often the answer is yes. Not merged; the method is not changed.

usage: among_counts.py IN_C OUT_C

The method `among` (kernel walk.lm2: "whether the name is one of the words of text, which are parted by one space") is renamed to
`..._impl`, and a wrapper with the same name counts each call by the text of the list and adds 1 to its yes count when the
implementation answers non-zero. The counts are written at the normal end of the run (atexit) to the file named by the environment
variable CT_AMONG_OUT, one line per distinct list: `calls yes text`. The translation itself is the same call.
"""
import re
import sys

NAME = "l_Walk_lmx_text_to_int_among_d0b770bb02bd2549"
PROTO = re.compile(r"^static int " + NAME + r"\(KernelLmx \* name, char \* text\);\s*$", re.M)
DEF = re.compile(r"^static int " + NAME + r"\(KernelLmx \* name, char \* text\)\s*\{", re.M)

WRAPPER = r"""
/* ct among (haiku, counting build only) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int NAME_impl(KernelLmx * name, char * text);
#define CT_AMONG_SLOTS 8192
static struct { char * key; long calls; long yes; } ct_among_table[CT_AMONG_SLOTS];
static int ct_among_used;
static void ct_among_dump(void) {
  const char * path = getenv("CT_AMONG_OUT");
  FILE * out;
  size_t i;
  if (!path) return;
  out = fopen(path, "w");
  if (!out) return;
  for (i = 0; i < CT_AMONG_SLOTS; i++) {
    if (ct_among_table[i].key) fprintf(out, "%ld %ld %s\n", ct_among_table[i].calls, ct_among_table[i].yes, ct_among_table[i].key);
  }
  fclose(out);
}
static void ct_among_count(char * text, int answer) {
  unsigned long h = 1469598103UL;
  size_t slot, n = 0;
  char * p = text;
  if (!ct_among_used) { ct_among_used = 1; atexit(ct_among_dump); }
  if (!text) return;
  while (p[n]) { h = (h ^ (unsigned char) p[n]) * 16777619UL; n++; }
  slot = (size_t) (h % CT_AMONG_SLOTS);
  while (ct_among_table[slot].key && strcmp(ct_among_table[slot].key, text) != 0) slot = (slot + 1) % CT_AMONG_SLOTS;
  if (!ct_among_table[slot].key) {
    ct_among_table[slot].key = (char *) malloc(n + 1);
    if (!ct_among_table[slot].key) return;
    memcpy(ct_among_table[slot].key, text, n + 1);
  }
  ct_among_table[slot].calls++;
  if (answer != 0) ct_among_table[slot].yes++;
}
static int NAME(KernelLmx * name, char * text) {
  int answer = NAME_impl(name, text);
  ct_among_count(text, answer);
  return answer;
}
""".replace("NAME_impl", NAME + "_impl").replace("NAME(", NAME + "(")


def main():
    src_path, out_path = sys.argv[1], sys.argv[2]
    text = open(src_path, encoding="utf-8", errors="surrogateescape").read()
    protos = list(PROTO.finditer(text))
    defs = list(DEF.finditer(text))
    if len(protos) != 1 or len(defs) != 1:
        raise SystemExit("expected one prototype and one definition, got %d and %d" % (len(protos), len(defs)))
    # the definition is renamed to the implementation; the wrapper with the old name is placed right after the prototype
    d = defs[0]
    text = text[:d.start()] + text[d.start():d.end()].replace(NAME + "(", NAME + "_impl(", 1) + text[d.end():]
    p = PROTO.search(text)
    text = text[:p.end()] + WRAPPER + text[p.end():]
    # the prototype of the implementation must come before the wrapper's use: the wrapper declares it itself
    open(out_path, "w", encoding="utf-8", errors="surrogateescape", newline="\n").write(text)
    print("instrumented:", src_path, "->", out_path)


if __name__ == "__main__":
    main()
