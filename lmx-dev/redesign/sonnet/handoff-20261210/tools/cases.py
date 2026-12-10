"""Print name:entry of every draft case of check_kernel_draft.py, one a line. usage: cases.py FILE"""
import ast
import sys

tree = ast.parse(open(sys.argv[1], encoding="utf-8").read())
for node in tree.body:
    if isinstance(node, ast.Assign) and node.targets[0].id == "CASES":
        for name, entry in ast.literal_eval(node.value).items():
            print(f"{name}:{entry}")
