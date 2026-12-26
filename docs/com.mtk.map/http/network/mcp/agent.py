"""MCP over stdio for an existing Mix client. Run python3 -I -B agent.py CLIENT."""
import json
import os
from pathlib import Path
import re
import secrets
import subprocess
import sys
from threading import Timer


VERSIONS = ('2025-11-25', '2025-06-18')
MAX_LINE = 512 * 1024
COUNT = dict(type='integer', minimum=0, maximum=2147483647)
PATH = dict(type='string', pattern=r'^[0-9]+(\.[0-9]+)*$', maxLength=8192,
            description='Dot-separated document path in the Mix tree, for example 0.2.')
SPAN = dict(beginByte=COUNT, endByte=COUNT)
CHANGE = dict(path=PATH, baseRevision=COUNT, **SPAN, text=dict(type='string'),
              requestId=dict(type='string', pattern='^[A-Za-z0-9_-]{1,32}$',
                             description='Use Wdesk_000000000001 with an independent stream per client (1-18 letters, digits, hyphens) and 12 increasing digits. Retry unchanged until answered. A larger number retires all smaller numbers. Never resubmit a retired write.'))


QUERY = dict(type='string', minLength=1, description='Literal UTF-8 text. Offsets are in bytes.')
STACK = dict(path=PATH, baseRevision=COUNT, requestId=CHANGE['requestId'])
REPLACE = dict(path=PATH, query=QUERY, baseRevision=COUNT, text=CHANGE['text'],
               requestId=CHANGE['requestId'], all=dict(type='boolean'))


def tool(name, description, fields, required=(), **constraints):
    schema = dict(type='object', properties=fields, required=list(required),
                  additionalProperties=False, **constraints)
    return dict(name=name, description=description, inputSchema=schema)


TOOLS = [
    tool('documents', 'List accessible named documents and active anonymous documents. Optional path selects a mounted owner.',
         dict(path=PATH)),
    tool('fragment', 'Read a UTF-8 byte range [beginByte,endByte) or text around a participant’s caret. '
         'Returns exact offsets, revision and byte length. The agent’s caret becomes visible.',
         dict(path=PATH, **SPAN, atByte=COUNT, around=dict(type='string', minLength=1),
              radius=dict(COUNT, maximum=4096)), ['path'],
         oneOf=[dict(required=list(SPAN)), dict(required=['around', 'radius']),
                dict(required=['atByte', 'radius'])]),
    tool('find', 'Find literal text anywhere in a document. Forward from fromByte or backward before it, '
         'wrapping at either end. Use endByte for next and beginByte with backward=true for previous.',
         dict(path=PATH, query=QUERY, fromByte=COUNT, backward=dict(type='boolean')), ['path', 'query']),
    tool('replace', 'Replace one match (all=false, beginByte required) or all matches as one undoable edit. '
         'Use the revision returned by find. Inspect skipped for conflicts with later edits.',
         dict(REPLACE, beginByte=COUNT), REPLACE,
         oneOf=[dict(properties={'all': dict(const=False)}, required=['beginByte']),
                {'properties': {'all': dict(const=True)}, 'not': dict(required=['beginByte'])}]),
    tool('watch', 'Poll once for changes since a revision without transferring the document.',
         dict(path=PATH, since=COUNT), ['path', 'since']),
    tool('propose', 'Suggest a replacement of UTF-8 bytes [beginByte,endByte) for a human to review.',
         CHANGE, CHANGE),
    tool('patch', 'Immediately replace UTF-8 bytes [beginByte,endByte). Requires edit permission.',
         CHANGE, CHANGE),
    tool('undo', 'Undo only your latest change, including a whole replace-all. Requires edit permission.',
         STACK, STACK),
    tool('redo', 'Redo only your latest undone change. Requires edit permission.', STACK, STACK),
    tool('revisions', 'List revision metadata, newest first. Defaults: skip 0, limit 10.',
         dict(path=PATH, skip=COUNT, limit=dict(type='integer', minimum=1, maximum=100)), ['path']),
    tool('version', 'Read a past or current document revision without changing the live text.',
         dict(path=PATH, revision=COUNT, atByte=COUNT), ['path', 'revision']),
    tool('snapshot', 'Read the current tree or document. Large documents return a window around atByte.', dict(path=PATH, atByte=COUNT)),
]
BY_NAME = {item['name']: item['inputSchema'] for item in TOOLS}


def valid(name, args):
    schema = BY_NAME[name]
    if not isinstance(args, dict) or not set(schema['required']) <= args.keys():
        return False
    for key, value in args.items():
        spec = schema['properties'].get(key)
        if not spec:
            return False
        if spec['type'] == 'boolean':
            if type(value) is not bool:
                return False
        elif spec['type'] == 'integer':
            if type(value) is not int or not spec['minimum'] <= value <= spec['maximum']:
                return False
        elif (not isinstance(value, str) or '\0' in value or
              not spec.get('minLength', 0) <= len(value) <= spec.get('maxLength', MAX_LINE) or
              ('pattern' in spec and not re.fullmatch(spec['pattern'], value))):
            return False
    if name == 'fragment':
        return args.keys() - {'path'} in (SPAN.keys(), {'around', 'radius'}, {'atByte', 'radius'})
    if name == 'replace':
        return args['all'] != ('beginByte' in args)
    return True


def environment(source):
    # The adapter has no admin or panel mode. Never inherit the operator’s
    # token, keys, journal, shell or general environment into the tree client.
    ip = source.get('LMX_TREE_IP', '127.0.0.1')
    port = source.get('LMX_TREE_PORT', '')
    if not re.fullmatch('[0-9]{1,5}', port) or not 1 <= int(port) <= 65535:
        raise SystemExit('Set LMX_TREE_PORT to the owner port')
    env = dict(LMX_TREE_MODE='agent', LMX_TREE_IP=ip, LMX_TREE_PORT=port)
    if os.name == 'nt':
        env['SystemRoot'] = source['SystemRoot']
    if 'LMX_TREE_AGENT_CHANNEL' in source:
        channel = Path(source['LMX_TREE_AGENT_CHANNEL'])
        operator = source.get('LMX_TREE_CHANNEL')
        if not channel.is_absolute() or not channel.is_dir() or (operator and channel.samefile(operator)):
            raise SystemExit('Provide an independent absolute agent key directory')
        env['LMX_TREE_CHANNEL'] = str(channel)
    else:
        token = source.get('LMX_TREE_AGENT_TOKEN')
        if ('LMX_TREE_CHANNEL' in source or ip != '127.0.0.1' or
                source.get('LMX_WWM_LOCAL') != '1' or not token or
                token in (source.get('LMX_WWM_TOKEN'), source.get('LMX_TREE_TOKEN'))):
            raise SystemExit('Use LMX_TREE_AGENT_CHANNEL or a separate local LMX_TREE_AGENT_TOKEN')
        env.update(LMX_WWM_LOCAL='1', LMX_TREE_TOKEN=token)
    return env


def encode(data):
    return json.dumps(data, ensure_ascii=False, allow_nan=False, separators=(',', ':'), sort_keys=True).encode('utf-8')


class Client:
    def __init__(self, program, env):
        self.program, self.env = program, env
        self.stream = secrets.token_hex(8)
        self.sequence = 0
        self.child = None

    def close(self):
        if self.child:
            with self.child as child:
                child.kill()
            self.child = None

    def call(self, name, args):
        # A JSON-RPC id identifies a call on this connection. A write receipt
        # must survive a new connection, and uses the caller's requestId.
        fields = args.copy()
        self.sequence += 1
        ticket = fields.pop('requestId', None) or f'W{self.stream}_{self.sequence:012d}'
        data = encode(dict(id=ticket, op=name, **fields))
        if len(data) > 65536:
            return dict(ok=False, error='requestTooLarge')
        if self.child is None or self.child.poll() is not None:
            self.close()
            self.child = subprocess.Popen([self.program], env=self.env,
                                          stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        timer = Timer(60, self.child.kill)
        timer.start()
        try:
            self.child.stdin.write(data + b'\n')
            self.child.stdin.flush()
            result = json.loads(self.child.stdout.readline())
            if not isinstance(result, dict) or type(result.get('ok')) is not bool:
                raise ValueError
            return result
        except (OSError, ValueError):
            self.close()
            return dict(ok=False, error='outcomeUnknown' if name in ('patch', 'propose', 'replace', 'undo', 'redo') else 'offline')
        finally:
            timer.cancel()


def unique(pairs):
    obj = dict(pairs)
    if len(pairs) != len(obj):
        raise ValueError
    return obj


def serve(client, source, sink):
    state = 'new'

    def send(body):
        sink.write(encode(dict(jsonrpc='2.0', id=rid, **body)) + b'\n')
        sink.flush()

    def error(code, message):
        send(dict(error=dict(code=code, message=message)))

    while True:
        rid = None
        raw = source.readline(MAX_LINE + 1)
        if not raw:
            return
        if len(raw) > MAX_LINE:
            while raw and not raw.endswith(b'\n'):
                raw = source.readline(MAX_LINE + 1)
            error(-32700, 'Message too long')
            continue
        if not raw.endswith(b'\n'):
            return  # EOF in a partial frame must not publish a change.
        try:
            msg = json.loads(raw.decode('utf-8'), object_pairs_hook=unique)
            encode(msg)  # Reject nonfinite numbers and unpaired UTF-16 escapes.
        except (ValueError, RecursionError):
            error(-32700, 'Invalid JSON')
            continue
        if not isinstance(msg, dict) or msg.get('jsonrpc') != '2.0':
            error(-32600, 'Invalid request')
            continue
        method, params = msg.get('method'), msg.get('params', {})
        if 'id' not in msg:
            if state == 'starting' and method == 'notifications/initialized' and isinstance(params, dict):
                state = 'ready'
            continue
        if method is None and ('result' in msg or 'error' in msg):
            continue
        if (not isinstance(method, str) or type(msg['id']) not in (int, str)
                or 'error' in msg or 'result' in msg):
            error(-32600, 'Invalid request')
            continue
        rid = msg['id']
        if not isinstance(params, dict):
            error(-32602, 'Expected parameters object')
        elif method == 'ping':
            send(dict(result={}))
        elif method == 'initialize':
            version = params.get('protocolVersion')
            info = params.get('clientInfo')
            if (state != 'new' or not isinstance(version, str) or not isinstance(info, dict)
                    or not isinstance(info.get('name'), str) or not isinstance(info.get('version'), str)
                    or not isinstance(params.get('capabilities'), dict)):
                error(-32602, 'Invalid initialization')
                continue
            state = 'starting'
            send(dict(result=dict(protocolVersion=version if version in VERSIONS else VERSIONS[0],
                                  serverInfo=dict(name='mix-documents', version='1.0'),
                                  capabilities=dict(tools={}))))
        elif state != 'ready':
            error(-32002, 'Initialize the session first')
        elif method == 'tools/list':
            if params.get('cursor') is not None:
                error(-32602, 'No more tools')
            else:
                send(dict(result=dict(tools=TOOLS)))
        elif method == 'tools/call':
            name, args = params.get('name'), params.get('arguments', {})
            if not isinstance(name, str) or name not in BY_NAME or not valid(name, args):
                error(-32602, 'Unknown tool or invalid arguments')
                continue
            result = client.call(name, args)
            send(dict(result=dict(content=[dict(type='text', text=encode(result).decode())],
                                  structuredContent=result, isError=not result['ok'])))
        else:
            error(-32601, 'Method not found')


if __name__ == '__main__':
    if len(sys.argv) != 2 or not Path(sys.argv[1]).is_file():
        raise SystemExit(__doc__)
    client = Client(Path(sys.argv[1]).resolve(), environment(os.environ))
    try:
        serve(client, sys.stdin.buffer, sys.stdout.buffer)
    finally:
        client.close()
