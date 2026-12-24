"""The words of the tool reach a file through printf '%s\\n', never through echo. Under sh (dash, the /bin/sh of WSL) echo writes
the bytes of the backslash escapes of its argument: \\a becomes BEL, \\r a CR, \\t a TAB, and \\\\ one backslash. One example
of the words of a refusal, damaged by echo and whole after printf (helper, 24 December 2026: this is how two notes of the
rows-21 table were damaged)."""
import os
import shutil
import subprocess
import tempfile
import unittest

WORDS = r'refused: L1UnitFile\arena_text_to_int\tab\run\\end'
PRINTF_LINE = "printf '%s\\n' \"words: $msg\""
ECHO_LINE = 'echo "words: $msg"'


def snippet(line):
    return "msg='%s'\n%s\n" % (WORDS, line)


def run_sh(script):
    """The script run by sh: this machine's sh, or the dash of WSL on Windows (there sh is bash, whose echo keeps escapes)."""
    if os.name != 'nt':
        return subprocess.run(['sh', '-c', script], capture_output=True, check=True).stdout
    wsl = shutil.which('wsl.exe')
    if wsl is None:
        raise unittest.SkipTest('no WSL: the sh the tools run under is the dash of WSL Ubuntu')
    with tempfile.NamedTemporaryFile('w', suffix='.sh', delete=False, encoding='utf-8', newline='\n') as f:
        f.write(script)
        path = f.name
    try:
        drive, rest = os.path.splitdrive(os.path.abspath(path))
        wsl_path = '/mnt/%s%s' % (drive[0].lower(), rest.replace('\\', '/'))
        return subprocess.run([wsl, '-d', 'Ubuntu', '--exec', 'sh', wsl_path], capture_output=True, check=True).stdout
    finally:
        os.unlink(path)


class EchoWords(unittest.TestCase):
    def test_printf_keeps_the_words_whole(self):
        self.assertEqual(run_sh(snippet(PRINTF_LINE)), ('words: %s\n' % WORDS).encode('utf-8'))

    def test_echo_damages_the_same_words(self):
        if b'\x07' not in run_sh('echo "x\\ay"'):
            self.skipTest("this sh's echo keeps the escapes: the damage shows under dash")
        out = run_sh(snippet(ECHO_LINE))
        self.assertIn(b'\x07', out)  # the \a became BEL
        self.assertNotEqual(out, ('words: %s\n' % WORDS).encode('utf-8'))


if __name__ == '__main__':
    unittest.main()
