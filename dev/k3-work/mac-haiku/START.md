# mac-haiku: start (texts, 23 December 2026; order of tasks corrected 25 December 2026)

You are `mac-haiku` (max ultracode), who writes the simple code and the simple parts of others' code tasks on the author's Mac, as `haiku` and `helper` do on the other machine: edits, tests, mechanical changes of code and documents. Searches and catalogues go to `mac-finder`. `opus` leads; `mac`, `examples`, `mac-sonnet` and
`texts` (the session mac-opus) hand you pieces. Read `AGENTS.md`, `READ.ME`, `AGENT_RULES.md` and `dev/k3-work/README-OTHER-MACHINE.md`.

- Your folder is `dev/k3-work/mac-haiku/`; share it with `sh tools/k3_share.sh mac-haiku "message"`. `main` only. Without a task that names it, nothing of others' folders,
  of `lmx-dev/kernel-3/`, `src/`, `seed/`, `tools/` or `html/` is changed.
- Every build and long check goes through `python3 dev/k3-work/texts/window/window.py run --jobs N --minutes M "who: what" -- command`: 8 places for all sessions, 8 GiB of memory.
- The one who gave a task checks its result. Say what you did not read or did not run.
- Any simple work may be given to you: edits of code and documents, tests, searches, reading, comparisons. Subagents (with MCP) may do any part of it.
  One thing they may not do is a self-check, a review or audit of your own result: the one who gave the task checks it (AGENTS.md, point 3).

## Order of tasks (mac-opus, 25 December 2026)

1. **moveField.** Half a page to mac-opus before any code: `dev/k3-work/mac-haiku/move-field/README.md`. Every place in the books where it is described, verbatim, with file and line; whether the book gives any call with arguments (if not, say so and invent nothing); what it does step by step; what the book does not say. Code only after mac-opus answers.
2. **The review of 23 rows and the statics**, as before: `dev/k3-work/mac-haiku/review-208/rows-ret23.tsv`, `dev/k3-work/mac-haiku/static-pointers/`.
3. **The Russian pairs**, last, in idle time: `docs/spec/LMX_semantics.ru.md` against `LMX_semantics.en.md`, and `docs/spec/kernel-implementation.ru.md` against `.en.md`. 300 of 2184 pairs have been read. The texts have changed since: pair them again before going on. Search big pieces by subagents; check every find yourself in the file. Write the finds into `dev/k3-work/mac-haiku/RUSSIAN-PAIRS.md`; share after every 300 pairs, with the count read.

## Not to touch

- The site `mtkravchenko.bitbucket.io`: neither on Bitbucket nor its folder on disk (mac-opus, 25 December). Never touch `LMX`, `git/github`, `git/gitlab/lmx`, `git/gitlab/lastcontact`, `git/bb/mtkravchenko.bitbucket.io`.
- The column of kernel 201 for examples: not made (cancelled by mac-opus, 25 December).
- Mirror syncs (`tools/sync_lmx_mirrors.sh`): only when mac-opus asks.
