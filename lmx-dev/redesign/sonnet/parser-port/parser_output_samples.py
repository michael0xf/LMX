"""Current source samples and syntax report; kernel-3 output expectations remain pending.

The full previous golden builder is preserved under lmx-dev/old.
"""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pending_sample_report import main

SAMPLES = {'words': 'D:\n    x: a + b\n    p\\field\n    f: g () (a b)\n',
 'literals': 'D:\n    x: 5 0x1f 010 10U 1.5 \'c\' L\'d\' "a\\nb"\n',
 'calls': 'D:\n    f(a,,c)\n    g()\n    h: a b\n',
 'squares': 'D:\n    x: [1 2]\n    y: a [i]\n',
 'records': 'D:\n'
            '    x :int 5\n'
            '    n :int -5\n'
            "    c :char 'a'\n"
            '    u :int\n'
            '    pp :@@int\n'
            '    q :@\n'
            '    m :lmx\n'
            '    a :[2]int\n'
            '    s :[]char "ab"\n',
 'trees': 'D:\n'
          '    x :int f()\n'
          '    s :@char "ab"\n'
          '    a :[]int [1 2]\n'
          '    c :char 300\n'
          '    v :uint -1\n'
          '    b :bool 2\n'
          '    p :@int 0\n',
 'heads': 'D:\n    m :@Model\n    a :[n + 1]int\n',
 'comment': '# top\nD:\n    # inner\n    f: a # tail\n',
 'depth': 'D:\n    x: a .(d)+ b\n',
 'paths': 'D:\n    x: a\\b(1)\n'}

if __name__ == "__main__":
    main(SAMPLES, sys.argv[1:], "lmx-dev/old/redesign/sonnet/parser-port/parser_output_samples.py")
