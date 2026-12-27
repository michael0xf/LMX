"""Generate build-time canonical family inventory; never a runtime registry."""
from pathlib import Path
import json
import re
import sys
from sync_effects import Source
from identifier_spelling import markdown_code, spell
from catalog_data import owner_data

R = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'tools'))
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'core_catalog' / 'tools'))
from rebuild_core import package_for
from normalize_lmx_closers import normalize_text

def write_lmx(path, lines):
    text = '\n'.join(lines) + '\n'
    cleaned, _ = normalize_text(text)
    path.write_text(cleaned, encoding="utf-8", newline="\n")
texts = {p.relative_to(R): p.read_text() for p in sorted((R/'src').rglob('*.lmx'))}
source = Source(texts)
effects = source.contracts()
roots = {}
for path, text in texts.items():
    starts = list(re.finditer(r'(?m)^(?:independent:\s*)?([A-Za-z_]\w*)\s*(?:::|:(?!:))', text))
    for i, match in enumerate(starts):
        roots[match[1]] = (path.as_posix(), text[match.start():starts[i+1].start() if i+1<len(starts) else len(text)])

def contract(api):
    owner, method = api.rsplit('\\', 1)
    if owner not in roots:
        raise ValueError('missing contract owner '+api)
    path, text = roots[owner]
    start = re.search(r'(?m)^    '+re.escape(method)+r':', text)
    if start is None:
        raise ValueError('missing contract method '+api)
    declaration = owner_data(text)
    source_declaration = declaration.pop('source_declaration')
    return {'source': path, **declaration,
            'declared_throws': effects.get(api, []),
            'throws_scope': 'explicit source declaration only; publication adds reached adapter/target failures',
            'source_declaration': source_declaration}

definitions = json.loads((R/'operation_definitions.json').read_text())['operations']
migration = json.loads((R/'CANONICAL_MIGRATION.json').read_text())
assert len({x['name'] for x in definitions}) == len(definitions)
assert len({x['old'] for x in migration['entries']}) == migration['baseline_count']
assert {x['new'] for x in migration['entries']} <= {x['name'] for x in definitions}
def input_declarations(owner, seen=()):
    if owner in seen:
        raise ValueError('cyclic declaration copy in publication ' + owner)
    data = owner_data(roots[owner][1])
    result = list(data['declared_inputs'])
    for written in data['declaration_copies']:
        match = re.search(r'copy\s*(?::|\()\s*@?([A-Za-z_]\w*)', written)
        if not match or match[1] not in roots:
            raise ValueError('unresolved declaration copy ' + written)
        result += input_declarations(match[1], (*seen, owner))
    return result

def template_for(operation, variant):
    # The library's published adapters use prefix for <=1 explicit input and
    # binary otherwise. Source descriptors retain actual declarations; the
    # runtime query supplies explicitArity by ordinary call roles, not names.
    if operation['name'] in {'record', 'type', 'optional'}:
        return 'suffix'
    if operation['name'] in {'identity', 'pipe', 'retry'}:
        return 'prefix'
    if variant['operand']['route'] != 'asOperand':
        return 'binary'
    count = len(input_declarations(variant['api'].split('\\')[0]))
    return 'prefix' if count <= 1 else 'binary'

rows = []
operands = ['# Prepared ordinary-value forms. Their ordinary adapter registers', '# its method address and an explicit template before translation.', '', 'StandardOperands:', '    const:']
public = ['# Canonical receiver projections. Complete family/role publication uses', '# PublishedFamilies and PUBLICATION_CONTRACT.md; this const projection', '# alone does not choose between semantic families or input roles.', 'fun:', '    const:']
families = ['# Explicit ordinary graph data for actor-context family publication.', '# Role, declared semantic family and full requirements select the same body.', '# Registration is in sys.operators; L2 native uses prepared addresses.', '', 'PublishedFamilies:']
registrations = ['# Initialize these direct forms before translating user expressions.', '# asOperand publications register themselves; adaptive profiles register the', '# real prepared method, never their construction factory.', '', 'RegisterPublicOperators:', '    register:']
registered = set()
# the package path of each name, a first step with the dot; the package is the catalogue's (core_catalog/tools/rebuild_core.py package_for), and where one path has two bodies the first stands, as for the bare name
packaged = {}
for index, d in enumerate(definitions, 1):
    name = d['name']
    first = d['variants'][0]
    for variant in d['variants']:
        variant['implementation_contract'] = contract(variant['api'])
        variant['operator_template'] = 'FxOperatorTemplates\\' + template_for(d, variant)
    row = {'id':index, 'name':name, 'public_name':name, 'api':first['api'], 'source':first['source'], 'signature':d['signature'], 'scope':d['scope'], 'status':'BODY_WITH_BRIDGE', 'implementation_layer':'core', 'availability':'source_and_explicit_registration_contract', 'namespace_root':'fun\\const', 'registration_status':'EXPLICIT_TABLE_NOT_RUN', 'registration_contract':'OPERATOR_REGISTRATION_MIGRATION.md', 'lmx_executed':False, 'forms':d['forms'], 'variants':d['variants']}
    row['former_name'] = next((e['old'] for e in migration['entries'] if e['new']==name), None)
    rows.append(row)
    public.append('        '+spell(name)+' :@ @('+first['api']+')')
    if index > 1:
        families.append('    ---')
    families.append('    '+spell(name)+':')
    for variant in d['variants']:
        packaged.setdefault(package_for(d, variant)+'.'+spell(name), variant['api'])
        assert (R/variant['source']).is_file(), variant
        if variant['operand']['route']=='asOperand':
            field = variant['operand']['target'].split('\\')[-1]
            operands.append('        '+field+' :@ FxAsOperand\\asOperand(@('+variant['api']+'), @('+variant['operator_template']+'))')
        elif variant['operand'].get('registration_phase') != 'after_role_preserving_profile_preparation' and variant['operand']['target'] != 'ArrayBinding\\bind':
            key = (variant['operand']['target'], variant['operator_template'])
            if key not in registered:
                registrations.append('        FxRegisterOperator\\register(@('+key[0]+'), @('+key[1]+'))')
                registered.add(key)
        families += ['        '+variant['family']+':', '            call :@ @('+variant['call']['target']+')']
        if variant['operand'].get('registration_phase') == 'after_role_preserving_profile_preparation':
            # A preparation source/factory is not a callable alias that may
            # already be registered. Its selected profile must be prepared.
            families += ['            prepare :@ @('+variant['operand']['target']+')',
                         '            template :lmx @('+variant['operator_template']+')']
        else:
            target = variant['operand']['target']
            reference = target if variant['operand']['route']=='asOperand' or target=='ArrayBinding\\bind' else '@('+target+')'
            families.append('            operand :@ '+reference)

public.append('        # the same names by their package paths')
public += ['        '+path+' :@ @('+api+')' for path, api in packaged.items()]
write_lmx(R/'src/public.lmx', public)
write_lmx(R/'src/public_operands.lmx', operands)
write_lmx(R/'src/public_families.lmx', families)
write_lmx(R/'src/public_registrations.lmx', registrations)
(R/'catalog.json').write_text(json.dumps(rows, ensure_ascii=False, indent=2)+'\n', encoding="utf-8", newline="\n")
lines = ['# Canonical library operations and publication status', '',
    f'{len(rows)} canonical names. Every input export is accounted for in [the migration inventory](CANONICAL_MIGRATION.json). Former names are not callable aliases.', '',
    'Ordinary methods retain their algorithms and real owner DATA. User forms are registered by method address and an ordinary template in sys.operators. See [the registration contract and adapter changes](OPERATOR_REGISTRATION_MIGRATION.md).', '',
    'Unary and binary user operators require explicit registration in `sys.operators`; user operators have the highest expression priority. A unary form is adjacent to its operand, a binary form is space-separated. Automatic type and explicit named depth follow ordinary call rules. The generator emits direct registrations; asOperand registers its created method. Role-dependent profiles register the actual prepared method after their ordinary preparation. No separate kernel registration API is introduced.', '',
    '| Name | Ordinary form | Implementations and operand form |', '| --- | --- | --- |']
for row in rows:
    variants = '; '.join(f"**{v['family']}** [{markdown_code(v['api'])}]({v['source']}) → {markdown_code(v['operand']['target'])} ({v['operand']['route']})" for v in row['variants'])
    lines.append(f"| {markdown_code(row['name'])} | {markdown_code(row['signature'])} | {variants} |")
lines += ['', '## Roles, results and failures', '']
for row in rows:
    lines.append(f"- **{row['name']}** — {row['scope']}. Roles: "+', '.join(row['variants'][0]['roles'])+'.')
lines += ['', 'Every variant retains its actual result, void/field-stream/control role, context and finite failures. Quoting does not select a different implementation. See [forms](../../OPERATION_FORMS.md), [generic operations](../../GENERIC_OPERATIONS.md), [monads](../../MONADIC_OPERATIONS.md) and [equality](../../GENERIC_EQUALITY.md).']
(R/'CATALOG.md').write_text('\n'.join(lines)+'\n', encoding="utf-8", newline="\n")
regex = json.loads((R/'REGEX_EXPORTS.json').read_text())
values = [x for x in regex['exports'] if x['role'] not in {'builder','receiver','text_profile','operand','source_profile'}]
(R/'value_symbols.json').write_text(json.dumps(values, ensure_ascii=False, indent=2)+'\n', encoding="utf-8", newline="\n")
print(json.dumps({'canonical_names':len(rows),'variants':sum(len(x['variants']) for x in rows),'baseline_exports_covered':len(migration['entries']),'runtime_executed':False}))
