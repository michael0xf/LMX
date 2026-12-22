def S(*lines):
    return ''.join(l + '\n' for l in lines)
CASES = [
 ('p0_e7_two_on_a_line', 'x :int 5 y :int 6\n', S('structure fields=2', '  frame head="int" body=structure fields=2', '    atom "x"', '    atom "5"', '  frame head="int" body=structure fields=2', '    atom "y"', '    atom "6"')),
 ('p0_e6_no_value_then_one', 'x :int\ny :int 6\n', S('structure fields=2', '  frame head="int" body=structure fields=1', '    atom "x"', '  frame head="int" body=structure fields=2', '    atom "y"', '    atom "6"')),
 ('p0_09_slice_both_open', 'x: [::-1]\n', S('structure fields=1', '  frame head="x" body=structure fields=1', '    Square structure fields=3', '      atom ":"', '      atom ":"', '      atom "-1"')),
 ('p0_10_suffix_slice', 'x: values[-1:]\n', S('structure fields=1', '  frame head="x" body=structure fields=1', '    frame head="values[" body=structure fields=2', '      atom "-1"', '      atom ":"')),
 ('p0_06_colon_number', 'x: [:3]\n', S('structure fields=1', '  frame head="x" body=structure fields=1', '    Square structure fields=2', '      atom ":"', '      atom "3"')),
 ('p0_07_colon_name', 'x: [:n]\n', S('structure fields=1', '  frame head="x" body=structure fields=1', '    Square structure fields=2', '      atom ":"', '      atom "n"')),
]
