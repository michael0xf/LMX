#!/usr/bin/env python3
"""Refresh the combined guide from authored Haskell comparison pages.

The historical command name remains usable. Both LMX styles are retained;
shared bodies appear once. This command neither selects by size nor recounts
statistics. Source fragments and comparison pages remain canonical.
"""
from pathlib import Path
import json
import os
import re
import sys

PATTERNS = Path(__file__).resolve().parents[2] / 'patterns'
EXAMPLES = PATTERNS / '../comparision'
GROUP = EXAMPLES / 'haskell_comparision'
TARGET = PATTERNS / 'LMX_examples_and_analogies.ru.md'
MARKER = '## Дополнительные главы и пояснения к примерам LMX'

# Standalone comparison pages retain these notes. The combined guide states
# them once in its introduction, before the individual scenarios.
SHARED_NOTES = (
    'Все размеры пересчитаны по актуальным исходникам. Обе LMX-формы включают объявления и полные Throws. Пользовательские Haskell-зависимости учитываются в полной границе один раз; несовпадающие механизмы остаются явно отмеченными аналогиями.',
    'LMX всегда стартует с корня как L3 Thread без DATA и пользовательских аргументов. Именованные операции фикстуры выполняются после старта обычным механизмом вызовов; они не заменяют точку запуска программы.',
)


def relative_links(text, source, destination):
    def move(match):
        link = match.group(2)
        if re.match(r'[a-zA-Z][a-zA-Z0-9+.-]*:', link) or link.startswith('#'):
            return match.group(0)
        path, sep, anchor = link.partition('#')
        target = (source / path).resolve()
        return match.group(1) + os.path.relpath(target, destination) + (sep + anchor if sep else '') + ')'
    return re.sub(r'(\]\()([^\s)]+)\)', move, text)


def main():
    if sys.argv[1:] not in ([], ['--guide-only']):
        raise SystemExit('usage: select_variants.py [--guide-only]')
    index = json.loads((GROUP / 'comparison_index.json').read_text())
    old = TARGET.read_text()
    if MARKER not in old:
        raise ValueError('Authored supplementary chapters must be retained')
    sys.path.insert(0, str(PATTERNS/'tools'))
    from guide_supplement import compose_guide
    expected = json.loads((EXAMPLES/'expected_results.json').read_text())
    header = '''# Примеры LMX и аналоги Haskell: две полные стилевые записи

Все 24 исходных сценария имеют отдельные Haskell-реализации и страницы сравнения в [haskell_comparision](../comparision/haskell_comparision/README.md). Сохранены обе LMX-формы одного договора; одинаковый минимальный текст показан один раз. Граница полной пары или ограниченной аналогии указана у каждого сценария.

LMX запускается с корня как L3 Thread без DATA и пользовательских аргументов. После запуска именованные операции примеров вызываются по обычным правилам. В Haskell отдельный Main служит для проверки примеров. [Профили запуска](../LMX_semantics.ru.md#source-entry-profiles).

Сравнение включает полный код: объявления, обработку отказов и необходимые вспомогательные функции. Общая зависимость учитывается один раз. Размеры приведены для опубликованных исходников; если механизмы языков позволяют показать только ограниченную аналогию, её граница объясняется рядом с примером и числовой победитель не выбирается.
'''
    parts = [header.rstrip()]
    for entry in index['entries']:
        page = EXAMPLES / entry['lmx_style_comparison']
        text = page.read_text().split('\n', 1)[1].strip()
        for note in SHARED_NOTES:
            text = text.replace(note + '\n\n', '')
        text = relative_links(text, page.parent, TARGET.parent)
        parts.append(f'<a id="{entry["id"].lower()}"></a>\n### {entry["id"]}. {entry["title"]}\n\n' + text)
    TARGET.write_text(compose_guide('\n\n'.join(parts), EXAMPLES, TARGET, expected['additional_fixtures']))
    print(json.dumps({'guide': str(TARGET.relative_to(PATTERNS)), 'scenarios': len(index['entries']),
                      'source_files_changed': False, 'metrics_recounted': False}))


if __name__ == '__main__':
    main()
