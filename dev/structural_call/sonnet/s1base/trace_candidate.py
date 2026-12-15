"""The four S1 traces on a candidate (OPUS-SONNET-S1-BUILDER-20261129-17): gdb over the native binaries of
dev/structural_call/opus/s1_accept.sh, in the lmx-dev sandbox-build slot; nothing is built and no lock is taken.

    python -I -B trace_candidate.py LABEL                 build2/opus-s1/LABEL/accept/native/NAME/p-prod.exe
    python -I -B trace_candidate.py LABEL --native DIR    the binaries DIR/NAME/p-prod.exe instead (the base: a check
                                                          of this script)

Writes build2/sonnet-s1base/cand-LABEL-NN/: the traces, report.txt with the facts taken from them and the lines of the
candidate's kernel source (build2/opus-s1/stage-LABEL/src/l2src).
"""
from pathlib import Path
import hashlib
import re
import subprocess
import sys
import time

ROOT = Path("C:/Nyasha_Planet/LMX")
HERE = Path(__file__).resolve().parent
OUT = ROOT / "build2/sonnet-s1base"
DRIVER = ROOT / "build2/lmx_dev/native/lmx-dev.exe"
GDB = Path("C:/Qt/Tools/mingw1310_64/bin/gdb.exe")
PLAN = {"a1_short_before": ["SumContext", "sum"], "b1_box": ["Box"], "c1_detached": ["C"], "e1_inner": ["Inner", "x"],
        "d1_grandchild": ["K"], "f1_two_k": ["K"], "g1_chain": ["Box", "Cell"],
        "h2_self_recursion": ["Count"]}


def fwd(path):
    return str(path).replace("\\", "/")


def run_trace(work, name, exe):
    command, trace = work / (name + ".gdb"), work / (name + ".trace.txt")
    command.write_text('python TRACE_OUT = r"%s"\npython WATCH = %r\nsource %s\n'
                       % (fwd(trace), PLAN[name], fwd(HERE / "s1_trace.py")), encoding="utf-8", newline="\n")
    argv = [fwd(DRIVER), "--root", fwd(ROOT), "sandbox-build", "--cwd", fwd(work), "--", fwd(GDB), "-nx", "-batch",
            "-x", fwd(command), "--args", fwd(exe), "0", "entry", "0"]
    for attempt in range(120):
        done = subprocess.run(argv, capture_output=True, timeout=600, stdin=subprocess.DEVNULL)
        said = (done.stdout + done.stderr).decode("utf-8", "replace")
        if "Pipeline busy" not in said:
            break
        time.sleep(5)
    found = re.search(r"sandbox-build log: (.*)", said)
    log = Path(found.group(1).strip()).read_text(encoding="utf-8", errors="replace") if found else said
    (work / (name + ".gdb.log")).write_text(log, encoding="utf-8", newline="\n")
    if "Pipeline busy" in said or not trace.is_file():
        return None
    return trace.read_text(encoding="utf-8").split("\n")


def returns(lines, serial):
    """The return line of the event with this serial number."""
    for line in lines:
        if line.startswith("    <- %s " % serial):
            return line.strip()[3:]
    return "no return seen"


def events(lines, pattern):
    found = []
    for line in lines:
        if re.match(r"\d+ ", line) and re.search(pattern, line):
            found.append((line.split(" ")[0], line))
    return found


def facts_a1(lines):
    said = ["entries into sum (invoke_data_value of sum): %d" % len(events(lines, r"invoke_data_value code \S+\(sum\)"))]
    for serial, line in events(lines, r"operand_read name SumContext"):
        said.append(line + "  =>  " + returns(lines, serial))
    for serial, line in events(lines, r"(data_visible|work_data_visible) name SumContext"):
        said.append(line + "  =>  " + returns(lines, serial))
    for serial, line in events(lines, r"(select_binding|lexical_binding|input_row) name SumContext"):
        said.append(line + "  =>  " + returns(lines, serial))
    for serial, line in events(lines, r"work_data_find_scope name SumContext \| owner 0x"):
        said.append(line + "  =>  " + returns(lines, serial))
    return said


def facts_b1(lines):
    said = [line for _, line in events(lines, r"(replace_leaf|store_path_int|assign_int) owner \S+\(Box\)")]
    said += sorted({line.split(" ", 1)[1] for _, line in events(lines, r"invoke_data_value code \S+\(Step\)")})
    said += [line for line in lines if re.search(r"built .*\\\[\d+\](Box|Step|independent) = ", line)]
    said += [line for line in lines if line.startswith("    built data of the first entry")]
    return said


def facts_c1(lines):
    said = [line for _, line in events(lines, r"(eval_structural|launch_prepared|invoke_data_value) code \S+\(C\)")]
    for serial, line in events(lines, r"work_open_parts code \S+\(C\)"):
        said.append(line + "  =>  " + returns(lines, serial))
    return said


def facts_e1(lines):
    said = []
    for serial, line in events(lines, r"input_next data"):
        answer = returns(lines, serial)
        if "ordinal" in answer:
            said.append(line + "  =>  " + answer)
    for serial, line in events(lines, r"bind_inputs data"):
        said.append(line + "  =>  " + returns(lines, serial))
    for serial, line in events(lines, r"(input_row|select_binding) name (Inner|x)\b"):
        said.append(line + "  =>  " + returns(lines, serial))
    for serial, line in events(lines, r"work_open_(marked|row) data"):
        said.append(line + "  =>  " + returns(lines, serial))
    for serial, line in events(lines, r"(eval_structural|invoke_data_value) code \S+\(C\)"):
        said.append(line + "  =>  " + returns(lines, serial))
    return said


def facts_k(lines):
    """Every lookup of K with its answer, between the entries into the readers, in the order of the run."""
    said = []
    for line in lines:
        if not re.match(r"\d+ ", line):
            continue
        if re.search(r"invoke_data_value code \S+\((Mid|Deep|After)\)", line):
            said.append(line)
        elif re.search(r"(data_visible|work_data_visible|select_binding|lexical_binding|input_row) name K\b", line):
            said.append(line + "  =>  " + returns(lines, line.split(" ")[0]))
    return said + [line for line in lines if re.search(r"built .*(const|K) = ", line)]


def facts_g1(lines):
    said = [line for line in lines if line.startswith("    built ")]
    for serial, line in events(lines, r"(data_visible|select_binding|lexical_binding) name (Box|Cell)\b"):
        said.append(line + "  =>  " + returns(lines, serial))
    return said


def facts_h2(lines):
    said = ["entries into Count (invoke_data_value of Count): %d" % len(events(lines, r"invoke_data_value code \S+\(Count\)"))]
    for serial, line in events(lines, r"(data_visible|select_binding|lexical_binding) name Count\b")[:6]:
        said.append(line + "  =>  " + returns(lines, serial))
    return said


FACTS = {"a1_short_before": facts_a1, "b1_box": facts_b1, "c1_detached": facts_c1, "e1_inner": facts_e1,
         "d1_grandchild": facts_k, "f1_two_k": facts_k, "g1_chain": facts_g1,
         "h2_self_recursion": facts_h2}

label = sys.argv[1]
native = Path(sys.argv[3]).resolve() if len(sys.argv) > 3 and sys.argv[2] == "--native" else ROOT / "build2/opus-s1" / label / "accept/native"
source = ROOT / "build2/opus-s1" / ("stage-" + label) / "src/l2src/lmx_graph_run.lm2"
if not source.is_file():
    source = ROOT / "selfbuild/src/l2src/lmx_graph_run.lm2"
OUT.mkdir(parents=True, exist_ok=True)
number = 1
while (OUT / ("cand-%s-%02d" % (label, number))).exists():
    number += 1
work = OUT / ("cand-%s-%02d" % (label, number))
work.mkdir()
report = ["candidate %s; kernel source %s %s" % (label, fwd(source), hashlib.sha256(source.read_bytes()).hexdigest()[:16])]
kernel = source.read_text(encoding="utf-8").split("\n")
for function in ("lmx_graph_input_row", "lmx_graph_select_binding", "lmx_graph_lexical_binding", "lmx_graph_operand_read",
                 "lmx_graph_data_find_scope", "lmx_graph_work_data_find_scope", "lmx_graph_input_next",
                 "lmx_graph_work_open_parts", "lmx_graph_data_visible", "lmx_graph_work_data_visible", "lmx_graph_eval_structural", "lmx_graph_launch_prepared"):
    at = [i for i, line in enumerate(kernel, 1) if line.startswith("fn: %s " % function)]
    report.append("%s starts at line %s" % (function, at[0] if at else "?"))
    if function == "lmx_graph_operand_read" and at:
        for i in range(at[0], at[0] + 80):
            if kernel[i - 1].strip() == "return: 3":
                report.append("  its answer 3 at line %d" % i)
                break
for name in PLAN:
    exe = native / name / "p-prod.exe"
    report.append("== " + name)
    if not exe.is_file():
        report.append("no binary " + fwd(exe))
        continue
    report.append("binary %s %s" % (fwd(exe), hashlib.sha256(exe.read_bytes()).hexdigest()))
    lines = run_trace(work, name, exe)
    if lines is None:
        report.append("no trace (the slot stayed busy or gdb gave none): not a result")
        continue
    report += [line for line in lines if line.startswith("no symbol")]
    ended = [line for line in lines if line.startswith("exit ")]
    if not ended:
        report.append("the trace has no exit line (see %s.gdb.log): not a result" % name)
        continue
    # The driver was started with entry 0: its exit says nothing about the program's value (s1_accept judges that).
    report.append("traced to the end; driver %s under entry 0" % ended[-1])
    report += FACTS[name](lines)
(work / "report.txt").write_text("\n".join(report) + "\n", encoding="utf-8", newline="\n")
print("\n".join(report))
print(work)
