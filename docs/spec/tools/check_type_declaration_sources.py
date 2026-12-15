#!/usr/bin/env python3
"""Source spelling check only; this is not P0, L2, or runtime execution.

Scan standalone LMX and explicitly marked Markdown LMX fences. JSON mirrors are
checked by their publication tools. Universal-reference/Array initializers are
intentionally not guessed to be typed declarations. The current positive forms
come from TYPE_DECLARATION_FORMS.md, never a duplicated legacy spelling table.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re

SPEC = Path(__file__).resolve().parents[1]
REPORT = SPEC / 'validation/type_declaration_checks.json'
HEAD = re.compile(r'(?<![\w\\])\b[A-Za-z_]\w*(?:@+|\[\])+\s*:(?!=|:)')
OLD_BODY = re.compile(r'^\s*(?:fn|sub)\s*:', re.M)
OLD_CATCH = re.compile(r'^\s*catch:\s+\w+\s*\(', re.M)
FENCE = re.compile(r'^[`~]{3}(?:lmx|lm3|lm2|lm1)\s*\n(.*?)^[`~]{3}\s*$', re.M | re.S)


def issues(text):
    # Strings carry data; generated LMX strings have a separate source-template review.
    text = re.sub(r'"(?:\\.|[^"\\])*"', '""', text)
    found = []
    for n, line in enumerate(text.splitlines(), 1):
        line = line.split('#', 1)[0]
        if HEAD.search(line):
            found.append({'line': n, 'issue': 'type constructors must precede their base TYPE'})
    for pattern, label in [(OLD_BODY, 'callable definition must be a DATA Structure with CODE child'),
                           (OLD_CATCH, 'handler must use structural DATA and a named CODE child')]:
        for m in pattern.finditer(text):
            found.append({'line': text.count('\n', 0, m.start()) + 1, 'issue': label})
    return found


def main():
    carriers = []; errors = []
    for base in (SPEC, SPEC.parent / 'tasks'):
        for path in sorted(base.rglob('*')):
            if path.suffix in {'.lmx', '.lm3', '.lm2', '.lm1'}:
                bodies = [('source', path.read_text())]
            elif path.suffix == '.md':
                bodies = [(f'fence_{i}', m[1]) for i, m in enumerate(FENCE.finditer(path.read_text()), 1)]
            else:
                continue
            for label, body in bodies:
                entry = {'path': str(path.relative_to(SPEC.parent)), 'carrier': label,
                         'sha256': hashlib.sha256(body.encode()).hexdigest()}
                carriers.append(entry)
                errors.extend(dict(entry, **issue) for issue in issues(body))
    forms = []
    for line in (SPEC / 'TYPE_DECLARATION_FORMS.md').read_text().splitlines():
        match = re.match(r'\| (T0[1-8]) \| `([^`]+)`', line)
        if match:
            forms.append({'id': match[1], 'spelling': match[2], 'source_format_issues': issues(match[2])})
    assert len(forms) == 8 and not any(row['source_format_issues'] for row in forms)
    # Only these four acceptance rows fix the role of the square initializer.
    # Do not infer the meaning of arbitrary user heads from their spelling.
    for row in forms:
        if row['id'] in ('T05', 'T07'):
            if not re.fullmatch(r'\[\]\w+: \w+ := \[.+\]', row['spelling']):
                errors.append({'form': row['id'], 'issue': 'named Array initializer requires :='})
        if row['id'] in ('T06', 'T08'):
            if not re.fullmatch(r'\[\]\w+: \[.+\]', row['spelling']):
                errors.append({'form': row['id'], 'issue': 'anonymous Array requires a direct square initializer'})
    report = {'schema_version': 2, 'status': 'SOURCE_FORMAT_CHECK_PASS' if not errors else 'SOURCE_FORMAT_CHECK_FAIL',
              'generated_at_utc': datetime.now(timezone.utc).isoformat(),
              'checker': str(Path(__file__).relative_to(SPEC)),
              'scope': 'Standalone LMX and Markdown LMX fences in spec and tasks; JSON mirrors use publication checks.',
              'carriers_checked': len(carriers), 'issues': errors, 'author_positive_forms': forms,
              'checked_carrier_inventory_sha256': hashlib.sha256(json.dumps(carriers,sort_keys=True).encode()).hexdigest(),
              'removed_controls': 'The former negative fixture list was retired; several entries were current positive forms, and ambiguous universal-reference initializers cannot be classified by spelling alone.',
              'source_templates': 'FxWrap source string and all publication mirrors use structural catch; generated source execution is NOT_RUN.',
              'parser_execution': 'NOT_RUN', 'runtime_execution': 'NOT_RUN'}
    REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'status': report['status'], 'carriers_checked':len(carriers), 'issues':len(errors)}))
    return bool(errors)


if __name__ == '__main__':
    raise SystemExit(main())
