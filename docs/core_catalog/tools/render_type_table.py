#!/usr/bin/env python3
"""Render the bilingual type catalogue from its ordinary LMX settings.

The two public pages are generated completely. In the canonical model guides,
only the marked type catalogue is generated; the existing conversion and
ownership chapters remain hand-written.
"""
from __future__ import annotations

import argparse
from pathlib import Path
import re
import sys

from native_type_table import read_table


ROOT = Path(__file__).resolve().parents[3]
TABLE = ROOT / 'docs/core_catalog/types/type_table.lmx'
BEGIN = '<!-- BEGIN SHARED TYPE TABLE -->'
END = '<!-- END SHARED TYPE TABLE -->'
GITHUB = 'https://github.com/michael0xf/LMX/blob/main/'


def code(value):
    return '`' + str(value).replace('|', r'\|').replace('`', '&#96;') + '`'


def source_link(path, label=None):
    return '[' + (label or Path(path).name) + '](' + GITHUB + path + ')'


def relative_link(target, output):
    import os
    return Path(os.path.relpath(ROOT / target, output.parent)).as_posix()


def text(lang, en, ru):
    return en if lang == 'en' else ru


def russian_description(value):
    """Use Russian prose for display while keeping type identifiers unchanged."""
    replacements = (
        ('Native-указатель callback', 'Нативный указатель на функцию обратного вызова'),
        ('Native-запись', 'Нативная запись'),
        ('Native-тип', 'Нативный тип'),
        ('Native арифметический', 'Нативный арифметический'),
        ('native-указатель', 'нативный указатель'),
        ('native-тип', 'нативный тип'),
        ('native-целый', 'нативный целый'),
        ('native-состояние', 'нативное состояние'),
        ('Native-состояние', 'Нативное состояние'),
        ('native-диапазоном', 'нативным диапазоном'),
        ('native layout', 'нативное размещение'),
        ('native long double', 'нативного long double'),
        ('native указатель', 'нативный указатель'),
        ('точный native', 'точный нативный'),
        ('Точный native', 'Точный нативный'),
        ('Точное native', 'Точное нативное'),
        ('Native C', 'Нативные C-типы'),
        ('native bool', 'нативный bool'),
        ('остаются native', 'сохраняют нативное представление'),
        ('выбранного header', 'выбранного заголовка'),
        ('socket header', 'заголовка сокетов'),
        ('из header', 'из заголовка'),
        ('C signal handler', 'обработчика сигналов C'),
        ('calling convention', 'соглашение вызова'),
        ('возможный LMX trampoline', 'возможный переходник вызова LMX'),
        ('function pointer', 'указатель на функцию'),
        ('C complex-значение', 'комплексное значение C'),
        ('floating-point исключений', 'исключений арифметики с плавающей точкой'),
        ('floating point', 'арифметики с плавающей точкой'),
        ('без padding', 'без добавочных разрядов'),
        ('квант и quantum', 'десятичный квант'),
        ('и quantum', 'и десятичным квантом'),
        ('clone и уничтожение', 'копирование и уничтожение'),
        ('указанный provider', 'указанная реализация'),
        ('Native-специализация', 'Нативная специализация'),
        ('native-специализация', 'нативная специализация'),
        ('default promotions C', 'стандартные повышения типов C'),
    )
    for before, after in replacements:
        value = value.replace(before, after)
    return re.sub(r'\bqualifiers\b', 'квалификаторы', value)


def group(row):
    binding = row['binding']
    if binding == 'numeric_provider':
        return 'numeric-types'
    if binding == 'language_type':
        return 'language-types'
    if binding == 'bootstrap_scalar':
        return 'machine-types' if row['cSpellings'] else 'bootstrap-profiles'
    family = row['family']
    if family in ('native_array_parameter', 'pointer_to_array'):
        return 'native-arrays'
    if family in ('function_pointer', 'function_parameter'):
        return 'native-callbacks'
    if family == 'qualified_native_type':
        return 'compound-types'
    return 'native-standard-types'


GROUPS = (
    ('machine-types', 'Machine types', 'Машинные типы'),
    ('bootstrap-profiles', 'Existing dev profiles and aliases', 'Существующие профили и синонимы dev'),
    ('native-standard-types', 'Shared standard and platform types', 'Общие стандартные и платформенные типы'),
    ('language-types', 'Ordinary LMX values', 'Обычные значения LMX'),
    ('compound-types', 'Qualified native types', 'Нативные типы с квалификаторами'),
    ('native-arrays', 'Native arrays and pointers to arrays', 'Нативные массивы и указатели на массивы'),
    ('native-callbacks', 'Shared callback roles', 'Общие виды функций обратного вызова'),
    ('numeric-types', 'Library-backed numeric families', 'Числовые семейства с библиотечной реализацией'),
)


def binding_cell(row, lang):
    parts = []
    binding = row['binding']
    if binding == 'bootstrap_scalar':
        parts.append(text(lang, 'Dev C projection', 'C-проекция dev'))
    elif binding == 'native_alias':
        parts.append(text(lang, 'Native binding settings', 'Настройка нативной привязки'))
    elif binding == 'numeric_provider':
        parts.extend((code(row['component']), code(row['target'])))
    else:
        parts.append(text(lang, 'Language contract', 'Договор языка'))
    parts.append(source_link(row['source']))
    if row['header']:
        parts.append(', '.join(code(h) for h in row['header'].split('|')))
    if binding != 'numeric_provider':
        parts.append(code(row['availability']))
    if row.get('contractSources'):
        parts.append(text(lang, 'Role evidence: ', 'Основание для роли: ') +
                     ', '.join(source_link(path) for path in row['contractSources'].split('|')))
    return '; '.join(parts)


def render_catalog(table, lang, output):
    setting = relative_link('docs/core_catalog/types/type_table.lmx', output)
    type_refs = relative_link('docs/spec/TYPE_REFERENCES.md', output)
    l2 = relative_link(f'docs/spec/L2_spec_{lang}.md', output) + '#c-argument-types'
    numeric_guide = relative_link('docs/core_catalog/new_primitives/README.ru.md', output)
    abi = relative_link('docs/core_catalog/types/abi_types.lmx', output)
    rows = table.rows
    lines = [BEGIN, '<a id="type-registry"></a>', '',
             text(lang, '## Shared type catalogue', '## Каталог общих типов'), '',
             text(lang,
                  f'The editable [type_table.lmx]({setting}) defines the {len(rows)} names below, their exact C declarations, descriptions and implementation links. Adapter DATA and this reference read the same settings. The selected header and ABI remain authoritative for native size, alignment and calling convention.',
                  f'Редактируемая [type_table.lmx]({setting}) задаёт {len(rows)} приведённых ниже имён, точные C-объявления, описания и связи с реализацией. DATA адаптеров и этот справочник используют одни настройки. Размер, выравнивание и соглашение вызова нативного типа определяются выбранными заголовками и ABI.'), '',
             text(lang,
                  f'A complete type uses the ordinary [TypeRef contract]({type_refs}). The [L2 C boundary]({l2}) retains qualifiers, pointer depth, Array shape and the exact native source. Equal storage sizes do not establish type identity.',
                  f'Полный тип использует обычный [договор TypeRef]({type_refs}). [Граница L2 с C]({l2}) сохраняет квалификаторы, глубину указателя, форму массива и точное исходное объявление. Одинаковый размер хранения не устанавливает тождество типов.'), '',
             text(lang, '### Where a type is declared', '### Где объявлен тип'), '',
             text(lang, '| Kind | Declaration and use |', '| Вид | Объявление и применение |'),
             '| --- | --- |',
             text(lang,
                  f'| Shared type | A row in [type_table.lmx]({setting}), such as `uint`, `native_bool`, `const_char_ptr` or `va_list`. Plain pointers compose normally: `@int`, `@@char`, `@FILE`; `@` is the untyped native address. |',
                  f'| Общий тип | Строка [type_table.lmx]({setting}), например `uint`, `native_bool`, `const_char_ptr` или `va_list`. Простые указатели образуются обычным образом: `@int`, `@@char`, `@FILE`; `@` — нетипизированный нативный адрес. |'),
             text(lang,
                  '| Library type | A named ordinary descriptor beside the adapters of that library, for example `LIBSSH2_SESSION` or `SDL_CompareCallback`. Its fields retain the native declaration and defining header. The adapter generator resolves the name in its library scope; the corresponding TypeRef registration in the kernel is a separate integration contract. |',
                  '| Библиотечный тип | Именованное обычное описание рядом с адаптерами этой библиотеки, например `LIBSSH2_SESSION` или `SDL_CompareCallback`. Его поля сохраняют нативное объявление и определяющий заголовок. Имя разрешает генератор адаптеров в области библиотеки; регистрация соответствующего TypeRef в ядре — отдельный договор интеграции. |'),
             text(lang,
                  '| Numeric family | One common `bigint`, `decimal` or `real` description with a concrete provider, build target and operations. A library payload with a similar name requires its own admitted conversion. |',
                  '| Числовое семейство | Одно общее описание `bigint`, `decimal` или `real` с конкретной библиотекой, целью сборки и операциями. Похожее имя хранимого библиотечного значения требует собственного допущенного преобразования. |'), '',
             text(lang,
                  'For example, `@LIBSSH2_SESSION` addresses the opaque session described by ' + source_link('third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h', 'libssh2.h') +
                  '. `SDL_CompareCallback` already contains a function pointer and retains SDL\'s `SDLCALL` convention from ' + source_link('third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h', 'SDL_stdinc.h') +
                  '; an extra `@` would address a callback-pointer cell. An annotation such as `SDL_OUT_Z_CAP(maxlen)` supplies bounds information rather than another type.',
                  'Например, `@LIBSSH2_SESSION` адресует непрозрачную сессию, описанную в ' + source_link('third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h', 'libssh2.h') +
                  '. Тип `SDL_CompareCallback` уже содержит указатель на функцию и сохраняет SDL-соглашение `SDLCALL` из ' + source_link('third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h', 'SDL_stdinc.h') +
                  '; дополнительный `@` адресовал бы ячейку указателя на функцию. Аннотация вроде `SDL_OUT_Z_CAP(maxlen)` задаёт сведения о границах, а не ещё один тип.'), '',
             text(lang,
                  '**Integration status.** Dev scalar rows describe the current compiler profile. Native rows configure adapter generation and retain the declarations used for lowering. Their full TypeRef binding is the integration contract; the kernel registration and the admission status of each call are checked separately. The ordinary descriptors keep their graph representation. Numeric providers have tested C99 reference code, while integration with the current TypeRef runtime is marked `LMX_INTEGRATION_NOT_RUN`.',
                  '**Состояние интеграции.** Машинные строки dev описывают текущий профиль компилятора. Строки нативных типов задают настройки генератора адаптеров и сохраняют объявления для трансляции. Связь с полным TypeRef — проектируемый договор интеграции; регистрация в ядре и допуск каждого вызова проверяются отдельно. Обычные описания сохраняют своё представление в графе. Для числовых библиотек проверен код примера на C99; подключение к текущей среде исполнения с TypeRef отмечено `LMX_INTEGRATION_NOT_RUN`.'), '',
             text(lang, '**Sections:** ', '**Разделы:** ') + ' · '.join(
                 '[' + text(lang, en, ru) + '](#' + anchor + ')' for anchor, en, ru in GROUPS), '']
    for anchor, en, ru in GROUPS:
        selected = [(name, row) for name, row in rows.items() if group(row) == anchor]
        if not selected:
            continue
        lines += [f'<a id="{anchor}"></a>', '', '### ' + text(lang, en, ru) + f' ({len(selected)})', '']
        if anchor == 'bootstrap-profiles':
            lines += [text(lang,
                'These existing dev spellings retain their documented C projection. In particular, `bool` lowers to `int`, whereas the adapter name `native_bool` retains C `bool`; `ssize_t` lowers to `ptrdiff_t`, whereas `native_ssize_t` retains the actual POSIX typedef.',
                'Эти существующие имена dev сохраняют указанную C-проекцию. В частности, `bool` транслируется в `int`, а имя адаптера `native_bool` сохраняет C `bool`; `ssize_t` транслируется в `ptrdiff_t`, а `native_ssize_t` сохраняет фактический POSIX typedef.'), '']
        elif anchor == 'native-arrays':
            lines += [text(lang,
                'An array written as a C formal parameter adjusts only its outermost dimension to a pointer. These rows describe that native declaration; the language Array types `[]T` and `[N]T` retain their own descriptor and conversion contract.',
                'У массива, записанного как формальный параметр C, в указатель преобразуется только внешнее измерение. Эти строки описывают нативное объявление; массивы языка `[]T` и `[N]T` сохраняют собственный дескриптор и договор преобразования.'), '']
        elif anchor == 'native-callbacks':
            lines += [text(lang,
                'The shared names below describe roles confirmed by their source uses. A library-specific callback has its own descriptor beside that library\'s adapters, named after the native operation and parameter: for example, `sqlite3_set_authorizer_xAuth_callback` or `mbedtls_ssl_conf_dbg_f_dbg_callback`. Its complete C prototype remains in `cType`. Equal prototypes alone do not establish a shared callback contract.',
                'Общие имена ниже обозначают роли, подтверждённые использованием в исходниках. У библиотечной функции обратного вызова своё описание рядом с адаптерами библиотеки; имя образуется из нативной операции и параметра, например `sqlite3_set_authorizer_xAuth_callback` или `mbedtls_ssl_conf_dbg_f_dbg_callback`. Полный C-прототип хранится в `cType`. Совпадения прототипов недостаточно для общего договора функции обратного вызова.'), '', text(lang,
                'A named C callback typedef retains its original name and calling convention. A native callback pointer does not imply an implemented LMX trampoline. A function parameter declared with empty `()` retains its unspecified parameter list; it is not rewritten as a `(void)` prototype.',
                'Именованный C-тип функции обратного вызова сохраняет исходное имя и соглашение вызова. Переходник к вызываемому LMX требует собственной реализации. Параметр-функция с пустыми `()` сохраняет неуточнённый список параметров; он не превращается в прототип `(void)`.'), '']
        elif anchor == 'numeric-types':
            lines += [text(lang,
                f'The following bindings identify actual reference provider code and build targets. Precision, rounding, ownership and conversion remain explicit. The [integration guide]({numeric_guide}) records the former int-code reference ABI and the remaining TypeRef work; the kernel draft\'s internal `roots\\real` double slot is a separate implementation detail.',
                f'Следующие привязки указывают реальный код библиотечных реализаций и цели сборки. Точность, округление, владение и преобразования заданы явно. [Руководство интеграции]({numeric_guide}) описывает прежний ABI примера с целыми кодами типов и оставшуюся работу с TypeRef; внутренний double-слот `roots\\real` чернового ядра — отдельная деталь реализации.'), '']
        lines += [text(lang,
            '| LMX type | Exact native representation | Meaning and contract | Implementation and availability |',
            '| Тип LMX | Точное нативное представление | Смысл и договор | Реализация и доступность |'),
            '| --- | --- | --- | --- |']
        for name, row in selected:
            value = code(row['cType']) if row['cType'] else text(lang, 'Ordinary LMX value', 'Обычное значение LMX')
            description = (row['descriptionEn'] if lang == 'en' else russian_description(row['descriptionRu'])).replace('|', r'\|')
            lines.append(f'| <a id="type-{name}"></a>{code(row["lmxType"])} | {value} | {description} | {binding_cell(row, lang)} |')
        lines.append('')
        if anchor == 'numeric-types':
            for _, row in selected:
                operations = ', '.join(code(op) for op in row.get('operations', '').split('|') if op)
                context = row.get('context')
                lines.append('- ' + code(row['lmxType']) + ': ' + operations + '. ' +
                             (text(lang, 'Context: ', 'Контекст: ') + code(context) + '. ' if context else '') +
                             text(lang, 'Build: ', 'Сборка: ') + source_link(row['build']) +
                             '; ' + code(row['status']) + '.')
            lines += ['', text(lang,
                f'Native `va_list` is separate from a numeric provider and from the ordinary `[]lmx` argument Array. At a high-level boundary, the existing [BridgeAbi\\VaList model]({abi}) records its owner and valid activation.',
                f'Нативный `va_list` отличается от числовых семейств и обычного аргумента-массива `[]lmx`. На высокой границе существующая [модель BridgeAbi\\VaList]({abi}) хранит владельца и действительную активацию.'), '']
    lines.extend([END, ''])
    return '\n'.join(lines)


def render_varargs(lang, output):
    guide = relative_link(f'docs/core_catalog/types/README.{lang}.md', output) + '#c-varargs'
    classifier = source_link('docs/core_catalog/types/c_abi_types.py')
    compiler = source_link('lmx-dev/bootstrap/compiler.py')
    return '\n'.join([
        '<a id="c-varargs"></a>', '',
        text(lang, '## One Array argument for C `...`', '## Один аргумент-массив для C `...`'), '',
        text(lang,
             f'The DATA declaration is `[]lmx: varargs`: one ordinary Array of links to typed Structures. A finite native specialization reads the elements in order and forms C arguments with default argument promotions. Ordinary `Emitter.door` in {compiler} emits the prepared call. The {classifier} plan retains `REQUIRES_VARARGS_SPECIALIZATION` until that executable specialization exists.',
             f'В DATA записывается `[]lmx: varargs`: один обычный массив ссылок на типизированные Structures. Конечная нативная специализация читает элементы по порядку и формирует C-аргументы со стандартными повышениями типов. Обычный `Emitter.door` в {compiler} выводит подготовленный вызов. План {classifier} сохраняет `REQUIRES_VARARGS_SPECIALIZATION` до появления исполняемой специализации.'), '',
        text(lang,
             f'The Array remains one LMX actual; this contract does not announce a generic dynamic unpacker. `va_list` keeps the selected ABI\'s native state and its `va_start` / `va_copy` / `va_end` activation lifecycle. See the [complete argument contract]({guide}).',
             f'Массив остаётся одним фактическим аргументом LMX; этот договор не объявляет готовой универсальную динамическую распаковку. `va_list` сохраняет нативное состояние выбранного ABI и жизненный цикл активации `va_start` / `va_copy` / `va_end`. См. [полный договор аргумента]({guide}).'), '',
    ])


def public_page(table, lang, output):
    title = text(lang, '# Types and implementations', '# Типы и реализации')
    nav = text(lang,
        f'[Basic operators](basic.{lang}.md) · [All operator groups](../operators.{lang}.md) · [Document catalog](../catalog.{lang}.md)',
        f'[Базовые операторы](basic.{lang}.md) · [Все группы операторов](../operators.{lang}.md) · [Каталог документов](../catalog.{lang}.md)')
    return title + '\n\n' + nav + '\n\n' + render_catalog(table, lang, output) + '\n' + render_varargs(lang, output)


def update_guide(existing, block):
    if BEGIN in existing:
        start = existing.index(BEGIN)
        end = existing.index(END, start) + len(END)
        return existing[:start] + block.rstrip() + existing[end:]
    start = existing.index('<a id="type-registry"></a>')
    end = existing.index('<a id="c-varargs"></a>', start)
    return existing[:start] + block + '\n' + existing[end:]


def expected_files(root=ROOT):
    table = read_table(root / 'docs/core_catalog/types/type_table.lmx')
    for lang in ('en', 'ru'):
        public = root / f'html/operators/types.{lang}.md'
        yield public, public_page(table, lang, public)
        guide = root / f'docs/core_catalog/types/README.{lang}.md'
        yield guide, update_guide(guide.read_text(), render_catalog(table, lang, guide))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument('--check', action='store_true', help='Check generated sections without writing files')
    modes.add_argument('--generate', action='store_true', help='Write generated sections (the default mode)')
    args = parser.parse_args(argv)
    stale = []
    for path, content in expected_files():
        if path.read_text() == content:
            continue
        stale.append(path.relative_to(ROOT).as_posix())
        if not args.check:
            path.write_text(content)
    if args.check and stale:
        print('Stale type documentation: ' + ', '.join(stale), file=sys.stderr)
        return 1
    print(('PASS: ' if args.check else 'Updated: ') + f'{len(stale)} files; shared type settings drive both languages and both documentation surfaces')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
