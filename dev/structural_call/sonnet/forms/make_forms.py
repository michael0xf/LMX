"""Write the call form probes: the same body as a graph row (entry Main) and as a hosted L2 program.

Norm: L2 spec #structural-call (C(), C(args), call(C), call(A C)); L2 spec #fn-signature (the SumContext example).
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
COUNTER = ["Counter:", "    int: steps 0", "end: Counter"]
STEP = ["Step:", "    int: x 5", "    add:", "        Counter\\steps := Counter\\steps + x", "    end: add", "end: Step"]
ARGS = ["Args:", "    int: x 2", "end: Args"]
SUM = ["SumContext:", "    int: first", "    int: second", "    return: int", "    sum:",
       "        return: first + second", "    end: sum", "end: SumContext"]
DEF = ["SumDef:", "    int: first 2", "    int: second 3", "    return: int", "    sum:",
       "        return: first + second", "    end: sum", "end: SumDef"]
OBSERVED = ["Observed:", "    int: seen 0", "end: Observed"]

# name -> (declarations, statements, observed place, expected value by the norm)
FORMS = {
    "h01_empty": (COUNTER + STEP, ["Step\\add()"], "Counter\\steps", 5),
    "h02_positional": (COUNTER + STEP, ["Step\\add(2)"], "Counter\\steps", 2),
    "h03_named": (COUNTER + STEP, ["Step\\add(x := 2)"], "Counter\\steps", 2),
    "h04_call": (COUNTER + STEP, ["call(Step\\add)"], "Counter\\steps", 5),
    "h05_call_a_c": (COUNTER + STEP, ["call((2) Step\\add)"], "Counter\\steps", 2),
    "h06_call_named_args": (COUNTER + STEP + ARGS, ["call(args := Args; code := Step\\add)"], "Counter\\steps", 2),
    "h07_call_code": (COUNTER + STEP, ["call(code := Step\\add)"], "Counter\\steps", 5),
    "h16_call_args_structure": (COUNTER + STEP + ARGS, ["call(Args Step\\add)"], "Counter\\steps", 2),
    "h08_value_positional": (OBSERVED + SUM, ["Observed\\seen := SumContext\\sum(2 3)"], "Observed\\seen", 5),
    "h09_value_named": (OBSERVED + SUM, ["Observed\\seen := SumContext\\sum(first := 2; second := 3)"], "Observed\\seen", 5),
    "h10_value_call_a_c": (OBSERVED + SUM, ["Observed\\seen := call((2 3) SumContext\\sum)"], "Observed\\seen", 5),
    "h11_value_call_c": (OBSERVED + DEF, ["Observed\\seen := call(SumDef\\sum)"], "Observed\\seen", 5),
    "h12_value_empty": (OBSERVED + DEF, ["Observed\\seen := SumDef\\sum()"], "Observed\\seen", 5),
    "h13_result_dropped": (OBSERVED + SUM, ["SumContext\\sum(2 3)", "Observed\\seen := 1"], "Observed\\seen", 1),
    "h14_local_initializer": (OBSERVED + SUM, ["int: r SumContext\\sum(2 3)", "Observed\\seen := r"], "Observed\\seen", 5),
    "h15_fn_control": (OBSERVED + ["fn: add (int: a; int: b) int", "    return: a + b", "end: add"],
                       ["Observed\\seen := add(2 3)"], "Observed\\seen", 5),
    "h17_fn_call_receiver": (OBSERVED + ["fn: add (int: a; int: b) int", "    return: a + b", "end: add"],
                             ["Observed\\seen := call((2 3) add)"], "Observed\\seen", 5),
}

graph, hosted = HERE / "graph", HERE / "hosted"
graph.mkdir(exist_ok=True)
hosted.mkdir(exist_ok=True)
rows = []
for name, (declarations, statements, place, value) in FORMS.items():
    head = ["# " + name + ": " + place + " is " + str(value) + " by the norm."]
    row = head + declarations + ["Main:"] + ["    " + line for line in statements]
    (graph / (name + ".lm3")).write_text("\n".join(row) + "\n", encoding="utf-8", newline="\n")
    program = head + declarations + statements + [
        "int: code 7", "if: " + place + " != " + str(value), "    code := 1", "---",
        'send: exit(exit_code: code; stdout: ""; stderr: "")', "return"]
    (hosted / (name + ".lm2")).write_text("\n".join(program) + "\n", encoding="utf-8", newline="\n")
    rows.append("runs\t" + (name + ".lm2") + "\t7\tnf")
(hosted / "rows.tsv").write_text("# call form probes\n" + "\n".join(rows) + "\n", encoding="utf-8", newline="\n")

MACHINE = {
    "m01_fn_control": ["    if: add(2 3) != 5"],
    "m02_fn_call_a_c": ["    if: call((2 3) add) != 5"],
    "m03_fn_call_c": ["    if: call(five) != 5"],
    "m04_fn_empty": ["    if: five() != 5"],
}
machine = HERE / "machine"
machine.mkdir(exist_ok=True)
for name, check in MACHINE.items():
    program = ["# " + name + ": a machine module, fn callees only (it holds no named Structure).",
               "fn: add (int: a; int: b) int", "    return: a + b", "end: add",
               "fn: five () int", "    return: 5", "end: five",
               "fn: main () int"] + check + ["        return: 1", "    ---", "    return: 0", "end: main"]
    (machine / (name + ".lm2")).write_text("\n".join(program) + "\n", encoding="utf-8", newline="\n")
print(len(FORMS), "forms,", len(MACHINE), "machine probes")
