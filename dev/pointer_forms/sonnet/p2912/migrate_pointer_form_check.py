"""Check the migrated rows on a4b: each row is run as the set runs it (`graph_trans-prod.exe 0 entry 0 -- run FILE 1`), old and new; the row builds when GRAPH-BEFORE-BEGIN is printed and no build error
is reported. Prints row, old answer, new answer, built. Also scans the remaining old-form lines with a TYPE word."""
import concurrent.futures
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path("C:/Nyasha_Planet/LMX")
EXE = ROOT / "build2/opus-lw/stage-a4b/opus-a4b-graph02/graph_trans-prod.exe"
NEW = ROOT / "dev/pointer_forms/sonnet/s5/tests/graph"
OLD = ROOT / "selfbuild/tests/graph"
ROWS = ("char schar short long llong float double flong signed uchar ushort unsigned uint ulong ullong size_t Boolean bool _Bool "
        "u8 uint8 u16 u32 u64 i8 int8 i16 i32 i64 f32 f64 int").split()
LEFT = re.compile(r"@:[ \t]+[A-Za-z_]\w*[ \t]+(?:" + "|".join(ROWS) + r")(?=[ \t;)]|$)")


def run(path):
    done = subprocess.run([str(EXE), "0", "entry", "0", "--", "run", str(path), "1"], capture_output=True, timeout=300, stdin=subprocess.DEVNULL)
    text = (done.stdout + done.stderr).decode("utf-8", "replace")
    answer = re.search(r"graph: run answered (\d+)", text)
    built = "GRAPH-BEFORE-BEGIN" in text and "build answered" not in text and "graph: build" not in text and "unknown" not in text.split("GRAPH-BEFORE-BEGIN")[0]
    return (answer.group(1) if answer else ("ok" if done.returncode == 0 else "rc%d" % done.returncode)), built, text


def one(name):
    old_answer, old_built, _ = run(OLD / name)
    new_answer, new_built, text = run(NEW / name)
    return name, old_answer, new_answer, new_built, text.split("GRAPH-BEFORE-BEGIN")[0][:100].replace("\n", " ")


names = sorted(p.name for p in NEW.glob("*.lm3"))
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
    for name, old, new, built, head in pool.map(one, names):
        print("%s\told=%s\tnew=%s\tbuilds=%s\t%s" % (name, old, new, "yes" if built else "NO", head if not built else ""))
left = 0
for p in sorted(OLD.glob("*.lm3")):
    target = NEW / p.name if (NEW / p.name).exists() else p
    for i, line in enumerate(target.read_text(encoding="utf-8").splitlines(), 1):
        if not line.lstrip().startswith("#") and LEFT.search(line):
            left += 1
            print("LEFT", p.name, i, line.strip()[:100])
print("left", left)
