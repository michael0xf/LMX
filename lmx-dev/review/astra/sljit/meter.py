"""Count C name requests only during native compilation and invocation."""
from pathlib import Path
import re
import sys

path = Path(sys.argv[1])
src = path.read_text()
# Preserve the original entry name in the registration tables.
matches = list(re.finditer(r'^static int (l_NativeTest_NativeTest_run_[0-9a-f]+)\(KernelLmx \* lm0_graph\)\n\{\n', src, re.M))
if len(matches) != 1:
    sys.exit("native probe entry missing or ambiguous")
start = matches[0]
wrapper = """static int test_body(KernelLmx * lm0_graph);
%s    unsigned long before = name_count;
    int rc = test_body(lm0_graph);
    if (rc || name_count != before)
        return rc ? rc : 98;
    puts("PASS native, 0 C names");
    return 0;
}
static int test_body(KernelLmx * lm0_graph)
{
""" % start[0]
src = src[:start.start()] + wrapper + src[start.end():]
src, n = re.subn(r'^(static char \* l_L1CName_L1CName_name_[0-9a-f]+\(.*?\)\n\{\n)',
                 r'\1    ++name_count;\n', src, flags=re.M)
if n != 1:
    sys.exit("L1CName entry missing or ambiguous")
Path(sys.argv[2]).write_text('static unsigned long name_count;\n' + src)
