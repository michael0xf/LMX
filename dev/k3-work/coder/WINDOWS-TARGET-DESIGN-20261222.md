# A target as a field of the recipe (design, one page; coder, 22 December 2026; for fable_pc and Opus)

Paper only. Facts of the platform places: `dev/k3-work/haiku/WINDOWS-TARGET-INVENTORY-20261222.md`. The author's measure
of what moves to a platform: the imprint, «минимально необходимая для развертывания на новой платформе … та же самая часть
которая необходима для старта бинарника» (`LMX_blog/2026-12-21-imprint-carries-the-minimal-part.md`). TinyCC only; nothing
is built on Windows by this.

## What holds the target today

- `kernel/target.lm2`: a constant, the kernel's own (`win` or `linux`), chosen by its own `os:` branch.
- `kernel/unit.lm2:132`: that word picks the branch of an `os:` block for the include items and registries of the unit.
- `kernel/walk.lm2:4923`: in method bodies the branch is picked by `state\target`, **which nothing sets**: a body always
  takes `default:`, whatever the constant says. A Windows unit would get Windows includes and Linux bodies.
- The compiler's switches and libraries stand in six scripts (`build_from_seed.sh`, `generations_wsl.sh`,
  `acceptance_by_tool_wsl.sh`, `daily_wsl.sh`, `tool_check_wsl.sh`, `syntax_build_wsl.sh` through `native_syntax.py`).

## The recipe

```lmx
recipe:
    components: arena types records names parser graph expression binding translator l1 cdoor interpreter thread
    product: "lmx.c"
    imprint: "imprint.lm2"
    targets:
        linux:
            switches: "-DLMX_USE_PTHREAD_TLS=1" "-DLMX_USE_LIBATOMIC=1" "-pthread"
            libraries: "atomic"
    checks:
```

- A row of `targets` is named by the word of the `os:` branch: `win` takes `win:`, `linux` takes `default:` (there is no
  `linux:` branch). No second field says the branch.
- `switches` and `libraries` are what a C compiler needs for that target's C. A library is its name; where the compiler
  and a library's file are on a machine is no fact of the target and stays with `CC` and the script.
- The `win` row is written when a build proves its contents. Nothing is guessed into it now.

## Which target a translation is for

The tool takes a fifth launch value, the name of a row; without it, the kernel's own (`Target\target\name()`). The product
still depends on the launch values alone (`kernel/tool.lm2:17`). A name with no row is refused. The chosen word goes to
the unit (in place of the constant at `unit.lm2:132`) **and** to the walk's `state\target`.

## What the scripts read

A shell cannot read LMX, and the first step on a platform is to compile the seed's C before any tool exists. So the tool
writes beside `lmx.c` a file `lmx.build` from the chosen row:

```text
target=linux
switches=-DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -pthread
libraries=atomic
```

The seed is committed as `seed/<target>/lmx.c` with `seed/<target>/lmx.build`; `build_from_seed.sh [<seed folder>]` compiles
by that file and compares both with what the tool writes, as it compares the C. The other scripts read the file of the
product or of the seed they compile; none holds a switch of its own. `seed/linux` stays where it is.

## Steps, each proved by generations and the acceptance

1. `targets` with the `linux` row; the tool writes `lmx.build`; the scripts read it. Proof: the C is byte for byte what it
   is today, the seed reproduces itself with both files.
2. The fifth launch value and `state\target`. Proof: without the value the C is unchanged; with `win` (a row in a test's
   own recipe) the unit holds `<windows.h>` and `GetCurrentThreadId`, the bodies no `pthread_create`. The C is not compiled.
3. What `win` still lacks in the sources, found by reading that C: `<dirent.h>` stands outside `os:`
   (`platform.lm2:4`, `opendir`/`readdir`); «an absolute path begins with `/`» (`l1_platform.lm2:65`). Each moves into its
   `os:` branch.

## Open, for your word

- The fifth launch value (above) against one recipe per target: one recipe keeps one list of components.
- A first Windows build is its own step, later. The archive's record of it (`lmx-dev/old/kernel-draft/VERIFICATION.md:405`)
  used TinyCC 0.9.28rc, `__thread`, its own atomics header and met `sizeof(long double)` 8 against 16; which TinyCC a
  Windows target names is for then.
