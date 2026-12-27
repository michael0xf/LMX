#!/usr/bin/env python3
# argument_path_test.py (mac-haiku, 26 December 2026): the shape the debugger's chain names (224 walk.lm2:22770: a step that meets a field of a
# pointer's group sets the container to 0; a path that is an argument of a call then asks the places of container 0 and reports no memory).
# S1 is the smallest program of that shape: a call Take\make(p\value 0) whose first argument walks through p :@Box to its field value.
# S0 has the same path outside a call; S2 has a plain argument. Probe: kernel_status's form.   python3 -B argument_path_test.py TOOL
import pathlib, sys
ROOT = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
HERE = ROOT / "dev/k3-work/mac-haiku/hunt14"
TOOL = pathlib.Path(sys.argv[1]).resolve()
LOGS = ROOT / "build/mac-haiku/hunt14"
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "docs/spec/patterns/LMX_Fn_Receivers/tools"))
import kernel_status as ks  # noqa: E402
import minimize_fn14 as m  # noqa: E402

def probe(path):
    return ks.PROBE.format(body=f"        method :@ @({path})\n        return: method != 0") + ks.ENTRY

PROGS = {
    "S0_control_path_not_argument": "Box:\n    value :int 1\nHolder:\n    return: int\n    p :@Box\n    m:\n        return: (cast: (int) p\\value)\n",
    "S1_path_as_call_argument": ("Box:\n    value :int 1\nTake:\n    return: int\n    value :int\n    count :int\n    make:\n        return: count\n"
                                 "Holder:\n    return: int\n    p :@Box\n    m:\n        return: Take\\make(p\\value 0)\n"),
    "S2_control_plain_argument": "Take:\n    return: int\n    value :int\n    count :int\n    make:\n        return: count\nHolder:\n    return: int\n    m:\n        return: Take\\make(7 0)\n",
}

def main():
    LOGS.mkdir(parents=True, exist_ok=True)
    rows = ["program\texit\tfirst line of the tool"]
    (HERE / "argument-path-tests").mkdir(exist_ok=True)
    with open(LOGS / "argument-path-test.log", "w", encoding="utf-8") as log:
        for name, group in PROGS.items():
            source = group + probe("Holder\\m")
            (HERE / "argument-path-tests" / f"{name}.lm2").write_text(source, encoding="utf-8")
            ok, code, first = m.judge(source, TOOL, log, name)
            rows.append("\t".join([name, code, first[:150]]))
            print(f"{name}: exit {code}: {first[:110]}", flush=True)
    (HERE / "argument-path-test.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
