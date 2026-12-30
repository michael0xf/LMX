# TEMPORARY — временная обвязка для проверки черновика Mix.
"""One data profile for all providers. Only the LMX Reader parses the document."""
from collections import defaultdict
import ast
import json
from pathlib import Path

DRAFT = Path(__file__).resolve().parents[2] / "lmx_commander"


FUNCTION_KEYS = tuple('F' + suffix for suffix in '123456789αβγ')
# Numeric names come from physical keys and older documents.
_KEY_NAMES = {f'F{i}': name for i, name in enumerate(FUNCTION_KEYS, 1)}
_KEY_NAMES.update({name.upper(): name for name in FUNCTION_KEYS})


def canonical_key(key):
    return _KEY_NAMES.get(key.upper(), key)


def literal(text):
    # The plain-text provider must not insert active Mix markup. Escape only
    # the two reserved characters of this spelling profile, in this order.
    return json.dumps(str(text).replace('%', '%25').replace('{', '%7B'), ensure_ascii=False)


def document(page):
    out = ['document:', '    title: ' + literal(page.title),
           '    revision: ' + literal(page.revision)]
    if page.folder is not None:
        out.append('    location: ' + literal(page.folder))
    for slot, item in enumerate(page.items):
        out.extend(['    item:', '        key: ' + literal(item.key),
                    '        caption: ' + literal(item.caption)])
        for key, value in [('ink', item.ink), ('detail', item.detail), ('action', item.action),
                           ('selectable', 'yes' if item.selectable else '')]:
            if value:
                out.append('        ' + key + ': ' + literal(value))
        out.append('        payload:')
        data = item.payload
        if isinstance(data, Path):
            out.append('            path: ' + literal(data))
        elif isinstance(data, str):
            out.append('            command: ' + literal(data))
        elif item.action == 'quote':
            out.append('            line: ' + literal(data[0]))
        else:
            # A local action may need an opaque value. Its handle is scoped
            # to this publication. It is never accepted from external text.
            out.append('            local: ' + literal(slot))
    return ('\n'.join(out) + '\n').encode()


def decode(engine, raw):
    children = defaultdict(list)
    for ident, parent, index, kind, _, ref, name, _, value in engine.read(raw):
        if ref or index != len(children[parent]):
            raise ValueError('unordered document')
        children[parent].append((ident, kind, name, value))

    def fields(parent, depth=0):
        result = {}
        if depth > 32:
            raise ValueError('invalid document depth')
        for i, kind, name, _ in children[parent]:
            if kind != 'frame' or not name or not children[i]:
                raise ValueError('expected a document field')
            if len(children[i]) == 1 and children[i][0][1] == 'literal':
                value = ast.literal_eval(children[i][0][3])
                if not isinstance(value, str):
                    raise ValueError('string expected')
                value = value.replace('%7B', '{').replace('%25', '%')
            else:
                value = fields(i, depth + 1)
            if name == 'item':
                result.setdefault('item', []).append(value)
            elif name in result:
                raise ValueError('duplicate scalar')
            else:
                result[name] = value
        return result

    tree = fields(0)
    if list(tree) != ['document']:
        raise ValueError('one document required')
    return tree['document']


def publish(engine, provider):
    """Bind actions on the owner's side. Discard the provider's row objects."""
    from manager import Item, Page
    raw = document(provider)
    data = decode(engine, raw)
    items = []
    for row in data.get('item', []):
        action = row.get('action', '')
        payload = row['payload']
        if 'path' in payload:
            value = Path(payload['path'])
        elif 'line' in payload:
            value = (int(payload['line']), row['caption'])
        elif 'command' in payload:
            value = payload['command']
        else:
            value = provider.items[int(payload['local'])].payload
        items.append(Item(row['key'], row['caption'], value, action, row.get('detail', ''),
                          row.get('selectable') == 'yes', ink=row.get('ink', '')))
    folder = Path(data['location']) if 'location' in data else None
    return Page(data['title'], items, folder, revision=int(data['revision']),
                editor=provider.editor, menu=provider.menu, raw=raw, diagnostic=provider.diagnostic)


def external(engine, raw):
    """A data file has no right to bind a local action, provider or handle."""
    data = decode(engine, raw)
    page = from_data(engine, data)
    page.raw = raw
    return page


def buttons(row):
    return [(canonical_key(i['key']), i['caption']) for i in row['payload']['item']]


def from_data(engine, data, mount=None):
    from manager import Item, Page, Manager
    items = []
    for row in data.get('item', []):
        kind = row.get('kind', 'text')
        value = row.get('payload')
        if kind == 'workspace':
            value = mount(value) if mount else Manager.embedded(engine, value)
        elif kind == 'buttons':
            value = buttons(row)
        else:
            kind = 'text'
        items.append(Item(row['key'], row['caption'], value, '', row.get('detail', ''), kind=kind, target=row.get('target', '')))
    return Page(data['title'], items, source=data)
