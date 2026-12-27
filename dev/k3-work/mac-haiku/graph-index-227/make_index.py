#!/usr/bin/env python3
# make_index.py (mac-haiku, 27 December 2026): the eight rows mac-opus asked for after the graph field matrix (graph-field-227).
# Four forms, each in two kinds: (a) the field is unchanged; (b) another method stores another Structure in the field.
#   IDX  an index behind a bare field:            copied\left\list[1]
#   LEN  length of that array:                    length(copied\left\list)
#   WIDX an element write behind a bare field:    copied\left\list[1] := 9, then read back
#   LEAD a path that begins with a backslash:     \IxPair\left\value
# The book (html/LMX_semantics.en.md) gives the expected values: the index is 0-based (reference[0] and destination[0] := source[0] at
# lines 2020-2021 and 2199; 0 <= k < length(array) at line 2187); length(array) is the total element count (2183); a[i] selects an
# array element (2273); a leading backslash selects the lexical scope above the running method (2344), and a path that begins with it
# is the surest way to the graph (2462).
# The first line of each program names its case without its answer: the answers are in EXPECTED.tsv only.
# It writes programs/, twins/ (the program without its end: line) and EXPECTED.tsv. Run from the repository root:
#   python3 -B dev/k3-work/mac-haiku/graph-index-227/make_index.py
import pathlib

M = pathlib.Path('dev/k3-work/mac-haiku/graph-index-227')
P, TW = M / 'programs', M / 'twins'
P.mkdir(parents=True, exist_ok=True)
TW.mkdir(parents=True, exist_ok=True)

TARGET = r'''IxTarget:
    list :[3]int [10 20 30]
'''
OTHER = r'''IxOther:
    list :[4]int [40 50 60 70]
'''
PAIR = r'''IxPair:
    left :@ @IxTarget
'''
RETARGET = r'''IxRetarget:
    p :@IxPair
    return: int
    take:
        p\left := @IxOther
        return: 0
'''
TARGET_V = r'''IxTarget:
    value :int 3
'''
OTHER_V = r'''IxOther:
    value :int 5
'''


def ind(lines, n):
    return ''.join(' ' * n + line + '\n' for line in lines)


def prog(head, run_lines):
    # the Structures (head), then Probe with the given lines in its run
    return head + 'Probe:\n    return: int\n    run:\n' + ind(run_lines, 8) + 'end: Probe\n'


items = []  # (name, note, expected, text)


def add(name, note, expected, text):
    items.append((name, note, expected, text))


add('IDX_a', 'index behind a bare field, the field unchanged: copied\\left\\list[1] (the index is 0-based)', 20,
    prog(TARGET + PAIR, ['copied :@ (copy(@IxPair))', r'return: copied\left\list[1]']))
add('IDX_b', 'index behind a bare field, another method stored IxOther in the field: copied\\left\\list[1] after the retarget', 50,
    prog(TARGET + OTHER + PAIR + RETARGET, ['copied :@ (copy(@IxPair))', r'IxRetarget\take(copied)', r'return: copied\left\list[1]']))
add('LEN_a', 'length behind a bare field, the field unchanged: length(copied\\left\\list) (book 2183: the total element count)', 3,
    prog(TARGET + PAIR, ['copied :@ (copy(@IxPair))', r'return: length(copied\left\list)']))
add('LEN_b', 'length behind a bare field, another method stored IxOther: length(copied\\left\\list) after the retarget', 4,
    prog(TARGET + OTHER + PAIR + RETARGET, ['copied :@ (copy(@IxPair))', r'IxRetarget\take(copied)', r'return: length(copied\left\list)']))
add('WIDX_a', 'element write behind a bare field, the field unchanged: copied\\left\\list[1] := 9, then read back', 9,
    prog(TARGET + PAIR, ['copied :@ (copy(@IxPair))', r'copied\left\list[1] := 9', r'return: copied\left\list[1]']))
add('WIDX_b', 'element write behind a bare field, another method stored IxOther: the write goes to IxOther, then read back', 9,
    prog(TARGET + OTHER + PAIR + RETARGET, ['copied :@ (copy(@IxPair))', r'IxRetarget\take(copied)', r'copied\left\list[1] := 9', r'return: copied\left\list[1]']))
add('LEAD_a', 'a path that begins with a backslash, the field unchanged: \\IxPair\\left\\value', 3,
    prog(TARGET_V + PAIR, [r'return: \IxPair\left\value']))
add('LEAD_b', 'a path that begins with a backslash, another method stored IxOther in the graph field: \\IxPair\\left\\value after the retarget', 5,
    prog(TARGET_V + OTHER_V + PAIR + RETARGET, [r'IxRetarget\take(@IxPair)', r'return: \IxPair\left\value']))

expected_lines = ['program\texpected']
for name, note, expected, text in items:
    (P / f'{name}.lm2').write_text(f'# {note}\n' + text, encoding='utf-8', newline='\n')
    twin = '\n'.join(line for line in text.split('\n') if not line.startswith('end: '))
    (TW / f'{name}.lm3').write_text(f'# {note}\n' + twin, encoding='utf-8', newline='\n')
    expected_lines.append(f'{name}\t{expected}')
(M / 'EXPECTED.tsv').write_text('\n'.join(expected_lines) + '\n', encoding='utf-8', newline='\n')
print('programs:', len(items), 'twins:', len(items))
