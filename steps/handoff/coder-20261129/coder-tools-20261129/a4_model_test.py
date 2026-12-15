# Working tool of coder: a check of the model of the reading in parts on the cuts of the cases of A4 (a scratch).
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from a2_controls import parts_model, line_cuts

data = b'x: "\xc3\xa9{a: 1}"\ny: "\\"{b}"\nz: "ab{c}de"\n'
print(len(data), line_cuts(data))
print("each [11]:", parts_model(data, [11], 1, None))
print("plain [11]:", parts_model(data, [11], 0, None))
print("chunk:", parts_model(data, [], 0, None))
print("bytes:", parts_model(data, list(range(1, len(data))), 0, None))
d2 = b"z: 0\ny: [f(1 2) 3]\nx: f(\n    a\n    g(2 3)\n)\n"
print(len(d2), line_cuts(d2), "chunk:", parts_model(d2, [], 0, None), "each 14,28:", parts_model(d2, [14, 28], 1, None))
d3 = b"z: 0\nx: f(\n    a\n"
print("refused lines:", parts_model(d3, line_cuts(d3), 0, None), "chunk:", parts_model(d3, [], 0, None))
