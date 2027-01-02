"""Check legacy batch flow and run the real failure paths on a Windows CI host."""
import os
from pathlib import Path
import re
import subprocess
import tempfile
import unittest

HERE = Path(__file__).resolve().parent
RUN = HERE / 'run.cmd'
CHECK = HERE.parent / 'ntgcc/check.cmd'


class BatchTests(unittest.TestCase):
    def test_nt4_control_flow(self):
        for script in (RUN, CHECK):
            lines = [s.strip().lower() for s in script.read_text('ascii').splitlines()
                     if s.strip() and not s.lower().startswith('rem ')]
            text = '\n'.join(lines)
            self.assertNotRegex(text, r'\bexit\b|goto\s+:|call\s+:|%~|%errorlevel%')
            labels = [s[1:] for s in lines if s.startswith(':')]
            self.assertEqual(len(set(labels)), len(labels))
            self.assertEqual(set(re.findall(r'\bgoto (\w+)', text)), set(labels))
            self.assertIn('set result=nul', lines[:4])
            self.assertIn(r'\find.exe "pass ', lines[-1])
            self.assertTrue(lines[-1].endswith('<%result%'))

    def test_two_installs_and_both_clients_required(self):
        run = RUN.read_text('ascii')
        for command in ('lmx.exe check', 'lmx.exe install list --from %MIRROR% --yes',
                        'lmx.exe install add gcc %VERSION% --from %MIRROR% --yes',
                        r'probe.exe %GCCROOT%', r'%COMSPEC% /c %GCCROOT%\check.cmd'):
            self.assertIn(command, run)
        for site in ('first', r'other\second'):
            self.assertIn('set SITE=%WORK%\\' + site, run)
            self.assertIn('if not exist %WORK%\\' + site + r'\passed.txt goto fail', run)
        self.assertIn(r'if not exist %OUTPUT%\kit.ok goto kitfail', run)
        check = CHECK.read_text('ascii').splitlines()
        order = [check.index(line) for line in (
            'set STATIC_RESULT=FAIL', 'static.exe', 'if errorlevel 1 goto dynamic',
            'if not errorlevel 0 goto dynamic', 'set STATIC_RESULT=PASS', ':dynamic',
            'full.exe', 'if not "%STATIC_RESULT%"=="PASS" goto fail', r'set RESULT=%O%\kit.ok')]
        self.assertEqual(order, sorted(order))
        self.assertEqual(check[order[6]+1:order[6]+3],
                         ['if errorlevel 1 goto fail', 'if not errorlevel 0 goto fail'])

    def test_calls_use_each_rebuilt_dll(self):
        run = RUN.read_text('ascii').splitlines()
        install = run.index(':install')
        for file in ('calls.exe', 'verify.exe'):
            self.assertLess(run.index(f'copy /b {file} %WORK%\\{file} >nul'), install)
            self.assertGreater(run.index(f'copy /b %WORK%\\{file} %OUTPUT%\\{file} >nul'), install)
        verify = run.index(r'.\verify.exe >%SITE%\calls.log 2>&1')
        self.assertLess(install, run.index('set PHASE=library-calls'))
        self.assertLess(run.index(r'cd /d %OUTPUT%'), verify)
        self.assertLess(verify, run.index('popd'))
        self.assertLess(run.index(':success'), run.index('set PHASE=package-calls'))
        self.assertLess(run.index(r'.\verify.exe >calls.log 2>&1'), run.index('set PHASE=final-report'))
        self.assertEqual(run[verify+1:verify+3],
                         ['if errorlevel 1 goto failed', 'if not errorlevel 0 goto failed'])

    @unittest.skipUnless(os.name == 'nt', 'requires Windows cmd.exe')
    def test_rejection_status(self):
        with tempfile.TemporaryDirectory() as work:
            for script in (RUN, CHECK):
                text = script.read_text('ascii').replace('\n', '\r\n')
                (Path(work)/script.name).write_bytes(text.encode('ascii'))
            def reject(command, message):
                result = subprocess.run([os.environ['COMSPEC'], '/c', command], cwd=work,
                                        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=30)
                self.assertNotEqual(result.returncode, 0, command)
                self.assertEqual(result.stdout.strip(), message.encode('ascii'))
            reject('run.cmd', 'Usage: run.cmd COMPACT FULLDIR MIRROR NEW_WORK [VERSION]')
            reject('check.cmd', 'GCC kit test failed')
            command = 'run.cmd absent absent absent fresh'
            reject(command, 'FAIL client-pair')
            for missing_peer in ('calls.exe', 'verify.exe'):
                file = Path(work)/missing_peer
                file.touch()
                reject(command, 'FAIL client-pair')
                file.unlink()
            for file in ('calls.exe', 'verify.exe'):
                (Path(work)/file).touch()
            reject(command, 'FAIL inputs')
            self.assertFalse((Path(work)/'fresh').exists())


if __name__ == '__main__':
    unittest.main()
