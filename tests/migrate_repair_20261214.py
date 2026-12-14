#!/usr/bin/env python3
"""Source migration helpers for the 14 December repair.

This edits source; it is neither a parser nor an oracle for graph/runtime
results. Run it on the old edition exactly once. Embedded strings are changed
only when their caller explicitly identifies them as LMX source.
"""
from __future__ import annotations

import ast
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools/astra_mcp'))
import documentation_migration as dm


def syntax_replace(source, pattern, replacement):
    mask = dm.masked(source)
    for m in reversed(list(re.finditer(pattern, mask))):
        value = replacement(m) if callable(replacement) else m.expand(replacement)
        source = source[:m.start()] + value + source[m.end():]
    return source


def migrate_source(source, *, published_fields=(), address_returns=False):
    """Migrate an old complete source, retaining intentional whitespace cases.

    The return is (new_source, review_notes). A leading backslash in this input
    has the *old* dereference meaning. Do not call on already repaired source.
    """
    source = migrate_extended_declarations(source)
    source = dm.migrate_legacy_dereferences(source)
    source, notes = dm.migrate_lmx(
        source, published_fields=published_fields,
        published_heads=dm.published_group_heads(source))
    source = dm.migrate_address_paths(source, address_returns=address_returns)
    source = syntax_replace(source, r'\bdynamic(?=:(?!=))', 'context')
    source = syntax_replace(source, r'\b(?:sys[\\.]typeof|typeof)(?=\s*\()', 'type')
    source = syntax_replace(source, r'\bsys\\(?=[A-Za-z_])', 'sys.')
    # An occurrence prefix is distinct from an array TYPE field in a path.
    # Concrete declaration TYPE steps such as \\[2]size_t\\shape stay intact.
    def occurrence(match):
        base = match['name']
        if base in dm.BUILTINS:
            return match[0]
        return '\\(' + match['index'] + ')' + base
    source = syntax_replace(source,
        r'\\\[(?P<index>[^\]\n]+)\](?P<name>[A-Za-z_][A-Za-z_0-9]*)', occurrence)
    return source, notes


def migrate_extended_declarations(source):
    """Single declarations with native or exact TYPE/name spellings.

    Keep the written TYPE unchanged. In particular, @c.X and computed prefix
    forms are not rewritten as value-level address expressions.
    """
    # Older L1 probes spelled a typed pointer input as @(char name), without
    # a declaration colon. This is not a current computed pointer depth.
    source = syntax_replace(
        source, r'@\((char|int|size_t|double|float)[ \t]+([A-Za-z_]\w*)\)',
        lambda match: match[2] + ' :@' + match[1])
    source = syntax_replace(
        source, r'(?<=return: )const: @\((char|int|size_t|double|float)\)',
        lambda match: 'const: @' + match[1])
    mask = dm.masked(source)
    protected = dm._case_child_heads(source)
    prefix = r'(?:(?:@(?:\([^()\n]*\))?)|(?:\[[^\]\n]*\]))*'
    bases = r'(?:c\.[A-Za-z_]\w*|`[^`\n]+`|\([^()\n]+\)|[A-Za-z_]\w*)?'
    pattern = re.compile(r'(?<![\w.:\\)\]])(?P<type>' + prefix + bases + r'):(?!=|:)')
    for match in reversed(list(pattern.finditer(source))):
        typ = match['type']
        if not typ or match.start() in protected:
            continue
        if mask[match.start()] == ' ' and source[match.start()] != '`':
            continue
        if not (typ.startswith(('@', '[', 'c.')) or typ in dm.BUILTINS):
            continue
        if typ.startswith('c.'):
            native = typ[2:]
            if not (native[:1].isupper() or native.startswith('_')
                    or native in dm.BUILTINS or native.endswith(('_t', '_fn'))):
                continue  # c.free: value is a call, not a declaration.
        stop = dm._end_of_declaration(source, match.end())
        rhs = source[match.end():stop].strip()
        if not rhs:
            continue
        exact = re.match(r'(`[^`\n]+`)(?:\s+(.*))?$', rhs)
        if exact:
            name = exact[1]
            value = (exact[2] or '').strip()
            if value.startswith(':='):
                value = value[2:].strip()
            # Multiple exact inputs are an ordinary grouped declaration.
            if value.startswith('`'):
                continue
            items = [(name, value)]
        elif '.' in typ or '`' in typ or '(' in typ:
            items = dm.declaration_items(rhs)
        else:
            continue
        if not items or len(items) != 1:
            continue
        name, value = items[0]
        replacement = name + ' :' + typ + (' ' + dm._initializer(value) if value else '')
        if stop < len(source) and source[stop] == '#':
            replacement += ' '
        source = source[:match.start()] + replacement + source[stop:]
    return source


def migrate_source_literals(source, accepts, *, transform=migrate_source):
    """Rewrite explicitly selected quoted LMX inputs.

    accepts(prefix, decoded, span) receives the text before a quote, its decoded
    value, and (start,end). It must identify an actual LMX source input (for
    example a parser fixture parameter), not ordinary display text or C code.
    Quoted names, character literals and comments are never selected. The
    caller remains responsible for semantic expected-output changes.
    """
    changes, notes = [], []
    i = 0
    while i < len(source):
        if source.startswith('{#', i):
            stop = source.find('}', i + 2)
            i = len(source) if stop < 0 else stop + 1
            continue
        if source[i] == '#':
            stop = source.find('\n', i)
            i = len(source) if stop < 0 else stop
            continue
        if source[i] not in '\"\'`':
            i += 1
            continue
        end = dm._literal_end(source, i)
        token = source[i:end]
        quote = source[i]
        run = len(token) - len(token.lstrip(quote))
        if quote != '\"' or run != 1:
            i = end
            continue
        try:
            value = ast.literal_eval(token)
        except (SyntaxError, ValueError):
            i = end
            continue
        if isinstance(value, str) and accepts(source[:i], value, (i, end)):
            updated, found = transform(value)
            notes.extend(found)
            if updated != value:
                changes.append((i, end, json.dumps(updated, ensure_ascii=False)))
        i = end
    for a, b, value in reversed(changes):
        source = source[:a] + value + source[b:]
    return source, notes


def migration_features(source):
    """Evidence for review, never a validity verdict."""
    text = dm.masked(source)
    expressions = {
        'declaration': r'(?m)^\s*(?:int|uint|size_t|double|float|char|lmx|@|\[\]char):',
        'old_scope': r'(?<!\w)(?:node\\|up\.)',
        'old_dynamic_modifier': r'\bdynamic(?=:(?!=))',
        'old_typeof': r'\b(?:sys[\\.]typeof|typeof)\s*\(',
        'old_priority_template': r'\b(?:operatorPriority|PRIORITY)\b',
        'path_type_step': r'\\(?:@|\[[^\]]*\]|int|size_t|double|char)[^\n ]*\\',
        'unspaced_binary': r'(?<=[A-Za-z0-9_)\]])(?:\+|\*|:=|=|!=|<=|>=|&&|\|\|)(?=[A-Za-z0-9_(])',
    }
    return {key: len(list(re.finditer(pattern, text)))
            for key, pattern in expressions.items()
            if re.search(pattern, text)}
