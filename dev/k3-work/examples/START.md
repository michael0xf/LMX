# examples: the author's 124 examples as programs that run

All 124 examples of the two books are READ by the parser (`tests/doc_examples.lm2`). Nobody has shown how many of them can be translated
and give the value the book says.

1. A table: each example (file, line, section), whether it is a whole program or a fragment, what the text around it says it gives, in
   the book's own words. An example the book calls wrong is expected to be refused.
2. For each, one small program that holds the example unchanged and checks the value, in the form of `lmx-dev/kernel-3/tests/*.lm2`
   (`return: 0` where it holds). See `dev/k3-work/haiku/family/` for programs of many cells with a control.
3. Do not guess where the book says no value: list the example with that remark.
4. Writing needs no compiler. Where a tool is there (the agent `mac` builds one on the Mac), run them; else `opus` runs them on WSL.
   Forms known as not written: `dev/k3-work/haiku/TRANSLATOR-FORMS-NOT-WRITTEN-20261222.md`.
5. Share in portions of about twenty examples, with the count: gives the value, refused with which words, gives another value.
