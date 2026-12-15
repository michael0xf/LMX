"""Writes the SHA-256 part of the normalize port (the FIPS 180-4 constants as decimal literals) to parts/13_sha.lm2."""
from pathlib import Path

K = [
    0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5,
    0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,
    0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da,
    0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967,
    0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85,
    0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3, 0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070,
    0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a, 0x5b9cca4f, 0x682e6ff3,
    0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208, 0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2,
]
H0 = [0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19]
assert len(K) == 64 and len(H0) == 8

lines = [
    '# SHA-256 of a byte buffer (hashlib.sha256 of the reference), FIPS 180-4 constants.',
    '# Unsigned arithmetic wraps modulo 2^32 under the machine contract of native L2.',
    'fn: p10_rotr (unsigned: x; unsigned: r) unsigned',
    '    return: (x >> r) | (x << (32U - r))',
    'end: p10_rotr',
    '',
    'fn: p10_sha_consts (unsigned@: kk; unsigned@: hh) int',
]
lines += ['    kk[%d] := %dU' % (i, v) for i, v in enumerate(K)]
lines += ['    hh[%d] := %dU' % (i, v) for i, v in enumerate(H0)]
lines += ['    return: 0', 'end: p10_sha_consts', '']
lines += '''# SHA-256 of n bytes of data as 64 lowercase hex digits.
fn: p10_sha256 (char@: data; size_t: n) char@
    size_t: total ((n + 9U + 63U) / 64U) * 64U
    char@: m c.malloc(total + 1U)
    unsigned@: kk c.calloc(64U, 4U)
    unsigned@: hh c.calloc(8U, 4U)
    unsigned@: w c.calloc(64U, 4U)
    char@: hex c.malloc(65U)
    if: m = 0 || kk = 0 || hh = 0 || w = 0 || hex = 0
        return: ""
    ---
    p10_sha_consts(kk, hh)
    size_t: q 0U
    while: q < n
        m[q] := data[q]
        q := q + 1U
    ---
    m[n] := (cast: (char) 128)
    q := n + 1U
    while: q < total
        m[q] := 0
        q := q + 1U
    ---
    size_t: bits n * 8U
    size_t: bi 0U
    while: bi < 8U
        m[total - 1U - bi] := (cast: (char) ((bits >> (8U * bi)) & 255U))
        bi := bi + 1U
    ---
    size_t: blk 0U
    while: blk < total
        size_t: t 0U
        while: t < 16U
            size_t: at blk + 4U * t
            w[t] := (((cast: (unsigned) m[at]) & 255U) << 24U) | (((cast: (unsigned) m[at + 1U]) & 255U) << 16U) | (((cast: (unsigned) m[at + 2U]) & 255U) << 8U) | ((cast: (unsigned) m[at + 3U]) & 255U)
            t := t + 1U
        ---
        while: t < 64U
            unsigned: x15 w[t - 15U]
            unsigned: x2 w[t - 2U]
            unsigned: s0 p10_rotr(x15, 7U) ^ p10_rotr(x15, 18U) ^ (x15 >> 3U)
            unsigned: s1 p10_rotr(x2, 17U) ^ p10_rotr(x2, 19U) ^ (x2 >> 10U)
            w[t] := w[t - 16U] + s0 + w[t - 7U] + s1
            t := t + 1U
        ---
        unsigned: a hh[0]
        unsigned: b hh[1]
        unsigned: c hh[2]
        unsigned: d hh[3]
        unsigned: e hh[4]
        unsigned: f hh[5]
        unsigned: g hh[6]
        unsigned: hq hh[7]
        t := 0U
        while: t < 64U
            unsigned: big1 p10_rotr(e, 6U) ^ p10_rotr(e, 11U) ^ p10_rotr(e, 25U)
            unsigned: chv (e & f) ^ ((e ^ 4294967295U) & g)
            unsigned: t1 hq + big1 + chv + kk[t] + w[t]
            unsigned: big0 p10_rotr(a, 2U) ^ p10_rotr(a, 13U) ^ p10_rotr(a, 22U)
            unsigned: mj (a & b) ^ (a & c) ^ (b & c)
            unsigned: t2 big0 + mj
            hq := g
            g := f
            f := e
            e := d + t1
            d := c
            c := b
            b := a
            a := t1 + t2
            t := t + 1U
        ---
        hh[0] := hh[0] + a
        hh[1] := hh[1] + b
        hh[2] := hh[2] + c
        hh[3] := hh[3] + d
        hh[4] := hh[4] + e
        hh[5] := hh[5] + f
        hh[6] := hh[6] + g
        hh[7] := hh[7] + hq
        blk := blk + 64U
    ---
    char@: digits "0123456789abcdef"
    size_t: hi 0U
    while: hi < 8U
        unsigned: word hh[hi]
        size_t: by 0U
        while: by < 4U
            unsigned: bt (word >> (24U - 8U * by)) & 255U
            hex[hi * 8U + by * 2U] := digits[bt >> 4U]
            hex[hi * 8U + by * 2U + 1U] := digits[bt & 15U]
            by := by + 1U
        ---
        hi := hi + 1U
    ---
    hex[64] := 0
    return: hex
end: p10_sha256
'''.split('\n')

out = Path(__file__).resolve().parent.parent / 'parts' / '13_sha.lm2'
out.write_text('\n'.join(lines).rstrip('\n') + '\n', encoding='utf-8', newline='\n')
print('written', out, 'lines', len(lines))
