#!/usr/bin/env python3
"""Render the scalar numeric JSON cases as independent LMX programs."""
import argparse
import json
import sys

from kernel_status import ENTRY, PROBE, ROOT, catalogue, closure, declarations


CASES = ROOT / 'tests/standard_text_numeric_cases.json'
INPUTS = {
    'sign': ('value',),
    'clamp': ('value', 'lower', 'upper'),
    'gcd': ('first', 'second'),
    'lcm': ('first', 'second'),
    'divMod': ('dividend', 'divisor'),
}


def body(case, path):
    operation = case['operation']
    inputs = INPUTS[operation]
    values = case['inputs']
    expected = case['expected']
    declarations = []
    if operation in ('sign', 'clamp'):
        declarations = [f'{name} :int {values[name]}' for name in inputs]
        actuals = ' '.join('@' + name for name in inputs)
    else:
        actuals = ' '.join(str(values[name]) for name in inputs)
    call = f'{path}({actuals})'

    if isinstance(expected, dict):
        failure = expected['failure']
        checks = ['---', '    ' + call, '    catch:',
                  f'        {failure}:', '            return: 0', '---', 'return: 1']
    elif isinstance(expected, list):
        quotient, remainder = expected
        checks = [
            '---',
            f'    answer :@ {call}',
            '    if: length(answer) != 2',
            '        return: 1',
            f'    if: answer[0]@ != {quotient}',
            '        return: 2',
            f'    return: answer[1]@ != {remainder}',
            '    catch:',
            '        NumericDomain:',
            '            return: 4',
            '---',
            'return: 5',
        ]
    elif operation == 'clamp':
        checks = ['---', f'    answer :@ {call}',
                  '    result :@int (cast: (@int) answer)',
                  f'    return: result@ != {expected}', '    catch:',
                  '        NumericDomain:', '            return: 2',
                  '---', 'return: 3']
    else:
        checks = [f'return: {call} != {expected}']
    return '\n'.join('        ' + line for line in declarations + checks)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('case', nargs='?', help='case ID from standard_text_numeric_cases.json')
    parser.add_argument('--interpreter', action='store_true', help='omit the Tool root call')
    options = parser.parse_args()
    cases = {case['id']: case for case in json.loads(CASES.read_text(encoding='utf-8'))['cases']
             if case['operation'] in INPUTS}
    if not options.case:
        print('\n'.join(cases))
        return
    if options.case not in cases:
        parser.error(f'no scalar numeric case named {options.case}')
    case = cases[options.case]
    path = next(variant['api'] for name, variant in catalogue() if name == case['operation'])
    group, _ = path.split('\\', 1)
    graph, _ = closure(*declarations(), group)
    program = f'# {case["id"]}, from {CASES.name}. Exit 0 when the expected result agrees.\n'
    program += graph + '\n' + PROBE.format(body=body(case, path))
    sys.stdout.write(program if options.interpreter else program + ENTRY)


if __name__ == '__main__':
    main()
