#!/usr/bin/env python3
"""Merge existing-format LMX documentation examples without running a parser.

The active catalogue remains README.md + index.tsv + places.tsv + src/*.lm[3x].
Text identity means CRLF/CR -> LF and exactly one final LF; indentation, spaces,
blank lines within the text and every other byte are preserved. Old source IDs
and recorded execution columns follow that identity, never a fuzzy match.

Usage:
  python -B merge_doc_examples.py ROOT --baseline IMMUTABLE_BASELINE
  python -B merge_doc_examples.py ROOT --baseline IMMUTABLE_BASELINE --check
  python -B merge_doc_examples.py ROOT --site [--check]

Optional --path-map JSON maps root-relative old file paths to current file paths.
The default map, when present, is the Haskell migration from this editing run.
ROOT is the LMX project root: docs/spec and tests/doc_examples are siblings
under their respective directories. All project writes are strictly under
ROOT/tests/doc_examples. No spec file is edited. README prose is retained; only
its generated counts are refreshed.
"""
from __future__ import annotations

import argparse
import collections
import csv
import hashlib
import io
import json
import os
import re
import tempfile
from pathlib import Path, PurePosixPath

INDEX_FIELDS = ['id', 'kind', 'places', 'p0', 'build', 'run', 'class', 'step_or_fix', 'note']
PLACE_FIELDS = ['id', 'doc', 'kind', 'block', 'line']
RETIRED_FIELDS = INDEX_FIELDS + ['source_sha256', 'source', 'retired_reason', 'successor_ids']
HISTORIC_PLACE_FIELDS = PLACE_FIELDS + ['revision', 'validity']
TRANSITION_FIELDS = ['old_id', 'old_sha256', 'new_id', 'new_sha256', 'evidence',
                     'prior_doc', 'prior_kind', 'prior_block', 'prior_line', 'prior_revision',
                     'current_doc', 'current_kind', 'current_block', 'current_line']
EXTRA_MARKDOWN = ('docs/spec/ARROW_EXAMPLES.md',)
SOURCE_ROOTS = (Path('docs/spec/patterns'), Path('docs/spec/comparision'))
# Old anchors and fixture IDs keep their original provenance across the move.
OLD_COMPARISONS = SOURCE_ROOTS[0] / 'examples'
CATALOGUE = Path('tests/doc_examples')


def normalized(data: bytes) -> bytes:
    return data.replace(b'\r\n', b'\n').replace(b'\r', b'\n').rstrip(b'\n') + b'\n'


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def relative_posix_path(path: Path, root: Path) -> PurePosixPath:
    """Order repository paths like Linux Path without host-specific case rules."""
    return PurePosixPath(path.relative_to(root).as_posix())


def tsv_rows(path: Path):
    if not path.exists():
        return []
    with path.open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream, delimiter='\t'))


def tsv_text(fields, rows):
    stream = io.StringIO(newline='')
    writer = csv.DictWriter(stream, fieldnames=fields, delimiter='\t',
                            lineterminator='\n', extrasaction='ignore')
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue()


def write_if_changed(path: Path, data: bytes):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and path.read_bytes() == data:
        return
    # Atomic replacement of this one file, without a temporary tree outside scope.
    with tempfile.NamedTemporaryFile(prefix='.merge-', dir=path.parent, delete=False) as stream:
        temporary = Path(stream.name)
        stream.write(data)
    temporary.replace(path)


def refreshed_readme(path: Path, summary, revision):
    """Replace generated statistics while preserving authored language rules."""
    text = path.read_text(encoding='utf-8')
    start = '<!-- doc-examples-generated-summary:start -->'
    end = '<!-- doc-examples-generated-summary:end -->'
    counts = ', '.join(str(value)+' с p0='+key for key, value
                       in sorted(summary['p0_recorded_not_rerun'].items()))
    generated = '\n'.join((start,
        f"В активном каталоге **{summary['active_texts']} различных текстов** и **{summary['active_places']} действующих мест**: {summary['file_places']} файловых и {summary['block_places']} блочных. По сравнению с переданным baseline {summary['unchanged_baseline_texts']} текстов сохраняют исходные байты и идентификаторы, {summary['new_active_texts_since_baseline']} активных текстов новые. В retired осталось {summary['retired_texts_all_known_revisions']} живых копий; removed_sources.json сохраняет {summary['removed_source_identities']} снятых идентичностей и их происхождение.",
        '', 'Исторические P0-колонки активного индекса: '+counts+'. Нового запуска parser/build/runtime не было.', end))
    if start in text or end in text:
        if text.count(start) != 1 or text.count(end) != 1 or text.index(end) < text.index(start):
            raise ValueError('Invalid generated README summary markers')
        begin, finish = text.index(start), text.index(end) + len(end)
        text = text[:begin] + generated + text[finish:]
    else:
        # One-time adoption of an existing README, without replacing its
        # independently maintained normative or acceptance sections.
        text, count = re.subn(r'^В активном каталоге \*\*[^\n]*$',
                              lambda _: generated, text, count=1, flags=re.M)
        if count != 1:
            raise ValueError('README needs one current numerical summary or generated markers')
    text = re.sub(r'^## Состояние редакции [^\n]+$',
                  lambda _: '## Состояние редакции '+revision, text, count=1, flags=re.M)
    text = re.sub(r' В активном индексе сейчас: [^\n]+\.', '', text)
    text = re.sub(r'(`retired\.tsv` и `retired/src` содержат \*\*)\d+(\*\*)',
                  lambda m: m[1]+str(summary['retired_texts_all_known_revisions'])+m[2], text)
    return text


def heading_key(text: str) -> str:
    text = re.sub(r'\s+#+\s*$', '', text).strip()
    text = re.sub(r'[`*_]', '', text)
    text = re.sub(r'\s+', ' ', text)
    # A case number is a stable section identity even if its explanatory title changed.
    match = re.match(r'^(?:[A-Z]{1,3}\d+[a-z]?|\d{2,3})[.: ]', text)
    return match.group(0).rstrip('.: ') if match else text


def scan_markdown(path: Path, root: Path, data: bytes, *, site=False):
    """CommonMark-style fences, same raw-body policy as the existing audit."""
    lines = data.replace(b'\r\n', b'\n').replace(b'\r', b'\n').splitlines(keepends=True)
    active = None
    anchor = symbol = ''
    ordinal = 0
    headings = []
    section_counts = collections.Counter()
    places = []
    for number, line in enumerate(lines, 1):
        plain = line.rstrip(b'\n')
        if active is None:
            if site and b'<a id="' in plain:
                target = re.fullmatch(rb' *<a id="(example|(?:example|worked)-capi_\w+|scenario-[a-z0-9_-]+)"></a> *', plain)
                anchor = target[1].decode() if target else ''
                symbol = ''
            elif anchor and not symbol and (name := re.search(rb'`(\w+)`', plain)):
                symbol = name[1].decode()
            heading = re.match(rb'^ {0,3}(#{1,6})[ \t]+(.+?)\s*$', plain)
            if heading:
                level = len(heading.group(1))
                label = heading_key(heading.group(2).decode('utf-8'))
                headings = [(depth, name) for depth, name in headings if depth < level]
                headings.append((level, label))
            match = re.fullmatch(rb'( {0,3})(`{3,}|~{3,})([^\r\n]*)', plain)
            if not match:
                continue
            indent, marker, info = match.groups()
            if marker.startswith(b'`') and b'`' in info:
                continue
            info = info.strip().decode('utf-8')
            language = info.split()[0].lower() if info else ''
            active = {'line': number + 1, 'char': marker[:1], 'width': len(marker),
                      'is_lmx': language == 'lmx' or (site and language in ('lm2', 'lm3')),
                      'language': language, 'indent': indent, 'body': [],
                      'heading_path': [name for _, name in headings]}
        else:
            closing = re.fullmatch(rb' {0,3}(' + re.escape(active['char']) + rb'{'
                                   + str(active['width']).encode() + rb',})[ \t]*', plain)
            if closing:
                if active['is_lmx']:
                    ordinal += 1
                    section = tuple(active['heading_path'])
                    section_counts[section] += 1
                    code = normalized(b''.join(active['body']))
                    places.append({'doc': path.relative_to(root).as_posix(),
                                   'kind': 'block', 'block': str(ordinal),
                                   'line': str(active['line']), 'data': code,
                                   'sha256': sha(code), 'heading_path': list(section),
                                   'section_ordinal': section_counts[section]})
                    if site:
                        places[-1].update(language=active['language'], anchor=anchor, symbol=symbol)
                        anchor = symbol = ''
                active = None
            else:
                # A call in a Markdown list is indented with its fence.
                # Keep the original patterns catalogue's raw-body convention.
                if site and active['language'] == 'lm2':
                    line = line.removeprefix(active['indent'])
                active['body'].append(line)
    if active and active['is_lmx']:
        raise ValueError(f'Unclosed LMX fence: {path}:{active["line"] - 1}')
    for place in places:
        place['section_count'] = section_counts[tuple(place['heading_path'])]
    return places


def in_scope(path: Path, patterns: Path):
    suffix = path.suffix.lower()
    if suffix == '.md' or suffix == '.lm3':
        return True
    return suffix == '.lmx' and 'LMX_Fn_Receivers' not in path.relative_to(patterns).parts


def input_paths(root: Path):
    paths = {path for folder in SOURCE_ROOTS for path in (root / folder).rglob('*')
             if path.is_file() and in_scope(path, root / folder)}
    paths.update(root/relative for relative in EXTRA_MARKDOWN if (root/relative).is_file())
    return sorted(paths, key=lambda path: relative_posix_path(path, root))


def discover(root: Path):
    observations = []
    input_hashes = {}
    for path in input_paths(root):
        raw = path.read_bytes()
        if path.suffix.lower() == '.md':
            found = scan_markdown(path, root, raw)
            observations.extend(found)
            if found:
                input_hashes[path.relative_to(root).as_posix()] = sha(raw)
        else:
            input_hashes[path.relative_to(root).as_posix()] = sha(raw)
            code = normalized(raw)
            observations.append({'doc': path.relative_to(root).as_posix(),
                                 'kind': 'file', 'block': '-', 'line': '1',
                                 'data': code, 'sha256': sha(code),
                                 'heading_path': [], 'section_ordinal': 0, 'section_count': 1})
    return observations, input_hashes


def snapshot_digest(hashes):
    return sha(json.dumps(hashes, ensure_ascii=False, sort_keys=True,
                          separators=(',', ':')).encode('utf-8'))


def place_key(place):
    return place['doc'], place['kind'], str(place['block'])


def project_doc(path):
    # Explicit older path maps were relative to docs/. Accept them without
    # changing the canonical project-relative locations stored in places.tsv.
    return 'docs/'+path if path.startswith('spec/') else path


def load_path_map(path: Path | None):
    if path is None or not path.exists():
        return {}
    mapping = json.loads(path.read_text(encoding='utf-8'))
    return {project_doc(old): project_doc(new) for old, new in mapping.items()}


def remapped_doc(doc, mapping):
    mapped = Path(mapping.get(doc, doc))
    if mapped.is_relative_to(OLD_COMPARISONS):
        mapped = SOURCE_ROOTS[1] / mapped.relative_to(OLD_COMPARISONS)
    return mapped.as_posix()


def removed_sources(root: Path):
    path = root / CATALOGUE / 'removed_sources.json'
    if not path.exists():
        return {}
    return {row['id']: row for row in json.loads(path.read_text())['sources']}


def load_catalogue(root: Path):
    directory = root / CATALOGUE
    metadata = []
    texts = {}
    for row in tsv_rows(directory / 'index.tsv'):
        if row['id'].startswith('#'):
            metadata.append(row)
            continue
        candidates = [p for suffix in ('.lm3', '.lmx')
                      for p in (directory/'src'/(row['id']+suffix),
                                directory/'retired/src'/(row['id']+suffix)) if p.is_file()]
        if not candidates:
            raise ValueError('Missing source for catalogue ID ' + row['id'])
        raw = candidates[0].read_bytes()
        texts[row['id']] = {'row': {key: row[key] for key in INDEX_FIELDS},
                           'data': normalized(raw), 'extension': candidates[0].suffix}
    for row in tsv_rows(directory / 'retired.tsv'):
        source = directory / row['source']
        data = normalized(source.read_bytes())
        if row['id'] in texts:
            raise ValueError('ID is both active and retired: ' + row['id'])
        if sha(data) != row['source_sha256']:
            raise ValueError('Retired source hash drift: ' + row['id'])
        texts[row['id']] = {'row': {key: row[key] for key in INDEX_FIELDS},
                           'data': data, 'extension': source.suffix}
    active_places = tsv_rows(directory/'places.tsv')
    receipt_path = directory/'merge_receipt.json'
    receipt = json.loads(receipt_path.read_text()) if receipt_path.exists() else {}
    return texts, metadata, active_places, receipt


def source_id_prefix(place):
    if place['doc'] == 'docs/spec/ARROW_EXAMPLES.md':
        return 'ARROW_EXAMPLES'
    doc = Path(place['doc'])
    if doc.is_relative_to(SOURCE_ROOTS[1]):
        # Preserve the ID family for a new version of an existing example.
        doc = OLD_COMPARISONS / doc.relative_to(SOURCE_ROOTS[1])
    relative = doc.relative_to(SOURCE_ROOTS[0])
    return relative.with_suffix('').as_posix().replace('/', '__')


def new_id(occurrences, reserved):
    # Markdown-backed texts use the established stable bNN rule, not the current ordinal.
    blocks = sorted((p for p in occurrences if p['kind'] == 'block'),
                    key=lambda p: (p['doc'], int(p['block'])))
    if blocks:
        prefix = source_id_prefix(blocks[0])
        number = 1
        while f'{prefix}.b{number:02}' in reserved:
            number += 1
        return f'{prefix}.b{number:02}', '.lm3'
    place = min(occurrences, key=lambda p: p['doc'])
    prefix = source_id_prefix(place)
    extension = Path(place['doc']).suffix.lower()
    if prefix not in reserved:
        return prefix, extension
    # File-only source versions need an opaque key distinct from the former bytes.
    number = 2
    while f'{prefix}.v{number:02}' in reserved:
        number += 1
    return f'{prefix}.v{number:02}', extension


def historic_observations(texts, places, observation_map, revision):
    observations = []
    unavailable = []
    for place in places:
        observed = observation_map.get(place_key(place))
        expected = texts.get(place['id'])
        if not observed or not expected or observed['data'] != expected['data']:
            unavailable.append(dict(place, reason='no_exact_baseline_occurrence',
                                    stored_sha256=sha(expected['data']) if expected else None,
                                    observed_sha256=observed['sha256'] if observed else None))
            continue
        observations.append({key: value for key, value in observed.items() if key != 'data'}
                            | {'id': place['id'], 'revision': revision})
    return observations, unavailable


def transition_rows(prior, current, path_map):
    """Only exact path/section-slot evidence; never infer a semantic replacement."""
    file_by_doc = {p['doc']: p for p in current if p['kind'] == 'file'}
    sections = collections.defaultdict(list)
    for place in current:
        if place['kind'] == 'block':
            sections[(place['doc'], tuple(place['heading_path']))].append(place)
    rows = []
    seen = set()
    for previous in prior:
        target_doc = remapped_doc(previous['doc'], path_map)
        current_place = None
        if previous['kind'] == 'file':
            current_place = file_by_doc.get(target_doc)
            evidence = 'renamed_source_file_path' if target_doc != previous['doc'] else 'source_file_path'
        else:
            group = sections.get((target_doc, tuple(previous.get('heading_path', []))), [])
            previous_count = previous.get('section_count', 0)
            if group and len(group) == previous_count:
                ordinal = previous.get('section_ordinal', 0)
                current_place = next((p for p in group if p['section_ordinal'] == ordinal), None)
            evidence = 'unique_document_section' if previous_count == 1 else 'unchanged_section_slot_count'
        if current_place is None or previous['sha256'] == current_place['sha256']:
            continue
        row = dict(old_id=previous['id'], old_sha256=previous['sha256'],
                   new_id=current_place['id'], new_sha256=current_place['sha256'],
                   evidence=evidence, prior_doc=previous['doc'], prior_kind=previous['kind'],
                   prior_block=str(previous['block']), prior_line=str(previous['line']),
                   prior_revision=previous['revision'], current_doc=current_place['doc'],
                   current_kind=current_place['kind'], current_block=str(current_place['block']),
                   current_line=str(current_place['line']))
        key = tuple(row[field] for field in TRANSITION_FIELDS)
        if key not in seen:
            seen.add(key)
            rows.append(row)
    return sorted(rows, key=lambda r: (r['old_id'], r['new_id'], r['prior_doc'], r['prior_line']))


def check(root: Path, baseline: Path):
    observations, hashes = discover(root)
    directory = root/CATALOGUE
    texts, metadata, active_places, receipt = load_catalogue(root)
    index = [r for r in tsv_rows(directory/'index.tsv') if not r['id'].startswith('#')]
    active = {r['id']: r for r in index}
    retired = {r['id']: r for r in tsv_rows(directory/'retired.tsv')}
    errors = []
    by_hash = {}
    for identifier, entry in texts.items():
        digest = sha(entry['data'])
        if digest in by_hash:
            errors.append('duplicate text: '+identifier+' and '+by_hash[digest])
        by_hash[digest] = identifier
    current_map = {place_key(p): p for p in observations}
    counts = collections.Counter()
    indexed_places = set()
    for place in active_places:
        key = place_key(place)
        if key in indexed_places:
            errors.append('duplicate active place '+repr(key))
        indexed_places.add(key)
        counts[place['id']] += 1
        observed = current_map.get(key)
        if place['id'] not in active:
            errors.append('place has no active index row '+place['id'])
        elif observed is None:
            errors.append('place absent from current source '+repr(key))
        elif observed['data'] != texts[place['id']]['data']:
            errors.append('place bytes differ '+repr(key))
        elif str(place['line']) != str(observed['line']):
            errors.append('place line differs '+repr(key))
    if indexed_places != set(current_map):
        errors.append('current occurrence set differs from places.tsv')
    for identifier, row in active.items():
        if int(row['places']) != counts[identifier] or not counts[identifier]:
            errors.append('wrong active place count '+identifier)
    expected_active = {identifier+texts[identifier]['extension'] for identifier in active}
    actual_active = {p.name for p in (directory/'src').iterdir() if p.is_file()}
    if actual_active != expected_active:
        errors.append('active src file set differs from index')
    expected_retired = {identifier+texts[identifier]['extension'] for identifier in retired}
    actual_retired = {p.name for p in (directory/'retired/src').iterdir() if p.is_file()} if (directory/'retired/src').exists() else set()
    if actual_retired != expected_retired:
        errors.append('retired source file set differs from retired.tsv')
    for folder in (directory/'src', directory/'retired/src'):
        for path in folder.glob('*'):
            if path.is_file() and normalized(path.read_bytes()) != path.read_bytes():
                errors.append('noncanonical LF/final LF '+str(path.relative_to(directory)))
    baseline_texts, _, _, _ = load_catalogue(baseline)
    removed = removed_sources(root)
    for identifier, entry in baseline_texts.items():
        if identifier in removed:
            if sha(entry['data']) != removed[identifier]['incoming_sha256']:
                errors.append('removed baseline identity mismatch '+identifier)
            continue
        if identifier not in texts or texts[identifier]['data'] != entry['data']:
            errors.append('baseline ID/text was lost or reused '+identifier)
        preserved = active.get(identifier) or retired.get(identifier)
        if preserved:
            for field in ('p0','build','run','class','step_or_fix','note','kind'):
                if preserved[field] != entry['row'][field]:
                    errors.append('historical field changed for identical text '+identifier+'/'+field)
    if receipt.get('input_snapshot_sha256') != snapshot_digest(hashes):
        errors.append('source snapshot changed since merge')
    result = {'status': 'FAIL' if errors else 'PASS', 'errors': errors,
              'active_texts': len(active), 'active_places': len(active_places),
              'file_places': sum(p['kind']=='file' for p in active_places),
              'block_places': sum(p['kind']=='block' for p in active_places),
              'retired_texts': len(retired), 'parser_or_runtime_executed': False,
              'snapshot_sha256': snapshot_digest(hashes)}
    return result


def merge(root: Path, baseline: Path, path_map, revision):
    directory = root/CATALOGUE
    observations, input_hashes = discover(root)
    baseline_observations, baseline_hashes = discover(baseline)
    baseline_map = {place_key(p): p for p in baseline_observations}
    baseline_texts, base_metadata, baseline_places, _ = load_catalogue(baseline)
    current_texts, current_metadata, previous_places, previous_receipt = load_catalogue(root)
    removed = removed_sources(root)
    known = {key: value for key, value in baseline_texts.items() if key not in removed}
    for identifier, value in current_texts.items():
        if identifier in known and known[identifier]['data'] != value['data']:
            raise ValueError('An existing ID was reused for different text: '+identifier)
        known[identifier] = value
    # A not-run marker is not a recorded parser return code. Keep the original
    # catalogue's '-' convention for an unavailable result, with explicit
    # NOT_RUN state in the note and receipt. Historical baseline codes are intact.
    for identifier, item in known.items():
        if identifier not in baseline_texts and item['row']['p0'] == 'NOT_RUN':
            item['row']['p0'] = '-'
    by_hash = {}
    for identifier, item in sorted(known.items()):
        digest = sha(item['data'])
        if digest in by_hash:
            raise ValueError('Different IDs already store identical text: '+identifier+' / '+by_hash[digest])
        by_hash[digest] = identifier
    occurrences = collections.defaultdict(list)
    for place in observations:
        occurrences[place['sha256']].append(place)
    reserved = set(known) | set(removed)
    active = {}
    allocated = []
    # Choose deterministically by location rather than hash order.
    hashes_by_location = sorted(occurrences, key=lambda h: min((p['doc'], p['kind'], int(p['line'])) for p in occurrences[h]))
    for digest in hashes_by_location:
        places = occurrences[digest]
        if digest in {row['incoming_sha256'] for row in removed.values()}:
            raise ValueError('A source explicitly removed for obsolete syntax reappeared: '+places[0]['doc'])
        if digest in by_hash:
            identifier = by_hash[digest]
        else:
            identifier, extension = new_id(places, reserved)
            reserved.add(identifier)
            allocated.append(identifier)
            row = dict(id=identifier, kind='fragment', places='0', p0='-',
                       build='-', run='-', **{'class':'не проверен'}, step_or_fix='-',
                       note=f'добавлено или изменено редакцией {revision}; P0/build/runtime NOT_RUN; новый текст, прежний вердикт не переносился')
            known[identifier] = {'row':row,'data':places[0]['data'],'extension':extension}
            by_hash[digest] = identifier
        row = dict(known[identifier]['row'])
        row['places'] = str(len(places))
        active[identifier] = row
        for place in places:
            place['id'] = identifier

    baseline_revision = 'baseline:'+snapshot_digest(baseline_hashes)[:16]
    prior, unavailable_baseline_places = historic_observations(
        baseline_texts, baseline_places, baseline_map, baseline_revision)
    # Previous merge anchors were recorded when those exact documents were current.
    prior.extend(previous_receipt.get('active_place_anchors', []))
    # Stable historical transitions keep their original prior-side observations.
    prior.extend(previous_receipt.get('retired_place_anchors', []))
    prior.extend(previous_receipt.get('historical_place_anchors', []))
    untrusted_prior = [p for p in prior if p['id'] not in known
                       or p['sha256'] != sha(known[p['id']]['data'])]
    # Rejected anchors remain an explicit historical diagnostic. They must not
    # disappear on the next no-op merge just because they were already removed
    # from the trusted anchor sets in the preceding receipt.
    untrusted_prior.extend(previous_receipt.get('untrusted_historical_anchors', []))
    untrusted_by_content = {
        json.dumps(p, ensure_ascii=False, sort_keys=True): p for p in untrusted_prior
    }
    untrusted_prior = [untrusted_by_content[key] for key in sorted(untrusted_by_content)]
    prior = [p for p in prior if p['id'] in known
             and p['sha256'] == sha(known[p['id']]['data'])]
    unique_prior = {}
    for place in prior:
        key = (place['id'],place['doc'],place['kind'],str(place['block']),str(place['line']),place['revision'])
        unique_prior[key] = place
    prior = [unique_prior[key] for key in sorted(unique_prior)]
    transitions = transition_rows(prior, observations, path_map)
    successors = collections.defaultdict(set)
    for row in transitions:
        successors[row['old_id']].add(row['new_id'])
    retired_ids = set(known) - set(active)
    retired_rows = []
    for identifier in sorted(retired_ids):
        item = known[identifier]
        retired_rows.append(dict(item['row'], source_sha256=sha(item['data']),
                                 source=f'retired/src/{identifier}{item["extension"]}',
                                 retired_reason='changed_at_recorded_place' if successors[identifier] else 'no_current_occurrence',
                                 successor_ids=';'.join(sorted(successors[identifier])) or '-'))
    historic_places = []
    for place in sorted(prior, key=lambda p:(p['id'],p['doc'],int(p['line']),p['revision'])):
        if place['id'] in retired_ids:
            historic_places.append({key:str(place[key]) for key in PLACE_FIELDS} |
                                   {'revision':place['revision'],'validity':'historical_not_active'})

    current_digest = snapshot_digest(input_hashes)
    anchors = [{key:value for key,value in place.items() if key!='data'} |
               {'revision':revision+':'+current_digest[:16]} for place in observations]
    def anchor_position(place):
        return (place['id'], place['doc'], place['kind'], str(place['block']),
                str(place['line']), place['sha256'])
    current_positions = {anchor_position(place) for place in anchors}
    # A changed occurrence can belong to a text still active elsewhere. Keep
    # its old anchor too; retiring only whole-text IDs would lose that history.
    historical_anchors = [p for p in prior if anchor_position(p) not in current_positions]
    baseline_ids = set(baseline_texts) - set(removed)
    summary = {'active_texts':len(active),'active_places':len(observations),
               'file_places':sum(p['kind']=='file' for p in observations),
               'block_places':sum(p['kind']=='block' for p in observations),
               'unchanged_baseline_texts':len(set(active)&baseline_ids),
               'new_active_texts_since_baseline':len(set(active)-baseline_ids),
               'retired_baseline_texts':len(baseline_ids-set(active)),
               'retired_texts_all_known_revisions':len(retired_ids),
               'removed_source_identities':len(removed),
               'new_ids_ever_allocated_since_baseline':len(set(known)-baseline_ids),
               'p0_recorded_not_rerun':dict(collections.Counter(row['p0'] for row in active.values())),
               'classes':dict(collections.Counter(row['class'] for row in active.values())),
               'kinds':dict(collections.Counter(row['kind'] for row in active.values())),
               'traceability_rows':len(transitions)}
    prior_receipt_bytes = (directory/'merge_receipt.json').read_bytes() if previous_receipt else None
    prior_receipt_path = previous_receipt.get('previous_receipt')
    if (previous_receipt and (previous_receipt.get('input_snapshot_sha256') != current_digest
            or previous_receipt.get('revision') != revision
            or previous_receipt.get('format') != 'doc-examples-merge-v2')):
        prior_receipt_path = 'history/merge_receipt_'+sha(prior_receipt_bytes)[:16]+'.json'
    receipt = {'format':'doc-examples-merge-v2','revision':revision,
               'project_layout':'LMX/docs/spec and LMX/tests/doc_examples; ROOT is LMX',
               'normalization':'CRLF/CR to LF; exactly one final LF; all other bytes, spaces and indentation preserved',
               'scope':'all .lm3, non-package .lmx, and lmx-tagged Markdown fences under docs/spec/patterns and docs/spec/comparision, plus explicit docs/spec/ARROW_EXAMPLES.md',
               'explicit_additional_markdown':list(EXTRA_MARKDOWN),
               'parser_execution':'NOT_RUN','build_execution':'NOT_RUN','runtime_execution':'NOT_RUN',
               'explicitly_removed_sources':len(removed), 'removed_sources_manifest':'removed_sources.json',
               'unverified_p0_representation':"index.tsv p0='-' and class='не проверен'; note and receipt explicitly say NOT_RUN",
               'input_snapshot_sha256':current_digest,'input_hashes':input_hashes,
               'baseline_index_sha256':sha((baseline/CATALOGUE/'index.tsv').read_bytes()),
               'baseline_source_snapshot_sha256':snapshot_digest(baseline_hashes),
               'unanchored_baseline_places':unavailable_baseline_places,
               'untrusted_historical_anchors':untrusted_prior,
               'previous_receipt':prior_receipt_path,
               'summary':summary,'allocated_ids_since_baseline':sorted(set(known)-baseline_ids),
               'active_place_anchors':anchors,
               'historical_place_anchors':historical_anchors,
               'retired_place_anchors':[p for p in prior if p['id'] in retired_ids],
               'transition_policy':'Exact file path (including explicit migration map), or same Markdown heading path with equal block-slot counts. This records changed occurrence slots, not inferred semantic equivalence. No fuzzy matching.',
               'file_version_policy':'A changed file-only text whose path-derived ID is already reserved receives .v02, .v03, etc. Old IDs never change their code.'}

    if prior_receipt_path == previous_receipt.get('previous_receipt') and 'previous_receipt_sha256' in previous_receipt:
        receipt['previous_receipt_sha256'] = previous_receipt['previous_receipt_sha256']
    readme = refreshed_readme(directory/'README.md', summary, revision)

    # If another agent regenerated a source while discovery/planning ran, do not
    # publish a mixed snapshot. Rerunning after that writer finishes is sufficient.
    _, fresh_hashes = discover(root)
    if fresh_hashes != input_hashes:
        raise RuntimeError('Documentation changed during discovery; no catalogue files written. Rerun merge.')

    if prior_receipt_bytes and prior_receipt_path != previous_receipt.get('previous_receipt'):
        write_if_changed(directory/prior_receipt_path, prior_receipt_bytes)
    for identifier, row in active.items():
        item = known[identifier]
        write_if_changed(directory/'src'/(identifier+item['extension']), item['data'])
    for identifier in retired_ids:
        item = known[identifier]
        write_if_changed(directory/'retired/src'/(identifier+item['extension']), item['data'])
    metadata = current_metadata or base_metadata
    write_if_changed(directory/'index.tsv', tsv_text(INDEX_FIELDS, metadata+[active[k] for k in sorted(active)]).encode())
    ordered_places = sorted(observations, key=lambda p:(p['doc'], 0 if p['kind']=='file' else 1, int(p['line'])))
    write_if_changed(directory/'places.tsv', tsv_text(PLACE_FIELDS, ordered_places).encode())
    write_if_changed(directory/'retired.tsv', tsv_text(RETIRED_FIELDS, retired_rows).encode())
    write_if_changed(directory/'retired_places.tsv', tsv_text(HISTORIC_PLACE_FIELDS, historic_places).encode())
    write_if_changed(directory/'transitions.tsv', tsv_text(TRANSITION_FIELDS, transitions).encode())
    write_if_changed(directory/'README.md', readme.encode())
    # The receipt intentionally describes the snapshot, not elapsed time, so a
    # no-op rerun can be compared byte-for-byte once the allocated IDs are settled.
    write_if_changed(directory/'merge_receipt.json', (json.dumps(receipt, ensure_ascii=False, indent=2)+'\n').encode())
    allowed_active = {identifier+known[identifier]['extension'] for identifier in active}
    for path in (directory/'src').glob('*'):
        if path.is_file() and path.name not in allowed_active:
            path.unlink()
    allowed_retired = {identifier+known[identifier]['extension'] for identifier in retired_ids}
    for path in (directory/'retired/src').glob('*'):
        if path.is_file() and path.name not in allowed_retired:
            path.unlink()
    result = check(root, baseline)
    return dict(summary, new_ids_allocated_this_run=len(allocated)), result


# Keep authored examples apart from the many generated single-call reference
# entries. A call with real arguments is always an example, even on one line.
HELP = Path('docs/core_catalog/bindings/help')
OPERATORS = Path('html/operators')
CALL_FORM = re.compile(rb'\w+(?:\\\w+)+\((?:input_\w+(?: input_\w+)*)?\)\n')
SECTIONS = {
    'paired': 'Парные примеры C99 и LMX',
    'libraries': 'Примеры библиотек',
    'examples': 'Исходные файлы примеров',
    'negative': 'Примеры из разделов с ожидаемым отказом',
    'language': 'Грамматика, семантика и введение',
    'fragments': 'Фрагменты спецификации и справочников',
    'patterns': 'Шаблоны проектирования и примеры со стрелками',
}


def site_inputs(root):
    """Read independent examples plus fenced listings, excluding project work logs."""
    dirs = ['html', 'docs/spec', 'docs/short', 'docs/core_catalog',
            'docs/runtime_server', 'docs/com.mtk.map', 'include_languages']
    for folder in dirs:
        if not (root / folder).is_dir():
            raise ValueError('Missing documentation tree: ' + folder)
    files = set(input_paths(root))
    for directory in dirs:
        for source in (root / directory).rglob('*'):
            rel = source.relative_to(root)
            if {'reviews', 'validation', 'vendor', 'java_original', 'tools'} & set(rel.parts):
                continue
            suffix = source.suffix.lower()
            if suffix == '.md' or (suffix in ('.lmx', '.lm3', '.lm2') and 'examples' in rel.parts):
                files.add(source)
    files.add(root / 'docs/core_catalog/core/wrapper_examples.lm2')
    files.update(root / 'docs/com.mtk.map/p0' / name for name in ('cases.lmx', 'example.lmx'))
    # Prefer a complete source over an excerpt and a canonical file over a
    # local documentation mirror. Repeated places get links, never new IDs.
    return sorted(files, key=lambda p: (p.suffix.lower() == '.md', 'doc_examples' in p.parts,
                                        p.parent != root / 'html', relative_posix_path(p, root)))


def site_section(source):
    if 'negative' in source.parts:
        return 'negative'
    if any(source.is_relative_to(folder) for folder in SOURCE_ROOTS) or source.name == 'ARROW_EXAMPLES.md':
        return 'patterns'
    if source.suffix.lower() != '.md':
        return 'examples'
    return 'language' if source.parent == Path('html') else 'fragments'


def library_sources(root, places, anchors):
    """Require the same worked example in the manifest and both translations."""
    entries = json.loads((root / 'docs/core_catalog/help/library_examples.json').read_bytes())
    names = {}
    for key, example in entries.items():
        slug = re.sub(r'[^A-Za-z0-9_]', '_', key)
        data = normalized('\n'.join(example['code']).encode())
        docs = {source for source, line, _ in places.get(data, ())
                if anchors.get((source, line)) == ('example' if source.parent == HELP
                                                   else 'example-' + example['method'])}
        help_files = {HELP / (slug + ext) for ext in ('.md', '.ru.md')}
        languages = {p.suffixes[-2] for p in docs if p.parent == OPERATORS and len(p.suffixes) >= 2}
        if not help_files <= docs or not {'.ru', '.en'} <= languages:
            raise ValueError('Worked example missing from translated help or operator pages: ' + key)
        names.setdefault(data, slug)
    return names


def check_function_groups(root, examples):
    """Each heading with method cards needs a worked call in both editions."""
    marker = re.compile(r'^#{1,6} .+$|^  \[(?:Полная справка|Full method reference)\]'
                        r'\([^)]*#method-(capi_\w+)\)', re.M)
    def collect(language):
        groups = {}
        for page in sorted((root / OPERATORS).glob('*.' + language + '.md')):
            title = page.stem
            number = 0
            for match in marker.finditer(page.read_text(encoding='utf-8')):
                if match[1] is None:
                    title = match[0]
                    number += 1
                else:
                    groups.setdefault((page.name, number, title), []).append(match[1])
        for group, methods in groups.items():
            if not any(method in examples for method in methods):
                raise ValueError('No worked call for ' + group[0] + ' ' + group[2])
        return list(groups.values())

    ru, en = collect('ru'), collect('en')
    if not ru or ru != en:
        raise ValueError('Function grouping differs between the two operator references')
    return len(ru)


def group_sources(root, rendered):
    """Check the code under each method's anchor, even on pages with many examples."""
    entries = json.loads((root / 'docs/core_catalog/help/group_examples.json').read_bytes())
    if entries.keys() != rendered.keys():
        raise ValueError('Missing or unknown group examples: ' + str(entries.keys() ^ rendered.keys()))
    names = {}
    for method, example in entries.items():
        data = normalized('\n'.join(example['code']).encode())
        pages = rendered[method]
        if method != example['method'] or any(body != data for body, _ in pages.values()):
            raise ValueError('Group example differs from its source: ' + method)
        slugs = {p.stem.removesuffix('.ru') for p in pages if p.parent == HELP}
        operators = {p.stem.rsplit('.', 1)[0] for p in pages if p.parent == OPERATORS}
        if (len(slugs) != 1 or not operators
                or any(HELP / (s + ext) not in pages for s in slugs for ext in ('.md', '.ru.md'))
                or any(OPERATORS / (s + ext) not in pages for s in operators for ext in ('.ru.md', '.en.md'))):
            raise ValueError('Group example missing from translated help or operator pages: ' + method)
        symbols = {symbol for _, symbol in pages.values()}
        if len(symbols) != 1 or '' in symbols:
            raise ValueError('Missing or inconsistent function names for ' + method)
        names.setdefault(data, (slugs.pop(), symbols.pop()))
    return names, check_function_groups(root, entries)


def paired_sources(root):
    """The complete authored file and each translated listing share one fixture."""
    import sys
    sys.path.insert(0, str(root / 'docs/core_catalog/tools'))
    from worked_examples import check_rendered, load_examples
    examples = load_examples(root / 'docs/core_catalog')
    check_rendered(root, examples)
    return {normalized((root / e['lmx']).read_bytes()): e for e in examples}


def example_index(title, parent, rows):
    lines = ['# ' + title, '', f'[{parent}](../README.md)', '',
             '| Тестовый исходник | Где встречается в документации |', '| --- | --- |']
    return ('\n'.join(lines + rows) + '\n').encode()


def pattern_locations(root):
    """Refresh line references only when every pattern still has the same code.

    Editing prose should not produce a second multi-megabyte copy of the
    receipt. Keep moved coordinates in its history. Content changes still go
    through the ordinary merge with an independent baseline.
    """
    directory = root / CATALOGUE
    receipt = json.loads((directory / 'merge_receipt.json').read_bytes())
    old = {place_key(p): p for p in receipt['active_place_anchors']}
    entries, hashes = discover(root)
    digest = snapshot_digest(hashes)
    fresh = []
    if len(entries) != len(old):
        raise ValueError('Pattern inventory changed. Run the regular --baseline merge first.')
    for entry in entries:
        previous = old.get(place_key(entry))
        if not previous or previous['sha256'] != entry['sha256']:
            raise ValueError('Pattern source changed. Run the regular --baseline merge first: ' + entry['doc'])
        current = {k: v for k, v in entry.items() if k != 'data'}
        current.update(id=previous['id'], revision=previous['revision'])
        if current != previous:
            receipt['historical_place_anchors'].append(previous)
            current['revision'] = 'locations:' + digest[:16]
        fresh.append(current)
    receipt.update(input_snapshot_sha256=digest, input_hashes=hashes, active_place_anchors=fresh)
    return {directory / 'places.tsv': tsv_text(PLACE_FIELDS, fresh).encode(),
            directory / 'merge_receipt.json': (json.dumps(receipt, ensure_ascii=False, indent=2) + '\n').encode()}


def site_examples(root: Path, check_only: bool):
    """Link identical examples to one active fixture, including existing suites."""
    folder = root / CATALOGUE / 'site'
    mirrors = {}
    for directory in ['doc_examples/src', 'spec_revision_examples/src', 'draft_examples/src',
                      'parser/current/dynamic_binding', 'l2/current/data_frames/src',
                      'catch_groups/src', 'array_pointer_revision/src', 'lmx_link_revision/src']:
        for path in sorted((root / 'tests' / directory).rglob('*'),
                           key=lambda path: relative_posix_path(path, root)):
            if path.suffix.lower() in ('.lmx', '.lm3', '.lm2'):
                mirrors.setdefault(normalized(path.read_bytes()), path)
    places = collections.defaultdict(list)
    forms = {}
    anchors = {}
    rendered = collections.defaultdict(dict)
    indexed = {}
    for index in (root / 'docs/spec/examples').glob('*/doc_examples/places.tsv'):
        for row in tsv_rows(index):
            key = (Path(row['doc']), row['line'] if row['kind'] == 'block' else '')
            indexed[key] = index.parent / 'src' / (row['id'] + '.lm3')
    for path in site_inputs(root):
        source = path.relative_to(root)
        data = path.read_bytes()
        if source.suffix.lower() != '.md':
            places[normalized(data)].append((source, '', source.suffix))
            continue
        if not re.search(rb'(?im)^ {0,3}(?:`{3,}|~{3,})[ \t]*lm[x23]\b', data):
            continue
        entries = scan_markdown(path, root, data, site=True)
        calls = []
        for entry in entries:
            body, lang = entry['data'], entry['language']
            if source.parent in (HELP, OPERATORS) and lang in ('lm2', 'lm3'):
                if marker := entry['anchor']:
                    anchors[(source, entry['line'])] = marker
                    if marker.startswith('worked-'):
                        pages = rendered[marker.removeprefix('worked-')]
                        if source in pages:
                            raise ValueError(f'Duplicate group example: {source}#{marker}')
                        pages[source] = (body, entry['symbol'])
                elif CALL_FORM.fullmatch(body):
                    calls.append(body)
                    continue
            places[body].append((source, entry['line'], '.' + lang))
        if calls:
            forms[source] = (len(calls), sha(b''.join(calls)))
    # A stale copy or a shifted listing in a chapter must not silently become
    # a second independent example.
    for data, sites in places.items():
        for source, line, _ in sites:
            mirror = indexed.pop((source, line), None)
            if mirror and normalized(mirror.read_bytes()) != data:
                raise ValueError('Documentation mirror differs: ' + str(mirror))
    if indexed:
        raise ValueError('Unresolved example links in chapter indexes: ' + str(list(indexed)))
    links = collections.defaultdict(list)
    by_library = collections.defaultdict(list)
    outputs = pattern_locations(root)
    libraries = library_sources(root, places, anchors)
    groups, group_count = group_sources(root, rendered)
    paired = paired_sources(root)
    dynamic = Path('docs/spec/examples/dynamic_binding')
    cases = json.loads((root / dynamic / 'cases.json').read_bytes())['cases']
    refusals = {dynamic / c['source'] for c in cases if c['negative']}
    refusals -= {dynamic / c['source'] for c in cases if not c['negative']}
    for data, sites in places.items():
        primary, _, suffix = sites[0]
        if data in paired:
            section = 'paired'
            label = paired[data]['id']
        elif data in libraries:
            section = 'libraries'
            label = libraries[data]
        elif data in groups:
            section = 'groups'
            slug, label = groups[data]
        else:
            section = 'negative' if primary in refusals else site_section(primary)
            label = re.sub(r'\.(en|ru)$', '', primary.stem)
            if primary.suffix.lower() == '.md':
                label += '_' + sha(data)[:12]
            else:
                prefix = primary.parent if section != 'negative' else primary.parent.parent
                label = (prefix.parent if prefix.name == 'examples' else prefix).name + '__' + label
        home = folder / section
        if section == 'groups':
            home /= slug
        fixture = mirrors.get(data)
        if fixture is None:
            if section == 'patterns' and 'LMX_Fn_Receivers' not in primary.parts:
                raise ValueError('Missing active pattern fixture for ' + str(primary))
            fixture = home / (label + suffix)
            if fixture in outputs:
                raise ValueError('Conflicting site fixture names: ' + str(fixture))
            outputs[fixture] = data
        refs = []
        if data in paired:
            from implementation_help import source_viewer_url
            document = (home / 'README.md').relative_to(root)
            relative = source_viewer_url(paired[data]['c99'], 1, document, 'ru', revision='main')
            refs.append(f'[Прототип C99]({relative})')
        for source, line, _ in sites:
            anchor = '#L' + line if line else ''
            name = source.name
            if marker := anchors.get((source, line)):
                anchor = '#' + marker
            if name == 'README.md' or source.parent in (Path('html'), Path('docs/spec')):
                name = source.parent.name + '/' + name
            relative = Path(os.path.relpath(root / source, home)).as_posix()
            if data in paired and source.suffix in ('.lm2', '.lm3'):
                relative = source_viewer_url(source.as_posix(), int(line or 1), document, 'ru', revision='main')
                refs.append(f'[{name}]({relative})')
            else:
                refs.append(f'[{name}{anchor if anchor.startswith("#L") else ""}]({relative}{anchor})')
        if primary.is_relative_to('docs/spec/examples') and primary.suffix.lower() != '.md':
            cases_path = Path(*primary.parts[:4]) / 'cases.json'
            if (root / cases_path).is_file():
                relative = Path(os.path.relpath(root / cases_path, home)).as_posix()
                refs.append(f'[Ожидания]({relative})')
        local = Path(os.path.relpath(fixture, home)).as_posix()
        links[section].append(f'| [`{fixture.name}`]({local}) | {" · ".join(refs)} |')
        if section == 'groups':
            by_library[slug].append(links[section][-1])

    for section, title in SECTIONS.items():
        outputs[folder / section / 'README.md'] = example_index(title, 'Указатель примеров', links[section])
    lines = ['# Примеры по группам функций', '', '[Указатель примеров](../README.md)', '',
             'Выберите библиотеку, затем имя функции. Рядом с каждым примером есть ссылки '
             'на полное описание и на раздел справочника, в котором его можно сравнить с другими функциями.', '',
             '| Библиотека | Примеров |', '| --- | ---: |']
    for slug, rows in sorted(by_library.items()):
        lines.append(f'| [{slug}]({slug}/README.md) | {len(rows)} |')
        outputs[folder / 'groups' / slug / 'README.md'] = example_index(
            slug, 'Примеры по группам функций', sorted(rows, key=str.casefold))
    outputs[folder / 'groups/README.md'] = ('\n'.join(lines) + '\n').encode()

    # Match both languages independently. A prose change leaves the fingerprint
    # untouched, while adding, dropping, reordering or editing a call changes it.
    lines = ['# Формы вызова в справочнике', '', '[Указатель примеров](README.md)', '',
             '| Раздел | RU | EN | Вызовов на страницу | SHA-256 форм в порядке документа |',
             '| --- | --- | --- | ---: | --- |']
    for source in sorted(forms):
        name = re.sub(r'\.(en|ru)$', '', source.stem)
        ru = source.with_name(name + '.ru.md')
        en = source.with_name(name + ('.md' if source.parent == HELP else '.en.md'))
        if forms.get(ru) != forms.get(en):
            raise ValueError('Call forms differ between translations: ' + str(source))
        if source == ru:
            count, digest = forms[source]
            lines.append(f'| {name} | [RU](../../../{ru.as_posix()}) | [EN](../../../{en.as_posix()}) | {count} | `{digest}` |')
    outputs[folder / 'calls.md'] = ('\n'.join(lines) + '\n').encode()
    extra = {path for path in folder.rglob('*') if path != folder / 'README.md'
             and path.suffix in ('.lmx', '.lm3', '.lm2', '.md')} - outputs.keys()
    changed = [p for p, data in outputs.items() if not p.exists() or p.read_bytes() != data]
    if not check_only:
        for path in changed:
            write_if_changed(path, outputs[path])
        # This tree is generated from the exact current selection. Keeping old
        # source files here would publish obsolete syntax as another live test.
        removed = []
        for path in sorted(extra):
            removed.append({'path': path.relative_to(root).as_posix(),
                            'sha256': sha(path.read_bytes()),
                            'reason': 'No current documentation occurrence selects this generated mirror.'})
            path.unlink()
        if removed:
            receipt_path = root / CATALOGUE / 'site_removed_sources.json'
            previous = json.loads(receipt_path.read_text()) if receipt_path.is_file() else {'sources': []}
            known_removed = {(entry['path'], entry['sha256']): entry for entry in previous['sources']}
            known_removed.update({(entry['path'], entry['sha256']): entry for entry in removed})
            previous.update(schema='lmx-site-generated-retirements-v1',
                            scope='Historical generated mirrors; no current execution claims.',
                            sources=[known_removed[key] for key in sorted(known_removed)])
            write_if_changed(receipt_path, (json.dumps(previous, ensure_ascii=False, indent=2)+'\n').encode())
        extra = set()
    return {'status': 'FAIL' if extra or (check_only and changed) else 'PASS',
            'places': sum(map(len, places.values())), 'distinct': len(places),
            'new_mirrors': len(places.keys() - mirrors.keys()), 'sections': {k: len(v) for k, v in links.items()},
            'function_groups': group_count, 'group_examples': len(rendered), 'group_displays': sum(map(len, rendered.values())),
            'call_forms': sum(count for count, _ in forms.values()), 'reference_pages': len(forms),
            'changed': len(changed), 'differences': [str(p.relative_to(root)) for p in changed] if check_only else [],
            'unreferenced': sorted(str(p.relative_to(root)) for p in extra)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', type=Path)
    parser.add_argument('--baseline', type=Path)
    parser.add_argument('--site', action='store_true',
                        help='Synchronize the supplementary linked site examples with current docs')
    parser.add_argument('--revision', default='2026-12-01')
    parser.add_argument('--path-map', type=Path,
                        default=Path(__file__).parent/'haskell/path_mapping.json')
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    if args.site:
        report = site_examples(args.root.resolve(), args.check)
        print(json.dumps(report, ensure_ascii=False, indent=2))
        raise SystemExit(0 if report['status'] == 'PASS' else 1)
    if args.baseline is None:
        parser.error('Expected --baseline unless using --site')
    root, baseline = args.root.resolve(), args.baseline.resolve()
    if root == baseline:
        parser.error('The immutable baseline must not be the writable working root')
    for candidate in (root, baseline):
        if not (candidate/'docs/spec/patterns').is_dir() or not (candidate/CATALOGUE/'index.tsv').is_file():
            parser.error('Expected LMX project root with docs/spec/patterns and tests/doc_examples/index.tsv: '+str(candidate))
    if args.check:
        result = check(root, baseline)
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        summary, result = merge(root, baseline, load_path_map(args.path_map), args.revision)
        print(json.dumps({'merge':summary,'verification':result}, ensure_ascii=False, indent=2))
    raise SystemExit(0 if result['status']=='PASS' else 1)


if __name__ == '__main__':
    main()
