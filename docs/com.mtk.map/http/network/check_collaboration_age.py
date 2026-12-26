"""T2. Age one fixed-size document through the actual owner and its journal.

Use --journal NEW_DIRECTORY to keep the synthetic fixture for a T4 soak.
"""
import argparse
from contextlib import ExitStack, nullcontext
from pathlib import Path
from statistics import median
from tempfile import TemporaryDirectory
from time import monotonic

from check_collaboration import same, span
from check_collaboration_link import Run, TOKENS, rss_kib
from check_restart import call


def check(exe, folder, counts, restarts):
    with ExitStack() as owner:
        test = Run(exe, folder, owner, 117, 0, 0)
        # Same residual tail (one operation) at each benchmark checkpoint.
        test.env['LMX_TREE_COMPACT'] = '125'
        port = test.start()
        text = test.text()
        point = span(text, 'one')['beginByte']
        doc = call(port, TOKENS['root'], 'bench', 'create', profile='lmx', pageBytes=55, text=text)
        same(doc, text, 0)
        path = doc['path']
        def request(key, op, **params):
            return call(port, TOKENS['agent'], key, op, path=path, **params)

        def patch(index):
            return request(f'Wbench_{index:012d}', 'patch', baseRevision=index-1,
                           beginByte=point, endByte=point+1, text='O' if index % 2 else 'o')

        prior = 0
        started = monotonic()
        for count in counts:
            for i in range(prior+1, count+1):
                result = patch(i)
                assert result['ok'] and result['revision'] == i, (i, result)
                if i % 5000 == 0 or i == 100:
                    print(f'writes={i} elapsed={monotonic()-started:.2f}s '
                          f'rss_KiB={rss_kib(test.child.pid)}', flush=True)
            rss = rss_kib(test.child.pid)
            samples = []
            memory = []
            for _ in range(restarts):
                owner.close()
                before = monotonic()
                port = test.start()
                samples.append(1000 * (monotonic() - before))
                memory.append(rss_kib(test.child.pid))
                assert patch(count) == result
            ms = median(samples)
            startup_rss = None if None in memory else median(memory)
            print(f'age={count} startup_samples_ms={[round(v, 2) for v in samples]} '
                  f'ready_samples_KiB={memory}', flush=True)
            sizes = [p.stat().st_size for p in folder.rglob('*') if p.is_file()]
            pages = [p.stat().st_size for p in (folder / 'data').glob('*.?????????')]
            print(f'age={count} owner_KiB={rss} ready_KiB={startup_rss} startup_ms={ms:.2f} '
                  f'files={len(sizes)} bytes={sum(sizes)} page_files={len(pages)} '
                  f'page_bytes={sum(pages)} active_bytes={sum(sizes)-sum(pages)}', flush=True)
            retired = patch(1)
            assert retired.get('error') == 'receiptExpired', retired
            for rev in (count, count-1, count//2, 1, 0):
                old = request('history', 'version', revision=rev)
                assert old['ok'] and old['revision'] == rev, (rev, old)
                assert old['text'] == (text.replace('one', 'One') if rev % 2 else text), old
            rows = request('page', 'revisions', skip=count-99, limit=100)
            assert rows['oldest'] == 0 and [row['revision'] for row in rows['revisions']] == list(range(99,-1,-1)), rows
            assert all(row['author'] == 'agent' for row in rows['revisions'][:-1])
            print(f'PASS age={count} archived versions and signatures, exact retry, retired id', flush=True)
            prior = count


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('tree', type=Path)
    cli.add_argument('--journal', type=Path)
    cli.add_argument('--restarts', type=int, default=3, help='measure the median of this many independent starts')
    cli.add_argument('--counts', nargs='+', type=int, default=[1000, 10000, 100000])
    args = cli.parse_args()
    if args.restarts < 1:
        cli.error('use at least one restart')
    if not __debug__ or min(args.counts) < 100 or sorted(set(args.counts)) != args.counts:
        cli.error('enable assertions and give strictly increasing counts >= 100')
    if args.journal:
        args.journal.mkdir(mode=0o700)
    with (nullcontext(args.journal) if args.journal else TemporaryDirectory()) as folder:
        check(args.tree.resolve(), Path(folder).resolve(), args.counts, args.restarts)


if __name__ == '__main__':
    main()
