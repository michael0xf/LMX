"""Run with python3 -B tools/test_sync_lmx_mirrors.py. All remotes are local."""
import tempfile
import unittest
from pathlib import Path
import sync_lmx_mirrors as sync
from sync_lmx_mirrors import git, rev


class Publication(unittest.TestCase):
    def test_repeated_updates(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            remote, repo = root/'remote', root/'repo'
            git(root, 'init', '-q', '--bare', '-b', 'main', remote)
            git(root, 'init', '-q', '-b', 'main', repo)
            git(repo, 'remote', 'add', 'origin', remote)
            git(repo, 'config', 'user.name', 'Test')
            git(repo, 'config', 'user.email', 'test@example.org')
            (repo/'file.txt').write_text('initial')
            git(repo, 'add', '.')
            git(repo, 'commit', '-qm', 'initial')
            git(repo, 'push', '-qu', 'origin', 'main')
            for n in range(3):
                old = rev(repo)
                stage = root/str(n)
                sync.candidate(stage, repo)
                git(stage, 'config', 'user.name', 'Test')
                git(stage, 'config', 'user.email', 'test@example.org')
                git(stage, 'read-tree', old)
                git(stage, 'checkout-index', '-a')
                prefix = 'lmx/' if self.bitbucket else ''
                idx = stage/prefix/'html/search-index'
                idx.mkdir(parents=True, exist_ok=True)
                for f in idx.iterdir():
                    f.unlink()
                (idx/f'{n}.gz').write_bytes(bytes([n]))
                (idx/'manifest.json').write_text(str(n))
                (stage/'file.txt').write_text(str(n))
                (stage/'program.zip').write_bytes(b'PK'+bytes([n]))
                (stage/'opaque').write_bytes(b'\0'+bytes([n]))
                git(stage, 'add', '-A')
                tip = sync.finish(stage, old, str(n))
                sync.publish(repo, stage, old, tip)
                self.assertEqual(rev(remote), tip)
                self.assertEqual(git(repo, 'status', '--porcelain'), b'')
                self.assertEqual(sync.finish(stage, tip, 'same'), tip)
            self.assertEqual(git(remote, 'rev-list', '--count', 'main'), b'4\n')
            for i, value in enumerate(['2','1','0','initial']):
                self.assertEqual(git(remote, 'show', f'main~{i}:file.txt'), value.encode())
                if i:
                    self.assertEqual(git(remote, 'ls-tree','-r','--name-only',f'main~{i}'), b'file.txt\n')
            with self.assertRaises(RuntimeError):
                sync.check(repo, old)

    bitbucket = False


class SitePublication(Publication):
    bitbucket = True


if __name__ == '__main__':
    unittest.main()
