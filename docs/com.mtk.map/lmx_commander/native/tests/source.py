"""F3 tests against a real PTY and the colour roles in html/viewer.css."""
from pathlib import Path
import re
import sys
import tempfile

sys.dont_write_bytecode = True
from terminal import Terminal

F3, DOWN, ESC = '\033OR', '\033[B', '\033'
ROLES = dict(g='signature', m='number', n='name', f='call', d='door', h='head',
             o='operator', s='string', c='comment', p='punctuation')
FALLBACK = dict(g='92', m='95', n='96', f='93', d='95', h='92', o='97',
                s='93', c='90', p='97')


def palette():
    css = (Path(__file__).resolve().parents[5] / 'html/viewer.css').read_text()
    rgb = {}
    for selectors, value in re.findall(r'([^{}]+)\{\s*color:\s*#([0-9a-fA-F]{6});\s*\}', css):
        for role in re.findall(r'\.lmx-token-([a-z]+)\b', selectors):
            rgb[role] = ';'.join(map(str, bytes.fromhex(value)))
    assert set(ROLES.values()) <= rgb.keys()
    return {key: '38;2;' + rgb[name] + ';44' for key, name in ROLES.items()}


def run(exe, output=None):
    colors = palette()
    modern = (Path(__file__).resolve().parents[1] / 'console.lm2').exists()
    source = 'Глава:\r\n    ёж :int 42 # comment\r\n    note: "😀" # text\r\n'
    with tempfile.TemporaryDirectory() as folder:
        tmp = Path(folder)
        left = tmp / 'Left'
        left.mkdir()
        (tmp / 'Right').mkdir()
        suffixes = ['lm2', 'lm3', 'lmx', 'txt']
        for suffix in suffixes:
            (left / ('view.' + suffix)).write_bytes(source.encode('utf-8-sig'))
        (left / 'x.lm2').write_bytes(b'input:\n    value := call(42\n')
        (left / 'y.LM3').write_bytes(b'row:\n    a :: @Row\n    x := c.sqrt(4)\n')
        (left / 'z.lmx').write_bytes(b'head: 17\n' + b' ' * (1024 * 1024))
        term = Terminal(exe, tmp)
        def do(seq, text):
            term.send(seq)
            return term.wait(text)
        def segment(role, text):
            raw = term.raw.rsplit(b'\x1b[2J', 1)[-1].decode('utf8', 'replace')
            code = colors[role] if modern else FALLBACK[role] + (';40' if role == 'p' else ';41' if role == 'o' else ';44')
            assert '\x1b[' + code + 'm' + text in raw, (role, text, raw)
        try:
            term.wait('view.lm2')
            for suffix in suffixes:
                frame = do(DOWN + F3, 'View  /demo/Left/view.' + suffix)
                assert '\ufeff' not in frame and 'Reader ' not in frame
                for line in source.splitlines():
                    # Terminal.frame reserves the second cell of a wide glyph.
                    assert line.replace('😀', '😀 ') in frame
                if suffix != 'txt':
                    segment('h', 'Глава')
                    segment('p', ':')
                    segment('n', 'ёж')
                    segment('m', '42')
                    segment('s', '"😀"')
                    segment('c', '# comment')
                else:
                    assert b'\x1b[38;2;' not in term.raw.rsplit(b'\x1b[2J', 1)[-1]
                if output and suffix == 'lm2':
                    Path(output, 'source.txt').write_bytes((frame.rstrip() + '\n').encode())
                do(ESC, '/demo/Right')
            frame = do(DOWN + F3, 'Reader ')
            assert 'call(42' in frame
            segment('f', 'call')
            do(ESC, '/demo/Right')
            do(DOWN + F3, 'c.sqrt(4)')
            segment('g', 'a')
            segment('o', '::')
            segment('d', 'c.sqrt')
            expanded = do(F3, 'c.sqrt(4)')
            assert '/demo/Right' not in expanded
            segment('d', 'c.sqrt')
            do(ESC, '/demo/Left')
            do(ESC, '/demo/Right')
            frame = do(DOWN + F3, 'head: 17')
            assert 'Reader ' not in frame and b'\x1b[38;2;' not in term.raw.rsplit(b'\x1b[2J', 1)[-1]
            do(ESC, '/demo/Right')
        finally:
            term.close()
    print('PASS: F3, BOM, CRLF, diagnostic, expansion, terminal colours and uncoloured fallback')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    run(Path(sys.argv[1]).resolve(), sys.argv[2] if len(sys.argv) > 2 else None)
