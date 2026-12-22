X = 'structure fields=0\n'
CASES = [
 ('pz_mark_word_postfix', 'a{m}b@\n', X), ('pz_word_postfix', 'ab@\n', X), ('pz_mark_word', 'a{m}b\n', X), ('pz_mark_step', 'a{m}b\\c\n', X),
 ('pz_path', 'x: a\\b\n', X), ('pz_occ', 'x: a\\(i)b\n', X), ('pz_occ_call', 'x: a\\(1)f(y)\n', X),
]
