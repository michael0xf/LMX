import hashlib
import io

def sha(p):
    return hashlib.sha256(io.open(p, 'rb').read()).hexdigest()

DEV = r'C:\Nyasha_Planet\LMX\dev\script_ports\helper'
H = r'C:\Nyasha_Planet\LMX\build2\helper-ports-20261129'
items = [
    ('part',  DEV + r'\part\register_examples_common.lm2'),
    ('p09',   DEV + r'\p09\register_expression_slices_examples.lm2'),
    ('p05',   DEV + r'\p05\register_operator_depth_examples.lm2'),
    ('exe09', H + r'\p09\build\register_expression_slices_examples.exe'),
    ('exe05', H + r'\p05\build\register_operator_depth_examples.exe'),
]
for tag, p in items:
    print(tag, sha(p))
