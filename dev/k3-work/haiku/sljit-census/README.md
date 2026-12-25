# SLJIT census (haiku, 24 December 2026; sonnet's request)

The first line of every table is the measure, verbatim: «мера: эмиттер достигнут тестовой дорогой (L1 текстом, прочитан второй раз),
это не дорога работающего приложения». The emitter is reached by the test road: the L1 text is read a second time, and no program runs.

## What is here

- `sljit_census.lm2` — the census program (group `SljitCensus`, entry `SljitCensus\run`). It reads the LMX text that the environment
  variable `LMX_CENSUS_PROGRAM` names, reads it as the acceptance does (sys.fromLmx, sys.translate, sys.fromLmx of the L1 text), walks the
  method groups of the program's own definitions in the L1 graph, and gives each method to `SljitEmit\method\compile` without running it.
  Output: `<path> written`, or `<path> fault <N>`; before a fault 15 the line `form <name> kind <K>` names the innermost refused form.
  `LMX_CENSUS_LIST=1` lists the frames of the methods (`frame <group> <name> <cells>`, `formal <group> <name> <kind>`), and
  `LMX_CENSUS_DUMP=1` prints the structure of the program's graph (three levels).
- `sljit_emit.lm2` — a copy of the kernel's emitter (kernel-3/tests/sljit_emit.lm2 of ff24922e5) with three changes that only the census
  uses: the first refusal is kept in `s[207]` (the inner writers of expression and statement), and compile prints it as `form ...`.
  `make_census_emitter.py SRC DST` makes the copy, with an assertion on each anchor. The kernel is not changed.
- `census_build.sh TAG TREE` — one build against a tree (the census is a kernel test: its folder must be the tree's kernel-3/tests). The
  build copies the census and the emitter copy into the tree's tests folder: after a build the tree's emitter must be restored from its archive.
- `case_build.sh TAG TREE TESTFILE ENTRY` — the acceptance's own build and run of a kernel test (used to check the tool on sljit_int: exit 0).
- `census_corpus.py names|run` — the corpus: the 680 rows of the acceptance table (each with its closure of files, as the preparer takes
  them) and the 102 kernel modules. `names` lists the frame names (`names.tsv`); `run` makes each text's census: a listing, the root calls of
  the methods with primitive formals (a method with a pointer, Array or declared formal is not called; it is listed as `not_called`), then the
  census of the augmented text. Four texts run at a time, each in its own folder. Output: `corpus.json`, and each text's folder.
- `census_tables.py corpus.json PREFIX` — `PREFIX-acceptance.tsv`, `PREFIX-kernel.tsv` (one line a text: methods, written, fault 15,
  fault 16, others, the census refusal, the first forms, the methods not called) and `PREFIX-forms-*.tsv` (counters per form; a call of
  a translator label `l_…` is `call (translator label)`).
- `programs/` — small texts for checks: `census_probe.lm2` (no root call: no method reached, as the translator writes only what is reached),
  `census_probe_rooted.lm2` (three methods written), `census_refused.lm2` (a call of a method and a double local: 15 with their forms),
  `census_kernel_ref.lm2` (a call of a kernel function: the form is its translator label).

## Two facts the census rests on (checked here)

- The translator writes only the definitions that the program's root calls reach. The census therefore gives each method a root call
  with zeros for its formals (`census_corpus.py`), and calls only the methods whose formals are primitive.
- The L2 graph of a method group: its `return:` declaration is a frame named `return` whose one cell is the TYPE atom; a `return:`
  statement of a body is a frame named `return` too, with an expression for its cell. The census tells them apart by that cell.

## Caveats

- The census tree is ff24922e5 (the kernel of the first census), not the kernel of 203; its tests folder is restored from the archive
  after each build. The corpus uses that tree.
- A method's path can show its module twice (`A\A\run`): the L1 graph holds a module's group under the module's name; the tables show it once.
