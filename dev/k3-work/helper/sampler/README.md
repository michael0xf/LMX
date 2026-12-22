# Sampler of the translator (helper, 22 December 2026)

Order of Opus (22 December): a sampler that does not touch the C of the tool. It is a shared library loaded by `LD_PRELOAD`:
its constructor starts `ITIMER_PROF` (CPU time, 5 ms) with a `SIGPROF` handler. The handler takes the program counter and
three return addresses (frame pointers) and writes each record at once with `write(2)` into `SAMPLER_OUT`. No gdb and no
rights are needed.

## Files

- `sampler.c` — the library (pinned TinyCC 0.9.27, `-shared`). It uses no `atexit`: the atexit of the TinyCC runtime is not
  glibc's, so a dump at exit never ran in the first version; the records are written as they are taken.
- `build.sh OUTDIR TOOL_C` — builds `libsampler.so`, `lmx_g` (the tool's C with `-g`: the shared tool is stripped, `nm` shows no
  symbols), and `selftest`. Binaries go to OUTDIR, a git-ignored run folder.
- `selftest.c` — a program with known functions (`spin_leaf` is the work, called by `spin_mid`, called by `main`).
- `analyze.py BINARY SAMPLES [TOP]` — names the records with `nm -n`: the first TOP functions by self time, and for the first
  three their callers (immediate, and two levels).

## Use

    sh build.sh RUN/sampler /home/mtk/k3-tool/lmx.c
    LD_PRELOAD=RUN/sampler/libsampler.so SAMPLER_OUT=RUN/samples.bin RUN/sampler/lmx_g RECIPE SOURCES PROGRAM PRODUCT
    python3 analyze.py RUN/sampler/lmx_g RUN/samples.bin 20

The sampled translation must be the same translation as the shared tool's: the C it writes is compared with the known sha of
today's run (`01c8750527c5…`, sources of origin/main 1a46faf44).

## Limits

- The frame pointer chain is followed only inside the main stack (between the interrupted stack pointer and `__libc_stack_end`);
  a record whose frame is not walkable has zeros for the callers.
- A sample inside libc or the loader is named "outside the binary".
- The share is of the samples taken: the timer counts CPU time, so a waiting process gets no samples.
