#!/usr/bin/env python3
# Programs of the book's blocks that have no row (finder's list, 63f9c2eca1; opus, 26 December): each block word for word from its page, with a method Probe that returns what the TEXT tells.
# Usage (from the repository root): python3 -I dev/k3-work/examples/book/make.py
import pathlib

here = pathlib.Path(__file__).resolve().parent
SEM = 'html/LMX_semantics.en.md'
GUIDE = 'html/LMX_semantics_guide.en.md'
BASIC = 'html/operators/basic.en.md'
MATH = 'html/operators/math.en.md'


def block(page, line):
    text = pathlib.Path(page).read_text().split('\n')
    start = line - 1
    while start > 0 and not text[start - 1].startswith('```'):
        start -= 1
    end = start
    while not text[end].startswith('```'):
        end += 1
    return '\n'.join(text[start:end]).rstrip()


# name: (blocks as (page, line), the answer the text tells, the lines of Probe's run)
PROGRAMS = {
    'guide293_onebranch': ([(GUIDE, 293)], 7, ['return: OneBranch\\run()']),
    'guide323_windowpixel': ([(GUIDE, 323)], 1, ['return: WindowPixel\\run()']),
    'guide462_advanceindex': ([(GUIDE, 462)], 123, ['return: AdvanceIndex\\run()']),
    'guide487_sumcontext': ([(GUIDE, 487)], 5, ['return: SumContext\\sum(2, 3)']),
    'guide610_decimalpair': ([(GUIDE, 610)], 74, ['return: Positions\\run()']),
    'guide657_shared': ([(GUIDE, 657)], 1, ['return: Shared\\update()']),
    # the block of calls is two statements of a body: they stand in Probe, after the block that declares sumPtr
    # the six that have a like file and no row
    'guide433_producer': ([(GUIDE, 390), (GUIDE, 433)], 50, ['return: 10 * Producer\\make()']),
    'guide721_codegraph': ([(GUIDE, 721)], 95, ['return: CodeGraph\\run()']),
    'grammar815_width': ([('html/LMX_grammar.en.md', 815)], 85, ['return: Calculation\\run()']),
    'basic162_price': ([(BASIC, 162)], 2, ['return: Price\\run()']),
    'call132_default': ([('html/operators/call.en.md', 132)], 14, ['return: ScaleBy\\run()']),
    'sys98_countervalue': ([('html/operators/sys.en.md', 98)], 1, ['zero :int CounterValue\\read(1 0)', 'seven :int CounterValue\\read(1 7)', 'missing :int CounterValue\\read(0 0)', 'return: (zero = 0 && seven = 7 && missing = 42 ? 1 : 0)']),
    'guide792_sumptr': ([(GUIDE, 783)], 55, ['first :int sumPtr(b := 3, a := 2)', 'second :int SumContext\\sum(rhs := 3, lhs := 2)', 'return: first * 10 + second']),
    'guide1066_pointrefs': ([(GUIDE, 1066)], 85, ['return: PointRefs\\run()']),
    'guide1324_headerprobe': ([(GUIDE, 1324)], 2, ['return: HeaderProbe\\count()']),
    'guide1561_demo': ([(GUIDE, 1561)], 30, ['return: Demo\\run()']),
    'sem1476_coordinateprobe': ([(SEM, 1446)], 1, ['got :int CoordinateProbe\\run()', 'return: (got = 4797 ? 1 : 0)']),
    'basic64_write': ([(BASIC, 64)], 7, ['return: Write\\run()']),
    'basic179_guard': ([(BASIC, 179)], 0, ['return: Guard\\accepts(0)']),
    'image24_dispatchsize': ([('html/operators/image-gpu--drawing-01.en.md', 24)], 16, ['return: DispatchSize\\groups()']),
    'math6381_frameoffset': ([(MATH, 6381)], 5, ['return: FrameOffset\\run()']),
    'math6410_twopowers': ([(MATH, 6410)], 8, ['return: TwoPowers\\run()']),
    'math6431_advance': ([(MATH, 6431)], 35, ['return: Advance\\run()']),
    'result54_prefixlength': ([('html/operators/result.en.md', 54)], 1, ['return: PrefixLength\\run()']),
    'seq5369_find': ([('html/operators/seq.en.md', 5369)], 9, ['return: Find\\run()']),
    'seq5383_sumrange': ([('html/operators/seq.en.md', 5383)], 50, ['return: SumRange\\run()']),
}

# where Probe answers 1 for a number too wide for a status
SAID = {'sem1476_coordinateprobe': 4797}

for name, (blocks, answer, run) in PROGRAMS.items():
    where = ' and '.join('%s:%d' % b for b in blocks)
    body = '\n'.join(block(*b) for b in blocks)
    text = '# book_%s: %s, the answer of the text is %s\n%s\nProbe:\n    import: @layout\n    return: int\n    run:\n%s\n' % (name, where, SAID.get(name, answer), body, '\n'.join('        ' + l for l in run))
    (here / 'programs' / (name + '.lm2')).write_text(text)
    print(name)
