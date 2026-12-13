#!/usr/bin/env python3
"""Read-only source/metadata ABI checks; never an LMX execution claim."""
from pathlib import Path
import argparse
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--report', type=Path)
    args = parser.parse_args()
    checks = []

    def require(name, passed, evidence):
        checks.append({'name': name, 'passed': bool(passed), 'evidence': evidence})

    texts = {p.relative_to(ROOT).as_posix(): p.read_text()
             for p in sorted((ROOT / 'src').rglob('*.lmx'))}
    roots = {}
    for path, text in texts.items():
        heads = list(re.finditer(r'(?m)^(?:independent:\s*)?([A-Za-z_]\w*):', text))
        for i, match in enumerate(heads):
            roots[match[1]] = (path, text[match.start():heads[i + 1].start()
                                         if i + 1 < len(heads) else len(text)])

    def body(name):
        return roots.get(name, ('', ''))[1]

    expected = r'lmx: T\s+@: left\s+operatorPriority: "[^"]+"\s+@: right\s+required: left right'
    for name in ['FxPreparedOperands', 'FxBetween', 'RxThenOperand', 'RxRepeatOperands']:
        require(name + ' input order', re.search(expected, body(name)), roots.get(name, ('MISSING',))[0])
    require('bind tail separates typed left and right',
            re.search(r'operatorPriority: "\+"\s+@: right\s+required: left right',
                      body('FxBindOperandTail')) and
            all(re.search(r'lmx: T\s+@@\w+: left\s+copy: FxBindOperandTail', body(name))
                for name in ['FxMaybeBindOperand', 'FxResultBindOperand']),
            'src/monadic_forms.lmx')
    require('the two forms of type share an implementation',
            re.search(r'lmx: T\s+T: value\s+operatorPriority: "\+"\s+required: T value\s+return: lmx\s+type:\s+return: type\(value\)',body('FxValueType'))
            and 'FxTypeOperand' not in roots, 'src/operation_forms.lmx')
    require('pattern combinations reuse the ordinary algorithms',
            r'RxSequence\then(patterns := FxTwo\make(left right))' in body('RxThenOperand')
            and body('RxRepeatOperands').count(r'RxRepeated\repeated(') == 3
            and r'RxRepeated\repeated(' in body('RxOptionalOperand')
            and r'RxChoice\choice(patterns := FxTwo\make(left right))' in body('RxAlternativeDispatch'),
            'src/regex/operands.lmx')
    require('bind delegates to the normal methods',
            r'FxBind\bind(' in body('FxMaybeBindOperand')
            and r'FxBindResult\bind(' in body('FxResultBindOperand'), 'src/monadic_forms.lmx')
    builder = body('FxAsOperand')
    require('builder separates sides and places optional depth last',
            '(lmx: T)' in builder and '(lmx: T; @: left)' in builder and
            '(@: right; int: depth; required: right)' in builder and
            '(@: right; int: depth; required: left right)' in builder and
            '"operatorPriority: "' in builder and
            re.search(r'copy\(before\)\s+copy\(readyProperties\)\s+copy\(after\)', builder),
            'src/coreStandardLisp.lmx')
    require('source result remains exact', 'source\\resultType' in builder and
            'FxWrap\\make(@Operand, @FxOperandValueEngine\\run,' in builder,
            'FxWrap projects the selected public R/void, engine @ is internal transport')
    require('dependent result policy is explicit',
            'operandDepthSource := operation' in builder,
            'PD01 integration contract; this check does not implement the provider')
    engine = body('FxOperandValueEngine')
    require('type first, then declared sides, then depth',
            all(part in engine for part in ['int: depthIndex := 2, rightIndex := 1',
                                            'depthIndex := 3', 'rightIndex := 2',
                                            'FxFrameRead\\read(heldFrame 1)']),
            'Right/depth indexes 1/2 or left/right/depth indexes 1/2/3')
    require('right is one occurrence, consumed by arity',
            'FxFrameRead\\read(heldFrame rightIndex)' in engine and
            '@: tail := \\right' in engine and 'heldState\\int\\count = 2' in engine,
            'Only the selected adapter consumes a group for a multi-input source')
    require('ordinary source never receives depth',
            all(name in engine for name in (r'FxOne\make(right)', r'FxTwo\make(left right)',
                                           r'FxAppend\append(FxOne\make(left) tail)')) and
            engine.count(r'FxFrameRead\read(heldFrame 1)') == 1 and
            engine.count(r'FxFrameRead\read(heldFrame rightIndex)') == 1 and
            engine.index(r'FxFrameRead\read(heldFrame 1)') < engine.index(r'FxFrameRead\read(heldFrame rightIndex)') and
            'FxApply\\apply(heldState\\@\\target args)' in engine,
            'Only logical args reach the original callable')
    require('explicit depth including zero shares Array executor',
            'FxKernel\\operandDepthContext(heldFrame args)' in engine and
            'FxArrayDepth\\apply(context depth args)' in engine,
            'One lifting body, no per-dot aliases')
    for name in ['FxRecordOperands', 'RxOptionalOperand']:
        require(name + ' left side only',
                re.search(r'lmx: T\s+\S+: left\s+operatorPriority: "[^"]+"\s+required: left',
                          body(name)) and
                not re.search(r'(?m)^\s+\S+:\s+right', body(name)),
                'The common type precedes the only operand')
    require('empty TYPE right group is diagnosed',
            'length(tail) = 0' in body('FxToOperand') and
            'throw: FxArity()' in body('FxToOperand'), 'src/fn_operand.lmx')
    for name in ['FxRecordOperands', 'FxSignatureOperand', 'FxToOperand', 'FxValueType',
                 'FxMaybeBindOperand', 'FxResultBindOperand', 'RxThenOperand',
                 'RxRepeatOperands', 'FxBetween', 'PipeLibrary', 'FindLibrary',
                 'SpecificationLibrary', 'MoneyLibrary', 'RetryLibrary']:
        text = body(name)
        require(name + ' no invented depth exception',
                'FxOperandWhole\\check(depth)' not in text and 'FxDepth' not in text,
                roots.get(name, ('MISSING',))[0])
    definitions = json.loads((ROOT / 'operation_definitions.json').read_text())
    operations = {item['name']: item for item in definitions['operations']}
    require('catalogue uses the same type method and no fictitious right input',
            all(operations['type']['forms'][form]['target'] == r'FxValueType\type'
                for form in ('call','operand')) and
            all(operations[name]['signature'] == name+'(left)' for name in ('optional','record')),
            'operation_definitions.json')
    contract = definitions['operand_contract']
    require('metadata input order and priority separator',
            contract['input_order'] == ['T', 'left', 'right', 'depth'] and
            contract['ready_properties'] == ['operatorPriority'],
            'operation_definitions.json')
    require('one template with a singular right and fresh omission',
            'matching_order' not in contract and 'forms' not in contract and
            'one selected occurrence' in contract['right'] and
            'nil' in contract['missing'] and 'required' in contract['uses'],
            'operation_definitions.json')
    require('explicit depth uses round modifier syntax',
            set(definitions['operand_contract']['depth_syntax']) ==
            {'op', '.(expression)op'} and
            definitions['operand_contract'].get('depth_modifier_start') == '.(' and
            'never a decimal point' in definitions['operand_contract'].get('depth_modifier_role', ''),
            'The .( sequence starts an operator/function modifier; Array/type brackets are unchanged')
    axis = definitions['operand_contract'].get('axis_depth', {})
    require('metadata uses explicit outer depth and maximum zero',
            'leading d logical Array axes' in axis.get('basis', '') and
            axis.get('flat_matrix_shape_2x2', {}).get('plain *') == 'scalar elementwise product' and
            axis.get('flat_matrix_shape_2x2', {}).get('depth 0 *') == 'maximum scalar elementwise product' and
            axis.get('flat_matrix_shape_2x2', {}).get('plain [*]') == 'whole matrix multiplication' and
            axis.get('flat_matrix_shape_2x2', {}).get('depth 1 [*]') == 'corresponding row-vector dot products',
            'Positive d counts leading axes, zero is maximum; selected base does not implicitly remap')
    require('Structure participates and reference indexing stays ordinary',
            'lmx-link references an existing LMX structure' in axis.get('structure', '')
            and '@link is an ordinary pointer with the same target address' in axis.get('structure', '') and
            r'struct[i]\[j]' in axis.get('structure', ''),
            'lmx-link, its target pointer and direct typed array payloads retain distinct roles')
    require('optional depth tested before demand',
            'depthSlot\\supplied = 0' in engine and
            engine.index('depthSlot\\supplied = 0') < engine.index('int: depth := \\FxFrameRead\\read(heldFrame depthIndex)') and
            'required: depth right' not in builder,
            'Missing modifier is not unconditional zero or dynamic autofill')
    require('zero depth has no whole-call bypass',
            'if: depth = 0' not in body('FxArrayDepth'),
            'Explicit zero selects scalar cells')
    indexed = body('FxArrayIndexedCell')
    require('stop precedes the next term evaluation',
            'heldContext\\hasStop' in indexed and
            indexed.index('heldContext\\hasStop') < indexed.index('@: term'),
            'A stopped reduction must not invoke later kernels')
    require('minimal fuse has no implicit streaming store',
            'FxFuseIntoPrepared' not in roots and 'FxFusePrepared' in roots,
            'External assignment follows the fresh final result')
    for row in definitions['operations']:
        for variant in row['variants']:
            route = variant['operand']['route']
            policy = variant['operand'].get('depth_policy')
            expected_policy = ('explicit-depth-value' if route == 'asOperand' or
                               variant['operand']['target'] == 'ArrayBinding\\bind'
                               else 'declared-role-contract')
            require(row['name'] + '/' + variant['family'] + ' policy',
                    policy == expected_policy, 'operation_definitions.json')
    source = '\n'.join(texts.values())
    require('no fabricated system template object', 'sys\\OPERANDS_TEMPLATE' not in source,
            'Actual DATA fields are supplied by ordinary source composition')
    require('no generated dotted operation aliases',
            not re.search(r'(?m)^\s+(?:@:\s+)?`?\.\.?\w', texts['src/public_operands.lmx']),
            'Canonical public names remain base names')
    contract = (ROOT / 'PUBLICATION_CONTRACT.md').read_text()
    require('publication contract follows outer depth and optional presence',
            'Explicit depth 0 means' in contract and
            'A .(1)[*] B' in contract and 'without demanding' in contract,
            'The authored guide retains the source transport and selection contract')
    failed = [check for check in checks if not check['passed']]
    report = {'status': 'FAIL' if failed else 'PASS', 'kind': 'limited_source_and_metadata_checks',
              'checks': len(checks), 'failed': failed,
              'production_parser': 'NOT_RUN', 'translator': 'NOT_RUN',
              'lmx_runtime': 'NOT_RUN', 'dependent_result_provider': 'PD01_REQUIRED_NOT_IMPLEMENTED',
              'source_sha256': {path: hashlib.sha256(text.encode()).hexdigest() for path, text in texts.items()},
              'metadata_sha256': hashlib.sha256((ROOT / 'operation_definitions.json').read_bytes()).hexdigest(),
              'results': checks}
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({key: value for key, value in report.items() if key not in {'results', 'source_sha256'}},
                     ensure_ascii=False, indent=2))
    return 1 if failed else 0


if __name__ == '__main__':
    raise SystemExit(main())
