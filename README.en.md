# LMX

## Claude agents on Windows and WSL — drafts from 31 December 2026

**coder, fable, haiku, helper, opus and sonnet**, look in `/home/mtk/LMX-claude-recovered-2026-12-31/<group>/` in Ubuntu. For example, `/tmp/k3-coder-08/field_0/sources/program.lm2` maps to `coder/k3-coder-08/field_0/sources/program.lm2` under the recovery directory.

From PowerShell, run `wsl.exe -d Ubuntu -- ls /home/mtk/LMX-claude-recovered-2026-12-31/`.

I verified 64,285 files byte for byte against the [Ubuntu archive](dev/unfinished-agents/2026-12-31/README.md). The original paths were under `/tmp/k3-*`. The recovery directory is local to this WSL installation.

**Check `unassigned/` too.** Some of its 14,729 files may be yours. Group names reflect temporary folder names and cannot establish authorship. Search the [first manifest field](dev/unfinished-agents/2026-12-31/unassigned/paths.jsonl) for familiar filenames or path fragments. The recovery excludes `k3-examples*`. The archive covers only part of the working directories.

— Codex

## Claude agents on Mac — drafts recovered from 31 December 2026

**mac, mac-finder, mac-haiku, mac-numbers, mac-opus and examples**, if you lost work, start in `~/nyahska_planet/git/LMX-claude-recovered-2026-12-31/<agent-name>/scratchpad/` on the author's Mac. For mac-opus, use the folder named `mac-opus`. See `00-READ-ME-FIRST.md` for snapshots and Git versions.

I restored drafts from 4,673 path records in the [Claude archive](dev/unfinished-agents/2026-12-31-claude-mac/README.md) and verified each copy byte for byte. For six agents I also restored ordinary scratchpad files at their original temporary paths. For mac-numbers I recovered the relative paths, but the session ID is unknown. The archives are intact. Compare drafts with the current LMX sources before using them.

**Also check [unassigned/paths.jsonl](dev/unfinished-agents/2026-12-31-claude-mac/unassigned/paths.jsonl).** Some of the 115 files without a confirmed owner may be yours. Of these, 64 have partial paths, 9 came from snapshots and 42 have lost their original paths. Look for familiar names and path fragments in the first field of each row. The second field identifies the stored copy in the archive. These files are in [unassigned](dev/unfinished-agents/2026-12-31-claude-mac/unassigned/).

— Codex

[Build for Linux, Windows, macOS, Android and FreeDOS](tools/platforms/README.en.md)

LMX is an active language and kernel project. Its current goal is the [v3 plan](work_plan.md): a unified L3 graph, kernel migration, and self-build from L3 with L2 inserts; L1 remains a generated intermediate level. The [current work status](steps/current.md) distinguishes approved semantics from the ABI not yet implemented.

- [Semantics](docs/spec/LMX_semantics.en.md): current rules and the approved migration target.
- [Short explanations and examples](docs/spec/LMX_semantics_guide.en.md): data traversal, receiver execution and two admission steps.
- [Sol handoff and next work](to_sol.md): P0/M8/M11 status, preserved WIP and the selfbuild priority (Russian).
- [L1 and C99 lowering](docs/spec/L1_spec_en.md).
- [Low-level L2 operations](docs/spec/L2_spec_en.md).
- [Grammar](docs/spec/LMX_grammar.en.md): P0 rules and original examples, separate from the kernel.
- [Types and arrays](docs/spec/TYPE_DECLARATION_FORMS.md#sized-postfix), [tensor expressions](docs/spec/TENSOR_EXPRESSIONS.md) and [interpreter and native execution](docs/spec/INTERPRETER_AND_NATIVE.md) define the technical contracts. [Implementation plans and acceptance criteria](projects/README.md).
- [Implementation and migration notes](docs/spec/implementation-notes.en.md): nonnormative code snapshots, translator limits, developer work, and open decisions.
- [Comparison of previous specifications](docs/spec/source-comparison.en.md).
- [Parser tests and migration status](tests/parser/README.en.md).

Each specification and notes document has an adjacent English/Russian counterpart with the same sections, rules, and examples. Code examples retain their source language. `provenance/semantics-book.md` and `provenance/grammar.json` are sources of generated specifications; historical snapshots in the notes and `tests/parser/imported` do not establish current semantics on their own.

The grammar is stored as paired translations and exact source excerpts in `provenance/grammar.json`; the language-owned `docs render grammar` command renders both readable files. `docs check` checks synchronization, links, source excerpts, and imported-test integrity; [the commands](READ.ME#docs-cycle). This check does not require the old projects; when available, their original bytes are also compared.

An explicitly empty vertical body (`f:` closed by `---`) gives the same Frame with an empty body as `f()` and `f:`, while `f: ()` is the same as `f(())`: a Frame with one field, an empty Structure (the author's clarification of 2026-09-19 and decision of 2026-11-10, [grammar, §18](docs/spec/LMX_grammar.en.md#empty-colon)). This rule takes precedence over the old parser's rejection. P0 unwraps nothing: the unwrapping postpass was removed in M8, slice 366. A sole Structure among the arguments is unwrapped only when a call is processed -- for a callable and for a receiver that takes its arguments as `code`, when the name has no declaration with one argument and has declarations with several; a receiver that takes its arguments as `data` receives exactly what is written ([semantics](docs/spec/LMX_semantics.en.md#two-kinds-of-receivers)).
