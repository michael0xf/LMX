#!/usr/bin/env python3
"""gen_methods.py (helper, 22 December 2026): random methods in the forms fifth's interpreter takes, one seed, each result
compared by three values: the builder's (computed here by construction, from the same syntax tree that prints the code),
the compiled (the method as an LMX group, run by the translated program) and the interpreted (the same text through the
text helper of fifth's check). A control: the interpreted expectation of the last method is changed by one for its first
input set; that case must fail once, and nothing else may.

The check module of the file is InterpreterRandomCheck for seed 1 and InterpreterRandomCheckN for seed N. The acceptance puts
into a case every file of tests/ that defines a module the case names, so the module of this file must be its own: two root
groups of the name InterpreterCheck make the walk refuse the file (Opus, 22 December: frame_nogroup InterpreterCheck).

Forms (fifth, 22 December): integer places and operations, := and the compound forms, x++ and --x, if:, else:, while:, break,
continue, return. Not generated yet: calls (they need the whole-program form), recursion, `!`. Division and remainder only by
a positive literal; no shifts; every value stays within 2^30 (a method that would leave it is drawn again), so C and the
interpreter agree on every value that is computed.

usage: gen_methods.py CHECK_FILE SEED COUNT OUT_TEST OUT_JSON
  CHECK_FILE  fifth's tests/interpreter_check.lm2 (its run: cases are replaced; its helpers stay; its module is renamed)
  OUT_TEST    the test file to write (LMX: the method groups, then the check module with its run)
  OUT_JSON    the syntax trees' values, the texts and the expectations
"""
import json
import random
import sys

LIMIT = 1 << 30
ARITH_OPS = ['+', '-', '*', '&', '|', '^']
TEST_OPS = ['<', '<=', '>', '>=', '=', '!=', '&&', '||']
CHECK_MODULE_OF_FIFTH = 'InterpreterCheck'


class Overflow(Exception):
    pass


class Brk(Exception):
    pass


class Cont(Exception):
    pass


class Ret(Exception):
    def __init__(self, value):
        self.value = value


def chk(v):
    if abs(v) > LIMIT:
        raise Overflow()
    return v


def trunc_div(x, y):
    q = abs(x) // abs(y)
    return q if (x >= 0) == (y >= 0) else -q


def ev(e, env):
    """the value of an expression, with C's int results (no overflow: a method that would overflow is redrawn)"""
    k = e[0]
    if k == 'lit':
        return e[1]
    if k == 'var':
        return env[e[1]]
    if k == 'neg':
        return chk(-ev(e[1], env))
    op = e[1]
    if op == '&&':
        return 1 if (ev(e[2], env) != 0 and ev(e[3], env) != 0) else 0
    if op == '||':
        return 1 if (ev(e[2], env) != 0 or ev(e[3], env) != 0) else 0
    x = ev(e[2], env)
    y = ev(e[3], env)
    if op == '+':
        return chk(x + y)
    if op == '-':
        return chk(x - y)
    if op == '*':
        return chk(x * y)
    if op == '/':
        return trunc_div(x, y)
    if op == '%':
        return x - y * trunc_div(x, y)
    if op == '&':
        return x & y
    if op == '|':
        return x | y
    if op == '^':
        return x ^ y
    if op == '<':
        return int(x < y)
    if op == '<=':
        return int(x <= y)
    if op == '>':
        return int(x > y)
    if op == '>=':
        return int(x >= y)
    if op == '=':
        return int(x == y)
    if op == '!=':
        return int(x != y)
    raise ValueError(op)


def fmt(e):
    k = e[0]
    if k == 'lit':
        return '(%d)' % e[1] if e[1] < 0 else str(e[1])
    if k == 'var':
        return e[1]
    if k == 'neg':
        return '(-%s)' % fmt(e[1])
    return '(%s %s %s)' % (fmt(e[2]), e[1], fmt(e[3]))


def gen_expr(rng, names, depth):
    if depth <= 0 or rng.random() < 0.25:
        if rng.random() < 0.6:
            return ('var', rng.choice(names))
        return ('lit', rng.randint(-9, 9))
    r = rng.random()
    if r < 0.08:
        return ('neg', gen_expr(rng, names, depth - 1))
    if r < 0.20:
        return ('bin', rng.choice(['/', '%']), gen_expr(rng, names, depth - 1), ('lit', rng.randint(2, 7)))
    op = rng.choice(ARITH_OPS) if rng.random() < 0.65 else rng.choice(TEST_OPS)
    return ('bin', op, gen_expr(rng, names, depth - 1), gen_expr(rng, names, depth - 1))


def gen_block(rng, st, depth, in_loop, count):
    out = []
    for _ in range(count):
        r = rng.random()
        if r < 0.28:
            out.append(('assign', rng.choice(st['locals']), gen_expr(rng, st['names'], 2)))
        elif r < 0.38:
            out.append(('compound', rng.choice(st['locals']), rng.choice(['+=', '-=', '*=']),
                        gen_expr(rng, st['names'], 1)))
        elif r < 0.46:
            out.append(('incdec', rng.choice(st['locals']), rng.choice(['post++', 'pre--'])))
        elif r < 0.60 and depth > 0:
            then = gen_block(rng, st, depth - 1, in_loop, rng.randint(1, 2))
            els = gen_block(rng, st, depth - 1, in_loop, rng.randint(1, 2)) if rng.random() < 0.5 else None
            out.append(('if', gen_expr(rng, st['names'], 2), then, els))
        elif r < 0.72 and depth > 0 and st['loops'] < 2:
            st['loops'] += 1
            counter = 'c%d' % st['loops']
            bound = rng.randint(1, 4)
            body = [('incdec', counter, 'post++')] + gen_block(rng, st, depth - 1, True, rng.randint(1, 2))
            out.append(('while', counter, bound, body))
        elif r < 0.80 and in_loop:
            out.append(('break',) if rng.random() < 0.5 else ('continue',))
        elif r < 0.88 and depth > 0:
            out.append(('if', gen_expr(rng, st['names'], 2), [('return', gen_expr(rng, st['names'], 2))], None))
        else:
            out.append(('assign', rng.choice(st['locals']), gen_expr(rng, st['names'], 2)))
    return out


def run_block(stmts, env):
    for s in stmts:
        k = s[0]
        if k == 'assign':
            env[s[1]] = chk(ev(s[2], env))
        elif k == 'compound':
            cur = env[s[1]]
            v = ev(s[3], env)
            if s[2] == '+=':
                env[s[1]] = chk(cur + v)
            elif s[2] == '-=':
                env[s[1]] = chk(cur - v)
            else:
                env[s[1]] = chk(cur * v)
        elif k == 'incdec':
            env[s[1]] = chk(env[s[1]] + (1 if s[2] == 'post++' else -1))
        elif k == 'if':
            if ev(s[1], env) != 0:
                run_block(s[2], env)
            elif s[3] is not None:
                run_block(s[3], env)
        elif k == 'while':
            env[s[1]] = 0
            while env[s[1]] < s[2]:
                try:
                    run_block(s[3], env)
                except Brk:
                    break
                except Cont:
                    continue
        elif k == 'break':
            raise Brk()
        elif k == 'continue':
            raise Cont()
        elif k == 'return':
            raise Ret(ev(s[1], env))
        else:
            raise ValueError(k)


def fmt_stmts(stmts, indent, out):
    pad = ' ' * indent
    for s in stmts:
        k = s[0]
        if k == 'assign':
            out.append('%s%s := %s' % (pad, s[1], fmt(s[2])))
        elif k == 'compound':
            out.append('%s%s %s %s' % (pad, s[1], s[2], fmt(s[3])))
        elif k == 'incdec':
            out.append('%s%s++' % (pad, s[1]) if s[2] == 'post++' else '%s--%s' % (pad, s[1]))
        elif k == 'if':
            out.append('%sif: %s' % (pad, fmt(s[1])))
            fmt_stmts(s[2], indent + 4, out)
            if s[3] is not None:
                out.append('%selse:' % pad)
                fmt_stmts(s[3], indent + 4, out)
        elif k == 'while':
            out.append('%s%s := 0' % (pad, s[1]))
            out.append('%swhile: %s < %d' % (pad, s[1], s[2]))
            fmt_stmts(s[3], indent + 4, out)
        elif k == 'break':
            out.append(pad + 'break')
        elif k == 'continue':
            out.append(pad + 'continue')
        elif k == 'return':
            out.append('%sreturn: %s' % (pad, fmt(s[1])))
        else:
            raise ValueError(k)


def method_lines(method):
    """the body lines with eight spaces (the run: method of a group, or the text one() puts after its own eight)"""
    lines = []
    for var, e in method['inits']:
        lines.append('        %s :int %s' % (var, fmt(e)))
    for c in method['counters']:
        lines.append('        %s :int 0' % c)
    fmt_stmts(method['body'], 8, lines)
    return lines


def text_of(method):
    """the statements as one() takes them: the first line without its eight spaces, the others with theirs"""
    return '\n'.join(method_lines(method))[8:]


def evaluate(method, xv, yv):
    env = {'x': xv, 'y': yv}
    for name, e in method['inits']:
        env[name] = chk(ev(e, env))
    for c in method['counters']:
        env[c] = 0
    try:
        run_block(method['body'], env)
    except Ret as r:
        return chk(r.value)
    raise ValueError('a method without return')


def draw_method(rng):
    """one method: the places p, q, r with their starts from x and y, a body, and a final return"""
    st = {'locals': ['p', 'q', 'r'], 'names': ['x', 'y', 'p', 'q', 'r'], 'loops': 0}
    inits = [('p', gen_expr(rng, ['x', 'y'], 2)), ('q', gen_expr(rng, ['x', 'y'], 2)),
             ('r', ('lit', rng.randint(-9, 9)))]
    body = gen_block(rng, st, 2, False, rng.randint(3, 6))
    body.append(('return', gen_expr(rng, st['names'], 2)))
    return {'inits': inits, 'body': body, 'counters': ['c%d' % i for i in range(1, st['loops'] + 1)]}


def lmx_string(s):
    return '"' + s.replace('\n', '\\n') + '"'


def case_lines(module, name, text, exp, inputs, control):
    """the run: lines of one method: the interpreted case through the text helper, and the compiled case"""
    out = []
    xv, yv = inputs
    inputs_text = '    x :int %d\n    y :int %d\n' % (xv, yv)
    if control:
        out.append('        control := control + %s\\text_value_rule_to_int\\one(%s, %d, 0, %s, 0, 0)'
                   % (module, lmx_string(text), exp + 1, lmx_string(inputs_text)))
    else:
        out.append('        failed := failed + %s\\text_value_rule_to_int\\one(%s, %d, 0, %s, 0, 0)'
                   % (module, lmx_string(text), exp, lmx_string(inputs_text)))
    out.append('        if: %s\\run(%d, %d) != %d' % (name, xv, yv, exp))
    out.append('            failed := failed + 1')
    return out


def group_lines(name, method):
    lines = [name + ':', '    x :int', '    y :int', '    return: int', '    run:']
    lines.extend(method_lines(method))
    return lines


def compose(module, check_lines, run_cases, groups):
    """fifth's check with its run: cases replaced; the method groups go BEFORE the check module (the order has no meaning
    here: the check takes its interpreter from the kernel)"""
    out = []
    state = 'before'
    for line in check_lines:
        if state == 'before' and line == '    run:':
            state = 'run'
            out.append(line)
            continue
        if state == 'run':
            if line.startswith('    ') and not line.startswith('     ') and line.strip().endswith(':') and line != '    run:':
                state = 'after'
                out.append(line)
                continue
            if line == '        failed :int 0':
                out.append(line)
                out.extend(run_cases)
                continue
            if line.startswith('        failed := failed + '):
                continue
            out.append(line)
            continue
        out.append(line)
    if state != 'after':
        raise SystemExit('the run: method of the check was not found or not closed')
    head = out.index(module + ':')
    grouped = []
    for g in groups:
        grouped.extend(g)
        grouped.append('')
    return out[:head] + grouped + out[head:]


def main():
    check_path, seed, count, out_test, out_json = (sys.argv[1], int(sys.argv[2]), int(sys.argv[3]),
                                                   sys.argv[4], sys.argv[5])
    module = 'InterpreterRandomCheck' if seed == 1 else 'InterpreterRandomCheck%d' % seed
    prefix = 'RandS%dMethod' % seed
    rng = random.Random(seed)
    methods = []
    while len(methods) < count:
        m = draw_method(rng)
        inputs = [(rng.randint(-9, 9), rng.randint(-9, 9)) for _ in range(2)]
        try:
            values = [evaluate(m, xv, yv) for xv, yv in inputs]
        except (Overflow, Brk, Cont):
            continue
        methods.append({'method': m, 'inputs': inputs, 'values': values})
    run_cases = ['        control :int 0']
    groups = []
    records = []
    for k, item in enumerate(methods, 1):
        name = prefix + '%02d' % k
        m = item['method']
        text = text_of(m)
        groups.append(group_lines(name, m))
        control = (k == count)
        for s, ((xv, yv), exp) in enumerate(zip(item['inputs'], item['values'])):
            run_cases.extend(case_lines(module, name, text, exp, (xv, yv), control and s == 0))
        records.append({'name': name, 'text': text, 'inputs': item['inputs'], 'values': item['values'],
                        'control_first_input': control})
    run_cases.append('        if: control != 1')
    run_cases.append('            failed := failed + 1')
    check_lines = [line.replace(CHECK_MODULE_OF_FIFTH, module)
                   for line in open(check_path, encoding='utf-8').read().splitlines()]
    test = compose(module, check_lines, run_cases, groups)
    with open(out_test, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(test) + '\n')
    with open(out_json, 'w', encoding='utf-8') as f:
        json.dump({'seed': seed, 'module': module, 'count': count, 'methods': records}, f, ensure_ascii=False,
                  indent=1)
    print('written: %s (module %s, %d methods, seed %d); %s' % (out_test, module, count, seed, out_json))


if __name__ == '__main__':
    main()
