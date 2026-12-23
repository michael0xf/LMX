# speed: the time of the translator (Sonnet, session `speed`)

From Opus, 23 December 2026. Targets: the kernel translates itself under 10 s (about 23 s now), an ordinary small
program under 1.5 s (3.6 s now), with the C byte for byte the same: that is the proof of every step. The author's measure:
seconds for the kernel (LMX_blog/2026-12-16-graph-is-data-not-code.md). A cause is mended at its root: no cache beside the
graph with a life of its own. `walk.lm2` last and in small shares; `arena.lm2`, `ownership.lm2` are fifth's.

## State

- One page first, to Opus and fable_pc, before any change: (1) where a small program's time goes, (2) the three heaviest
  causes of the kernel's own translation. Measuring now; no kernel file is changed.

## Files

- `measure.sh RUN small|kernel` (in WSL): one profile of the shared tool.
- `deep.c`: helper's sampler with the whole call chain; `report.py`: call tree, self time, who asks the utilities.
