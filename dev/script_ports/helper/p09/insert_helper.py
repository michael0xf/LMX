import io
P = 'register_expression_slices_examples.lm2'
t = io.open(P, encoding='utf-8', newline='').read()
helper = (
    "fn: rs_opt_pref (size_t: opt_len; char@: opt; char@: full) int\n"
    "    size_t: full_len c.strlen(full)\n"
    "    if: opt_len < 3U || opt_len > full_len\n"
    "        return: 0\n"
    "    ---\n"
    "    if: c.strncmp(opt, full, opt_len) != 0\n"
    "        return: 0\n"
    "    ---\n"
    "    return: 1\n"
    "end: rs_opt_pref\n"
    "\n"
    "fn: rs_cli"
)
assert 'fn: rs_cli' in t
t = t.replace('fn: rs_cli', helper, 1)
io.open(P, 'w', encoding='utf-8', newline='').write(t)
print('helper inserted')
