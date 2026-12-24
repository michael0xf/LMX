# mac-numbers, 24 December: the cases of probe128.c and their exact values, by Fraction. python3 -B probe128.py <the built probe>
import random
import subprocess
import sys
from fractions import Fraction

P, EMIN, EMAX = 113, -16382, 16383                      # significand bits, the exponents of the 1.xxx form
TINY = Fraction(1, 2 ** 16494)                          # the smallest subnormal
HUGE = (2 - Fraction(1, 2 ** 112)) * 2 ** EMAX          # the largest finite


def exact(text):
    return Fraction(text.lstrip('+-')), text.startswith('-')


def encode(value, negative):
    """the 128 bits of the binary128 nearest to value >= 0, ties to even"""
    sign = int(negative) << 127
    if value == 0:
        return sign
    e = value.numerator.bit_length() - value.denominator.bit_length()
    if Fraction(2) ** e > value:
        e -= 1
    e = max(e, EMIN)                                    # below it the grid is that of the subnormals
    unit = Fraction(2) ** (e - (P - 1))
    q = value / unit
    n = q.numerator // q.denominator
    rest = q - n
    if rest > Fraction(1, 2) or (rest == Fraction(1, 2) and n & 1):
        n += 1
    if n == 2 ** P:
        n, e = n // 2, e + 1
    if e > EMAX:
        return sign | (0x7fff << 112)
    if n < 2 ** (P - 1):                                # subnormal (or zero)
        return sign | n
    return sign | ((e + 16383) << 112) | (n - 2 ** (P - 1))


def decimal_of(value):
    """the exact decimal of a dyadic rational, as digits and an exponent"""
    num, den = value.numerator, value.denominator
    k = den.bit_length() - 1
    assert den == 1 << k
    return '%de-%d' % (num * 5 ** k, k) if k else '%d' % num


def cases():
    out = ['0', '-0', '0.0', '-0.0', '1', '-1', '0.1', '-0.1', '1.5', '3.14159265358979323846264338327950288',
           '1e-99999', '-1e-99999', '1e99999', '-1e99999', '123456789012345678901234567890', '1e22', '1e23', '2.5', '1e-4966']
    # TINY / 2 and TINY * 5 / 2 (exact halves over an even neighbour, both signs) FAIL where the numeral is read by bf_atof alone (probe128.c built with
    # -DPROBE_PLAIN_ATOF): that is why the reading goes past the format and rounds once. TINY * 3 / 2 (over an odd neighbour) guards against mending it downwards
    for v in (TINY, TINY / 2, TINY * Fraction(3, 2), TINY * 2, TINY * Fraction(5, 2),
              Fraction(2) ** EMIN, Fraction(2) ** EMIN - TINY, Fraction(2) ** EMIN - TINY / 2,
              HUGE, HUGE + Fraction(2) ** (EMAX - P), HUGE + Fraction(2) ** (EMAX - P) - 1, Fraction(2) ** (EMAX + 1)):
        out += [decimal_of(v), '-' + decimal_of(v)]
    random.seed(11)
    # exactly half way between two neighbours, an even and an odd one below it, and a hair to either side
    for _ in range(40):
        e = random.choice([0, 1, -1, 60, -60, 200, -200, EMIN, EMAX - 1])
        n = random.randrange(2 ** (P - 1), 2 ** P)
        unit = Fraction(2) ** (e - (P - 1))
        half = (Fraction(n) + Fraction(1, 2)) * unit
        for v in (half, half + unit / 2 ** 40, half - unit / 2 ** 40):
            out.append(random.choice(['', '-']) + decimal_of(v))
    for _ in range(3000):
        digits = str(random.randrange(1, 10 ** random.randint(1, 60)))
        out.append(random.choice(['', '-']) + digits + 'e%d' % random.choice([random.randint(-40, 40), random.randint(-4990, 4890), random.randint(-20, 0)]))
    return out


def main(probe):
    todo = cases()
    run = subprocess.run([probe], input='\n'.join(todo) + '\n', capture_output=True, text=True, check=True)
    lines = run.stdout.split('\n')[:len(todo)]
    bad = {'read': 0, 'text': 0, 'again': 0}
    shown = 0
    for text, line in zip(todo, lines):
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
        for k in found:
            bad[k] += 1
        if found and shown < 6:
            shown += 1
            print('case %s: %s: got %s want %032x written %s again %s' % (text[:60], found, got, want, written[:60], again))
    print('%d cases; wrong: read %d, written text %d, read back %d' % (len(todo), bad['read'], bad['text'], bad['again']))
    return 1 if any(bad.values()) or len(lines) != len(todo) else 0


if __name__ == '__main__':
    sys.set_int_max_str_digits(0)
    sys.exit(main(sys.argv[1]))
