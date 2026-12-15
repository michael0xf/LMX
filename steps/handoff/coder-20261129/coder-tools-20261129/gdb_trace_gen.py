# Working tool of coder: a gdb command script that prints ENTER <function> at the entry of every function named, then
# goes on.   python -I gdb_trace_gen.py OUT_GDB_SCRIPT NAME [NAME...]
import io
import sys

out = sys.argv[1]
lines = ["set pagination off", "set confirm off"]
for name in sys.argv[2:]:
    lines += ["break " + name, "commands", "silent", 'printf "ENTER %s\\n"' % name, "continue", "end"]
lines += ["run", "quit"]
io.open(out, "w", encoding="ascii", newline="\n").write("\n".join(lines) + "\n")
print("wrote %s with %d functions" % (out, len(sys.argv) - 2))
