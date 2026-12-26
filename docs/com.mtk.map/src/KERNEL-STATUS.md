# Mix на Tool 218 · 25 декабря

Первый общий отказ возникает при записи объявления указателя на функцию из
[io.lmx](io.lmx). Даже для вызова `MapIntegerRecord\make(0)` читатель
отвергает строку с `fnptr: MapFileReadAPI` (код 14, незакрытое точное имя,
строка 29, колонка 42). Последний байт диагностики меняется между запусками.
Без обёртки, прямо из R0, получен также код 11 на имени этого типа.
Просьба проверить время жизни текста типа и вывод двух сигнатур с `throws`.

## Опись

Linux x86-64, seed `c668f0e54`. Все 18 исходников прочитаны до семантического
разбора. В порядке из [README](../README.md) после bytes добавлен placement,
который нужен storage. Считаю тела на втором уровне, включая четыре тела
MapWorldLocal. Поля со ссылками на CODE и сигнатуры в счёт не входят.

В колонке C указан минимум подтверждённых определений в сгенерированном C
при отдельных вызовах без io. Ноль означает отсутствие подтверждения.
Для io проверен полный граф. Диагностика относится к первому телу или
следующей показательной пробе. Это проверка перевода, без запуска вызовов
с фиктивными аргументами. Качество аргументов и типы самого черновика влияют
на результат. Прогон всех точек входа в полном графе ведётся отдельно.

| Файл | Тел | C | Первая проверенная граница |
|---|---:|---:|---|
| contracts | 1 | 1 | make возвращает адрес, срок жизни надо проверить отдельно |
| collections | 90 | 2 | sum с обработчиком []char и offset проходят. create останавливается на copy. В hash не распознан i64 |
| bytes | 49 | 0 | view, операция var@ |
| placement | 4 | 0 | register, повторное объявление scope в общей группе |
| storage | 42 | 0 | allocateId, доступ к полю. Обе shift останавливаются на anchors[i] |
| cursor | 39 | 0 | create, вызов через поле locate |
| values | 17 | 0 | equal, сравнение != |
| dictionary | 15 | 0 | same, MapNil распознан как шаг цикла |
| tags | 17 | 0 | create, вызов через поле length |
| scope | 13 | 0 | context, position не разрешён как метод |
| anchors | 9 | 0 | create, merge |
| persistence_marks | 4 | 0 | add, вызов через поле size |
| api | 26 | 1 | starts проходит отдельно, в полном графе проверить fnptr |
| io | 14 | 0 | save, доступ к полю. На простом корне отказ в MapFileReadAPI |
| factory | 26 | 0 | run, вызов через поле terminal |
| bunch_metadata | 3 | 0 | capture, position не разрешён как метод |
| concurrency | 16 | 0 | build, merge |
| transfer | 7 | 0 | start, операция \|\| |
| **Всего** | **392** | **4** | |

[Скрипт](../validation/kernel_status.py) собирает один граф из исходных
текстов, по очереди делает достижимым каждое тело, перехватывает MapFailure.
Каждая проба получает чистый каталог. Результат C требует определения группы
в продукте. Проверка `--without-io` нужна для локализации общей ошибки.

```sh
python3 docs/com.mtk.map/validation/kernel_status.py /path/to/lmx --jobs 2
python3 docs/com.mtk.map/validation/kernel_status.py /path/to/lmx --without-io --match 'MapIntegerRecord|MapVectorOffset|MapSizeSum|MapTextPrefix'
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

Проставить конкретные TYPE там, где требуется доступ к полям, проверить
пять объявлений i64, разделить повторные формалы placement. Проверить
сигнатуры семи sys.toLmx и пяти sys.fromLmx. Простые вызовы с одним
аргументом дают код 11 на operand. По этому результату нельзя заключить,
что сериализации нет. Для MapFailure нужен обработчик со строкой []char.
При подстановке @char из native меняется тип полезной нагрузки. Действующая
[привязка](native/bind.awk) меняет также выделение памяти и адресацию
страниц. Удалять её можно после перевода потребителей и сравнения правок.
