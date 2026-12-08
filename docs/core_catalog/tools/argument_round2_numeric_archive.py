#!/usr/bin/env python3
"""Propose source-audited numeric/archive argument meanings for remaining gaps.

Readable, component-scoped rules describe concrete operations, mathematical
operands, serialized values and object contents. They do not change retained
C contracts or overwrite an existing meaning. All authored explanations are
labelled as inferences; source quotations are not manufactured by this tool.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from copy import deepcopy
import gzip
import hashlib
import json
from pathlib import Path
import re

from argument_documentation import (
    _declarations, _include_alias_jobs, _same_signature, _source_data,
)
from argument_help import enrich_argument_meanings
from argument_inferred_semantics import (
    ANONYMOUS, Evidence, compile_rules, read_json, recover_definition_names,
    rule_meaning,
)


ROLE_FILE = Path(__file__).with_name('argument_round2_numeric_archive_roles.json')


def recover_decimal_names(records, evidence):
    """Use only explicit source macros and complete ordered C type vectors."""
    project = evidence.project
    prefix = Path('third_party/lmx_c99_compact/vendor/decnumber')
    files = set((project / prefix).glob('*.c'))
    targets = defaultdict(list)
    for record in records.values():
        if record['component'] == 'base:decnumber':
            targets[record['symbol']].append(record)
    if not targets:
        return {}, []
    jobs = _include_alias_jobs(project, files, targets, evidence.pinned,
                               evidence.revision)
    # The same retained local type macros occur in ordinary non-instantiated
    # definitions (decContext/decNumber); no guessed typedef equivalence.
    local_header = prefix / 'decNumberLocal.h'
    header_text = (project / local_header).read_text()
    substitutions = dict(re.findall(
        r'(?m)^\s*#\s*define\s+(\w+)\s+(u?int(?:8|16|32|64)_t)\s*(?://[^\n]*)?$',
        header_text))
    type_proof = evidence.source(local_header.as_posix(), 1,
                                 'verified_decimal_local_type_macros')
    for path in sorted(files):
        text = path.read_text()
        if '#include "decNumberLocal.h"' in text:
            jobs.append((path, targets, substitutions,
                         {symbol: [type_proof] for symbol in targets}))
    candidates = defaultdict(list)
    for path, local_targets, aliases, proofs in jobs:
        rel = path.relative_to(project).as_posix()
        evidence.verify(rel)
        for decl in _declarations(_source_data(path.read_bytes()), local_targets):
            if decl['body'] is None:
                continue
            for record in local_targets[decl['symbol']]:
                shapes = _same_signature(decl['parts'], record['arguments'], aliases)
                if not shapes or not all(name for name, _ in shapes):
                    continue
                names = tuple(name for name, _ in shapes)
                source = evidence.source(rel, decl['line'], 'verified_decimal_named_definition')
                related = [{**p, 'revision': evidence.revision}
                           for p in proofs.get(decl['symbol'], [])]
                candidates[record['id']].append({'names': names, 'source': source,
                                                   'related_sources': related})
    result, conflicts = {}, []
    for entry_id, found in candidates.items():
        if len({tuple(item['names']) for item in found}) != 1:
            conflicts.append(entry_id)
        else:
            result[entry_id] = found[0]
    return result, sorted(conflicts)


def collect_numeric_archive(project, records, revision, data=None):
    data = data or read_json(ROLE_FILE)
    components = set(data['components'])
    selected = {r['id']: r for r in records.values()
                if r['component'] in components and
                any(not a.get('description') for a in r['arguments'])}
    evidence = Evidence(project, revision)
    rules = compile_rules(data)
    recovered, recovery_report = recover_definition_names(selected, evidence)
    decimal, decimal_conflicts = recover_decimal_names(selected, evidence)
    for key, value in decimal.items():
        if key in recovered and tuple(recovered[key]['names']) != tuple(value['names']):
            decimal_conflicts.append(key)
            recovered.pop(key)
        else:
            recovered[key] = value
    output, remaining, counts, rule_counts = {}, [], Counter(), Counter()
    markers = {}
    for entry_id, record in sorted(selected.items()):
        names = recovered.get(entry_id)
        source = None
        for pos, argument in enumerate(record['arguments']):
            if argument.get('description'):
                continue
            original = argument['c_name']
            use_definition = bool(names and ANONYMOUS.fullmatch(original))
            name = names['names'][pos] if use_definition else original
            meaning = rule_meaning(record, argument, name, rules)
            if meaning is None:
                remaining.append({'id': entry_id, 'component': record['component'],
                                  'symbol': record['symbol'], 'c_name': original,
                                  'resolved_name': name, 'c_type': argument['c_type']})
                continue
            if source is None:
                source = evidence.declaration(record)
            if source is None:
                raise ValueError('Missing retained native declaration: ' + entry_id)
            meaning['source'] = {**source, 'inference_rule': meaning['inference_rule'],
                                 'inference_name': name}
            for hint in meaning.pop('inference_evidence', []):
                key = (hint['path'], hint['marker'])
                if key not in markers:
                    evidence.verify(hint['path'])
                    text = (evidence.project / hint['path']).read_text(errors='replace')
                    if text.count(hint['marker']) != 1:
                        raise ValueError('Missing/ambiguous rule evidence: ' + str(key))
                    markers[key] = evidence.source(
                        hint['path'], 1 + text.count('\n', 0, text.index(hint['marker'])),
                        'numeric_archive_operation_evidence')
                meaning.setdefault('related_sources', []).append(deepcopy(markers[key]))
            if use_definition:
                meaning.setdefault('related_sources', []).extend(
                    [names['source'], *names.get('related_sources', [])])
                meaning['meaning_kind'] = 'inferred_definition_role'
            output.setdefault(entry_id, {})[original] = meaning
            counts[record['component']] += 1
            rule_counts[meaning['inference_rule']] += 1
    report = {'format': 'lmx.round2-numeric-archive-report.v1',
              'source_revision': revision, 'components': sorted(components),
              'arguments': sum(counts.values()), 'methods': len(output),
              'by_component': dict(sorted(counts.items())),
              'by_rule': dict(sorted(rule_counts.items())),
              'remaining': len(remaining),
              'remaining_by_component': dict(sorted(Counter(r['component'] for r in remaining).items())),
              'definition_recovery': recovery_report,
              'decimal_recovered_methods': len(decimal),
              'decimal_conflicts': sorted(set(decimal_conflicts)),
              'source_files': dict(sorted(evidence.cache.items())),
              'rules': len(rules),
              'rules_replay_sha256': hashlib.sha256(json.dumps(data, sort_keys=True).encode()).hexdigest()}
    return output, report, remaining


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--project-root', type=Path, default=Path(__file__).resolve().parents[3])
    ap.add_argument('--output-dir', type=Path, required=True)
    args = ap.parse_args()
    project = args.project_root.resolve()
    bindings = project / 'docs/core_catalog/bindings'
    index = bindings / 'help/index.json.gz'
    supplement = bindings / 'argument_help_sources.json.gz'
    method_sources = bindings / 'method_help_sources.json'
    records = enrich_argument_meanings(read_json(index)['entries'], read_json(supplement))
    proposal, report, remaining = collect_numeric_archive(
        project, records, read_json(method_sources)['source_revision'])
    report['input_sha256'] = {str(p.relative_to(project)): hashlib.sha256(p.read_bytes()).hexdigest()
                              for p in (index, supplement, method_sources, ROLE_FILE, Path(__file__).resolve())}
    args.output_dir.mkdir(parents=True, exist_ok=True)
    for name, value in (('proposal.json', proposal), ('report.json', report), ('remaining.json', remaining)):
        (args.output_dir / name).write_text(json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + '\n')
    print(f"Numeric/archive: {report['arguments']} meanings in {report['methods']} methods; {len(remaining)} remaining")


if __name__ == '__main__':
    main()
