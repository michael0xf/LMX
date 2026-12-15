# By-hand L2 translation of ONE module with a chosen frontend: the first command line of the build record that
# holds the module token is taken, the frontend executable and both output paths are replaced, and the command is run
# with cwd = STAGE/src (the stage is the grandparent directory of the record). Working tool of coder (2026-11-27).
#   python -I one_l2.py RECORD_TXT MODULE_TOKEN FRONTEND_EXE CHECK_DIR [LOG_NAME]
# The outputs are CHECK_DIR/<stem>.h.lm1 and CHECK_DIR/<stem>.lm1; the console output goes to LOG_NAME (default
# CHECK_DIR/<stem>.lm1.log). Prints: exit code, sizes, and the lines of the log that name an error.
import io
import os
import subprocess
import sys


def main():
    record, token, frontend, check = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
    log_name = sys.argv[5] if len(sys.argv) > 5 else None
    chosen = None
    for line in io.open(record, encoding="utf-8", errors="replace").read().splitlines():
        if line.startswith("$ ") and any(word == token or word.endswith("/" + token) for word in line[2:].split(" ")):
            chosen = line[2:]
            break
    if chosen is None:
        print("no command for", token)
        sys.exit(2)
    args = chosen.split(" ")
    args[0] = os.path.abspath(frontend)
    os.makedirs(check, exist_ok=True)
    stem = token.rsplit("/", 1)[-1].rsplit(".", 1)[0]
    header_index = args.index("--header") + 1
    args[header_index] = os.path.join(check, stem + ".h.lm1")
    out = os.path.join(check, stem + ".lm1")
    args[-1] = out
    log = log_name or (out + ".log")
    stage = os.path.dirname(os.path.dirname(os.path.abspath(record)))
    cwd = os.path.join(stage, "src")
    handle = io.open(log, "w", encoding="utf-8", newline="\n")
    done = subprocess.run(args, cwd=cwd, stdout=handle, stderr=subprocess.STDOUT)
    handle.close()
    print("frontend exit %d | out %s (%d bytes) | header %d bytes | log %s" % (
        done.returncode, out, os.path.getsize(out) if os.path.exists(out) else -1,
        os.path.getsize(args[header_index]) if os.path.exists(args[header_index]) else -1, log))
    for line in io.open(log, encoding="utf-8", errors="replace").read().splitlines():
        low = line.lower()
        if "error" in low or "refus" in low or "invariant" in low:
            print("  " + line[:400])


if __name__ == "__main__":
    main()
