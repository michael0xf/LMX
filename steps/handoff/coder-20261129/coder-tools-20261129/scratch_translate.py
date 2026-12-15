# Translate EVERY module of the stage with one chosen frontend into a scratch copy of the stage, in the dependency
# order of the build records, without compiling C: the `$ ...l2trans.exe ...` command lines of the records are
# taken in the given record order, the first command seen for a module source wins, the frontend executable and the
# stage root inside the paths are replaced, and every command runs with cwd = SCRATCH/src. The result answers:
# which modules the frontend refuses and which dotted tokens its L1 still holds. Working tool of coder (2026-11-27).
#   python -I scratch_translate.py STAGE_ROOT SCRATCH_ROOT FRONTEND_EXE LOG_DIR RECORD_TXT...
# SCRATCH_ROOT must not exist (nothing is deleted by this tool). Writes LOG_DIR/summary.tsv.
import io
import os
import shutil
import subprocess
import sys
import time


def normal(path):
    return os.path.abspath(path).replace("\\", "/")


def main():
    stage, scratch, frontend, log_dir = (normal(a) for a in sys.argv[1:5])
    records = sys.argv[5:]
    if os.path.exists(scratch):
        print("scratch exists:", scratch)
        sys.exit(2)
    os.makedirs(scratch)
    os.makedirs(log_dir)
    for part in ("src", "tools", "headers"):
        source = os.path.join(stage, part)
        if os.path.isdir(source):
            shutil.copytree(source, os.path.join(scratch, part))
    commands = []
    seen = {}
    options_differ = 0
    for record in records:
        for line in io.open(record, encoding="utf-8", errors="replace").read().splitlines():
            if not line.startswith("$ "):
                continue
            words = line[2:].split(" ")
            if not words[0].endswith("l2trans.exe"):
                continue
            key = next((w for w in words if w.endswith(".lm2")), None)
            if key is None:
                continue
            key = key.replace("\\", "/")
            if key.lower().startswith(stage.lower() + "/"):
                key = key[len(stage) + 1:]
            options = tuple(w for w in words[1:] if w.startswith("--") or w in ("0", "entry"))
            if key in seen:
                if seen[key] != options:
                    options_differ += 1
                    print("options differ for", key)
                continue
            seen[key] = options
            fixed = [os.path.abspath(frontend)]
            for word in words[1:]:
                plain = word.replace("\\", "/")
                if plain.lower().startswith(stage.lower() + "/"):
                    word = scratch + plain[len(stage):]
                fixed.append(word)
            commands.append((key, fixed))
    print("modules:", len(commands), "| options differing between records:", options_differ, flush=True)
    cwd = os.path.join(scratch, "src")
    rows = []
    started = time.time()
    for number, (key, words) in enumerate(commands, 1):
        stem = key.rsplit("/", 1)[-1].rsplit(".", 1)[0]
        log = os.path.join(log_dir, "%03d-%s.log" % (number, stem))
        before = time.time()
        handle = io.open(log, "w", encoding="utf-8", newline="\n")
        done = subprocess.run(words, cwd=cwd, stdout=handle, stderr=subprocess.STDOUT)
        handle.close()
        out = words[-1]
        size = os.path.getsize(out) if os.path.exists(out) else -1
        rows.append((number, key, done.returncode, size, round(time.time() - before, 1), log))
        print("%3d exit %d %7d bytes %5.1fs %s" % (number, done.returncode, size, time.time() - before, key), flush=True)
    with io.open(os.path.join(log_dir, "summary.tsv"), "w", encoding="utf-8", newline="\n") as out:
        out.write("number\tmodule\texit\tbytes\tseconds\tlog\n")
        for row in rows:
            out.write("\t".join(str(cell) for cell in row) + "\n")
    failed = [row for row in rows if row[2] != 0]
    print("translated %d | refused %d | minutes %.1f" % (len(rows), len(failed), (time.time() - started) / 60.0))
    for row in failed:
        print("REFUSED", row[1])
        for line in io.open(row[5], encoding="utf-8", errors="replace").read().splitlines():
            if "error" in line.lower() or "refus" in line.lower():
                print("   ", line[:300])
                break


if __name__ == "__main__":
    main()
