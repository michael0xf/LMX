"""Reads the pairs of parser_random's output (generator of Haiku's copy, with `source:` per pair).

A pair is: `@@MISMATCH`, `family N`, `source:`, the source text up to `expected:`, `expected:`, the
expected dump up to `read:`, `read:`, the read dump up to `@@END`. The source is the text of the pair itself.
"""
import re


def read_pairs(path):
    lines = open(path, encoding='utf-8', errors='replace').read().split('\n')
    pairs = []
    i = 0
    while i < len(lines):
        if lines[i] != '@@MISMATCH':
            i += 1
            continue
        family = ''
        j = i + 1
        if j < len(lines) and lines[j].startswith('family '):
            family = lines[j].split()[1]
            j += 1
        source, expected, read = None, [], []
        if j < len(lines) and lines[j] == 'source:':
            j += 1
            text = []
            while j < len(lines) and lines[j] != 'expected:':
                text.append(lines[j])
                j += 1
            source = '\n'.join(text)
        if j < len(lines) and lines[j] == 'expected:':
            j += 1
            while j < len(lines) and lines[j] != 'read:':
                expected.append(lines[j])
                j += 1
        if j < len(lines) and lines[j] == 'read:':
            j += 1
            while j < len(lines) and lines[j] != '@@END':
                read.append(lines[j])
                j += 1
        pairs.append({'index': len(pairs), 'family': family, 'source': source,
                      'expected': expected, 'read': read})
        i = j
    return pairs


def first_difference(expected, read):
    for k, (a, b) in enumerate(zip(expected, read)):
        if a != b:
            return k, a, b
    if len(expected) != len(read):
        k = min(len(expected), len(read))
        a = expected[k] if k < len(expected) else '<end>'
        b = read[k] if k < len(read) else '<end>'
        return k, a, b
    return None
