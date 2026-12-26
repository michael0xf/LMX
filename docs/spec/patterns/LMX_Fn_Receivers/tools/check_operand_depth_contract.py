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

    ordinary = r'@: left right\s+required: left right'
    for name in ['FxPreparedOperands', 'FxBetween', 'RxThenOperand', 'RxRepeatOperands']:
        require(name + ' ordinary binary inputs', re.search(ordinary, body(name)), roots.get(name, ('MISSING',))[0])
    for name in ['FxPreparedOperands', 'FxRecordOperands', 'FxBetween',
                 'FxMaybeBindOperand', 'FxResultBindOperand', 'RxThenOperand',
                 'RxRepeatOperands', 'RxOptionalOperand']:
        require(name + ' has no fictitious generic input',
                bool(body(name)) and not re.search(r'(?m)^    (?:T :lmx\b|lmx: T\b)', body(name)),
                'Registration supplies no type slot to this ordinary DATA')
    require('bind shares ordinary tail and typed left input',
            re.search(r'right :@\s+required: left right', body('FxBindOperandTail')) and
            all(re.search(r'left :@@\w+\s+copy: FxBindOperandTail', body(name))
                for name in ['FxMaybeBindOperand', 'FxResultBindOperand']), 'src/monadic_forms.lmx')
    require('type forms share the ordinary method and automatic T',
            re.search(r'T :lmx\s+value :T\s+required: T value\s+return: lmx\s+type:\s+return: FxTypeOf\\descriptor\(value\)', body('FxValueType'))
            and re.search(r'T :lmx\s+value :T\s+required: T value\s+return: lmx\s+descriptor:\s+return: type\(value\)', body('FxTypeOf'))
            and 'FxTypeOperand' not in roots, 'src/operation_forms.lmx')
    require('identity retains its actual generic type contract',
            re.search(r'T :lmx\s+arg :T\s+return: T\s+identity:\s+return: arg', body('FxIdentity')),
            'src/generic_combinators.lmx; removing an unused adapter input does not remove real generic inputs')
    require('pattern combinations reuse ordinary algorithms',
            r'RxSequence\then(patterns := FxTwo\make(left right))' in body('RxThenOperand')
            and body('RxRepeatOperands').count(r'RxRepeated\repeated(') == 3
            and r'RxRepeated\repeated(' in body('RxOptionalOperand'), 'src/regex/operands.lmx')
    require('bind delegates to normal methods',
            r'FxBind\bind(' in body('FxMaybeBindOperand') and
            r'FxBindResult\bind(' in body('FxResultBindOperand'), 'src/monadic_forms.lmx')
    templates = body('FxOperatorTemplates')
    for name, left, right in [('prefix', 0, 1), ('suffix', 1, 0), ('binary', 1, 1)]:
        require(name + ' template sides',
                re.search(r'    ' + name + r':\s+left :int ' + str(left) + r'\s+right :int ' + str(right), templates),
                'src/operator_registration.lmx')
    registration = body('FxRegisterOperator')
    require('ordinary registration writes the open table by method address',
            all(part in registration for part in [r'registration\operation := operation',
                r'registration\template := template', 'sys.resize(sys.operators, at + 1)',
                'sys.operators[at] := registration', 'return: operation']),
            'src/operator_registration.lmx; preparation before translation, not a native name lookup')
    builder, engine = body('FxAsOperand'), body('FxOperandValueEngine')
    require('source public arity comes from ordinary query roles',
            'source\\explicitArity' in builder and 'length(source\\inputTypes)' not in builder,
            'Physical inputTypes/declarations/frameSlot order remains intact')
    require('builder starts empty and adds only explicit sides and optional depth',
            all(part in builder for part in ['inputs :@ (copy(()))', 'left :@; required: left',
                'right :@; required: right', 'depth :int; copy(output)']) and
            '(T :lmx)' not in builder,
            'src/coreStandardLisp.lmx; the target uses its own ordinary generic-call rules')
    require('source result remains exact and actual callable is registered',
            'source\\resultType' in builder and
            'FxWrap\\make(@Operand, @(FxOperandValueEngine\\run),' in builder and
            'FxRegisterOperator\\register(operand template)' in builder,
            'No registration of the source factory or text marker')
    require('dependent result policy is explicit', 'operandDepthSource :@ operation' in builder,
            'PD01 integration contract; source checks do not implement the provider')
    require('one or two sides preserve real frame order',
            all(part in engine for part in ['depthIndex :int heldState\\sides',
                'FxFrameRead\\read(heldFrame 0)', 'FxFrameRead\\read(heldFrame 1)']) and
            'FxFrameRead\\read(heldFrame 2)' not in engine,
            'Only this synthetic DATA has sides in slots 0/1 and depth at sides; other frame indexes are unchanged')
    require('nullary source consumes an explicit empty unary group',
            'heldState\\count = 0' in engine and 'length(first@) != 0' in engine and 'throw: FxArity()' in engine,
            'There is no 0/0 template')
    require('only adapter opens an explicitly supplied group',
            'args := first@' in engine and 'FxAppend\\append(FxOne\\make(first) second@)' in engine,
            'The grouper retains one occurrence per declared side')
    require('ordinary source receives logical arguments, not depth',
            'FxApply\\apply(heldState\\target args)' in engine and 'FxKernel\\operandDepthContext(heldFrame args)' in engine,
            'Selected depth uses the common Array executor')
    require('optional depth presence is tested before demanding it',
            'depthSlot\\supplied = 0' in engine and
            engine.index('depthSlot\\supplied = 0') < engine.index('depth :int (FxFrameRead\\read(heldFrame depthIndex))@'),
            'Missing modifier differs from explicitly supplied zero')
    require('explicit depth shares Array executor',
            'FxArrayDepth\\apply(context depth args)' in engine and 'if: depth = 0' not in body('FxArrayDepth'),
            'Explicit zero selects maximum scalar depth without a whole-call bypass')
    for name in ['FxRecordOperands', 'RxOptionalOperand']:
        require(name + ' ordinary unary input',
                re.search(r'left :@\s+required: left', body(name)) and
                not re.search(r'(?m)^\s+right :', body(name)),
                'The same ordinary method receives its one real side, without an invented generic input')
    definitions = json.loads((ROOT / 'operation_definitions.json').read_text())
    operations = {item['name']: item for item in definitions['operations']}
    require('catalogue uses the same type method and no fictitious right input',
            all(operations['type']['forms'][form]['target'] == r'FxValueType\type'
                for form in ('call','operand')) and
            all(operations[name]['signature'] == name+'(left)' for name in ('optional','record')),
            'operation_definitions.json')
    contract = definitions['operand_contract']
    require('metadata uses explicit registry and no priority marker',
            contract['input_order'] == ['left?', 'right?', 'depth?'] and
            contract['ready_properties'] == [] and 'sys.operators' in json.dumps(contract),
            'operation_definitions.json')
    require('metadata confines automatic type supply to actual generic contracts',
            contract.get('generic_type') ==
            'Automatic only when required by the actual generic contract; ordinary call rules, never the field name T',
            'No universal T slot is created or counted by operator registration')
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
    indexed = body('FxArrayIndexedCell')
    require('stop precedes next term evaluation',
            'heldContext\\hasStop' in indexed and indexed.index('heldContext\\hasStop') < indexed.index('term :@'),
            'A stopped reduction must not invoke later kernels')
    require('minimal fuse has no implicit streaming store',
            'FxFuseIntoPrepared' not in roots and 'FxFusePrepared' in roots,
            'External assignment follows fresh final result')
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
    require('no fabricated template or old priority marker', 'sys\\OPERANDS_TEMPLATE' not in source and 'operatorPriority:' not in source,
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
