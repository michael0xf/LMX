import io
P = r'C:\Nyasha_Planet\LMX\build2\helper-ports-20261129\p09\register_expression_slices_examples.lm2'
t = io.open(P, encoding='utf-8', newline='').read()
NL = chr(92) + 'n'
marks = [
    ('    if: os_directory_entries(examples_dir, @ names, @ kinds, @ found) != 0',
     '    c.fprintf(c.stderr, "M1 enumeration' + NL + '")\n' + '    if: os_directory_entries(examples_dir, @ names, @ kinds, @ found) != 0'),
    ('    # The source contents and their hashes.',
     '    c.fprintf(c.stderr, "M2 sources' + NL + '")\n    # The source contents and their hashes.'),
    ('    # The examples README: the part before the begin marker, whitespace-stripped.',
     '    c.fprintf(c.stderr, "M3 readme read' + NL + '")\n    # The examples README: the part before the begin marker, whitespace-stripped.'),
    ('    rs_rstrip_ws(head, head_len, @ head_len)',
     '    c.fprintf(c.stderr, "M4 rstrip' + NL + '")\n    rs_rstrip_ws(head, head_len, @ head_len)'),
    ('    if: rs_buf_str(rm_data, @ rm_len, @ rm_cap, head) != 0',
     '    c.fprintf(c.stderr, "M5 head buf' + NL + '")\n    if: rs_buf_str(rm_data, @ rm_len, @ rm_cap, head) != 0'),
    ('    i := 0U\n    while: i < cases\n        if: c.strcmp(sorted[i], rs_case_name(i)) != 0',
     '    c.fprintf(c.stderr, "M6 readme blocks' + NL + '")\n    i := 0U\n    while: i < cases\n        if: c.strcmp(sorted[i], rs_case_name(i)) != 0'),
    ('    # index.tsv',
     '    c.fprintf(c.stderr, "M7 readme done' + NL + '")\n    # index.tsv'),
    ('    # places.tsv',
     '    c.fprintf(c.stderr, "M8 index done' + NL + '")\n    # places.tsv'),
    ('    # The validation report: the fixed head, then the cases with computed hashes.',
     '    c.fprintf(c.stderr, "M9 places done' + NL + '")\n    # The validation report: the fixed head, then the cases with computed hashes.'),
    ('    # Compare and write, in the insertion order of the reference outputs.',
     '    c.fprintf(c.stderr, "M10 json done' + NL + '")\n    # Compare and write, in the insertion order of the reference outputs.'),
    ('    # The report line: json.dumps of the summary object on one line.',
     '    c.fprintf(c.stderr, "M11 compare done' + NL + '")\n    # The report line: json.dumps of the summary object on one line.'),
]
count = 0
for anchor, replacement in marks:
    if anchor in t:
        t = t.replace(anchor, replacement, 1)
        count += 1
io.open(P, 'w', encoding='utf-8', newline='').write(t)
print('markers added:', count)
