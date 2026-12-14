"""Conservative text migration for the 14 December LMX documentation repair.

This is an editing helper, not a language parser or an execution oracle. It
preserves quoted strings, exact names, comments and foreign-language fences.
Call migrate_lmx(code, published_fields={...}) on a complete LMX fragment.
Groups of two or more declarations stay grouped unless explicitly published.
Ambiguous legacy forms are reported instead of guessed. Review every diff.
"""
from __future__ import annotations

import re
from collections import defaultdict

BUILTINS = frozenset('int uint byte ubyte char wchar bool float double long ulong short ushort signed unsigned longlong ulonglong int8 uint8 int16 uint16 int32 uint32 int64 uint64 i8 u8 i16 u16 i32 u32 i64 u64 f32 f64 bigint size_t ssize_t ptrdiff_t intptr uintptr lmx void real decimal complex string'.split())
NAME = r'[A-Za-z_][A-Za-z_0-9]*'
TYPE = rf'(?:(?:\[[^\]\n]*\])|@(?:\([^\n()]*\))?)*(?:{NAME})?(?:\\{NAME})*'
# Never reinterpret a tail after a bracket/counter as a complete type head.
# Nested computed type forms that TYPE cannot read stay for explicit review.
HEAD = re.compile(rf'(?<![\w.:\\)\]])(?P<type>{TYPE}):(?!=|:)')


def _literal_end(source: str, start: int) -> int:
    quote = source[start]
    count = 1
    while start + count < len(source) and source[start + count] == quote:
        count += 1
    count = count if count >= 3 else 1
    end = start + count
    while end < len(source):
        if source[end] == '\\':
            end += 2
        elif source.startswith(quote * count, end):
            return end + count
        else:
            end += 1
    return len(source)


def masked(source: str) -> str:
    """Keep syntax offsets, replacing literals and comments with spaces."""
    out = list(source)
    i = 0
    while i < len(source):
        if source.startswith('{#', i):
            end = source.find('}', i + 2)
            end = len(source) if end < 0 else end + 1
        elif source[i] == '#':
            end = source.find('\n', i)
            end = len(source) if end < 0 else end
        elif source[i] in '\"\'`':
            quote = source[i]
            count = 1
            while i + count < len(source) and source[i + count] == quote:
                count += 1
            count = count if count >= 3 else 1
            closing = quote * count
            end = i + count
            while end < len(source):
                if source[end] == '\\':
                    end += 2
                elif source.startswith(closing, end):
                    end += count
                    break
                else:
                    end += 1
        else:
            i += 1
            continue
        for pos in range(i, min(end, len(source))):
            if out[pos] != '\n':
                out[pos] = ' '
        i = end
    return ''.join(out)


def is_type(head: str, type_names: set[str]) -> bool:
    return bool(head) and (head.startswith(('@', '[')) or head in BUILTINS or head in type_names)


def top_tokens(text: str):
    """Whitespace/comma separated items; bracketed expressions stay whole."""
    mask = masked(text)
    i = 0
    while i < len(text):
        if text[i].isspace():
            i += 1
            continue
        if text[i] == ',':
            yield ',', i, i + 1
            i += 1
            continue
        start = i
        stack = []
        while i < len(text):
            if text[i] in '\"\'`' and mask[i] == ' ':
                i = _literal_end(text, i)
                continue
            c = mask[i]
            if c in '([{':
                stack.append(c)
            elif c in ')]}' and stack:
                stack.pop()
            elif not stack and (text[i].isspace() or c == ','):
                break
            i += 1
        yield text[start:i], start, i


def declaration_items(rhs: str):
    """Return (name,value) pairs, or None for an ambiguous legacy form."""
    tokens = list(top_tokens(rhs.strip()))
    if not tokens:
        return []
    # Explicit commas establish complete declaration boundaries.
    commas = [at for at, t in enumerate(tokens) if t[0] == ',']
    if commas:
        chunks = re.split(r',', rhs) if not any(ch in masked(rhs) for ch in '([') else None
        if chunks is None:
            bounds = [0] + [tokens[at][2] for at in commas]
            ends = [tokens[at][1] for at in commas] + [len(rhs)]
            chunks = [rhs[a:b] for a, b in zip(bounds, ends)]
        out = []
        for chunk in chunks:
            part = declaration_items(chunk.strip())
            if part is None:
                return None
            out += part
        return out
    assign = [at for at, t in enumerate(tokens) if t[0] == ':=']
    if assign:
        first = assign[0]
        if first == 0 or any(not re.fullmatch(NAME, t[0]) for t in tokens[:first]):
            return None
        items = [(t[0], '') for t in tokens[:first-1]]
        starts = [first-1] + [at-1 for at in assign[1:]]
        for n, start in enumerate(starts):
            if not re.fullmatch(NAME, tokens[start][0]):
                return None
            stop = starts[n+1] if n+1 < len(starts) else len(tokens)
            value = rhs[tokens[start+1][2]:tokens[stop][1] if stop < len(tokens) else len(rhs)].strip()
            items.append((tokens[start][0], value))
        return items
    if all(re.fullmatch(NAME, t[0]) for t in tokens):
        return [(t[0], '') for t in tokens]
    if re.fullmatch(NAME, tokens[0][0]):
        # Old initializer form without :=; retain it as the initializer.
        return [(tokens[0][0], rhs[tokens[0][2]:].strip())]
    return None


def _end_of_declaration(source: str, start: int) -> int:
    # A declaration tail stops at the first physical newline. Masking the
    # complete file for every declaration made whole-tree editing quadratic.
    # No prefix context is read below; preserve absolute coordinates at return.
    origin = start
    newline = source.find('\n', start)
    source = source[start:newline + 1 if newline >= 0 else len(source)]
    mask = masked(source)
    stack = []
    i = 0
    while i < len(source):
        if source[i] in '\"\'`' and mask[i] == ' ':
            i = _literal_end(source, i)
            continue
        c = mask[i]
        if c == '\n' or (not stack and c in ');]}'):
            break
        if c in '([{':
            stack.append(c)
        elif c in ')]}' and stack:
            stack.pop()
        # A real line comment belongs to the line, not the initializer.
        if not stack and source[i] == '#' and mask[i] == ' ':
            break
        i += 1
    return origin + i


def _case_child_heads(source: str):
    protected = set()
    stack = []
    offset = 0
    for line in masked(source).splitlines(keepends=True):
        if not line.strip():
            offset += len(line)
            continue
        indent = len(line) - len(line.lstrip())
        while stack and stack[-1][0] >= indent:
            stack.pop()
        m = re.match(r'\s*([^\s:]+):(?!=|:)', line)
        if m:
            start = offset + m.start(1)
            if stack and stack[-1][1] == 'case':
                protected.add(start)
            if m[1] == 'case':
                child = HEAD.search(line, m.end())
                if child:
                    protected.add(offset + child.start())
            stack.append((indent, m[1]))
        offset += len(line)
    return protected


def _initializer(value: str):
    # Preserve the whole initializer when the declaration operator receives
    # high precedence. A single call/group/literal needs no extra parentheses.
    return '(' + value + ')' if len(list(top_tokens(value))) > 1 else value


def migrate_legacy_dereferences(source: str):
    """Translate operand-leading old backslash dereferences, before up/node.

    Use ONLY on the old source edition: in repaired text a leading backslash
    is lexical access. This function never interprets a typed @ path step as a
    dereference. It leaves exact-name operands to the review pass.
    """
    mask=masked(source)
    pattern=re.compile(r'(?<![\w@)\]\\`])(?P<prefix>\\+)(?=[A-Za-z_(])')
    changes=[]
    def group_end(at):
        stack=[mask[at]];at+=1
        while at<len(mask) and stack:
            if mask[at] in '([':stack.append(mask[at])
            elif mask[at] in ')]':stack.pop()
            at+=1
        return at
    def component(at):
        start=at
        while at<len(mask) and (mask[at].isalnum() or mask[at] in '_.@'):
            at+=1
        while at<len(mask) and mask[at] in '([':
            at=group_end(at)
            # A round occurrence selector or typed square may be followed by
            # the name belonging to that same step.
            while at<len(mask) and (mask[at].isalnum() or mask[at]=='_'):
                at+=1
        return at if at>start else start
    covered_until=0
    for m in pattern.finditer(mask):
        if m.start()<covered_until:continue
        # masked() hides exact identifiers/literals; their closing delimiter is
        # still a path operand boundary in the original source, not whitespace.
        if m.start() and source[m.start()-1] in '`"\'':
            continue
        start=m.end();end=component(start)
        if end==start:continue
        while end<len(mask) and mask[end]=='\\':
            step=end+1
            if step<len(mask) and mask[step]=='\\':
                break  # additional path dereferences require a separate review
            stop=component(step)
            if stop==step:break
            end=stop
        operand=source[start:end]
        if '\\' in operand:
            operand='('+operand+')'
        value=operand+'@'*len(m['prefix'])
        changes.append((m.start(),end,value));covered_until=end
    for start,end,value in reversed(changes):
        source=source[:start]+value+source[end:]
    return source


def migrate_address_paths(source: str, *, address_returns=False):
    """Keep an old address-of-whole-path explicit under the new precedence.

    This is a spelling migration for written @A\\b forms, not type inference.
    It preserves strings/comments/exact identifiers, @Type and the lexical @\\.
    Already parenthesized @(A\\b) is unchanged. Call/index groups are balanced.
    Typed heads and name :@Type paths are preserved. Bare return: @A\\B is
    ambiguous without DATA/CODE role analysis, so it is left for review unless
    address_returns=True is explicitly requested for known value-return CODE.
    """
    mask = masked(source)
    changes = []
    pattern = re.compile(r'(?<![\w@:\\)\]])@(?=[A-Za-z_`])')
    def group_end(at):
        stack = [mask[at]]
        at += 1
        while at < len(mask) and stack:
            if mask[at] in '([':
                stack.append(mask[at])
            elif mask[at] in ')]':
                stack.pop()
            at += 1
        return at
    def component(at):
        start = at
        if at < len(source) and source[at] == '`':
            at = _literal_end(source, at)
        else:
            while at < len(mask) and (mask[at].isalnum() or mask[at] in '_.'):
                at += 1
        while at < len(mask) and mask[at] in '([':
            at = group_end(at)
            while at < len(mask) and (mask[at].isalnum() or mask[at] == '_'):
                at += 1
        return at if at > start else start
    covered = -1
    for m in pattern.finditer(source):
        if mask[m.start()] != '@':
            continue
        if m.start() < covered:
            continue
        line_start = source.rfind('\n', 0, m.start()) + 1
        if not address_returns and re.search(r'\breturn:\s*$', source[line_start:m.start()]):
            continue
        start = m.end()
        end = component(start)
        path = False
        while end < len(mask) and mask[end] == '\\':
            stop = component(end + 1)
            if stop == end + 1:
                break
            path = True
            end = stop
        if path and not (end < len(mask) and mask[end] == ':'):
            operand = migrate_address_paths(source[start:end], address_returns=address_returns)
            changes.append((m.start(), end, '@(' + operand + ')'))
            covered = end
    for a, b, value in reversed(changes):
        source = source[:a] + value + source[b:]
    return source


def published_names_from_paths(source: str):
    """Candidate published names explicitly accessed through old type groups.

    This helper is deliberately separate from migrate_lmx: a caller can review
    or narrow its candidates when several unrelated fragments share one text.
    """
    mask = masked(source)
    names = set()
    for m in re.finditer(r'(?:\\|(?<![\w.])up\.)(?P<type>' + TYPE + r')\\(?P<name>' + NAME + r')', mask):
        if is_type(m['type'], set()):
            names.add(m['name'])
    names.update(re.findall(r'(?<![\w.])node\\(' + NAME + r')', mask))
    return names


def published_group_heads(source: str):
    """Find declaration heads used as graph storage, with lexical ownership.

    Pure data records and groups explicitly addressed through their owning
    structure are storage. A same-named formal in an unrelated method is not
    storage merely because another record exposes that field.
    """
    mask = masked(source)
    lines = mask.splitlines(keepends=True)
    stack = []
    entries = []
    children = defaultdict(list)
    offset = 0
    for line in lines:
        if not line.strip():
            offset += len(line)
            continue
        indent = len(line)-len(line.lstrip())
        while stack and stack[-1]['indent'] >= indent:
            stack.pop()
        m = re.match(r'\s*([^\s:]+):(?!=|:)', line)
        entry = {'offset': offset, 'indent': indent, 'parent': stack[-1] if stack else None,
                 'head': m[1] if m else None, 'head_start': offset+m.start(1) if m else None,
                 'line': line, 'raw': source[offset:offset+len(line)]}
        entries.append(entry)
        children[entry['parent']['head_start'] if entry['parent'] else None].append(entry)
        if m:
            stack.append(entry)
        offset += len(line)
    records=[]
    for e in entries:
        head=e['head']
        if not head or not is_type(head,set()) or (e['parent'] and e['parent']['head']=='case'):
            continue
        rhs=e['raw'].split(':',1)[1].strip()
        if rhs:
            items=declaration_items(rhs.split('#',1)[0].strip())
        else:
            items=[]
            for child in children[e['head_start']]:
                if child['head']:
                    items=[];break
                part=declaration_items(child['raw'].strip().split('#',1)[0])
                if not part:
                    items=[];break
                items+=part
        if items:
            records.append((e,head,{name for name,_ in items}))
    published=set()
    # A copied/merged model exposes the same declared graph fields through its
    # explicitly created local alias. Do not infer aliases from arbitrary calls.
    aliases = dict(re.findall(r'\b(' + NAME + r')\s+:@\s+\(?\s*merge\(\s*@(' + NAME + r')\b', mask))
    for e,head,names in records:
        parent=e['parent']
        siblings=children[parent['head_start'] if parent else None]
        if parent and siblings and all(s['head'] and (is_type(s['head'],set()) or s['head'] in {'const','immutable','independent','context'}) for s in siblings):
            published.add(e['head_start'])
    for e in entries:
        for m in re.finditer(r'(?<![\w.\\])(?:(?:up\.|\\)(?:\([0-9]+\))?(?P<type>'+TYPE+r')\\|node\\)(?P<name>'+NAME+r')',e['line']):
            current=e['parent']
            while current:
                found=[r for r in records if r[0]['parent'] is current and m['name'] in r[2] and (m['type'] is None or m['type']==r[1])]
                if found:
                    published.update(r[0]['head_start'] for r in found)
                    break
                current=current['parent']
        for m in re.finditer(r'(?P<owner>'+NAME+r')\\(?P<type>'+TYPE+r')\\(?P<name>'+NAME+r')',e['line']):
            if not is_type(m['type'],set()):
                continue
            for decl,head,names in records:
                if decl['parent'] and decl['parent']['head']==aliases.get(m['owner'], m['owner']) and head==m['type'] and m['name'] in names:
                    published.add(decl['head_start'])
    return published


def migrate_lmx(source: str, *, published_fields=(), published_heads=(), type_names=()):
    """Return (updated_source, review_notes); no filesystem side effects."""
    notes = []
    published = set(published_fields)
    public_heads = set(published_heads)
    public_lines = {source.count('\n',0,pos) for pos in public_heads}
    types = set(type_names)
    # Descriptor variables that may appear in a later declaration head.
    for match in re.finditer(r'\blmx\s*:\s*([^\n]+)', masked(source)):
        items = declaration_items(match[1])
        if items:
            types.update(name for name, _ in items)
    types.update(re.findall(rf'\b({NAME})\s+:lmx\b', masked(source)))
    converted = defaultdict(set)
    public_converted = defaultdict(set)
    remaining = defaultdict(set)
    text = source
    case_heads = _case_child_heads(source)
    matches = [m for m in HEAD.finditer(masked(source)) if is_type(m['type'], types) and m.start() not in case_heads]
    for m in reversed(matches):
        typ = m['type']
        start, end = m.start(), m.end()
        # Type branch headers and vertical groups are handled separately.
        stop = _end_of_declaration(text, end)
        rhs = text[end:stop].strip()
        if not rhs:
            continue
        # Do not swallow a following colon-headed item in an inline group.
        if any((h := HEAD.match(masked(token))) and is_type(h['type'], types) for token, _, _ in top_tokens(rhs)):
            notes.append('review inline declaration with another head: ' + text[start:stop])
            continue
        items = declaration_items(rhs)
        if not items:
            notes.append('review declaration: ' + text[start:stop])
            continue
        if len(items) > 1 and m.start() not in public_heads and not all(name in published for name, _ in items):
            remaining[typ].update(name for name, _ in items)
            continue
        repl = ', '.join(name + ' :' + typ + (' ' + _initializer(value) if value else '') for name, value in items)
        # Keep spacing before the comment or enclosing item.
        if stop < len(text) and text[stop] == '#':
            repl += ' '
        text = text[:start] + repl + text[stop:]
        converted[typ].update(name for name, _ in items)
        if m.start() in public_heads or all(name in published for name,_ in items):
            public_converted[typ].update(name for name,_ in items)
    # A vertical declaration group may collapse only when its direct children
    # are declarations. Nested CODE and case branches are deliberately kept.
    vertical_case_lines = {text.count('\n', 0, pos) for pos in _case_child_heads(text)}
    lines = text.splitlines(keepends=True)
    i = len(lines)-1
    while i >= 0:
        line = lines[i]
        m = re.fullmatch(rf'(?P<indent>[ \t]*)(?P<type>{TYPE}):[ \t]*(?:\n)?', line)
        if not m or not is_type(m['type'], types) or i in vertical_case_lines:
            i -= 1
            continue
        indent = len(m['indent'].expandtabs(4))
        end = i+1
        while end < len(lines) and (not lines[end].strip() or len(lines[end])-len(lines[end].lstrip()) > indent):
            end += 1
        body = [(k, lines[k].strip()) for k in range(i+1,end) if lines[k].strip() and not lines[k].lstrip().startswith('#')]
        items = []
        for _, raw in body:
            if '#' in raw or re.search(r'(?<!:):(?![=])', masked(raw)):
                items=[]
                break
            part=declaration_items(raw)
            if not part:
                items=[]
                break
            items += part
        typ=m['type']
        if items and (len(items)==1 or i in public_lines or all(name in published for name,_ in items)) and len(body)==len([l for l in lines[i+1:end] if l.strip()]):
            newline='\n' if line.endswith('\n') else ''
            replacement=[m['indent']+name+' :'+typ+(' '+_initializer(value) if value else '')+newline for name,value in items]
            trailing=[]
            while end-1 > i and not lines[end-1].strip():
                trailing.insert(0,lines[end-1]);end-=1
            lines[i:end]=replacement
            converted[typ].update(name for name,_ in items)
            if i in public_lines or all(name in published for name,_ in items):
                public_converted[typ].update(name for name,_ in items)
        elif items:
            remaining[typ].update(name for name,_ in items)
        i -= 1
    text=''.join(lines)
    # Operate on actual syntax only: strings can contain generated LMX and are
    # a separate review obligation, never silently rewritten as user text.
    mask=masked(text)
    changes=[]
    for m in re.finditer(r'(?<![\w.])(?:up\.|node\\)',mask):
        changes.append((m.start(),m.end(),'\\'))
    for a,b,repl in reversed(changes):
        text=text[:a]+repl+text[b:]
    for typ,names in converted.items():
        safe=(names-remaining[typ]) | public_converted[typ]
        if not safe:
            continue
        mask=masked(text)
        pattern=re.compile(r'\\(?:\([0-9]+\))?'+re.escape(typ)+r'\\(?P<name>'+ '|'.join(map(re.escape,sorted(safe,key=len,reverse=True))) + r')(?![A-Za-z_0-9])')
        for m in reversed(list(pattern.finditer(mask))):
            text=text[:m.start()]+'\\'+m['name']+text[m.end():]
    # In the old graph, S\\@\\p can select a field in a grouped @ declaration.
    # It is not a generic dereference marker. Only the proven converted-field
    # rule above may remove this type-group step. Old backslash dereferences
    # require a semantic review and must not be confused with the new lexical
    # leading backslash.
    return text, notes


def migrate_markdown(text: str, *, published_fields=(), type_names=()):
    """Migrate only explicitly tagged LMX code fences; leave other languages."""
    notes=[]
    pattern=re.compile(r'(?m)^(?P<fence>`{3,}|~{3,})(?P<lang>lmx|lm2|lm3)[ \t]*\n(?P<code>[\s\S]*?)^(?P=fence)[ \t]*$')
    def repl(m):
        code, found=migrate_lmx(m['code'],published_fields=published_fields,type_names=type_names)
        notes.extend(found)
        return m['fence']+m['lang']+'\n'+code+m['fence']
    return pattern.sub(repl,text),notes
