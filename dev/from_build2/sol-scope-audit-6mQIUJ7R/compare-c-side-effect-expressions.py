from pathlib import Path
import subprocess

job=Path(__file__).resolve().parent
root=job.parents[1]
cases={
    "prefix_increment": ("Observed\\value := ++x", 3, 3),
    "postfix_increment": ("Observed\\value := x++", 2, 3),
    "prefix_decrement": ("Observed\\value := --x", 1, 1),
    "postfix_decrement": ("Observed\\value := x--", 2, 1),
    "compound_add": ("x += 3\n        Observed\\value := x", 5, 5),
    "compound_shift": ("x <<= 1\n        Observed\\value := x", 4, 4),
    "assign_value": ("Observed\\value := (x := 7)", 7, 7),
    "assign_twice": ("Observed\\value := x := 7", 7, 7),
    "logical_short_circuit": ("Observed\\value := 1 || effect()", 1, 2),
    "conditional": ("Observed\\value := x ? 7 : 8", 7, 2),
}
template="""Observed:
    int: value 0
    int: place 0
    int: effects 0
end: Observed

fn: effect () int
    Observed\\effects := Observed\\effects + 1
    return: 0
end: effect

Trial:
    run:
        int: x 2
        {expression}
        Observed\\place := x
"""
import argparse, re
cli=argparse.ArgumentParser()
cli.add_argument("graph",type=Path)
cli.add_argument("output",type=Path)
args=cli.parse_args()
args.output.mkdir()
for name, (expression, value, place) in cases.items():
    source=args.output / (name + ".lm3")
    source.write_text(template.format(expression=expression),encoding="utf-8",newline="\n")
    result=subprocess.run([args.graph,"0","entry","0","--","run",source,"1","Trial\\run"],
                          cwd=args.output,capture_output=True,encoding="utf-8",errors="replace",timeout=20)
    text=result.stdout+result.stderr
    (args.output/(name+".log")).write_text(text,encoding="utf-8")
    matches=re.findall(r"^ *int: (value|place|effects) (-?\d+)$",text,re.M)
    actual=dict((key,int(number)) for key,number in matches)
    expected=dict(value=value, place=place, effects=0)
    answer=re.search(r"graph: (?:run answered|build answered) \d+.*",text)
    ok=result.returncode==0 and actual==expected
    print(name, "PASS" if ok else "FAIL", expected, actual, answer[0] if answer else result.returncode)

