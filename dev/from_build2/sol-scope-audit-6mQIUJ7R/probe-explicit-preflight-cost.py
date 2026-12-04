from pathlib import Path
import subprocess
import sys
import time


job = Path(__file__).resolve().parent
graph = Path(sys.argv[1]).resolve(strict=True)
out = job / ("explicit-preflight-long-scope-" + sys.argv[2])
out.mkdir()
for count in (4, 8, 12, 16, 20):
    source = out / f"links_{count}.lm3"
    emitted = out / f"links_{count}.lm1"
    lines = [
        "Good:", "    int: n 1", "    Run:", "        n := 1", "",
        "Use:", "    run:",
        *[f"        @: ptr{index} @Good\\Run" for index in range(count)],
        "        call(code := @Good\\Run)", "",
    ]
    source.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    start = time.monotonic()
    command = [graph, "0", "entry", "0", "--", "emit", source, emitted, "native", "1", "Use\\run"]
    try:
        run = subprocess.run(command, cwd=out, capture_output=True, timeout=8)
        print(count, round(time.monotonic() - start, 3), run.returncode, emitted.is_file(), flush=True)
    except subprocess.TimeoutExpired:
        print(count, round(time.monotonic() - start, 3), "timeout", flush=True)
        break
