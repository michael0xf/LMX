# Working tool of coder for the slice P0/MIX A3: what the hosted frontend does with a `py.` head once the P0 admits it.
# The P0 of the base refuses every `py.` form at the dot, so the frontend never saw one. Three small programs are translated
# by hand by the base's and by the candidate's frontend (the fixed parts convert.lm2 and primitive.lm2), and the answers
# are written side by side: the exit, the diagnostics, and whether the L1 holds a call through the C door (`c.`).
#   python -I a3_hosted_probe.py BASE_STAGE BASE_TAG CAND_STAGE CAND_TAG OUT_DIR
import io
import os
import subprocess
import sys

EXIT = 'send: exit(exit_code: run(); stdout: ""; stderr: "")\nreturn\n'
PROGRAMS = [
    ("p1_py_call", "fn: run () int\n    x: py.abs(-7)\n    return: x\nend: run\n" + EXIT),
    ("p2_py_dotted", "fn: run () int\n    return: py.math.factorial(6)\nend: run\n" + EXIT),
    ("p3_c_call", 'include: "<stdlib.h>"\nfn: run () int\n    return: c.abs(-7)\nend: run\n' + EXIT),
    ("p4_py_bare", "fn: run () int\n    x: py.abs\n    return: 1\nend: run\n" + EXIT),
    ("p5_py_empty", "fn: run () int\n    x: py.\n    return: 1\nend: run\n" + EXIT),
]


def hosted(stage, tag, source, target):
    done = subprocess.run([stage + "/%s-feh01/l2trans.exe" % tag, "0", "entry", "0", "--", source, "l2src/convert.lm2",
                           "l2src/primitive.lm2", target], stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                          cwd=stage + "/src", timeout=600)
    out = done.stdout.replace(b"\r\n", b"\n").decode("utf-8", "replace")
    err = done.stderr.replace(b"\r\n", b"\n").decode("utf-8", "replace")
    text = ""
    if os.path.exists(target):
        text = io.open(target, encoding="utf-8", errors="replace").read()
        os.remove(target)
    return done.returncode, out + err, text


def main():
    base, btag, cand, ctag, out_dir = sys.argv[1:6]
    os.makedirs(out_dir, exist_ok=True)
    for name, program in PROGRAMS:
        source = out_dir + "/" + name + ".lm2"
        with io.open(source, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(program)
        answers = []
        for stage, tag in ((base, btag), (cand, ctag)):
            target = out_dir + "/%s-%s.lm1" % (name, tag)
            try:
                code, log, l1 = hosted(stage, tag, source, target)
            except subprocess.TimeoutExpired:
                answers.append(("TIMEOUT", "", ""))
                continue
            errors = [line.strip() for line in log.split("\n") if "error" in line.lower() or "refus" in line.lower()]
            answers.append((code, errors[:3], l1))
        (code_b, errors_b, l1_b), (code_c, errors_c, l1_c) = answers
        print("== %s | %s" % (name, program.replace("\n", " / ")))
        print("   base      : exit %s | L1 %d lines | %s" % (code_b, len(l1_b.split("\n")), " ; ".join(e[:200] for e in errors_b)))
        print("   candidate : exit %s | L1 %d lines | %s" % (code_c, len(l1_c.split("\n")), " ; ".join(e[:200] for e in errors_c)))
        if l1_c:
            door = [line.strip()[:160] for line in l1_c.split("\n") if "c." in line or "abs" in line or "factorial" in line]
            print("   candidate L1, the lines with the name or the C door: %s" % (" ; ".join(door[:6]) if door else "none"))
        if name == "p3_c_call":
            print("   the C call gives the same L1 as the base: %s" % (l1_b == l1_c and l1_c != ""))
    print("A3-HOSTED-PROBE-END")


if __name__ == "__main__":
    main()
