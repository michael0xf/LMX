# The sources a4_graph2.py could not compare, read whole by the base tool and by the candidate: the claim of the witness
# is that neither class is brought by A4.
#   - `print-refused`: the candidate does not print the graph of the whole reading; the base must not print it either.
#   - `timeout`: a reading in parts did not end in 900 s; the whole `check` of the base must not end within HANG seconds
#     either (the candidate is measured alike).
# One line a source; the last line counts them.
#   python -I a4_refused_base.py BASE_GRAPH CANDIDATE_GRAPH GRAPH2_TSV
import io
import subprocess
import sys

HANG = 120


def whole(exe, path, bound):
    try:
        done = subprocess.run([exe, "0", "entry", "0", "--", "check", path], stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                              timeout=bound)
    except subprocess.TimeoutExpired:
        return "timeout", 0
    return done.returncode, 1 if b"the graph does not print" in done.stderr else 0


def main():
    base, candidate, tsv = sys.argv[1:4]
    with io.open(tsv, encoding="utf-8") as handle:
        rows = [item.rstrip("\n").split("\t") for item in handle.readlines()[1:] if item.strip()]
    refused = sorted({cells[8] for cells in rows if cells[6] == "print-refused"})
    hanging = sorted({cells[8] for cells in rows if cells[6] == "timeout"})
    both = 0
    for path in refused:
        base_code, base_refused = whole(base, path, 900)
        cand_code, cand_refused = whole(candidate, path, 900)
        both += 1 if base_refused and cand_refused else 0
        print("BASE-PRINT %s | base exit %s refused %d | candidate exit %s refused %d"
              % (path, base_code, base_refused, cand_code, cand_refused))
    hang = 0
    for path in hanging:
        base_code, _ = whole(base, path, HANG)
        cand_code, _ = whole(candidate, path, HANG)
        hang += 1 if base_code == "timeout" and cand_code == "timeout" else 0
        print("BASE-HANG %s | base whole check: %s | candidate whole check: %s (bound %d s)" % (path, base_code, cand_code, HANG))
    print("BASE-PRINT-END sources %d | refused by both %d | timeouts %d | hang on the base too %d"
          % (len(refused), both, len(hanging), hang))
    return 0 if both == len(refused) and hang == len(hanging) else 1


if __name__ == "__main__":
    sys.exit(main())
