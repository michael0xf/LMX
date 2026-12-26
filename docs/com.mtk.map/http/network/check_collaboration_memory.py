"""Linux RSS of a journaled owner receiving 16,000 identical HTTP fragment reads."""
from contextlib import ExitStack
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from time import monotonic

from check_collaboration import same, tree
from check_collaboration_link import Run, TOKENS, rss_kib
from check_restart import call


def check(exe):
    if not sys.platform.startswith('linux'):
        print('SKIP owner RSS check requires Linux /proc')
        return
    with TemporaryDirectory() as temp, ExitStack() as stack:
        owner = Run(exe, Path(temp), stack, 0, 0, 0)
        port = owner.start()
        text = owner.text()
        doc = call(port, TOKENS['root'], 'initial', 'create', profile='lmx',
                   pageBytes=55, text=text)
        same(doc, text, 0)
        size = len(text.encode())
        params = dict(path=doc['path'], beginByte=0, endByte=size)

        # Fragment reads bypass the receipt ledger. Keep the same id, token
        # and byte range, and the same owner process throughout the run.
        started = monotonic()
        samples = []
        first = None
        for reads in range(16001):
            if reads:
                result = call(port, TOKENS['agent'], 'read', 'fragment', **params)
                if first is None:
                    assert result['ok'] and result['revision'] == 0 and result['text'] == text, result
                    assert result['beginByte'] == 0 and result['endByte'] == result['bytes'] == size, result
                    first = result
                assert result == first, (reads, result)
            if reads % 1000 == 0:
                owner.health('fragment')
                rss = rss_kib(owner.child.pid)
                samples.append(rss)
                print(f'reads={reads} rss_KiB={rss} elapsed_s={monotonic()-started:.1f}', flush=True)

        # The allocator warms up in the first half. Check every subsequent
        # sample against the 8,000-read baseline, including intermediate peaks.
        warm = samples[8]
        growth = max(samples[8:]) - warm
        assert growth <= 1024, ('owner RSS increased by more than 1 MiB after warmup', samples)
        print('PASS 16000 unchanged HTTP fragments at revision 0, '
              f'peak growth after 8000 reads={growth} KiB (limit 1024 KiB)')


if __name__ == '__main__':
    check(tree())
