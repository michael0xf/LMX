# The sentences of the redactions against the author's own words (plan 69; mac-opus, begun 29 December 2026)

The author, 29 December: «Это все обсуждалось но Астра записала видимо криво как всегда». The rule: AGENT_RULES.md#a-redaction-is-a-draft. Three rules
were turned that day: `[2][3]int` and a flat list, the launched text as an actor, the type input that «takes no position».

**What is looked for:** a sentence of html/LMX_semantics that brings a MECHANISM, a BAN or an EXCEPTION, and came with a redaction (3ac52c293,
c2ae59ed5, Astra's later patches). An explanation, an example and a repetition are passed over.

**Order:** chapter 6, 7, 15, 17, 3; about one a day. The tables of the graph stay first.

**Where the older text is.** The history of this repository begins with 3ac52c293, so `git log -S` and `git blame` stop there. The whole history, from 19
September, is in the clone of GitLab, `/Users/mtk0xf/nyahska_planet/git/gitlab/lmx` (reading alone): `git log --all -S'words' -- html docs LMX_blog`.

**Where the author's words are:** docs/DECISIONS.md, provenance/semantics-sources (l1.txt, older.txt), LMX_blog and its history in both clones, the pages of
fable_pc in dev/k3-actors/fable.

**The journal is the first source.** LMX_blog holds the author's clarifications with his words verbatim; only 79 files are in this tree. All 392 of the
whole history were gathered into `build/texts/journal` (generated: from the clone of GitLab, the last text of each file). mac-finder makes ONE index of his
words for every chapter, `dev/k3-work/mac-finder/AUTHOR-WORDS-INDEX.tsv`: date, file, subject, chapter, the quotation whole. A sentence of the book is held
against it by SUBJECT: the author did not speak in the words of the book, so a search by the words of the sentence finds nothing and proves nothing (the
first table of chapter 6 said «none» 89 times of 90 for that reason).

**The table** (`CH06.tsv`, …): the sentence (ru) · its line in ru and en · the commit that brought it · the text it replaced, if there was one · the author's own
words, verbatim, with date and file, or «none» · the verdict: «his words», «follows from his words», «none», «against his words».
mac-finder fills all but the last; I judge; «none» and «against» go to fable_pc, one by one where they matter. No sentence of the book is changed without the
author's word.
