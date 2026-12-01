"""The S0 control programs (OPUS-SONNET-S0-CONTROLS-20261129-14). Writes them beside this script.

D texts: the file is read as a description with the entry Main (run, and graph-check for native and forced).
R texts: the same calls in the root code with `send: exit` (run, and graph-program for the native binary).
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent

DECLARATIONS = ["Counter:", "    int: steps 0", "end: Counter", "Step:", "    int: x 5", "    add:",
                "        Counter\\steps := Counter\\steps + x", "    end: add", "end: Step", "Args:", "    int: x 2",
                "end: Args"]
GROUPS = ["@: Counter (int: steps 0)", "@: Step (int: x 5; add(Counter\\steps := Counter\\steps + x))",
          "@: Args (int: x 2)"]
CALLS = {"empty": (["Step\\add()"], 5), "call_one": (["call(Step\\add)"], 5),
         "call_two": (["call(Args Step\\add)"], 2),
         "all": (["Step\\add()", "call(Step\\add)", "call(Args Step\\add)"], 12)}


def write(name, lines):
    (HERE / name).write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


for name, (calls, value) in CALLS.items():
    head = "# s0 " + name + ": Counter steps is " + str(value) + " by the norm."
    write("d_" + name + ".lm2", [head] + DECLARATIONS + ["Main:"] + ["    " + call for call in calls])
    write("r_" + name + ".lm2", [head + " The program exits with it."] + GROUPS + calls
          + ['send: exit(exit_code: Counter\\steps; stdout: ""; stderr: "")', "return"])

PAIR = ["Counter:", "    int: a 0", "    int: b 0", "end: Counter", "Pair:", "    Counter\\a := 1",
        "    Counter\\b := 1", "end: Pair"]
write("d_row13.lm2", ["# s0 row 13: call(Pair) is ambiguous and refused before effects: Counter a 0, b 0."] + PAIR
      + ["Main:", "    call(Pair)"])
write("d_row14.lm2", ["# s0 row 14: call(code := Pair) runs Pair without E: Counter a 1, b 1."] + PAIR
      + ["Main:", "    call(code := Pair)"])
print(sorted(p.name for p in HERE.glob("*.lm2")))
