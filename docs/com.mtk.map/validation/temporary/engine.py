# TEMPORARY — временная обвязка для проверки черновика Mix.
"""Local test adapter. The algorithms run in the generated LMX program."""
from pathlib import Path
import os
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))
from tools.lmx_dev import catalogue
from document import decode


class Engine:
    def __init__(self, folder):
        root = self.root = Path(folder).resolve()
        self.resources = []
        self.private = tempfile.TemporaryDirectory(prefix='map-read-')
        self.file = Path(self.private.name).resolve() / 'wire.lmx'
        if any(c.isspace() for c in str(self.file)):
            raise ValueError('use a TMPDIR with no spaces')
        self.process = subprocess.Popen([root / 'engine/lmx'], stdin=subprocess.PIPE,
                                        stdout=subprocess.PIPE, text=True, encoding='utf-8',
                                        env=dict(os.environ, HOME=self.private.name))

    def __enter__(self):
        return self

    def __exit__(self, *_):
        for obj in self.resources:
            obj.close()
        self.private.cleanup()
        self.process.stdin.close()
        self.process.stdout.close()
        if self.process.wait(timeout=10):
            raise RuntimeError('LMX engine stopped')

    def exchange(self, request):
        self.process.stdin.write(request + '\n')
        self.process.stdin.flush()
        line = self.process.stdout.readline()
        if not line:
            raise RuntimeError('no response from LMX')
        return line.split()

    def run(self, cmd, *args):
        if cmd in (10, 16) or not 2 <= cmd <= 26 or len(args) > 5 or any(abs(n) > 500_000_000 for n in args):
            raise ValueError('out of range for the small terminal harness')
        fields = [cmd, *args, *([0] * (5 - len(args)))]
        return tuple(map(int, self.exchange(' '.join(str(int(n)) for n in fields))))

    def pair(self, a, b):
        # The transport's length limit has no bearing on Mix address widths.
        for p in (a, b):
            if not p or len(p) > 8192 or not p.isascii() or any(c.isspace() or c == '\0' for c in p):
                raise ValueError('address token')
        result = self.exchange('1 ' + a + ' ' + b)
        if result == ['invalid']:
            raise ValueError('address spelling')
        p, q, covers, order = result
        return p, q, int(covers), int(order)

    def canonical(self, text):
        return self.pair(text, text)[0]

    def owner(self, path, table):
        # Longest complete prefix. Reject duplicates even with different padding.
        best = -1
        chosen = None
        known = set()
        for candidate, owner in table:
            key, _, covers, _ = self.pair(candidate, path)
            if key in known:
                raise ValueError('ambiguous binding')
            known.add(key)
            if covers and len(key) > best:
                best, chosen = len(key), owner
        return chosen

    def neighbour(self, path, occupied, step):
        if step not in (-1, 1):
            raise ValueError('one neighbour at a time')
        best = None
        for other in occupied:
            value, _, _, side = self.pair(other, path)
            if side == step and (best is None or self.pair(best, value)[3] == step):
                best = value
        return best

    def syntax(self, text):
        # One role per original byte, returned by the L2 scanner. Convert to
        # Unicode indices once, before the list is split or scrolled.
        source = text.encode('utf-8')
        if not source:
            return (0, 0, 0), ''
        if len(source) > 1024 * 1024 or b'\0' in source:
            raise ValueError('source size or NUL')
        self.file.write_bytes(source)
        status = tuple(map(int, self.exchange('29 ' + str(self.file))))
        ink = self.file.read_bytes()
        if len(ink) != len(source) or len(status) != 3:
            raise ValueError('incomplete role map')
        return status, ''.join(chr(role) for byte, role in zip(source, ink) if byte & 192 != 128)

    def read(self, raw):
        self.file.write_bytes(raw)
        self.process.stdin.write('10 ' + str(self.file) + '\n')
        self.process.stdin.flush()
        data = []
        for line in self.process.stdout:
            if line == '.\n':
                break
            data.append(line)
        else:
            raise RuntimeError('Reader stopped')
        rows = catalogue.parse(''.join(data), 1)[0]
        if rows['code'] or rows['diag']:
            raise ValueError(str(rows['diag'][:1]))
        return rows['nodes']

    def tools(self, raw, entries):
        # The owner supplies the same bytes as for the displayed list. Pair
        # the native action codes with stable keys, independent of row order.
        self.file.write_bytes(raw)
        actions = tuple(map(int, self.exchange('30 ' + str(self.file))))
        kinds = ('', 'menu', 'calculate', 'audio', 'note', 'archive')
        if len(actions) != len(entries) or len({key for key, _ in entries}) != len(entries):
            raise ValueError('Некорректная привязка Tools')
        # Native-only menu items may omit action. A supplied action still
        # has to be recognised by MixaTools, even outside the Canvas subset.
        if 0 in actions:
            menu = next(row for row in decode(self, raw)['item'] if row['key'] == 'APPS')
            if any(i == 0 and 'action' in row for i, row in zip(actions, menu['payload']['item'])):
                raise ValueError('Некорректная привязка Tools')
        return {key: kinds[i] for (key, _), i in zip(entries, actions) if 0 < i < len(kinds)}

    def legacy(self, operation, value='', slot=0):
        if slot not in (0, 1):
            raise ValueError('invalid panel')
        # Private local bridge, no command interpreter. The native kit owns
        # selected/excepted paths and the reverse index across every UI turn.
        text = str(value)
        if operation == 8:
            if len(text.encode()) >= 4096 or any(c in text for c in '\n\r\0'):
                raise ValueError('Введите одну строку LMX')
        elif len(text.encode()) >= 1024 or any(c in text for c in '\n\r\0\\'):
            raise ValueError('Путь не поддерживается ноябрьским файловым портом')
        self.file.write_bytes(text.encode())
        request = f'16 {operation + 10 * slot} {self.file}'
        if operation != 7:
            fields = self.exchange(request)
            if operation == 8:
                if fields[0] != '0':
                    raise ValueError('Ошибка выражения LMX')
                return fields[1]
            return int(fields[0])
        self.process.stdin.write(request + '\n')
        self.process.stdin.flush()
        selected, exceptions = [], []
        for line in self.process.stdout:
            if line == '.\n':
                return tuple(selected), tuple(exceptions)
            if line.startswith('+'):
                selected.append(Path(line[1:-1]))
            elif line.startswith('-'):
                excluded = Path(line[1:-1])
            elif line.startswith('='):
                exceptions.append((excluded, Path(line[1:-1])))
            else:
                raise RuntimeError('selection port')
        raise RuntimeError('selection owner stopped')
