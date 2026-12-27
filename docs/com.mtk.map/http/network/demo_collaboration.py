"""Два Commander и текстовый агент на Windows. Нужен Python 3.8+.

    На Linux используйте demo_collaboration.sh TOOL COMMANDER TREE.
    py -3 -B demo_collaboration.py C:\\mix\\window\\lmx_commander.exe C:\\mix\\tree\\lmx.exe

COMMANDER и TREE — пути к готовым программам вместе с их обычными библиотеками.
На Windows рядом с папкой tree нужна client с lmx.exe. Консольные Commander
получают отдельные консоли.

В каждом Commander нажмите Alt+N и F4. В исходной консоли введите docs,
затем read и offer 5. В редакторе F7 принимает предложение, F8 отклоняет.
Вместо этих команд можно отправить одну строку JSON, например
    {"op":"watch","path":"0","since":0}
Ключ владельца root позволяет менять права bob и agent через F9.

Закройте редакторы по Esc и F10, затем введите quit в исходной консоли.
Сервер доступен только на 127.0.0.1. Документ и ключи живут один сеанс.
"""
from contextlib import ExitStack
import json
import os
from pathlib import Path
import secrets
import subprocess
import sys
from tempfile import TemporaryDirectory
from threading import Timer


IP = '127.0.0.1'


def start(stack, program, folder, env, **options):
    child = stack.enter_context(subprocess.Popen([program], cwd=folder, env=env, **options))
    stack.callback(child.kill)
    return child


def line(child):
    timer = Timer(45, child.kill)
    timer.start()
    try:
        data = child.stdout.readline()
        if not data:
            raise SystemExit(f'{child.args[0]} stopped or did not respond in 45 seconds')
        return data
    finally:
        timer.cancel()


def editor(stack, commander, folder, env):
    folder.mkdir()
    (folder / 'Left').mkdir()
    (folder / 'Right').mkdir()
    (folder / 'Left' / (folder.name + '.txt')).touch()
    env.update(LMX_LEFT='Left', LMX_RIGHT='Right', HOME=str(folder))
    flags = 0 if commander.with_name('SDL3.dll').exists() else subprocess.CREATE_NEW_CONSOLE
    start(stack, commander, folder, env, creationflags=flags)


def prompt(agent):
    serial = 0

    def request(**command):
        nonlocal serial
        serial += 1
        command.setdefault('id', f'demo{serial}')
        agent.stdin.write(json.dumps(command, ensure_ascii=False).encode() + b'\n')
        agent.stdin.flush()
        return json.loads(line(agent))

    print('Both editors: Alt+N, F4. Agent: docs, read, offer 5, JSON or quit. F7 accept, F8 reject.')
    while True:
        cmd = input('agent> ').strip()
        if cmd == 'quit':
            return
        if cmd == 'docs':
            answer = request(op='documents')
        elif cmd == 'read' or cmd.startswith('offer '):
            answer = request(op='fragment', path='0', beginByte=0, endByte=9)
            if cmd != 'read' and answer.get('ok'):
                text = answer['text']
                digit = cmd[6:].strip()
                if not (len(text) == 9 and text.startswith('a :int ') and text[7].isdigit() and text[8:] == '\n'
                        and len(digit) == 1 and digit in '0123456789'):
                    print('offer expects one digit and a first line like "a :int 1". Use JSON for other edits.')
                    continue
                answer = request(op='propose', path='0', baseRevision=answer['revision'],
                                 beginByte=7, endByte=8, text=digit)
        else:
            try:
                command = json.loads(cmd)
                if not isinstance(command, dict) or 'op' not in command:
                    raise ValueError
            except ValueError:
                print('Enter docs, read, offer 5, a JSON object with an op, or quit.')
                continue
            answer = request(**command)
        print(json.dumps(answer, ensure_ascii=False), flush=True)


def demo(commander, tree):
    parent = tree.parent.parent if tree.parent.name.lower() == 'product' else tree.parent
    client = parent.parent / 'client' / 'lmx.exe'
    base = dict(LMX_WWM_LOCAL='1', SystemRoot=os.environ['SystemRoot'],
                PATH=str(Path(os.environ['SystemRoot']) / 'System32'))
    for exe in (tree, client, commander):
        if not exe.is_file():
            raise SystemExit(f'Missing executable: {exe}')
    with TemporaryDirectory(prefix='mix-') as temp, ExitStack() as stack:
        folder = Path(temp).resolve()
        base.update(TEMP=temp, TMP=temp)
        root, bob, agent = (secrets.token_hex(24) for _ in range(3))
        node = dict(base, LMX_TREE_MODE='node', LMX_WWM_TREE='1', LMX_WWM_SERVICE='root',
                    LMX_WWM_BIND=IP, LMX_WWM_PORT='0', LMX_WWM_TOKEN=root,
                    LMX_WWM_PEERS=f'bob={bob},agent={agent}', LMX_WWM_ROLES='bob=edit,agent=suggest')
        server = start(stack, tree, folder, node, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE)
        base.update(LMX_TREE_IP=IP, LMX_TREE_PORT=str(int(line(server))))
        init = dict(id='init', op='create', profile='lmx', pageBytes=32, text='a :int 1\nb :int 2')
        reply = subprocess.run([client], cwd=folder, env=dict(base, LMX_TREE_MODE='admin', LMX_TREE_TOKEN=root),
                               input=json.dumps(init).encode() + b'\n', stdout=subprocess.PIPE, check=True, timeout=45)
        created = json.loads(reply.stdout)
        if not created.get('ok') or created.get('path') != '0':
            raise SystemExit('Cannot create the demonstration document')
        for who, token in [('root', root), ('bob', bob)]:
            path = '/' + client.as_posix()
            editor(stack, commander, folder / who, dict(base, LMX_TREE_CLIENT=path, LMX_TREE_TOKEN=token))
        prompt(start(stack, client, folder, dict(base, LMX_TREE_MODE='agent', LMX_TREE_TOKEN=agent),
                     stdin=subprocess.PIPE, stdout=subprocess.PIPE))


if __name__ == '__main__':
    if os.name != 'nt':
        raise SystemExit('On Linux use demo_collaboration.sh TOOL COMMANDER TREE')
    if len(sys.argv) == 3:
        try:
            demo(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve())
        except (KeyboardInterrupt, EOFError):
            pass
    else:
        raise SystemExit(__doc__)
