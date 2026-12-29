# contract.py ROOT: a call through a place with a signature is by position (mac-sonnet, 29 December 2026; mac-opus, fable_pc). The «public labels» of the
# redaction of 3 December leave the books and contracts: the author, 1 December, item 11: in what is passed into `::` only the types are taken, as if it were an
# enumeration of types, the names are wholly ignored (as in C), substructures too. Laid after the contract.py of copy-empty, group-literal, instance-own and
# launched-text; then tools/build_semantics.py. Every replacement asks that its place is exactly one.
import os
import subprocess
import sys

R = sys.argv[1]


def load(f):
    p = os.path.join(R, f)
    s = open(p, encoding='utf-8', newline='').read()
    return p, ('\r\n' if '\r\n' in s else '\n'), s.replace('\r\n', '\n')


def ed(f, L):
    p, nl, s = load(f)
    for a, b in L:
        if s.count(a) != 1:
            sys.exit('%s: %d places of %r' % (f, s.count(a), a[:110]))
        s = s.replace(a, b)
    open(p, 'w', encoding='utf-8', newline='').write(s.replace('\n', nl))


def between(f, first, last, new):
    # from the one `first` to the end of the one `last` after it, both kept inside `new` or replaced by it
    p, nl, s = load(f)
    if s.count(first) != 1:
        sys.exit('%s: %d places of %r' % (f, s.count(first), first[:110]))
    a = s.index(first)
    b = s.find(last, a)
    if b < 0 or s.count(last) != 1:
        sys.exit('%s: %d places of %r' % (f, s.count(last), last[:110]))
    s = s[:a] + new + s[b + len(last):]
    open(p, 'w', encoding='utf-8', newline='').write(s.replace('\n', nl))


B = 'provenance/semantics-book.md'
EXAMPLE = '''```lmx
SelectSignature :: (count :int; text :[]char; return: int)

First:
    n :int
    s :[]char
    return: int
    select:
        return: n

Reordered:
    text :[]char
    count :int
    return: int
    select:
        return: count

chosen :@SelectSignature @(First\\select)
```

'''

between(B, '#### Публичные метки и собственный контракт кандидата', 'по-прежнему попадают в позиции кандидата 1 и 2.',
        '''#### Имена сигнатуры игнорируются

Из описания, данного `::`, берутся только типы, по порядку, как будто это перечисление типов. Записанные там имена полностью игнорируются, как в C; вложенные структуры тоже игнорируются. Поэтому вызов через указатель передаёт аргументы по позиции.

''' + EXAMPLE + '''`chosen(3 "x")` даёт `n` значение `3`, а `s` — строку, и метод возвращает `3`. Имена `count` и `text` поясняют читателю смысл позиций и в вызове не участвуют: `chosen(text := "x", count := 3)` отвергается на обеих дорогах, потому что у вызова через указатель нет имён, по которым сопоставить аргумент. Прямой вызов использует имена из `First`: `First\\select(s := "x", n := 3)`.

Если переставить типы входов в `First`, кандидат перестанет соответствовать сигнатуре. Она требует сначала `int`, затем `[]char`. У двух входов типа `int` перестановка имён совместимость сохранит. При передаче по-прежнему первая позиция соответствует первой, вторая — второй.''')

between(B, '#### Public labels and the candidate\'s own contract', 'still reaches candidate positions 1 and 2.',
        '''#### The names of a signature are ignored

From the description given to `::` only the types are taken, in their order, as if it were a list of types. The names written there are ignored entirely, as in C; nested Structures are ignored too. A call through a pointer therefore passes its arguments by position.

''' + EXAMPLE + '''`chosen(3 "x")` gives `n` the value `3` and `s` the string, and the method returns `3`. The names `count` and `text` tell a reader what the positions mean and take no part in the call: `chosen(text := "x", count := 3)` is refused on both roads, because a call through a pointer has no names to match an argument by. A direct call uses the names of `First`: `First\\select(s := "x", n := 3)`.

Swapping the types in `First` would break the match. The signature requires `int` first, then `[]char`. For two inputs of type `int`, swapping the names preserves compatibility. The first position still maps to the first, the second to the second.''')

ed(B, [
    ('and a signature-constrained reference also applies its public-label/position map.', 'and through a signature-constrained reference the actuals are given by position alone.'),
    ('`sumPtr(a := 2, b := 3)` вызывает выбранную реализацию через позиционную сигнатуру и даёт 5. Прямой `SumContext\\sum(a := 2, b := 3)` использует собственные метки входов. Имена формалов могут служить явному именованному отображению актуалов, но не входят в равенство типов и не переставляют типы для совпадения.',
     '`sumPtr(2 3)` вызывает выбранную реализацию через позиционную сигнатуру и даёт 5; `sumPtr(a := 2, b := 3)` отвергается: через сигнатуру имён нет. Прямой `SumContext\\sum(a := 2, b := 3)` использует собственные имена входов. Имена формалов не входят в равенство типов и не переставляют типы для совпадения.'),
    ('`sumPtr(a := 2, b := 3)` calls the selected implementation through its positional signature and yields 5. Direct `SumContext\\sum(a := 2, b := 3)` uses its own input labels. Formal names may support explicit named-actual mapping, but do not enter type equality or reorder types to make a match.',
     '`sumPtr(2 3)` calls the selected implementation through its positional signature and yields 5; `sumPtr(a := 2, b := 3)` is refused: through a signature there are no names. Direct `SumContext\\sum(a := 2, b := 3)` uses its own input names. Formal names do not enter type equality or reorder types to make a match.'),
    ('а не метки сигнатуры. Положительное сравнение сигнатур никогда не док', 'а не имена сигнатуры. Положительное сравнение сигнатур никогда не док'),
    ('not the signature labels. A positive signature comparison never prove', 'not the signature\'s names. A positive signature comparison never prove'),
    ('Через ссылку, ограниченную сигнатурой, `a` является публичной меткой этой сигнатуры и отображается на позицию кандидата; прямые вызовы используют собственные имена кандидата.',
     'Через ссылку, ограниченную сигнатурой, такой аргумент отвергается: там передают только по позиции ([имена сигнатуры игнорируются](#fn-public-labels)); прямые вызовы используют собственные имена метода.'),
    ('Through a signature-constrained reference, `a` is the public label of that signature and maps to the candidate\'s position; direct calls use the candidate\'s own names.',
     'Through a signature-constrained reference such an actual is refused: actuals there go by position alone ([the names of a signature are ignored](#fn-public-labels)); direct calls use the method\'s own names.'),
    (' Через ссылку, ограниченную сигнатурой, отображение «публичная метка → позиция» использует только обычное внешнее имя фактического аргумента.',
     ' Через ссылку, ограниченную сигнатурой, именованная форма не передаётся: там только позиции.'),
    (' Through a signature-constrained reference, only the ordinary outer actual name uses the public-label-to-position map.',
     ' Through a signature-constrained reference no named form is passed: there are positions alone.'),
    ('#### Требуемые наблюдения A01–G01: аргументы-объявления, import и метки сигнатуры', '#### Требуемые наблюдения A01–G01: аргументы-объявления, import и вызов через сигнатуру'),
    ('#### Required observations A01–G01: declaration arguments, import and signature labels', '#### Required observations A01–G01: declaration arguments, import and a call through a signature'),
    ('Указатель с требованием сигнатуры отображает публичные метки на известные позиции цели и проверяет упорядоченные требования типов.',
     'Через указатель с требованием сигнатуры аргументы передаются только по позиции; проверяются упорядоченные требования типов.'),
    ('A signature-constrained pointer maps its public labels to the known target positions and checks their ordered type requirements.',
     'A call through a signature-constrained pointer is by position and checks the ordered type requirements.'),
    ('| C27 | `chosen(text := "x", count := 3)` из раздела о публичных метках сигнатуры | Подача через внешние метки сигнатуры; candidate n = 3, s = "x"; результат 3 |',
     '| C27 | `chosen(text := "x", count := 3)` из раздела о вызове через сигнатуру | Отказ словами на обеих дорогах: через сигнатуру имён нет; `chosen(3 "x")` даёт 3 |'),
    ('| C27 | `chosen(text := "x", count := 3)` from the section on public labels | The supply through the external labels of the signature; candidate `n = 3`, `s = "x"`; the result 3 |',
     '| C27 | `chosen(text := "x", count := 3)` from the section on a call through a signature | Refused by words on both roads: through a signature there are no names; `chosen(3 "x")` yields 3 |'),
    ('| C33 | Метка сигнатуры x, реальное имя кандидата y; caller содержит только x | Метка сигнатуры сама по себе не создаёт autofill для y |',
     '| C33 | Имя в сигнатуре x, реальное имя кандидата y; caller содержит только x | Имя в сигнатуре ничего не заполняет: через сигнатуру передают только по позиции |'),
    ('| C33 | The signature label `x`, the real name of the candidate `y`; the caller has only `x` | The signature label by itself creates no autofill for `y` |',
     '| C33 | The signature\'s name `x`, the candidate\'s real name `y`; the caller has only `x` | The signature\'s name fills nothing: through a signature the actuals go by position |'),
    ('Public-label-to-position mapping is resolved while preparing', 'Through a signature the actuals take their positions as written, and this is settled while preparing'),
    ('Записанные публичные имена параметров сохраняют текущее отображение именованных фактических аргументов на позиции.',
     'Имена параметров, записанные в сигнатуре, в вызове не участвуют: через сигнатуру аргументы передают по позиции.'),
    ('Written public parameter names retain the current named-actual-to-position map.',
     'Parameter names written in a signature take no part in a call: through a signature the actuals go by position.'),
    ('При вызове через именованное требование публичные имена фактических аргументов отображаются на позиции по прежним правилам, а разрешённое автозаполнение',
     'При вызове через именованное требование фактические аргументы передаются по позиции, а разрешённое автозаполнение'),
    ('In a call through a named requirement\nthe public names of actuals are mapped to positions by the earlier rules, and\npermitted autofill',
     'In a call through a named requirement\nthe actuals go by position, and\npermitted autofill'),
])

G = 'docs/spec/LMX_semantics_guide'
ed(G + '.en.md', [
    ('may differ from the signature\'s a/b. A call through the typed reference uses its public labels:\n\n~~~lmx\nsumPtr(b := 3, a := 2)\nSumContext\\sum(rhs := 3, lhs := 2)\n~~~\n\nBoth return 5. The first maps b → position 2 → rhs and a → position 1 → lhs. Each RHS is evaluated once in written\norder, so a call that supplies effectful b before a keeps that effect order.',
     'may differ from the signature\'s a/b. A call through the typed reference goes by position; the names of the signature take no part in it, and lhs/rhs are not names for calls through sumPtr:\n\n~~~lmx\nsumPtr(2 3)\nSumContext\\sum(rhs := 3, lhs := 2)\n~~~\n\nBoth return 5. `sumPtr(b := 3, a := 2)` is refused: through a signature there is no name to match. In the direct call each RHS\nis evaluated once in written order, so a call that supplies an effectful `rhs` first keeps that effect order.'),
    ('after which all actuals must be named.\nThe map does not rename the candidate or give its own formal names a second public alias.', 'after which all actuals must be named.'),
    ('`priorityCall(name := "+")` maps name to the candidate\'s query.', '`priorityCall("+")` passes `"+"` to the candidate\'s query; `priorityCall(name := "+")` is refused.'),
    ('A signature-constrained pointer maps its public labels to the known target positions and checks their ordered type requirements.',
     'A call through a signature-constrained pointer is by position and checks the ordered type requirements.'),
])
ed(G + '.ru.md', [
    ('lhs/rhs могут отличаться от a/b сигнатуры. Вызов через типизированную ссылку использует её публичные имена:\n\n~~~lmx\nsumPtr(b := 3, a := 2)\nSumContext\\sum(rhs := 3, lhs := 2)\n~~~\n\nОба вызова возвращают 5. Первое отображает b → позиция 2 → rhs, а a → позиция 1 → lhs. Каждая правая часть вычисляется\nодин раз в записанном порядке, поэтому вызов, который подаёт эффектный b раньше a, сохраняет этот порядок эффектов.',
     'lhs/rhs могут отличаться от a/b сигнатуры. Вызов через типизированную ссылку идёт по позиции: имена a и b из сигнатуры в вызове не участвуют, а lhs и rhs не являются именами для вызовов через sumPtr:\n\n~~~lmx\nsumPtr(2 3)\nSumContext\\sum(rhs := 3, lhs := 2)\n~~~\n\nОба вызова возвращают 5. `sumPtr(b := 3, a := 2)` отвергается: через сигнатуру имени для сопоставления нет. В прямом вызове каждая правая часть\nвычисляется один раз в записанном порядке, поэтому вызов, который подаёт эффектный `rhs` первым, сохраняет этот порядок эффектов.'),
    ('после чего все фактические аргументы должны быть именованы. Отображение не переименовывает кандидата и не даёт его\nсобственным формальным именам второго публичного псевдонима.', 'после чего все фактические аргументы должны быть именованы.'),
    ('`priorityCall(name := "+")` отображает name на query кандидата.', '`priorityCall("+")` передаёт `"+"` в query кандидата; `priorityCall(name := "+")` отвергается.'),
    ('Указатель с требованием сигнатуры отображает публичные метки на известные позиции цели и проверяет упорядоченные требования типов.',
     'Через указатель с требованием сигнатуры аргументы передаются только по позиции; проверяются упорядоченные требования типов.'),
    ('описания сигнатур с одним позиционным правилом совместимости: метки входов могут различаться,', 'описания сигнатур с одним позиционным правилом совместимости: имена входов могут различаться,'),
])
ed(G + '.en.md', [('labels may differ, but count, order, complete requirements and the result must', 'names may differ, but count, order, complete requirements and the result must')])

ed('docs/spec/implementation-notes.en.md', [('A reference constrained\nby a signature accepts its public actual labels and maps positions to the candidate.', 'Through a reference constrained\nby a signature the actuals are given by position alone.')])
ed('docs/spec/implementation-notes.ru.md', [('Ссылка, ограниченная сигнатурой, принимает публичные фактические метки сигнатуры и сопоставляет\nпозиции с кандидатом.', 'Через ссылку, ограниченную сигнатурой, аргументы передают\nтолько по позиции.')])

CALL_EN_OLD = ('A signature-constrained callable keeps the established public-label-to-position\nmapping. Names may label explicit actuals, but neither names nor defaults reorder\nor change the signature\'s type positions.')
CALL_EN_NEW = ('A call through a signature is by position: the signature gives the input types in\norder and the result type, its names take no part (as in C), and a named actual there is\nrefused. Neither names nor defaults reorder the type positions.')
ed('docs/spec/L2_spec_en.md', [(CALL_EN_OLD, CALL_EN_NEW)])
ed('docs/spec/L2_spec_ru.md', [('Указатель с ограничением сигнатуры сохраняет принятое отображение публичных\nметок в позиции. Имена могут обозначать actual, но имена и defaults не меняют\nи не переставляют типовые позиции сигнатуры.',
     'Вызов через сигнатуру идёт по позиции: из сигнатуры берутся типы входов по порядку\nи тип результата, имена не участвуют (как в C), именованный аргумент там\nотвергается. Имена и defaults не переставляют типовые позиции.')])
ed('docs/spec/kernel-implementation.en.md', [(CALL_EN_OLD, CALL_EN_NEW),
    ('The signature public-label-to-position map can be resolved\nbefore emission without searching names at every native call or reordering actual effects.', 'Through a signature the actuals take their positions as written:\nnothing is mapped at the native call and no actual effect is reordered.'),
    ('**What the kernel does not do yet.** ', '**What the kernel does not do yet.** Kernels 232 and 233 still accept the signature\'s names in a call through a signature ([the names of a signature are ignored](LMX_semantics.en.md#fn-public-labels)); this goes away after 233. ')])
ed('docs/spec/kernel-implementation.ru.md', [
    ('Отображение\nпубличной метки сигнатуры в позицию можно разрешить до выдачи, без поиска имён при каждом native-вызове и без переупорядочения\nэффектов фактических аргументов.',
     'Через сигнатуру\nаргументы занимают позиции в написанном порядке: на native-вызове ничего не сопоставляется, и эффекты фактических аргументов\nне переупорядочиваются.'),
    ('**Чего ядро пока не делает.** ', '**Чего ядро пока не делает.** Ядра 232 и 233 ещё принимают имена сигнатуры в вызове через сигнатуру ([имена сигнатуры игнорируются](LMX_semantics.ru.md#fn-public-labels)); это уходит после 233. ')])
ed('docs/spec/kernel-implementation.en.md', [('Only the written outer actual label uses\nthe public-name/position map through signature interfaces.', 'Through a signature interface there are no names:\nactuals go by position alone.')])
ed('docs/spec/kernel-implementation.ru.md', [('Отображение публичных имён и позиций через интерфейсы сигнатур использует только записанная внешняя метка фактического аргумента.', 'Через интерфейс сигнатуры имён нет: фактические аргументы там идут только по позиции.')])

# the examples for the tests (the comparisons with other languages and the guide of examples: comparisons.py, a commit of its own)
X = 'docs/spec/patterns/LMX_regression_examples.to_fable.en.md'
ed(X, [
    ('Named actuals through that requirement use its public labels and then map by position to the real candidate.', 'Through that requirement actuals go by position alone; a named actual there is refused.'),
    ('### B-10 — Named-signature external labels map by position, even when candidate names are swapped', '### B-10 — Through a signature the actuals go by position, even when candidate names are swapped'),
    ('        return: chosen(left := 2, right := 7)\n', '        return: chosen(2 7)\n'),
    ('Expect **27**, not 72. The signature\'s `left` is external position 1, which maps to candidate `right`; signature `right` maps to candidate `left`. A direct `Backend\\encode(left := 2, right := 7)` returns **72** because it uses the candidate\'s own labels.',
     'Expect **27**, not 72: position 1 is the candidate\'s `right`, position 2 its `left`; the signature\'s names take no part. `chosen(left := 2, right := 7)` is refused. A direct `Backend\\encode(left := 2, right := 7)` returns **72** because it uses the candidate\'s own names.'),
    ('**Basis:** [the positional branch of `satisfies`](../LMX_semantics.en.md#fn-satisfies); [public labels](../LMX_semantics.en.md#fn-public-labels); [signature labels for passed declarations](../LMX_semantics.en.md#fn-public-labels).',
     '**Basis:** [the positional branch of `satisfies`](../LMX_semantics.en.md#fn-satisfies); [a call through a signature](../LMX_semantics.en.md#fn-public-labels).'),
    ('### B-11 — A signature supplies type shape and public labels, not its default', '### B-11 — A signature supplies type shape, not names and not its default'),
    ('int: a := chosen(), b := chosen(publicValue := 0)', 'int: a := chosen(), b := chosen(0)'),
    ('Reject `chosen(actualValue := 3)` as an unknown external label, while direct `Backend\\read(actualValue := 3)` returns 3.',
     'Reject `chosen(publicValue := 0)` and `chosen(actualValue := 3)`: through a signature there are no names; direct `Backend\\read(actualValue := 3)` returns 3.'),
    ('Supplying `publicValue := 3` passes the positional actual explicitly.', '`chosen(3)` passes the actual explicitly, by position.'),
])
def every(f, old, new):
    p, nl, s = load(f)
    if old not in s:
        sys.exit('%s: no place of %r' % (f, old[:110]))
    open(p, 'w', encoding='utf-8', newline='').write(s.replace(old, new).replace('\n', nl))


ed(X, [
    ('; [public labels](../LMX_semantics.en.md#fn-public-labels); [declaration selection and `required`](../LMX_semantics.en.md#declaration-selection); [signature labels for passed declarations](../LMX_semantics.en.md#fn-public-labels).',
     '; [a call through a signature](../LMX_semantics.en.md#fn-public-labels); [declaration selection and `required`](../LMX_semantics.en.md#declaration-selection).'),
    ('- `selected(text := "abc", count := 6)` returns 6.', '- `selected(6 "abc")` returns 6; `selected(text := "abc", count := 6)` is refused: through a signature there are no names.'),
])
every(X, '[public labels](../LMX_semantics.en.md#fn-public-labels)', '[a call through a signature](../LMX_semantics.en.md#fn-public-labels)')

# the sentences of the old rule that do not say «label» (found by «public name», «signature names»)
ed('docs/spec/CORE.md', [('A subsequent `sumPtr(first := 2, second := 3)` maps the public signature names\nto positions and then to the candidate\'s `a` and `b`. Named passing does not\nrename the candidate or change RHS effect order.',
                         'A call through `sumPtr` is by position: `sumPtr(2 3)` passes 2 to `a` and 3 to `b`.\nThe names `first` and `second` take no part, and `sumPtr(first := 2, second := 3)`\nis refused.')])
ed('docs/spec/L2_L3_CODING_INSTRUCTION.md', [
    ('A call through a signature-constrained reference uses the public signature names to\nselect argument positions. Those positions map to the candidate\'s corresponding\nparameters even if its names differ.',
     'A call through a signature-constrained reference is by position: the signature gives\nthe input types in order and the result type, its names take no part, and a named\nactual there is refused.'),
    ('; matching does not rename the candidate.', '.'),
    ('| Signatures | Positional types, public signature names, candidate names/defaults,', '| Signatures | Positional types, a named actual refused, candidate names/defaults,'),
])
ed('docs/spec/L2_spec_en.md', [
    ('Only that outer label uses a signature interface\'s public-name-to-position map;\nthe declaration\'s internal name', 'Through a signature interface there are no names, actuals go by position alone;\nthe declaration\'s internal name'),
    ('The public-name-to-position mapping used by\ncalls through a signature-constrained reference is retained without reordering actual effects.', 'A call through\na signature-constrained reference is by position, without reordering actual effects.'),
])
ed('docs/spec/L2_spec_ru.md', [
    ('Отображение публичного имени в позицию интерфейса сигнатуры использует только эта внешняя метка;', 'Через интерфейс сигнатуры имён нет, фактические аргументы там идут только по позиции;'),
    ('Отображение публичного\nимени в позицию, которое используют вызовы через ссылку с ограничением сигнатуры, сохраняется без перестановки фактических эффектов.', 'Вызов через\nссылку с ограничением сигнатуры идёт по позиции, без перестановки фактических эффектов.'),
])
ed(G + '.en.md', [('reference, an explicit outer public name follows the ordinary public-name → position → candidate-place map;\nthe declaration\'s internal name does not participate.', 'reference a named actual is refused: there are positions alone;\nthe declaration\'s internal name does not participate.')])
ed(G + '.ru.md', [('сигнатурой, явное внешнее публичное имя следует обычному отображению «публичное имя → позиция → место-кандидат»; внутреннее имя объявления в нём не участвует.', 'сигнатурой, именованный фактический аргумент отвергается: туда передают только по позиции; внутреннее имя объявления не участвует.')])
ed('docs/spec/SIGNATURE_EXPRESSION_REVIEW.md', [('Публичные имена для именованной передачи не переставляют типы при сопоставлении и не становятся частью типового тождества.', 'Имена, записанные в сигнатуре, в вызове не участвуют и не входят в типовое тождество.')])
ed(B, [
    ('`p(a := 1, b := 2)` | Сопоставление сигнатуры положительно; кандидат получает b = 1, a = 2, без перестановки по именам |',
     '`p(1 2)` | Сопоставление сигнатуры положительно; кандидат получает b = 1, a = 2, без перестановки по именам; `p(a := 1, b := 2)` отвергается |'),
    ('| C30 | Именованные actuals записаны в обратном порядке', '| C30 | В прямом вызове именованные actuals записаны в обратном порядке'),
    ('допустимый p() использует default кандидата 2, p(x := 3) передаёт 3 в y |', 'допустимый p() использует default кандидата 2, p(3) передаёт 3 в y |'),
    ('`p(a := 1, b := 2)` | The signature match is positive; the candidate gets `b = 1`, `a = 2`, without a permutation by names |',
     '`p(1 2)` | The signature match is positive; the candidate gets `b = 1`, `a = 2`, without a permutation by names; `p(a := 1, b := 2)` is refused |'),
    ('| C30 | The named actuals are written in the reverse order', '| C30 | In a direct call the named actuals are written in the reverse order'),
    ('an admissible `p()` uses the default 2 of the candidate, `p(x := 3)` passes 3 into `y` |', 'an admissible `p()` uses the default 2 of the candidate, `p(3)` passes 3 into `y` |'),
])

ed(B, [
    ('| F03 | Именованные actuals переданы через ссылку с требованием сигнатуры | Имена интерфейса сигнатуры переводятся в позиции кандидата; прежний счётчик действует; вычисляемые actuals исполняются по одному разу |',
     '| F03 | Именованные actuals переданы через ссылку с требованием сигнатуры | Отказ словами на обеих дорогах: через сигнатуру имён нет |'),
    ('| F03 | Named actuals are passed through a reference with a signature requirement | The names of the signature interface are translated into the positions of the candidate; the former counter acts; computed actuals are executed once |',
     '| F03 | Named actuals are passed through a reference with a signature requirement | Refused by words on both roads: through a signature there are no names |'),
    ('| C28 | Именованный actual использует только внутреннее имя n, которого нет в интерфейсе сигнатуры chosen | Отказ по неизвестному внешнему имени; прямой вызов First\\select с n допустим |',
     '| C28 | Именованный actual с внутренним именем n передан через chosen | Отказ: через сигнатуру имён нет; прямой вызов First\\select с n допустим |'),
    ('| C28 | A named actual uses only the inner name `n`, which is not in the signature interface of `chosen` | Refusal by the unknown external name; the direct call `First\\select` with `n` is allowed |',
     '| C28 | A named actual with the inner name `n` is passed through `chosen` | Refused: through a signature there are no names; the direct call `First\\select` with `n` is allowed |'),
    ('| A13 | Вызов через именованное требование с метками, отличными от собственных имён F;', '| A13 | Вызов через именованное требование, имена которого отличны от собственных имён F;'),
    ('| A13 | A call through a named requirement with labels different from F\'s own names;', '| A13 | A call through a named requirement whose names differ from F\'s own;'),
])

P = 'docs/spec/patterns/LMX_Fn_Receivers/'
ed(P + 'src/regex/support.lmx', [('pattern(source := source, position := position, captures := captures)', 'pattern(source position captures)')])
ed(P + 'examples/fn_and_assignment.lmx', [('oldStyle(p0 := 9, p1 := 2.0, p2 := @FxFnReadySamples)', 'oldStyle(9 2.0 @FxFnReadySamples)')])
ed(P + 'examples/fn_equivalence.lmx', [('acceptsGenerated(amount := 2, factor := 1.5, suffix := "abc")', 'acceptsGenerated(2 1.5 "abc")'),
                                        ('oldAcceptsNewProcedure(amount := 3, suffix := "xy")', 'oldAcceptsNewProcedure(3 "xy")')])
# the array example: its register script would also take back a sentence corrected by hand in the README, so the one line is changed in its three places
A = 'docs/spec/examples/array_expressions/'
for f in ('matrix_bridge_models.lm3', 'README.md', 'doc_examples/src/array_expressions__008_matrix_bridge_models.lm3'):
    ed(A + f, [('reverseAxisAccess(array := @values, axis := 1)', 'reverseAxisAccess(@values 1)')])


def builder(path, *args):
    subprocess.run([sys.executable, '-B', os.path.join(R, path)] + list(args), cwd=R, check=True, stdout=subprocess.DEVNULL)


builder(P + 'tools/assemble.py')
print('signature calls are by position')
