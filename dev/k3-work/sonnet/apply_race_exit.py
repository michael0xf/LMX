#!/usr/bin/env python3
# For 230, not 229 (opus, 28 December): where the checks' Thread is not settled in ten seconds, the tool says so and ends the process with the verdict — it does not
# go on to Stub\finish, which releases the arena that Thread still reads. usage: python3 -I apply_race_exit.py TREE (over 229, which holds apply_229_race)
import sys, pathlib

p = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/kernel/tool.lm2"
b = p.read_bytes()
nl = "\r\n" if b"\r\n" in b else "\n"
s = b.decode("utf-8").replace("\r\n", "\n")
old = '''                            Platform\\text\\line("tool: the Thread of the checks of the build is still at work: its memory is not given back")
                        else:
'''
new = '''                            Platform\\text\\line("tool: the Thread of the checks of the build is still at work: its memory is not given back")
                            c.exit(ToolBuild\\build\\verdict)
                        else:
'''
assert s.count(old) == 1, s.count(old)
p.write_bytes(s.replace(old, new).replace("\n", nl).encode("utf-8"))
print("applied race exit")
