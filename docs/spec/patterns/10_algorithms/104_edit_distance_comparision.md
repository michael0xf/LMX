# 104. Levenshtein distance / расстояние редактирования

Расстояние Левенштейна показывает, сколько вставок, удалений и замен понадобится, чтобы превратить одну последовательность в другую.

## Что получает и возвращает алгоритм

left и right — конечные random-access последовательности; same(a,b) — заданный стабильный полный предикат равенства без изменения inputs. Любые фактические типы, в том числе записи, поддерживаются через существующий допуск callback. Вставка, удаление и замена имеют стоимость 1; совпадение — 0. Возвращается одно неотрицательное целое, edit script не строится. same вызывается ровно n*m раз, сначала по left, внутри по right; при пустой стороне не вызывается. Текст предварительно представлен одинаковыми токенами: пример с emoji работает над явно заданными токенами и не предполагает равенство UTF-16 code units, байтов, Unicode scalar values или графем. Нормализация текста не выполняется.

## Почему эти языки

Python — естественный контроль для последовательностей и NLP; JavaScript — для обработки пользовательского текста и токенов на клиенте. Оба примера принимают массивы и явный comparator, поэтому строковая кодировка не подменяет задачу.

## Алгоритм, источники и стоимость

Учебник Introduction to Information Retrieval задаёт динамическую рекуррентность минимума для вставки, удаления и замены и оценку O(n*m). Здесь эта же рекуррентность обобщена со строковых символов на токены с явно переданным равенством.

[Manning / Raghavan / Schütze: edit distance](https://nlp.stanford.edu/IR-book/html/htmledition/edit-distance-1.html).

Ровно n*m вызовов same, O(n*m+n+m) всех шагов с учётом пустых сторон и начальной строки; O(m) одновременно нужных элементов строк DP. Каждая строка создаётся заново, поэтому совокупный объём выделений — O(n*m); освобождение завершённых строк зависит от runtime. Функциональный внешний fold также создаёт range длины n, внутренний — range длины m: логическая дополнительная память функциональной формы O(n+m), а не безусловно O(m).

Python и JavaScript выбирают минимум вызовом функции. Цикл LMX явно сравнивает те же три стоимости.

## LMX: общий договор двух форм

Процедура хранит предыдущую и текущую строки в локальных переменных. Как и в Python, для каждой клетки она сравнивает стоимость удаления, вставки и замены. Предикат `same` получает пару токенов. В функциональной версии строки и клетки вычисляют две вложенные свёртки.

| Стиль | Вызов |
| --- | --- |
| Процедурный | `EditDistance\run(left right same)` |
| Функциональный | `EditDistance\run(left right same)` |

### Вспомогательные методы функциональной версии

[Исходник](examples/lmx/common/104_edit_distance.lm3). Эти определения нужны только функциональной версии и целиком входят в её размер.

```lmx
EditState:
    left :@ 0
    right :@ 0
    same :@ 0
    previous :@ 0
    current :@ 0
    i :int 0

EditPrepare:
    @: left right same
    return: @
    make:
        state :@ (merge(@EditState, ()))
        state\left := left
        state\right := right
        state\same := same
        return: state

EditCell:
    state :@
    int: west j
    return: int
    value:
        throws: copy(@(FxSeqRead\read\throws)) copy(@(FxApply\apply\throws)) copy(@(FxSeqPredicate\truth\throws)) ReceiverIndex
        @:
            first := FxSeqRead\read(state\left, state\i - 1)
            second := FxSeqRead\read(state\right, j - 1)
            flag := FxApply\apply(state\same, FxTwo\make(first second))
        cost :int 1
        if: FxSeqPredicate\truth(flag) != 0
            cost := 0
        best :int (state\previous[j] + 1)
        if: west + 1 < best
            best := west + 1
        if: state\previous[j - 1] + cost < best
            best := state\previous[j - 1] + cost
        return: best
```

## LMX — процедурный

[Исходник](examples/lmx/procedural/104_edit_distance.lm3).

```lmx
EditDistance:
    @: left right same
    return: int
    run:
        throws: copy(@(FxSeqAllocate\make\throws)) copy(@(FxSeqRead\read\throws)) copy(@(FxApply\apply\throws)) copy(@(FxSeqPredicate\truth\throws)) ReceiverIndex
        m :int length(right)
        previous :@ FxSeqAllocate\make([]int, m + 1)
        j :int 0
        while: j <= m
            previous[j] := j
            j += 1
        i :int 1
        while: i <= length(left)
            current :@ FxSeqAllocate\make([]int, m + 1)
            current[0] := i
            first :@ FxSeqRead\read(left, i - 1)
            j := 1
            while: j <= m
                @:
                    second := FxSeqRead\read(right, j - 1)
                    flag := FxApply\apply(same, FxTwo\make(first second))
                cost :int 1
                if: FxSeqPredicate\truth(flag)
                    cost := 0
                best :int (previous[j] + 1)
                if: current[j - 1] + 1 < best
                    best := current[j - 1] + 1
                if: previous[j - 1] + cost < best
                    best := previous[j - 1] + cost
                current[j] := best
                j += 1
            previous := current
            i += 1
        return: previous[m]
```

## LMX — функциональный

[Исходник](examples/lmx/104_edit_distance.lm3); требуется общая часть выше.

```lmx
EditWrite:
    state :@
    int: west j
    return: int
    cell:
        throws: copy(@(EditCell\value\throws))
        state\current[j] := EditCell\value(state west j)
        return: state\current[j]

EditRow:
    @: state previous
    i :int
    return: @
    build:
        throws: copy(@(FxSeqAllocate\make\throws)) copy(@(range\throws)) copy(@(foldl\throws)) copy(@(partial\throws)) ReceiverIndex
        state\previous := previous
        state\i := i
        state\current := FxSeqAllocate\make([]int, length(state\right) + 1)
        state\current[0] := i
        foldl(range(1, length(state\right) + 1), (record(i)), partial(@(EditWrite\cell), (state)))
        return: state\current

EditDistance:
    @: left right same
    return: int
    run:
        throws: copy(@(range\throws)) copy(@(foldl\throws)) copy(@(partial\throws)) ReceiverIndex
        @:
            state := EditPrepare\make(left right same)
            initial := range(0, length(right) + 1)
            previous := (foldl(range(1, length(left) + 1), (record(initial)), partial(@(EditRow\build), (state))))@
        return: previous[length(right)]
```

## Python

[Полный исходник](examples/python/104_edit_distance.py).

```python
from operator import eq


def edit_distance(left, right, same=eq):
    previous = list(range(len(right) + 1))
    for i, first in enumerate(left, 1):
        current = [i]
        for j, second in enumerate(right, 1):
            cost = 0 if same(first, second) else 1
            current.append(min(previous[j] + 1, current[-1] + 1,
                               previous[j - 1] + cost))
        previous = current
    return previous[-1]
```

## JavaScript

[Полный исходник](examples/javascript/104_edit_distance.js).

```javascript
function editDistance(left, right, same = (a, b) => a === b) {
    let previous = Array.from({length: right.length + 1}, (_, index) => index);
    for (let i = 1; i <= left.length; ++i) {
        const current = [i];
        for (let j = 1; j <= right.length; ++j) {
            const cost = same(left[i - 1], right[j - 1]) ? 0 : 1;
            current.push(Math.min(previous[j] + 1, current[j - 1] + 1,
                                  previous[j - 1] + cost));
        }
        previous = current;
    }
    return previous[right.length];
}

module.exports = {editDistance};
```

## Что получается на разных входах

Все фиксированные случаи этой задачи из [cases.json](tests/cases.json) приведены ниже; алгоритм принимает и остальные допустимые входы.

| Случай | Вход | Ожидаемый результат |
| --- | --- | --- |
| `edit_empty` | `{"left":[],"right":[]}` | `0` |
| `edit_insert` | `{"left":[],"right":["a","b"]}` | `2` |
| `edit_kitten` | `{"left":["k","i","t","t","e","n"],"right":["s","i","t","t","i","n","g"]}` | `3` |
| `edit_unicode_tokens` | `{"left":["я","🙂","好"],"right":["я","好"]}` | `1` |
| `edit_records` | `{"left":[{"key":1,"label":"a"},{"key":2,"label":"b"}],"right":[{"key":1,"label":"different"},{"key":3,"label":"c"}],"comparator":"key"}` | `1` |

## Размер полного исходника

| Запись | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX — процедурный | 708 | 34 |
| LMX — функциональный | 1511 | 65 |
| Python | <span style="color:#176233"><u>296</u></span> | 11 |
| JavaScript | 388 | 14 |

Для каждой LMX-формы считаются все её source_files, включая общие определения ровно один раз. Все объявления и Throws входят в размер. Зелёным подчёркнут минимум полного сопоставимого листинга; равные минимумы выделены вместе.
