import io
P = 'register_expression_slices_examples.lm2'
B = '\\n'      # two characters: backslash, n
Q = '\\"'      # two characters: backslash, double quote
lines = io.open(P, encoding='utf-8', newline='').read().split('\n')
# locate the spliced rs_cli parse loop: from the line '    while: i < argc'
# that follows 'fn: rs_cli', to the line '    return: rc' that precedes 'end: rs_cli'.
start = end = None
for i, l in enumerate(lines):
    if l == 'fn: rs_cli (int: argc; char@@: argv) int':
        j = i
        while j < len(lines) and lines[j] != 'end: rs_cli':
            if lines[j] == '    while: i < argc' and start is None:
                start = j
            if lines[j] == '    return: rc':
                end = j
            j += 1
        break
assert start is not None and end is not None, (start, end)
new = []
A = lambda s: new.append(s)
A('    while: i < argc')
A('        char@: a argv[i]')
A('        int: handled 0')
A('        if: c.strcmp(a, "-h") = 0 || c.strcmp(a, "--help") = 0')
A('            c.fprintf(c.stdout, "usage: register_expression_slices_examples.exe [-h] [--check]' + B + B + 'Register the new examples in doc_examples format; never run an LMX parser.' + B + 'This is a standalone additive cohort because the supplied docs archive does' + B + 'not contain the project\'s root doc_examples directory. Its stable IDs and TSV' + B + 'columns can be merged into that directory without inheriting historic PASS.' + B + B + 'options:' + B + '  -h, --help  show this help message and exit' + B + '  --check' + B + '")')
A('            return: 0')
A('        ---')
A('        if: a[0] = 45 && a[1] = 45 && a[2] != 0')
A('            size_t: at 1U')
A('            int: has_eq 0')
A('            while: a[at] != 0')
A('                if: a[at] = 61')
A('                    has_eq := 1')
A('                    at := at + 1U')
A('                    break')
A('                ---')
A('                at := at + 1U')
A('            ---')
A('            size_t: opt_len at - 1U')
A('            if: has_eq != 0 && rs_opt_pref(opt_len, a, "--check") != 0')
A('                a[opt_len] := (cast: (char) 0)')
A('                c.fprintf(c.stderr, "usage: register_expression_slices_examples.exe [-h] [--check]' + B + 'register_expression_slices_examples.exe: error: argument %s: ignored explicit argument \'' + Q + '%s' + Q + '\'' + B + '", a, a + at)')
A('                return: 2')
A('            ---')
A('            if: has_eq != 0 && rs_opt_pref(opt_len, a, "--help") != 0')
A('                a[opt_len] := (cast: (char) 0)')
A('                c.fprintf(c.stderr, "usage: register_expression_slices_examples.exe [-h] [--check]' + B + 'register_expression_slices_examples.exe: error: argument %s: ignored explicit argument \'' + Q + '%s' + Q + '\'' + B + '", a, a + at)')
A('                return: 2')
A('            ---')
A('            if: rs_opt_pref(opt_len, a, "--check") != 0')
A('                check_flag := 1')
A('                handled := 1')
A('            ---')
A('            if: handled = 0 && rs_opt_pref(opt_len, a, "--help") != 0')
A('                c.fprintf(c.stdout, "usage: register_expression_slices_examples.exe [-h] [--check]' + B + B + 'Register the new examples in doc_examples format; never run an LMX parser.' + B + 'This is a standalone additive cohort because the supplied docs archive does' + B + 'not contain the project\'s root doc_examples directory. Its stable IDs and TSV' + B + 'columns can be merged into that directory without inheriting historic PASS.' + B + B + 'options:' + B + '  -h, --help  show this help message and exit' + B + '  --check' + B + '")')
A('                return: 0')
A('            ---')
A('        ---')
A('        if: handled = 0')
A('            unknown[unknown_n] := txt_dup(a)')
A('            unknown_n := unknown_n + 1U')
A('        ---')
A('        i := i + 1')
A('    ---')
A('    if: unknown_n > 0U')
A('        c.fprintf(c.stderr, "usage: register_expression_slices_examples.exe [-h] [--check]' + B + 'register_expression_slices_examples.exe: error: unrecognized arguments:")')
A('        size_t: k 0U')
A('        while: k < unknown_n')
A('            c.fprintf(c.stderr, " %s", unknown[k])')
A('            k := k + 1U')
A('        ---')
A('        c.fprintf(c.stderr, "' + B + '")')
A('        return: 2')
A('    ---')
A('    c.free(unknown)')
A('    int: rc rs_run(tools_dir, check_flag)')
A('    return: rc')
out = lines[:start] + new + lines[end + 1:]
io.open(P, 'w', encoding='utf-8', newline='').write('\n'.join(out))
print('fixed; lines', len(lines), '->', len(out))
