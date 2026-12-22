# End of the list of forms (helper, 22 December 2026). Ready for the lead; NOT in kernel-3 yet.
# The three files are the tests without tests/not-written.lm2 and without the code 99 counted apart:
#   reader_check.lm2   set, stream and own references: no list, no "not written" line; a 99 is a wrong answer
#   parser_random.lm2  families 1 to 23; the generator's atom mark is 250U (internal, never a Reader answer)
#   doc_examples.lm2   every block of html/LMX_grammar.en.md and html/LMX_semantics.en.md; a refusal (code 99 included) is red
# Proof (22 December 2026): origin/main 5fa85a89c, with kernel/reader.lm2, operations.lm2, writer.lm2 and tests/builder_pair.lm2
# of commit 2b150b712 (fifth), these three files, kernel-3/tests/reader-own-reference.txt (349 records) and the two html pages;
# tests/not-written.lm2 absent. reader_check PASS (wrong 0), parser_random PASS (mismatches 0), doc_examples PASS (red 0),
# builder_pair PASS (fifth's version). main's builder_pair fails with this Reader: exit 90 at its line 179, a check that expects
# code 99 for f(:int 5); fifth's version replaces that check.
# The lead puts these files into lmx-dev/kernel-3/tests with fifth's Reader and then deletes tests/not-written.lm2.
