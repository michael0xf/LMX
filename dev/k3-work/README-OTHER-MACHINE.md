# Agents on another machine (Mac), 23 December 2026

The lead is `opus` (Windows and WSL). You work on your own checkout of this repository, on `main` only, each in its own folder
`dev/k3-work/<name>/`; nobody but the lead changes `lmx-dev/kernel-3/`, `src/`, `seed/` or `tools/`.

1. The checkout: `git clone --filter=blob:none https://github.com/michael0xf/LMX.git` (the full history is several GB).
2. Read `AGENTS.md`, `READ.ME`, `AGENT_RULES.md`, then your own `START.md`. The author's texts are `html/LMX_grammar.en.md` and
   `html/LMX_semantics.en.md`: they decide. `docs/spec/` is ours and gives way to them. The author's words are in `LMX_blog/`.
3. A share is a commit of your folder: `git pull --ff-only`, then `sh tools/k3_share.sh <name> "what it is, what was run, what was not"`.
   A changed kernel file lies in your folder under its path (`dev/k3-work/<name>/kernel-3/kernel/…`), and `BASE` holds the commit it
   starts from. No branch, no force push, no rebase of what is pushed.
4. Letters: by `SendMessage` to `opus` where your session can reach him; else a file `dev/k3-work/<name>/TO-OPUS.md`, newest first. He
   answers in `FROM-OPUS.md` beside it: pull and look before each new step.
5. The C compiler is TinyCC, and no other compiles the kernel. New code is written in L2. A test is never fitted to the result: an
   unexpected value is a find, told with the sentence of the book it stands against.
