# Mix на Tool 218 · 25 декабря

## Исправления библиотеки после первой описи

В [проверке без подстановок](../validation/native/check_forms.sh) Tool 218
читает первые восемь модулей от `contracts` до `dictionary`. На Linux x86-64
TinyCC и GCC собрали и исполнили [программу](../validation/native/mix_forms.lm2)
с кодом 0. Она вызывает пять методов, для которых в таблице ниже ещё указаны
прежние отказы.

| Методы | Что проверено |
| --- | --- |
| `MapNumberHash\hash` | Накопитель `int64_t` вмещает промежуточное произведение. Последовательность из максимального и минимального `int`, нуля, −1 и 1234567 даёт 311015 с учётом переполнения Java `int`. Единственная ячейка −1 даёт −1. |
| `MapLongIndexOf\indexOf` | Значения 42 и 4294967338 различаются, первая из двух одинаковых записей найдена, отрицательное 64-битное значение тоже. |
| `MapAnchorAt\read`, `MapAnchorsInserted\shift`, `MapAnchorsErased\shift` | После вставки ровно в точку курсора сдвигается только правая привязка. Удаление перед курсором сдвигает его назад, удаление в самой точке сохраняет позицию. |

`MapAnchorAt` перенесён из нативных страниц в [storage.lmx](storage.lmx).
Общий исходник теперь содержит 393 тела. Все 36 блоков двух нативных файлов
после подстановки типов совпали с прежними с учётом перемещения одного
блока. [Проверка страниц](native/README.md) тоже прошла.

```sh
F=docs/com.mtk.map
CC=tcc sh "$F/validation/native/check_forms.sh" "$TOOL"
python3 "$F/validation/kernel_status.py" "$TOOL" --without-io --match 'MapNumberHash|MapLongIndexOf|MapLongRemove|MapBytesHash|MapWorld(Register|Bind|Address|Child)|MapAnchorAt|MapAnchors(Split|Inserted|Erased)|MapValueSame'
```

Из 13 выбранных вызовов пять дали определения C. Остальные восемь дали код
15. В `MapLongRemove`, `MapBytesHash`, `MapAnchorsSplit` и `MapWorldChild`
следующая граница — вызовы через поля `indexOf`, `getSigned`, `moveAnchor`
и `size`. Четыре операции [размещения](placement.lmx) получили собственные
группы аргументов. Имена `MapWorldLocal\register`, `bind`, `address` и
`local` сохранены. Повторное объявление `scope` больше не встречается.
В первых трёх группах Tool останавливается на полях `scope`, `home` и
`placement`, у которых инициализатором служит ссылка на метку.

В [словаре](dictionary.lmx) проверка совпадения адресов и проверка отсутствия
идут до чтения типа значения. Отказ `a counted step that is called` в
`MapValueSame` воспроизводится и без `MapNil`, на одном `type@(p)`.
Отдельно в `contracts` ссылка на метку стала обычной константой.
Если поместить это объявление в корень модуля, Tool 218 принимает следующую
пробу, но в C оставляет необъявленное имя `MapNil`. Когда ту же строку
`const` переносят в начало `run`, программа собирается и возвращает 0.

```lmx
MapAbsent:
    absent :int 1
const: MapNil :@ @MapAbsent
Probe:
    return: int
    run:
        left :@ MapNil
        return: left != @MapAbsent
Probe\run()
```

## Граница полного графа при первой проверке

Первый общий отказ возникает при записи объявления указателя на функцию из
[io.lmx](io.lmx). Даже для вызова `MapIntegerRecord\make(0)` читатель
отвергает строку с `fnptr: MapFileReadAPI` (код 14, незакрытое точное имя,
строка 29, колонка 42). Последний байт диагностики меняется между запусками.
Без обёртки, прямо из R0, получен также код 11 на имени этого типа.
Просьба проверить время жизни текста типа и вывод двух сигнатур с `throws`.

## Исходная опись до правок библиотеки

Linux x86-64, seed `c668f0e54`. Все 18 исходников прочитаны до семантического
разбора. В порядке из [README](../README.md) после bytes добавлен placement,
который нужен storage. Считаю тела на втором уровне, включая четыре тела
MapWorldLocal. Поля со ссылками на CODE и сигнатуры в счёт не входят.

**Полный граф, 392 отдельных вызова, 0 продуктов C.** Код 11 получен
25 раз, 14 — 10 раз, 15 — 357 раз. В 197 пробах первая диагностика
сообщает об отсутствии вызова через путь, включая merge и copy.
MapFactoryAdd с параллельной нагрузкой завершился сигналом 9, отдельно
повторён с кодом 15. Колонки 11/14/15 показывают число отказов Tool.
Нулевые аргументы и пустые строки нужны только для достижимости тела.
Это не проверка исполнения и не классификация всех отказов как ошибок ядра.

В колонке «C без io» указано число подтверждённых определений после
повторения **только десяти** проб с кодом 14 без io. Для clear, reserve
и capacity следующий отказ относится к sys (раздел 7l). Остальные семь
дали определения в C. Диагностика ниже относится к первому телу или
следующей показательной пробе.

| Файл | Тел | 11/14/15 | C без io | Первая проверенная граница |
|---|---:|---:|---:|---|
| contracts | 1 | 0/1/0 | 1 | make возвращает адрес, срок жизни надо проверить отдельно |
| collections | 90 | 3/6/81 | 3 | sum с обработчиком []char и offset проходят. create останавливается на copy. В hash не распознан i64 |
| bytes | 49 | 1/1/47 | 1 | view, операция var@ |
| placement | 4 | 4/0/0 | 0 | register, повторное объявление scope в общей группе |
| storage | 42 | 1/0/41 | 0 | allocateId, доступ к полю. Обе shift останавливаются на anchors[i] |
| cursor | 39 | 0/0/39 | 0 | create, вызов через поле locate |
| values | 17 | 0/1/16 | 1 | equal, сравнение != |
| dictionary | 15 | 0/0/15 | 0 | same, MapNil распознан как шаг цикла |
| tags | 17 | 2/0/15 | 0 | create, вызов через поле length |
| scope | 13 | 10/0/3 | 0 | context, position не разрешён как метод |
| anchors | 9 | 0/0/9 | 0 | create, merge |
| persistence_marks | 4 | 0/0/4 | 0 | add, вызов через поле size |
| api | 26 | 0/1/25 | 1 | starts проходит отдельно, в полном графе проверить fnptr |
| io | 14 | 0/0/14 | — | save, доступ к полю. На простом корне отказ в MapFileReadAPI |
| factory | 26 | 0/0/26 | 0 | run, вызов через поле terminal |
| bunch_metadata | 3 | 3/0/0 | 0 | capture, position не разрешён как метод |
| concurrency | 16 | 1/0/15 | 0 | build, merge |
| transfer | 7 | 0/0/7 | 0 | start, операция \|\| |
| **Всего** | **392** | **25/10/357** | **7** | |

[Скрипт](../validation/kernel_status.py) собирает один граф из исходных
текстов, по очереди делает достижимым каждое тело, перехватывает MapFailure.
Каждая проба получает чистый каталог. Результат C требует определения группы
в продукте. Проверка `--without-io` нужна для локализации общей ошибки.

```sh
python3 docs/com.mtk.map/validation/kernel_status.py /path/to/lmx --jobs 2
python3 docs/com.mtk.map/validation/kernel_status.py /path/to/lmx --without-io --match 'MapIntegerRecord|MapVectorOffset|MapSizeSum|MapTextPrefix|MapVectorSize|MapVectorClear|MapVectorReserve|MapVectorCapacity|MapLinkPrefix|MapBytesFoldAscii'
```

## Что передать разработчикам ядра

Числа показывают вхождения конструкции в исходном тексте. Это не количество
независимых ошибок. Для каждой строки таблицы вставить выражение в тело
программы ниже и переводить отдельно. Для проверки вызова через поле
оставить в Model поле f. Для остальных его и Other можно удалить.

```lmx
Other:
    return: int
    go:
        return: 1
Model:
    a :int 1
    f :@ @(Other\go)
Probe:
    return: int
    run:
        x :@ @Model
        Model\f()
        return: 0
Probe\run()
```

| Мест | Выражение | Наблюдение |
|---:|---|---|
| 322 поля вида `:@ @(...)` | `Model\f()` | 15, вызов по пути через поле. Прямой вызов Other\go служит контролем |
| 60 | `merge(@Model, ())` | 15, вызов merge |
| 3 | `copy(())` | 15, вызов copy. Отдельно 388 объявлений throws в телах и два в сигнатурах, их сюда не включать |
| по 1 | `independent(immutable((absent :int 1)))` и `immutable(x)` | 15, отдельно для каждого имени |
| 23, 1, 1 | `sys.resize(x, 2)`, `sys.reserve(x, 4)`, `sys.capacity(x)` | заменить объявление x на `x :[]char`. Код 11, раздел 7l |

Индекс поля встречается 47 раз. На двух настоящих методах shift получен код
15 «An index of a member of a path is not written yet». Контроль проходит
на конкретном TYPE (код 0). Непрозрачный указатель в Mix требует правки у нас.

```lmx
Page:
    anchors :[2]int
Probe:
    p :@Page
    return: int
    run:
        return: p\anchors[0]
Probe\run(@Page)
```

Для fnptr взять первые десять строк io.lmx, перед ними MapThrows из contracts,
после них простой корень. Ниже получен код 11 на MapFileReadAPI.

```lmx
MapThrows:
    MapFailure
MapFileReadAPI :: (path :[]char; return: []char; throws: copy(@MapThrows))
MapFileWriteAPI :: (path :[]char; text :[]char; throws: copy(@MapThrows))
MapFilePort:
    readText :@MapFileReadAPI
    writeText :@MapFileWriteAPI
Probe:
    return: int
    run:
        return: 0
Probe\run()
```

## Что остаётся в библиотеке

Проставить конкретные TYPE там, где ещё требуется доступ к полям. Проверить
сигнатуры семи sys.toLmx и пяти sys.fromLmx. Простые вызовы с одним
аргументом дают код 11 на operand. По этому результату нельзя заключить,
что сериализации нет. Для MapFailure нужен обработчик со строкой []char.
При подстановке @char из native меняется тип полезной нагрузки. Действующая
[привязка](native/bind.awk) меняет также выделение памяти и адресацию
страниц. Удалять её можно после перевода потребителей и сравнения правок.
