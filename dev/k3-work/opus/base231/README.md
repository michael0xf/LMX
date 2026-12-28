# The frozen kernel 231 (opus, 28 December 2026)

`kernel-231-over-230.patch`: the folder `lmx-dev/kernel-3/kernel` of the joined tree of 231 (34 parts, tree `9f23cd4632440560510c6ae6e261fe1ef7e724d0` on the Windows machine) over the released 230 (`be5e0b91d`). It is the base of the work on the tables of the graph (work_plan.md, item 54).

```sh
git archive be5e0b91d | tar x -C TREE
cd TREE && git init -q . && git -c core.autocrlf=false apply --whitespace=nowarn PATCH
```

Checked: applied to a clean 230 it gives every file of the frozen folder byte for byte. The joined tree has not passed the whole table yet: a red beside it wants the same row asked of the base.

`tests-231-over-230.patch`: everything else of the same tree: the tests, programs, `tests/parser` and libraries of 231; applied the same way after the first. `acceptance_cases-231.tsv`: the table of 231 (put it over `tools/lmx_dev/acceptance_cases.tsv`). `pair` is known red until the corpus with the fence `###` comes.
