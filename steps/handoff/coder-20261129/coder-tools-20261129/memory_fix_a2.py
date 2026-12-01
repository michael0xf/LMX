# Working tool of coder: three exact edits of the memory note of the slice (a regex means a script file).
#   python -I memory_fix_a2.py MEMORY_FILE
import io
import sys

path = sys.argv[1]
text = io.open(path, encoding="utf-8").read()
lines = text.split("\n")
done = [False, False, False]
for k, line in enumerate(lines):
    if line.startswith("**A2 design (CONFIRMED by Sol):**") and " Tests pinned FIRST by" in line:
        lines[k] = line[:line.index(" Tests pinned FIRST by")] + (
            " Code was assembled by `Temp/lmx_coder_assemble/a2_make.py REPO PARTS` (parts in `p0mix-a2/parts/`, a reviewed dry copy in "
            "`p0mix-a2/dry/`); the tests were pinned BEFORE each candidate by `a2_controls.py REPO BASE_GRAPH CONTROLS --write`.")
        done[0] = True
    if line.startswith("**A2 candidates (28 Nov evening):**") and "coder-p0a205" not in line:
        lines[k] = line + (
            " 5 `coder-p0a205` (stage `stage-p0a2-05`, chain 19:05 to 19:20, acc `p0mix-a2/a2-05/`) = candidate 4 + the lazy prefix "
            "(`prefix_done` of `LmP0LayoutScan`: the indent and the dots of the line a scan starts on are read once the first byte that "
            "is neither has arrived; found by the corpus in parts on `invalid_paren_bounded_level_return.lmx`) -- PUBLISHED.")
        done[1] = True
    if line.startswith("**Shared-checkout rule in force:**") and "`700d288e5` at 16:35 SP 28 Nov." in line:
        lines[k] = line.replace("HEAD = origin/main = `700d288e5` at 16:35 SP 28 Nov.", "HEAD = origin/main = `9d0dbf6db` at 20:11 SP 28 Nov.")
        done[2] = True
if done != [True, True, True]:
    raise SystemExit("MEMORY-REFUSED: %r" % done)
io.open(path, "w", encoding="utf-8", newline="\n").write("\n".join(lines))
print("memory note edited: %r" % done)
