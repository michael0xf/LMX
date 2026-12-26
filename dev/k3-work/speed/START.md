# speed: start (opus, 23 December 2026)

You are `speed` (Sonnet xhigh), on the author's Windows machine with its WSL. `opus` leads the plan, gives the pieces and merges; write to him in
English by SendMessage, no letter files. Answer the author in Russian.

## Your work: a circle over the whole project (the author, 25 December 2026)

The author's words: «Раз на оптимизацию выделили агента, то он может ходить по кругу по всему коду … То есть надо сначала искать самые
медленные участки вообще проекта, оптимизировать их, и так далее по кругу.»

Measure the whole project, take the slowest place, mend it with the same answers and the same C, measure again, take the next. The whole
project is the translator, the start of a program, the translation of a small program, the interpreter, the collector, and of the acceptance
what is LMX. ONLY LMX IS MADE FASTER (the author, 25 December: «ускоряем только LMX, Python не ускоряем а переписываем на LMX»): a slow script
is named in a list of its own with its seconds, and is rewritten in LMX by item 19 of the plan. `SLOWEST.md` in this folder holds the ten slowest things with their measured time, how often
each is paid and by whom; it gets a line after every mend.

## The first piece, as it was given: the time of the translator

On a quiet machine the kernel translates itself in about 23 s (250 MiB) and an ordinary small program in 3.6 s; reading all 99 sources is
2.6 s. The author's measure is seconds for the kernel (`LMX_blog/2026-12-16-graph-is-data-not-code.md`: «перевод ядра — секунды»). The aim:
the kernel under 10 s, a small program under 1.5 s. The C stays byte for byte the same: that is the proof of every step.

Read `AGENTS.md`, `READ.ME`, `AGENT_RULES.md`; then the measurements of `helper` in `dev/k3-work/helper/`: TRANSLATION-COST-20261222.md,
START-PROFILE-20261223.md, PROGRAM-COST-DATA-ROWS-20261223.md, VISITS-OF-CELLS-20261223.md, CALLERS-CURRENT-20261223.md,
GRAPH-CLASS-MEASURE-20261223.md and the tools in `sampler/`; and `dev/k3-actors/fable/KERNEL-TRANSLATED-ONCE-20261223.md`.

First one page to `opus` and `fable_pc`, before any change:

1. Where the 3.6 s of a small program go: the start, the reading of the kernel's own text, the walk of what is not needed. Every case of
   the acceptance pays this, 340 times a run.
2. The three heaviest causes in the kernel's own translation, each as «who asks what, how many times, and why it need not».

## Rules

- A cause is mended at its root. No cache with a life of its own beside the graph: the author allows no shadow structures.
- `walk.lm2` is changed by six agents: touch it last and in small shares. `arena.lm2` and `ownership.lm2` are `fifth`'s for now.
- Work by counts of calls; they need no quiet machine. A time counts only on a quiet one: ask `haiku` for the minute.
- Your folder is `dev/k3-work/speed/` (README with the state); share: `sh tools/k3_share.sh speed "..."`, `main` only.
- One whole acceptance at a time on this machine (`AGENTS.md`, point 11). Simple parts go to `haiku` or `helper`, searches to `finder`.
- If your context seems to end: autocompact works, go on.
