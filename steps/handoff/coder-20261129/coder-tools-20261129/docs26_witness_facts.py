# coder: the facts of the witness note for the two packets of 2026-11-25 (2) and (3), read from the receipt tables
# of the work directory and from the working tree (read-only).
#   python -I docs26_witness_facts.py REPO WORKDIR
import hashlib
import io
import json
import os
import sys

repo, work = sys.argv[1:3]
B = 'third_party/lmx_c99_compact/'


def rows(name):
    text = io.open(work + '/' + name, encoding='utf-8').read().split('\n')
    return [line.split('\t') for line in text if line]


def sha(data):
    return hashlib.sha256(data).hexdigest()


def fingerprint(name):
    return sha(io.open(work + '/' + name, 'rb').read()), os.path.getsize(work + '/' + name)


print('== 1. archival snapshot (path, bytes, sha256) by packet')
total = count = 0
agg = {}
for line in rows('archive-sha256.tsv')[1:]:
    path, size, _ = line
    total += int(size)
    count += 1
    key = '/'.join(path.split('/')[:4])
    if key.endswith('/docs'):
        key = 'docs'
    elif key.endswith('/third_party'):
        key = 'third_party'
    else:
        key = 'root files'
    packet = path.split('/')[2]
    agg.setdefault((packet, key), [0, 0])
    agg[(packet, key)][0] += 1
    agg[(packet, key)][1] += int(size)
for key in sorted(agg):
    print('  %s %-13s files %5d  bytes %10d' % (key[0], key[1], agg[key][0], agg[key][1]))
print('  total files %d  bytes %d (%.1f MiB)' % (count, total, total / 1048576.0))

print('== 2. paths added by force')
forced = [line for line in io.open(work + '/archive-forced-paths.txt', encoding='utf-8').read().split('\n') if line]
packets = {}
for path in forced:
    packets.setdefault(path.split('/')[2], []).append(path)
for key in sorted(packets):
    print('  %s: %d paths, %d bytes' % (key, len(packets[key]),
                                        sum(os.path.getsize(repo + '/' + p) for p in packets[key])))
ignored = [line for line in io.open(work + '/bundle-ignored-paths.txt', encoding='utf-8').read().split('\n') if line]
print('  working bundle, hidden by build/: %d paths, %d bytes' % (
    len(ignored), sum(os.path.getsize(repo + '/' + p) for p in ignored)))

print('== 3. normalization table: path, bytes_author, bytes_lf, crlf_author, lf_only_author, sha256_author, sha256_lf')
norm = rows('normalized.tsv')[1:]
areas = {}
ba = bl = cr = lf = 0
for r in norm:
    parts = r[0][len(B):].split('/')
    area = parts[0] if len(parts) > 2 else '(root)'
    if parts[0] == 'vendor' and len(parts) > 2:
        area = 'vendor/' + parts[1]
    a = areas.setdefault(area, [0, 0, 0, 0])
    a[0] += 1
    a[1] += int(r[1])
    a[2] += int(r[2])
    a[3] += int(r[3])
    ba += int(r[1])
    bl += int(r[2])
    cr += int(r[3])
    lf += int(r[4])
print('  rows %d | bytes author %d | bytes LF %d | difference %d | CRLF %d | LF already in the author bytes %d'
      % (len(norm), ba, bl, ba - bl, cr, lf))
top = sorted(areas.items(), key=lambda item: -item[1][3])
print('  by area (files, CRLF): ' + ', '.join('%s %d/%d' % (k, v[0], v[3]) for k, v in top))
bad = [r[0] for r in norm if int(r[1]) - int(r[2]) != int(r[3])]
print('  rows where bytes_author - bytes_lf != CRLF count: %d' % len(bad))

print('== 4. the bundle against packet 3 (kind, path, bytes_author, bytes_staged, sha256_author, sha256_staged)')
kinds = {}
for r in rows('bundle-vs-packet.tsv')[1:]:
    k = kinds.setdefault(r[0], [0, 0, 0])
    k[0] += 1
    k[1] += int(r[2])
    k[2] += int(r[3])
for k in sorted(kinds):
    print('  %-7s paths %d  bytes author %d  bytes staged %d' % (k, kinds[k][0], kinds[k][1], kinds[k][2]))

print('== 5. the seven pinned sources and the four binaries of the working tree')
pinned = ['vendor/libtess2/Source/geom.c', 'vendor/libtess2/Source/geom.h',
          'vendor/libfixmath/libfixmath/fix16.h', 'vendor/libfixmath/libfixmath/fract32.h',
          'vendor/libfixmath/libfixmath/uint32.h', 'vendor/softfloat/source/include/softfloat.h',
          'vendor/softfloat/source/include/softfloat_types.h']
bins = ['extensions/postgresql/prebuilt/windows-x86_64/bin/libpq.dll',
        'extensions/postgresql/prebuilt/windows-x86_64/lib/libpq.dll.a',
        'prebuilt/windows-x86_64/runtime/libwinpthread-1.dll', 'vendor/postgresql/src/port/win32.ico']
for path in pinned + bins:
    data = io.open(repo + '/' + B + path, 'rb').read()
    print('  %s %8d bytes  CRLF %5d  bare CR %d  %s' % ('pinned ' if path in pinned else 'binary ', len(data),
          data.count(b'\r\n'), data.count(b'\r') - data.count(b'\r\n'), sha(data)))

print('== 6. pins (table, path, status, sha_tree, sha_pin)')
pins = {}
for r in rows('pins2.tsv')[1:]:
    p = pins.setdefault(r[0], {})
    p[r[2]] = p.get(r[2], 0) + 1
for table in sorted(pins):
    print('  %s: %s' % (table, ', '.join('%s %d' % (k, v) for k, v in sorted(pins[table].items()))))

print('== 7. P0 of the catalogue texts through lmx-dev (path, execution, result, phase, line, column, message, run, diagnostics)')
p0 = rows('p0-catalog.tsv')[1:]
res = {}
for r in p0:
    name = r[0].rsplit('.', 1)[1]
    key = (name, r[1], r[2])
    res[key] = res.get(key, 0) + 1
print('  rows %d | %s' % (len(p0), ', '.join('%s %s %s: %d' % (k[0], k[1], k[2], v) for k, v in sorted(res.items()))))
print('  runs: %d | columns per row: %s | diagnostics not 0: %d'
      % (len(set(r[8] for r in p0)), sorted(set(len(r) for r in p0)), sum(1 for r in p0 if r[-1] != '0')))

print('== 8. fingerprints of the receipt tables (sha256 of the table file, bytes)')
for name in ('archive-sha256.tsv', 'archive-forced-paths.txt', 'normalized.tsv', 'bundle-vs-packet.tsv',
             'index-apply.tsv', 'staged-apply.txt', 'bundle-ignored-paths.txt', 'pins2.tsv', 'pin-scan.tsv',
             'p0-catalog.tsv', 'eol-ctrl.tsv'):
    if os.path.exists(work + '/' + name):
        print('  %s  %d  %s' % (fingerprint(name)[0], fingerprint(name)[1], name))

print('== 9. PATCH_INFO of packet 2')
info = json.load(io.open(repo + '/docs/tasks/25-Nov-2026-2/docs/core_catalog/PATCH_INFO.json', encoding='utf-8'))
for key in sorted(info):
    value = info[key]
    text = json.dumps(value, ensure_ascii=False)
    print('  %s: %s' % (key, text if len(text) < 200 else text[:200] + ' ...'))
