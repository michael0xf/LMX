# dev/k3-work/mac-haiku/real/cases128.py (mac-haiku, 24 December 2026, for mac-numbers): the numerals that cases() of
# dev/k3-work/mac-numbers/real/probe128.py lacks, by kind: spellings with many leading zeros, with many trailing zeros, huge exponents
# with tiny mantissas, the powers of two and of ten with their neighbours and midpoints (and a hair to each side), long exact decimals
# of ties, and random numerals with runs of zeros. The expected values are the checker's own (encode, exact, decimal_of of
# probe128.py, imported and not copied); this file only adds numerals, and a numeral is judged as the checker judges it.
#   python3 -B dev/k3-work/mac-haiku/real/cases128.py <the built probe>     (from the root of the checkout)
# The probe is built by: tcc -I third_party/lmx_c99_compact/vendor/libbf -o <out> dev/k3-work/mac-numbers/real/probe128.c
# Output: the count of numerals per kind, the wrong ones per kind (at most ten shown), and the exit code: 0 when every line is right.
import importlib.util
import pathlib
import random
import subprocess
import sys
from fractions import Fraction

ROOT = pathlib.Path(__file__).resolve().parents[4]
_spec = importlib.util.spec_from_file_location("probe128", ROOT / "dev/k3-work/mac-numbers/real/probe128.py")
probe = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(probe)
P, EMIN, EMAX = probe.P, probe.EMIN, probe.EMAX
TINY = probe.TINY
encode, exact, decimal_of = probe.encode, probe.exact, probe.decimal_of


def decode(bits):
    """the finite value of 128 bits, as the checker's binary128 (sign, 15 exponent bits, 112 fraction bits)"""
    sign = -1 if bits >> 127 else 1
    e = (bits >> 112) & 0x7fff
    m = bits & ((1 << 112) - 1)
    assert e != 0x7fff, 'not finite'
    if e == 0:
        return sign * Fraction(m) * Fraction(2) ** (EMIN - (P - 1))
    return sign * Fraction(m + 2 ** (P - 1)) * Fraction(2) ** (e - 16383 - (P - 1))


def spacing(v):
    """the distance from a positive finite value to the next binary128 above it"""
    e = v.numerator.bit_length() - v.denominator.bit_length()
    if Fraction(2) ** e > v:
        e -= 1
    if e < EMIN:
        return TINY
    return Fraction(2) ** (e - (P - 1))


def leading_zeros():
    out = []
    for k in (1, 2, 10, 100, 1000, 4000):
        out.append('0' * k + '1')
        out.append('-' + '0' * k + '3')
    for k in (10, 100, 1000, 4000, 16000):
        out.append('0.' + '0' * k + '1')
        out.append('0.' + '0' * k + '1e%d' % (k + 1))
    out += ['000001.5', '0000.000e5', '00000000e-99999', '-0000000e99999', '0' * 3000 + '1e-3000', '0' * 3000 + '7e-3001']
    return out


def trailing_zeros():
    out = []
    for k in (1, 10, 100, 1000, 4000, 4932, 4933, 4950):
        out.append('1' + '0' * k)
        out.append('1' + '0' * k + 'e-%d' % k)
    out += ['123456789' + '0' * 10 + 'e-10', '3.' + '0' * 3000, '-2.5' + '0' * 1000, '0.1' + '0' * 2000,
            '9' * 60 + 'e-60', '1.' + '0' * 60 + 'e-4932', '-7' + '0' * 4000 + 'e-4000']
    return out


def huge_exponents():
    out = []
    for e in (4931, 4932, 4933, 4934, 4950, 4960, 4964, 4965, 4966, 4967, 4968, 4975, 16383, 16384, 99999, 65536,
              -4931, -4932, -4933, -4934, -4950, -4960, -4964, -4965, -4966, -4967, -4968, -4975,
              -16381, -16382, -16383, -16384, -16445, -16446, -16495, -16496, -99999):
        out.append('1e%d' % e)
    out += ['1.' + '0' * 3000 + '1e-4932', '1.' + '0' * 3000 + '1e4932', '0.' + '0' * 4930 + '1e4950',
            '1e' + '0' * 200 + '4932', '1e-' + '0' * 200 + '4965', '9.' + '9' * 3000 + 'e4932',
            '5e-4966', '9e-4966', '2e-4965', '1.5e-4965', '7e-4966', '5e-4967', '1.2e-4965']
    return out


def powers_of_ten():
    out = []
    for k in (-4966, -4965, -4964, -4932, -4931, -309, -308, -307, -23, -22, -1, 0, 1, 22, 23, 38, 308, 309, 4931, 4932, 4933):
        bits = encode(Fraction(10) ** k, False)
        if (bits >> 112) & 0x7fff == 0x7fff:          # 10^k is past the largest finite: infinity, no finite neighbour
            out += ['1e%d' % k, '9.' + '9' * 40 + 'e%d' % (k - 1)]
            continue
        nearest = decode(bits)
        if nearest == 0:                               # 10^k is below half the smallest subnormal: zero
            out.append('1e%d' % k)
            continue
        ulp = spacing(nearest)
        for c in (nearest, nearest - ulp / 2, nearest + ulp / 2, nearest - ulp, nearest + ulp):
            if c <= 0:
                continue
            s = decimal_of(c)
            out.append(s)
            out.append('-' + s)
        # the decimal spellings of 10^k with a long tail of nines and of zeros, a hair on each side of 10^k
        out += ['1e%d' % k, '9.' + '9' * 40 + 'e%d' % (k - 1), '1.' + '0' * 40 + '1e%d' % k, '0.' + '9' * 40 + '5e%d' % k]
    return out


def powers_of_two():
    out = []
    for k in (-16495, -16494, -16493, -16382, -16381, -16383, -16384, -1074, -1023, -1022, -64, -53, -52, -1, 0, 1,
              52, 53, 63, 64, 113, 114, 1023, 1024, 4095, 4096, 16382, 16383):
        p = Fraction(2) ** k
        below = spacing(p / 2) if p > 0 else TINY
        above = spacing(p)
        for c in (p, p - below / 2, p + above / 2, p - below / 4, p + above / 4, p - below, p + above, p - TINY / 2, p + TINY / 2):
            if c <= 0:
                continue
            s = decimal_of(c)
            out.append(s)
            out.append('-' + s)
        # the same power written with its first decimal digits, and that rounded to the next and to the previous one
        digits = str(int(Fraction(2) ** k * 10 ** 0)) if k >= 0 else ''
        if k >= 0 and len(digits) > 40:
            head = digits[:40]
            out += [head + 'e%d' % (len(digits) - 40), str(int(head) + 1) + 'e%d' % (len(digits) - 40)]
    return out


def boundary_of_the_largest():
    """the decimal numerals next to the midpoint between the largest finite value and infinity, short and long"""
    largest = Fraction(2 ** EMAX * 2) - Fraction(2) ** (EMAX - (P - 1))     # (2 - 2^-112) * 2^16383
    mid = largest + Fraction(2) ** (EMAX - P)                               # the tie: rounds to even, which is infinity
    assert mid.denominator == 1
    s = str(int(mid))
    out = [s, str(int(mid) - 1), str(int(mid) + 1)]
    for d in (30, 35, 40, 45, 50, 60):
        head = int(s[:d])
        out.append(str(head) + 'e%d' % (len(s) - d))
        out.append(str(head + 1) + 'e%d' % (len(s) - d))
    return out


def long_ties(seed=23):
    out = []
    rnd = random.Random(seed)
    for e in (0, -1, 1, -60, 60, -4000, 4000, -16380, 16300, EMIN, EMAX - 1):
        unit = Fraction(2) ** (e - (P - 1))
        for _ in range(2):
            n = rnd.randrange(2 ** (P - 1), 2 ** P)
            half = (n + Fraction(1, 2)) * unit
            for hair_bits in (100, 1000, 3000):
                hair = unit / 2 ** hair_bits
                for v in (half + hair, half - hair):
                    out.append(rnd.choice(['', '-']) + decimal_of(v))
    return out


def zero_runs(seed=41, count=400):
    out = []
    rnd = random.Random(seed)
    for _ in range(count):
        head = ''.join(rnd.choice('0123456789') for _ in range(rnd.randint(1, 30)))
        zeros = '0' * rnd.choice([1, 5, 50, 500, 3000])
        tail = ''.join(rnd.choice('0123456789') for _ in range(rnd.randint(1, 30)))
        text = rnd.choice(['', '-']) + head + zeros + ('.' + tail if rnd.random() < 0.5 else tail)
        exponent = rnd.choice([rnd.randint(-4990, 4890), rnd.randint(-40, 40), rnd.randint(-20, 0)])
        out.append(text + 'e%d' % exponent)
    return out


def kinds():
    return [('leading zeros', leading_zeros()), ('trailing zeros', trailing_zeros()),
            ('huge exponents, tiny mantissas', huge_exponents()), ('powers of ten and neighbours', powers_of_ten()),
            ('powers of two and neighbours', powers_of_two()), ('largest finite, the midpoint to infinity', boundary_of_the_largest()),
            ('long exact ties with a hair', long_ties()), ('zero runs, random', zero_runs())]


def main(probe_path):
    sys.set_int_max_str_digits(0)
    named = [(name, text) for name, texts in kinds() for text in texts]
    todo = [text for _, text in named]
    assert all(len(t) < 65000 for t in todo), 'a numeral reaches the probe line buffer'
    run = subprocess.run([probe_path], input='\n'.join(todo) + '\n', capture_output=True, text=True, check=True)
    lines = run.stdout.split('\n')[:len(todo)]
    counts, wrong, shown = {}, {}, 0
    failures = []
    if len(lines) != len(todo):
        print('the probe answered %d lines for %d numerals: a line of input was split or lost' % (len(lines), len(todo)))
        return 1
    for (kind, text), line in zip(named, lines):
        counts[kind] = counts.get(kind, 0) + 1
        got, written, again = line.split(' ')
        value, negative = exact(text)
        want = encode(value, negative)
        found = []
        if int(got, 16) != want:
            found.append('read')
        if written in ('Inf', '-Inf'):
            if int(got, 16) != ((1 << 127 if written[0] == '-' else 0) | (0x7fff << 112)):
                found.append('text')
        else:
            v2, n2 = exact(written)
            if encode(v2, n2) != int(got, 16):
                found.append('text')
        if again != got:
            found.append('again')
        if found:
            wrong[kind] = wrong.get(kind, 0) + 1
            failures.append((kind, text, found, got, want, written, again))
    total = len(todo)
    print('%d numerals in %d kinds' % (total, len(counts)))
    for kind in counts:
        print('  %-42s %5d numerals, wrong %d' % (kind, counts[kind], wrong.get(kind, 0)))
    for kind, text, found, got, want, written, again in failures[:10]:
        print('  WRONG [%s] %s (%d digits): %s; got %s want %032x written %s again %s'
              % (kind, text[:50] + ('...' if len(text) > 50 else ''), len(text), ','.join(found), got, want, written[:60], again))
    if failures:
        print('wrong: %d of %d' % (len(failures), total))
        return 1
    print('all pass: %d of %d' % (total, total))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
