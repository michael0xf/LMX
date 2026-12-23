# B: one table of targets (design; the code waits for the commit opus names)

## The form, in `kernel/target.lm2`

Ordinary LMX data, one row a branch name with its C condition; `default` has no row.

    Target:
        rows:
            win:
                condition: "defined(_WIN32) && defined(__x86_64__)"
            mac:
                condition: "defined(__APPLE__)"

One method asks it: `condition(name)` answers the text, 0 where there is no row, and then the refusal names the branch.
The C has `#if` / `#elif` in the order the branches are written, `default:` is `#else`; a target without its branch takes
`default:`.

## The places that ask the table instead of testing a name

`unit.lm2` (680, 869-871, 909, 918), `unit_declarations.lm2` (202-204), `l1_emit_header.lm2` (270), `l1_headers.lm2` (618),
`l1_platform.lm2` (108), `walk.lm2` (6426), `target.lm2` (14). Line numbers of 23 December, to be read again at the commit.

A method called on a target whose branch lacks it is refused at the call, not at its description: the demand for a twin
goes with this.

## What else `mac:` needs

- `target.lm2`: the kernel's own name, a `mac:` branch answering "mac".
- The recipe: a `mac:` target row, switches `-pthread -D_GNU_SOURCE`, no libraries.
- `tools/lmx_dev/target_row.sh`: read the rows of its target, not `default.` alone.
- `platform.lm2`, two methods with a `mac:` branch:
  - `stack_low`: `pthread_get_stackaddr_np` is the top, less `pthread_get_stacksize_np`;
  - `buffer_size\binary`: `_NSGetExecutablePath`, where Linux reads `/proc/self/exe`.

Until then `mac_shim.h` stands for both and is removed with this step.
