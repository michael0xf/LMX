#!/usr/bin/env python3
"""Synchronize a focused Markdown cohort by exact text, never an old block index.

The immutable baseline and all previously registered bytes retain their IDs.
An old origin is relocated only to byte-identical normalized text in its own
document. If none remains, the fixture is retired with its old provenance.
Explicit source_selection.json entries register current blocks as new texts;
old execution claims or observations are never inferred for changed code.
No parser, compiler, or LMX runtime is invoked. Writes stay in this directory.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import copy
import hashlib
import importlib.util
import json
from pathlib import Path
import re

DIRECTORY = Path('tests/spec_revision_examples')
EXECUTION_FIELDS = ('parser_execution', 'build_execution', 'runtime_execution')


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def encoded(value) -> bytes:
    return (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode('utf-8')


def extractor(root: Path):
    path = root / 'tests/doc_examples/tools/author/audit_merged_catalogue.py'
    spec = importlib.util.spec_from_file_location('spec_revision_fences', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return path, module


def origin(doc: str, document_hash: str, block: dict) -> dict:
    return {'doc': doc, **{k: block[k] for k in ('block', 'line', 'open_line', 'close_line')},
            'source_sha256': document_hash, 'normalized_code_sha256': sha(block['data'])}


def load_known(root: Path, manifest: dict) -> dict:
    known = {}
    for fixture in manifest['fixtures']:
        data = (root / fixture['source']).read_bytes()
        if sha(data) != fixture['sha256']:
            raise ValueError('Fixture bytes changed under an existing ID: ' + fixture['id'])
        known[fixture['id']] = (copy.deepcopy(fixture), data)
    retired_path = root / DIRECTORY / 'retired_manifest.json'
    if retired_path.is_file():
        retired = json.loads(retired_path.read_text(encoding='utf-8'))
        for record in retired['fixtures']:
            fixture = record['fixture']
            data = (root / fixture['source']).read_bytes()
            if sha(data) != fixture['sha256'] or fixture['id'] in known:
                raise ValueError('Invalid retired identity: ' + fixture['id'])
            known[fixture['id']] = (copy.deepcopy(fixture), data)
    return known


def removed_sources(root: Path) -> dict:
    path = root / DIRECTORY / 'removed_sources.json'
    if not path.is_file():
        return {}
    return {entry['id']: entry for entry in json.loads(path.read_text())['sources']}


def snapshot(hashes: dict, selection_hash: str) -> str:
    return sha(json.dumps({'documents': hashes, 'selection': selection_hash},
                          sort_keys=True, separators=(',', ':')).encode())


def summary_readme(manifest: dict) -> bytes:
    counts = manifest['distinct_fixtures'], manifest['source_places'], manifest['retired_fixtures']
    text = f'''# Тестовые зеркала изменённых блоков спецификации

Редакция {manifest['revision']}: **{counts[0]} различных текстов**, **{counts[1]} действующих мест**
и **{counts[2]} временных retired-копий**. В [removed_sources.json](removed_sources.json)
учтены **{manifest.get('removed_fixtures', 0)} снятых исходников** по commit/path/hash.
Идентичный код EN/RU
может иметь один тестовый исходник и несколько точных мест происхождения.
Примеры из `patterns`, `comparision` и `ARROW_EXAMPLES.md` входят в отдельный каталог [tests/doc_examples](../doc_examples/README.md).

[manifest.json](manifest.json) перечисляет текущие документы, номера блоков,
строки, SHA-256 документа и нормализованного кода. [source_selection.json](source_selection.json)
задаёт дополнительно выбранные главы или точные проверенные тексты. Другие исходные примеры остаются
активны только при точном совпадении прежнего текста в прежнем документе.

## Идентичность и история

Номер блока — текущая позиция, а не идентификатор примера. Перемещение блока
обновляет его происхождение после сравнения всех байтов. Изменённый или снятый
текст не становится текущим тестом. После завершённой миграции его ID и
[историческое происхождение](removed_sources.json) сохраняются без живой копии
отменённого синтаксиса. `retired_manifest.json` может временно перечислять
тексты, для которых ещё требуется такое решение. Новый код получает новый
ID; старые нормативные наблюдения и результаты исполнения ему не приписываются.
Идентификаторы с суффиксом .s и частью SHA-256 являются непрозрачными ключами
текста и не означают номер блока. Исходные manifests сохранены без изменения
в history; их пути и SHA-256 перечислены в текущем manifest.

Нормализуются только CRLF/CR и один завершающий LF. Отступы, пробелы и другие
байты сохраняются. Сверка использует существующий Markdown extractor.

## Граница проверки

**Parser, build и runtime: NOT_RUN.** Синхронизация исходника с Markdown не
подтверждает корректность или исполнимость LMX. Сохранившиеся нормативные
наблюдения относятся только к неизменённым текстам. Новые фрагменты и листинги
требуют подготовленного контекста, а не выдуманного отдельного результата.
Полные DATA-frame примеры находятся в
[своей группе](../../docs/spec/examples/data_frames/README.md), примеры
раскрытия lmx — в [отдельной группе](../../docs/spec/examples/lmx_expression_revision/README.md).

## Сверка и обновление

Из корня проекта, без записи:

    python3 -B tests/spec_revision_examples/check_sync.py

После завершения правок документов:

    python3 -B tests/spec_revision_examples/sync_from_sources.py --baseline /path/to/immutable/LMX --revision {manifest['revision']}

Для повторной проверки плана без записи добавить --check. Инструмент сравнивает
старые тексты целиком, сохраняет историю, затем обновляет src и manifest вместе.
Он никогда не назначает старому fixture другой текст по прежнему номеру блока.
'''
    return text.encode('utf-8')


def plan(root: Path, baseline: Path, revision: str) -> tuple[dict, set, dict, dict]:
    if root == baseline:
        raise ValueError('Baseline must be a separate immutable project tree')
    directory = root / DIRECTORY
    baseline_raw = (baseline / DIRECTORY / 'manifest.json').read_bytes()
    baseline_manifest = json.loads(baseline_raw)
    current_raw = (directory / 'manifest.json').read_bytes()
    current_manifest = json.loads(current_raw)
    selection_raw = (directory / 'source_selection.json').read_bytes()
    selection = json.loads(selection_raw)
    extractor_path, module = extractor(root)
    removed = removed_sources(root)
    known = {ident: item for ident, item in load_known(baseline, baseline_manifest).items()
             if ident not in removed}
    for ident, entry in load_known(root, current_manifest).items():
        if ident in known and known[ident][1] != entry[1]:
            raise ValueError('An existing ID was reused for a different text: ' + ident)
        known[ident] = entry
    by_hash = {}
    for ident, (_, data) in known.items():
        digest = sha(data)
        if digest in by_hash:
            raise ValueError('Duplicate text IDs: ' + by_hash[digest] + ' and ' + ident)
        by_hash[digest] = ident

    documents = {o['doc'] for fixture, _ in known.values() for o in fixture['origins']}
    documents.update(entry['doc'] for entry in selection['documents'])
    hashes, blocks = {}, {}
    for doc in sorted(documents):
        source = root / doc
        if not source.is_file():
            hashes[doc], blocks[doc] = None, []
            continue
        hashes[doc] = sha(source.read_bytes())
        found, unclosed, _ = module.fenced_blocks(source, root)
        if unclosed:
            raise ValueError('Unclosed LMX fence in ' + doc)
        blocks[doc] = found

    selected, metadata = {}, {}
    # Current ordinals play no part in matching a previously registered text.
    for ident, (fixture, data) in known.items():
        for doc in {o['doc'] for o in fixture['origins']}:
            for block in blocks[doc]:
                if block['data'] == data:
                    key = (doc, block['block'])
                    selected[key] = block
                    metadata[key] = fixture
    for entry in selection['documents']:
        doc = entry['doc']
        if hashes[doc] is None:
            raise ValueError('Selected document is missing: ' + doc)
        requested = entry.get('blocks', 'all')
        requested_hashes = entry.get('code_sha256')
        present = {b['block'] for b in blocks[doc]}
        if requested != 'all' and set(requested) - present:
            raise ValueError('Explicit selected blocks are missing from ' + doc)
        if requested_hashes is not None and set(requested_hashes) - {sha(b['data']) for b in blocks[doc]}:
            raise ValueError('Explicit reviewed code hashes are missing from ' + doc)
        for block in blocks[doc]:
            if requested != 'all' and block['block'] not in requested:
                continue
            if requested_hashes is not None and sha(block['data']) not in requested_hashes:
                continue
            key = (doc, block['block'])
            selected[key] = block
            metadata.setdefault(key, {
                'fixture_kind': entry.get('kinds_by_code_sha256', {}).get(sha(block['data']), entry['fixture_kind']),
                'ordinary_call': None, 'normative_observations': [],
                'authority': entry.get('authority', [doc]),
                'required_context': 'Prepared declarations and the documented dependencies are required. This newly registered text has no inferred runtime result.',
                'scope_note': 'New source identity; parser/build/runtime NOT_RUN. No prior verdict or observation was transferred.',
                **{field: 'NOT_RUN' for field in EXECUTION_FIELDS},
            })

    groups = defaultdict(list)
    for key in sorted(selected):
        groups[sha(selected[key]['data'])].append(key)
    active, active_ids, outputs = [], set(), {}
    for digest, keys in sorted(groups.items(), key=lambda item: item[1][0]):
        if digest in {entry['sha256'] for entry in removed.values()}:
            raise ValueError('A retired obsolete source returned to active documentation: ' + keys[0][0])
        first = keys[0]
        data = selected[first]['data']
        ident = by_hash.get(digest)
        if ident is None:
            prefix = re.sub(r'[^A-Za-z0-9_-]', '_', Path(first[0]).stem)
            ident = prefix + '.s' + digest[:16]
            if ident in known or ident in removed:
                raise ValueError('Truncated hash identity collision: ' + ident)
            fixture = copy.deepcopy(metadata[first])
            fixture.update(id=ident, sha256=digest)
        else:
            fixture = copy.deepcopy(known[ident][0])
        fixture['source'] = (DIRECTORY / 'src' / (ident + '.lm3')).as_posix()
        fixture['origins'] = [origin(doc, hashes[doc], selected[(doc, number)]) for doc, number in keys]
        for field in EXECUTION_FIELDS:
            fixture[field] = 'NOT_RUN'
        active.append(fixture)
        active_ids.add(ident)
        outputs[root / fixture['source']] = data

    retired = []
    for ident in sorted(set(known) - active_ids):
        fixture, data = known[ident]
        fixture = copy.deepcopy(fixture)
        fixture['source'] = (DIRECTORY / 'retired/src' / (ident + '.lm3')).as_posix()
        retired.append({'fixture': fixture,
                        'retired_reason': 'no_exact_current_occurrence_in_registered_documents',
                        'provenance_status': 'historical_not_current',
                        'replacement_policy': 'No replacement inferred from an old block ordinal.'})
        outputs[root / fixture['source']] = data

    input_snapshot = snapshot(hashes, sha(selection_raw))
    history = {entry['path']: entry for entry in current_manifest.get('history_manifests', [])}
    history_payloads = [baseline_raw]
    if current_manifest.get('input_snapshot_sha256') != input_snapshot or current_manifest.get('revision') != revision:
        history_payloads.append(current_raw)
    for payload in history_payloads:
        digest = sha(payload)
        path = DIRECTORY / 'history' / ('manifest_' + digest[:16] + '.json')
        history[path.as_posix()] = {'path': path.as_posix(), 'sha256': digest}
        outputs[root / path] = payload
    for record in history.values():
        path = root / record['path']
        if path not in outputs and (not path.is_file() or sha(path.read_bytes()) != record['sha256']):
            raise ValueError('Historical manifest is missing or changed: ' + record['path'])

    manifest = {'schema': 'lmx-spec-revision-example-mirrors-v2', 'revision': revision,
                'scope': selection['scope'], 'identity_policy': 'Exact normalized code bytes; old block numbers never identify a new text.',
                'baseline_manifest_sha256': sha(baseline_raw),
                'history_manifests': [history[key] for key in sorted(history)],
                'source_selection': (DIRECTORY / 'source_selection.json').as_posix(),
                'source_selection_sha256': sha(selection_raw),
                'input_snapshot_sha256': input_snapshot, 'input_hashes': hashes,
                'normalization': 'Existing audit_merged_catalogue.fenced_blocks: CRLF/CR to LF, exactly one final LF; all other bytes retained.',
                'extractor': 'tests/doc_examples/tools/author/audit_merged_catalogue.py#fenced_blocks',
                'extractor_sha256': sha(extractor_path.read_bytes()),
                'source_places': len(selected), 'distinct_fixtures': len(active),
                'retired_fixtures': len(retired),
                'removed_fixtures': len(removed),
                **{field: 'NOT_RUN' for field in EXECUTION_FIELDS},
                'fixtures': sorted(active, key=lambda f: f['id'])}
    outputs[directory / 'manifest.json'] = encoded(manifest)
    outputs[directory / 'retired_manifest.json'] = encoded({
        'schema': 'lmx-spec-revision-retired-mirrors-v1',
        'scope': 'Historical source identities and origins; no current source or runtime assertion.',
        'fixtures': retired})
    outputs[directory / 'README.md'] = summary_readme(manifest)
    stale = set()
    for folder in (directory / 'src', directory / 'retired/src'):
        stale.update(path for path in folder.glob('*.lm3') if path not in outputs)
    summary = {'distinct_fixtures': len(active), 'source_places': len(selected),
               'retired_fixtures': len(retired),
               'fixture_kinds': dict(Counter(f['fixture_kind'] for f in active)),
               **{field: 'NOT_RUN' for field in EXECUTION_FIELDS}}
    return outputs, stale, summary, hashes


def synchronize(root: Path, baseline: Path, revision: str, check_only: bool = False) -> dict:
    outputs, stale, summary, hashes = plan(root, baseline, revision)
    changed = [path for path, data in outputs.items() if not path.is_file() or path.read_bytes() != data]
    if not check_only:
        for doc, expected in hashes.items():
            source = root / doc
            actual = sha(source.read_bytes()) if source.is_file() else None
            if actual != expected:
                raise RuntimeError('Source changed during planning; no output written: ' + doc)
        for path in changed:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(outputs[path])
        for path in stale:
            path.unlink()
    return {'status': 'FAIL' if check_only and (changed or stale) else 'PASS', **summary,
            'changed': sorted(path.relative_to(root).as_posix() for path in changed),
            'removed_active_or_retired_copies': sorted(path.relative_to(root).as_posix() for path in stale)}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument('--baseline', type=Path, required=True)
    parser.add_argument('--revision', help='Snapshot label. Defaults to the current manifest revision.')
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    revision = args.revision
    if revision is None:
        manifest = args.root / DIRECTORY / 'manifest.json'
        revision = json.loads(manifest.read_text(encoding='utf-8'))['revision']
    report = synchronize(args.root.resolve(), args.baseline.resolve(), revision, args.check)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report['status'] == 'PASS' else 1


if __name__ == '__main__':
    raise SystemExit(main())
