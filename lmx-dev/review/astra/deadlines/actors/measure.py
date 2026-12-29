"""Put wall-clock timers around known generated bodies in a new C file."""

from pathlib import Path
import re
import sys

# The translator shortens some identifiers before appending their hash.
NAMES = (
    "Interpreter_arena_service_letter_answer",
    "Interpreter_arena_root_tests_to_int_chec",
    "Interpreter_arena_lexical_result_serve",
    "Tool_lender_holder_above_number_verdict",
    "Tool_arena_launch_run",
    "NcDebug_source_run",
    "NcDebugTarget_program_execute",
    "NcWindow_app_run",
    "NcScript_entry_dispatch",
    "NcScript_program_execute",
)
PROBE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <time.h>

static long long probe_now_ms(void) {
    struct timespec now;
    clock_gettime(CLOCK_MONOTONIC, &now);
    return 1000LL * now.tv_sec + now.tv_nsec / 1000000L;
}
static void probe_print(const char *name, long long started) {
    long long elapsed = probe_now_ms() - started;
    const char *path = getenv("LMX_ACTOR_LOG");
    if (!path) return;
    FILE *file = fopen(path, "a");
    if (!file) return;
    fprintf(file, "%s\t%lld\n", name, elapsed);
    fclose(file);
}
"""


def wrap(match):
    name, stem, args, body = match.groups()
    terms = ", ".join(re.search(r"(\w+)\s*$", item)[1] for item in args.split(","))
    print("timer", stem)
    return f"""static int {name}_body({args})
{body}
static int {name}({args})
{{
    long long started_ms = probe_now_ms();
    int code = {name}_body({terms});
    probe_print("{stem}", started_ms);
    return code;
}}"""


def main():
    if len(sys.argv) != 3:
        raise SystemExit("usage: python3 measure.py lmx.c NEW_FILE.c")
    source = Path(sys.argv[1]).read_text()
    pattern = (r"^static int (l_(" + "|".join(NAMES)
               + r")_[a-f0-9]{16})\(([^\n)]*)\)\n(\{.*?^\})")
    source, count = re.subn(pattern, wrap, source, flags=re.M | re.S)
    if not count:
        raise SystemExit("no measured bodies found")
    index = source.index("/*@ definition")
    with Path(sys.argv[2]).open("x") as out:
        out.write(source[:index] + PROBE + source[index:])


if __name__ == "__main__":
    main()
