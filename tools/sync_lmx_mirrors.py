"""Synchronize published main into isolated GitLab and Bitbucket candidates."""
import argparse
from functools import cache
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess as sp
import sys
from tempfile import TemporaryDirectory
import zlib

ROOT = Path(__file__).resolve().parents[1]
BASE = Path(os.getenv('LMX_SYNC_TEST_BASE', ROOT.parent))
SOURCE = Path(os.getenv('LMX_SYNC_TEST_SOURCE', BASE / ROOT.name))
LAB = Path(os.getenv('LMX_SYNC_TEST_GITLAB', BASE / 'gitlab/lmx2'))
SITE = Path(os.getenv('LMX_SYNC_TEST_SITE', BASE / 'bb/mtkravchenko.bitbucket.io'))
MAIN = 'refs/heads/main'
BB = 'https://mtkravchenko.bitbucket.io'
BINARY = set('png jpg jpeg gif webp ico bmp pdf doc docx xls xlsx zip apk gz bz2 xz 7z rar bin exe dll so dylib wasm mp3 mp4 ogg wav mov woff woff2 ttf otf sig jar ppt pptx pages epub tar pyc pyo avi webm'.split())
INDEX = re.compile(r'(^|/)(html/(search-index/.*|source-files\.json|patterns-documents\.json|downloads/.*)|sitemap\.xml|docs/core_catalog/(catalog_index\.json|reading/index-prototypes/manifest\.json)|comparison_index\.json)$')


def git(repo, *args, data=None):
    return sp.check_output(['git', '-C', repo, *args], input=data)


def rev(repo, name='HEAD'):
    return git(repo, 'rev-parse', name).decode().strip()


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def candidate(path, *repos):
    git(path.parent, 'init', '-q', '-b', 'main', path)
    objects = [git(r, 'rev-parse', '--path-format=absolute', '--git-path', 'objects').decode().strip()
               for r in repos]
    (path / '.git/objects/info/alternates').write_text(''.join(s+'\n' for s in objects))


class Objects:
    """Batch Git reads. New trees and commits stay inside the temporary repo."""
    def __init__(self, repo):
        self.repo = repo

    def __enter__(self):
        self.cat = sp.Popen(['git', 'cat-file', '--batch'], cwd=self.repo,
                            stdin=sp.PIPE, stdout=sp.PIPE)
        return self

    def __exit__(self, *exc):
        self.cat.stdin.close()
        self.cat.stdout.close()
        self.cat.wait()

    def get(self, oid):
        self.cat.stdin.write(oid.encode()+b'\n')
        self.cat.stdin.flush()
        key, kind, size = self.cat.stdout.readline().split()
        raw = self.cat.stdout.read(int(size))
        require(key.decode() == oid and self.cat.stdout.read(1) == b'\n', oid)
        return raw

    def put(self, kind, data):
        obj = kind + b' ' + str(len(data)).encode() + b'\0' + data
        oid = hashlib.sha1(obj).hexdigest()
        path = self.repo / '.git/objects' / oid[:2] / oid[2:]
        path.parent.mkdir(exist_ok=True)
        if not path.exists():
            path.write_bytes(zlib.compress(obj, 1))
        return oid


def obsolete(repo, parent, tree, objects):
    current = {line.split()[2] for line in git(repo, 'ls-tree', '-r', tree).splitlines()}
    listing = git(repo, '-c', 'core.quotePath=false', 'rev-list', '--objects', parent)
    blobs = git(repo, 'cat-file', '--batch-check=%(objecttype) %(objectname) %(rest)', data=listing)
    remove = set()
    for line in blobs.splitlines():
        if not line.startswith(b'blob '):
            continue
        _, key, name = line.split(b' ', 2)
        if key in current:
            continue
        # rev-list returns just one path per object. Classify extensions
        # and generated files per tree entry so a shared text copy survives.
        oid = key.decode()
        content = objects.get(oid)
        if b'\0' in content or content.startswith(b'version https://git-lfs.github.com/spec/v1'):
            remove.add(oid)
    return remove


def clean_history(repo, parent, tree):
    """Preserve every text snapshot, merge edge, author, date and message."""
    with Objects(repo) as obj:
        remove = obsolete(repo, parent, tree, obj)
        tip = {}
        for row in git(repo, 'ls-tree', '-rz', tree).split(b'\0'):
            if row:
                attr, name = row.split(b'\t', 1)
                tip[os.fsdecode(name)] = attr.split()[2].decode()
        skipped = set()

        @cache
        def clean(key, prefix=""):
            buf = obj.get(key)
            out = bytearray()
            i = 0
            while i < len(buf):
                end = buf.index(b'\0', i) + 1
                entry = buf[i:end]
                child = buf[end:end+20].hex()
                i = end+20
                path = prefix + os.fsdecode(entry.split(b' ', 1)[1][:-1])
                if entry.startswith(b'40000 '):
                    child = clean(child, path + '/')
                elif child in remove or (tip.get(path) != child and
                        (INDEX.search(path) or path.lower().rsplit('.', 1)[-1] in BINARY)):
                    # Identical bytes may still be needed under a different text path.
                    skipped.add(child)
                    continue
                if child:
                    out.extend(entry + bytes.fromhex(child))
            if out == buf:
                return key
            return obj.put(b'tree', out) if out else None

        mapped = {}
        empty = git(repo, 'mktree', data=b'').decode().strip()
        for key in git(repo, 'rev-list', '--reverse', '--topo-order', parent).decode().splitlines():
            header, msg = obj.get(key).split(b'\n\n', 1)
            lines = re.split(rb'\n(?! )', header)
            changed = []
            for line in lines:
                if line.startswith(b'tree '):
                    line = b'tree ' + (clean(line[5:].decode()) or empty).encode()
                elif line.startswith(b'parent '):
                    line = b'parent ' + mapped[line[7:].decode()].encode()
                changed.append(line)
            if changed == lines:
                mapped[key] = key
            else:
                changed = [l for l in changed if not l.startswith((b'gpgsig ', b'gpgsig-sha256 ', b'mergetag '))]
                mapped[key] = obj.put(b'commit', b'\n'.join(changed)+b'\n\n'+msg)
        require(len(set(mapped.values())) == len(mapped), 'history collapsed')
        print('Removed superseded versions:', len(skipped), 'commits retained:', len(mapped), flush=True)
        return mapped[parent], mapped


def search(root):
    folder = root / 'html/search-index'
    manifest = json.loads((folder / 'manifest.json').read_bytes())
    records = [manifest['routing'], *manifest['shards']]
    keep = {'manifest.json'}
    for record in records:
        name = record['path']
        require(Path(name).name == name and name not in keep, name)
        keep.add(name)
        require(hashlib.sha256((folder/name).read_bytes()).hexdigest() == record['sha256'], name)
    for path in folder.iterdir():
        if path.name not in keep:
            path.unlink()


def build_lab(path, parent, source):
    candidate(path, LAB, SOURCE)
    git(path, 'read-tree', source)
    git(path, 'apply', '--cached', ROOT/'tools/gitlab_site.patch')
    git(path, 'checkout-index', '-a', '-u')
    # Keep the mirror's deployment files. Reapply the reader changes to the
    # fresh upstream files, failing on conflicts instead of overwriting them.
    git(path, 'checkout', parent, '--', '.gitlab-ci.yml', 'tools/gitlab_pages.py')
    search(path)
    git(path, 'add', '-u', '--', 'html/search-index')
    return finish(path, parent, source, True)


def finish(path, parent, source, lab=False):
    tree = git(path, 'write-tree').decode().strip()
    base, mapping = clean_history(path, parent, tree)
    if lab and mapping:
        script = path/'tools/gitlab_pages.py'
        raw = script.read_text()
        updated = re.sub(r'(?<=\x22)[0-9a-f]{40}(?=\x22)', lambda m: mapping.get(m[0], m[0]), raw)
        if raw != updated:
            script.write_text(updated)
            git(path, 'add', '--', 'tools/gitlab_pages.py')
            tree = git(path, 'write-tree').decode().strip()
    if tree == rev(path, base+'^{tree}'):
        tip = base
    else:
        tip = git(path, 'commit-tree', tree, '-p', base, '-m', 'Sync LMX from GitHub '+source).decode().strip()
    git(path, 'update-ref', MAIN, tip)
    with Objects(path) as obj:
        require(not obsolete(path, tip, tree, obj), 'stale objects in candidate')
    return tip


def build_site(path, parent, lab, source):
    candidate(path, SITE)
    git(path, 'read-tree', parent)
    git(path, 'rm', '-qrf', '--cached', '--ignore-unmatch', '--', 'lmx')
    sys.path.insert(0, str(lab/'tools'))
    import gitlab_pages as pages
    site = pages.site
    base = BB + '/lmx'
    output = path/'lmx'

    def prepare(root):
        pages.prepare(root, base)
        for f in root.rglob('*'):
            if f.is_file() and f.suffix.lower() in pages.TEXT:
                data = f.read_bytes()
                new = data.replace(b'https://michael0xf.gitlab.io/lastcontact', BB.encode())
                if new != data:
                    f.write_bytes(new)

    sitemap, docs = site.sitemap_document(base+'/')
    site.stage_site(output, docs, site.search_publication_inputs(), prepare=prepare)
    (output/'sitemap.xml').write_bytes(sitemap)
    (output/'.nojekyll').unlink(missing_ok=True)
    search(output)
    git(path, 'add', '-f', '--', 'lmx')
    return finish(path, parent, source)


def check(repo, expected):
    require(git(repo, 'symbolic-ref', 'HEAD').strip().decode() == MAIN and
            rev(repo) == expected and not git(repo, 'status', '--porcelain'), f'Dirty or moved: {repo}')
    refs = git(repo, 'ls-remote', 'origin', MAIN).split()
    require(refs and refs[0].decode() == expected, f'Remote changed: {repo}')


def publish(repo, path, old, tip):
    check(repo, old)
    if old == tip:
        return
    git(repo, 'fetch', '--quiet', '--no-tags', '--no-write-fetch-head', str(path), MAIN)
    check(repo, old)
    git(repo, 'push', '--force-with-lease='+MAIN+':'+old, 'origin', tip+':'+MAIN)
    git(repo, 'read-tree', '-u', '-m', old, tip)
    git(repo, 'update-ref', MAIN, tip, old)
    check(repo, tip)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dry-run', action='store_true')
    parser.add_argument('--gitlab', action='store_true')
    args = parser.parse_args()
    git(SOURCE, 'fetch', '-q', 'origin', 'main')
    source = rev(SOURCE, 'origin/main')
    repos = [LAB] if args.gitlab else [LAB, SITE]
    old = {repo:rev(repo) for repo in repos}
    for repo in repos:
        check(repo, old[repo])
    with TemporaryDirectory(prefix='lmx-sync-') as tmp:
        lab, site = Path(tmp)/'lab', Path(tmp)/'site'
        heads = [(LAB, lab, build_lab(lab, old[LAB], source))]
        if not args.gitlab:
            heads.append((SITE, site, build_site(site, old[SITE], lab, source)))
        for repo, path, tip in heads:
            print(repo, old[repo], '->', tip, flush=True)
            if not args.dry_run:
                publish(repo, path, old[repo], tip)


if __name__ == '__main__':
    main()
