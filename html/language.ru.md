# Язык LMX

1. [Грамматика](read.html?doc=grammar&lang=ru) — запись данных, выражений и разметки Mix.
2. [Семантика](read.html?doc=semantics&lang=ru) — значения, типы, вызовы и исполнение.
3. [Семантика на примерах](read.html?doc=guide&lang=ru) — от объявлений до изменения работающей программы.
4. [Типы и реализации](read.html?doc=operators%2Ftypes.ru.md&lang=ru) — примитивные типы и код их реализации.
5. [Примеры исходного кода](examples.html?lang=ru) — вызовы, связывание, массивы, выражения и обработка отказов.
6. [Операторы языка](operators.html?lang=ru) — базовые операторы и справочник по группам.
7. [Сравнительные примеры реализации на LMX шаблонов проектирования](patterns.html?lang=ru)
8. [Репозиторий проекта](https://github.com/michael0xf/LMX)
9. [Документы проекта LMX](index.html?lang=ru#project-documents)
10. [LMX Embedded и адаптеры для 21 языка](#embedded)

[Compact](#compact) и Full — две начальные комплектации LMX. В обеих есть ядро, его граф, [загрузчик модулей](verify-downloads.ru.md#installer) и переводчик. Compact начинает с небольшого набора модулей. Full — полностью загруженный Compact, вместе с оболочкой LMX Commander.

В настольном Compact откройте папку `LMX`, в SDK — `LMX-Embedded`. Для обновления подписанного каталога модулей выполните `./lmx-cli install list --online --yes` в Linux (x86-64, ARM64) или macOS, в Windows x64 используйте PowerShell и `.\lmx-cli.exe install list --online --yes`. [Команды для Android и RISC-V](verify-downloads.ru.md#abi1).

В **Windows NT x86** подключите `lmx.dll` из Compact к 32-разрядной программе. Заголовки и примеры есть в [репозитории](https://github.com/michael0xf/LMX/tree/main/lmx-dev/libraries/api). Проверьте библиотеку запуском `check.exe`. Для работы с модулями запустите `lmx.exe`. В GDI выберите Check, в Win32 Console выполните `lmx check`. Для установки Commander сначала обновите подписанный список через Update list online или `lmx install list --online --yes`. Встроенный список создан до публикации этих ZIP.

В **FreeDOS** CWSDPMI уже встроен в `LMX.EXE`. Команда `LMX` открывает графическое или текстовое меню загрузчика. Чтобы проверить подпись встроенного каталога, выполните `LMX check`. Команда `LMX install list` покажет доступные модули.

Чтобы запустить [LMX Commander](commander.ru.md), скачайте [полную сборку LMX](index.html?lang=ru#downloads). В Linux (x86-64, ARM64), Windows x64 и macOS можно также [установить Commander из Compact](verify-downloads.ru.md#commander-modules).

Тот же установщик работает и в полной сборке. Он покажет, какие компиляторы Си и версии Python доступны для вашей системы, и с вашего согласия установит выбранную версию. [Как установить GCC в Linux x86-64](verify-downloads.ru.md#compiler).

**Lingvamyxa (LMX)** — самоприменимый (написанный на самом себе) гомоиконный акторный язык парадигмы Live Programming с персистентным рантаймом.

<a id="interpreter"></a>
Встроенный в [Commander](commander.ru.md) **живой интерпретатор LMX** запускает программы без внешнего компилятора. Программа может на ходу менять собственный код, подгружать новые фрагменты и автоматически сохранять текущее состояние прямо в исходном тексте.

```lmx
observer:
    int:
        last := 0, total := 0
    return: int
    events:
        value :int
        remember:
            last := value
        accumulate:
            total += value
        @:
            first := @remember
            second := @accumulate
        notify:
            first(value)
            second(value)
    demo:
        events\notify(3)
        events\notify(8)
        return: total
```

LMX-пример паттерна [Observer](../docs/spec/patterns/05_observer_comparison.md). Один обработчик запоминает последнее число, другой складывает все полученные числа. После событий `3` и `8` у первого остаётся `8`, у второго — `11`. Вызов `observer\demo()` возвращает `11`.

**Кроссплатформенность и бутстрап.** LMX полностью реализован на самом LMX. Для переноса на новую платформу используется лишь компактный, автоматически генерируемый [C99-отпечаток ядра](https://github.com/michael0xf/LMX/tree/main/seed). Он компилируется на целевой системе и самостоятельно разворачивает остальное окружение.

**Интеграция с ИИ.** Рантайм LMX предоставляет [текстовый API](agents.ru.md) для LLM-агентов и одновременно служит MCP-сервером. Для навигации по работающей программе рантайм индексирует собственное текущее состояние в базе данных.

**Архитектура и модель данных.** Код и данные в LMX изоморфны — они представлены одними и теми же универсальными массивами. Поток атомов образует хранилище LMX, выражения входят в него как структуры операций и операндов. Структурно программа представляет собой лексический лес таких массивов, связанный в динамический граф. Детерминированная сериализация лексического дерева обеспечивает чистый `git diff` без переупорядочивания узлов.

**Акторная модель.** Независимо исполняющиеся части программы на LMX (акторы) взаимодействуют посредством [сообщений](operators/message.ru.md#base-message-operations). Эта архитектура единообразно масштабируется от локальных акторов с прямой адресацией в памяти до распределённых межмашинных взаимодействий с сетевой адресацией.

**[World Wide Mix](operators/basic.ru.md#wwm-api) (WWM).** С точки зрения WWM в мире существует всего один документ. Любая его часть, будь то целая библиотека, книга, глава или отдельный абзац, в свою очередь может рассматриваться как самостоятельный документ. Два соседних абзаца могут находиться на разных компьютерах, а над одним и тем же абзацем могут [одновременно работать](commander.ru.md#wwm) люди и программы.

**Единый синтаксис для любых данных.** При минимальном количестве правил и символов разметки грамматика LMX поддерживает описание иерархических и табличных структур, а также пересекающихся множеств — что особенно удобно для сложной разметки текста. Благодаря этому приложениям на LMX не нужны внешние форматы вроде JSON, XML или CSV — любые конфигурации, базы знаний и пользовательские данные описываются непосредственно средствами самого языка.

## Аналитическая типизация

Общие требования к данным выражаются абстрактными типами, в том числе для примитивов. В LMX отсутствуют неопределённые типы наподобие `any`. При обобщении тип служит параметром алгоритма, при перегрузке — ключом выбора реализации.

Например, уровень белого в восьмибитной шкале равен `255`, в нормированной — `1.0`.

```lmx
light:
    case:
        int:
            return: int
            white:
                return: 255
        double:
            return: double
            white:
                return: 1.0
```

Выражение `light\(choose(type(pixel)))\white()` вернёт `255` для `pixel :int` и `1.0` для `pixel :double`.

`satisfies` проверяет используемые поля на всех уровнях вложенности, к которым явно обращается принимающее выражение (`Consumer`), и совместимость примитивов по таблице конвертации actor. Дочерний actor наследует эту таблицу. Затем `satisfies` выполняет заданный `test` — аналитическую проверку поведения. Результат `satisfies` кешируется, в том числе при компиляции.

## Два уровня абстракции и гибридное исполнение

Язык объединяет два подмножества:

- *Низкоуровневое* — для системного программирования, прямой работы с памятью, управления ресурсами и критичных к задержкам задач (уровень C99).
- *Высокоуровневое* — для быстрой разработки бизнес-логики, работы с динамическими структурами, метапрограммирования и оркестрации (уровень Python).

Одну и ту же программу можно интерпретировать в контролируемой среде (**sandbox**) и исполнять как машинный код (**native execution**). Установку новой версии машинного кода на границе хода описывает [раздел о компиляции](LMX_semantics.ru.md#explicit-compilation).

LMX совмещает выразительность динамических языков со строгостью системных.

## Сравнение с другими языками

Для сравнения здесь используется **GoF** (Gang of Four) — классическая подборка 23 design patterns, повторяемых способов решения задач проектирования.

При явных контрактах, типизации и повсеместных операциях низкого уровня — таких как взятие адреса (@) — код на LMX для этих примеров в сумме на 15% короче кода на Python без необязательных аннотаций типов (5 817 против 6 870 непробельных символов).

[Сравнительные примеры реализации на LMX шаблонов проектирования](patterns.html?lang=ru).

**Встраиваемость.** В LMX предусмотрены ворота в [C99](LMX_semantics.ru.md#c-boundary) и [Python](LMX_semantics.ru.md#python-gateway). Через одни и те же ворота `py.*` можно обращаться как к внешнему, так и к встроенному интерпретатору Python.

<a id="modules"></a>**Модульность.** По запросу через [C API](read.html?doc=c-api&lang=ru) [встроенный установщик](read.html?doc=c-api&lang=ru#lmx_loader_apply) покажет список компонентов и установит или удалит выбранные, позволяя перейти от [Compact](#compact) к [Full](index.html?lang=ru#downloads) и обратно.

<a id="embedded"></a>
## LMX Embedded · адаптеры для 21 языка

Ядро LMX можно встроить в программу на любом языке, который поддерживает вызов функций Си. Эти функции объявлены в [`lmx.h`](c-api/lmx.h). [Адаптер](#adapters) передаёт им аргументы и возвращает результат в привычном для вашего языка виде.

[Комплект разработчика (SDK)](#compact-sdk) содержит библиотеку LMX, заголовочный файл, адаптеры и примеры. Выберите комплект для системы и процессора, на которых будет работать программа.

### Где проверяли адаптеры

<a id="adapter-tests"></a>

| Система и процессор | Проверенные языки |
| --- | --- |
| Linux x86-64 | Все 21 · библиотека и клиенты для glibc |
| Linux ARM64 | C, Python, Fortran · библиотека и клиенты для glibc |
| Linux RISC-V 64 musl | C · проверка в эмуляторе QEMU |
| Windows x64 | 18 из 21 · все, кроме Swift, Free Pascal, Fortran |
| Windows NT 4.0 SP6a · x86 | C, C++, CPython 2.4.4, Free Pascal, Fortran |
| Windows 11 · 32-разрядная программа | 19 из 21 · все, кроме Swift, Dart |
| macOS arm64 | 19 из 21 · все, кроме Free Pascal, Fortran |
| macOS Intel | 19 из 21 · все, кроме Free Pascal, Fortran |
| Android 11+ arm64 / Android 11+ x86-64 | Только сборка с библиотекой · C, C++ · приложение запускали в эмуляторе Android x86-64, клиенты для обоих процессоров — в эмуляторе QEMU |
| FreeDOS x86 | C, C++, MicroPython 1.24.1 |

<a id="adapters"></a>
### Подключение и примеры

- **C** · [lmx.h](c-api/lmx.h) · [Подключение](read.html?doc=c-api&lang=ru#availability) · [Пример](c-api/message.c)
- **C++** · [lmx.hpp](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/cpp/lmx.hpp) · [Подключение](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/cpp/README.md) · [Пример](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/cpp/check.cpp)
- **Python** · [адаптер lmx](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/python/lmx/_api.py) · [Подключение](read.html?doc=c-api&lang=ru#python-client) · [Пример](read.html?doc=c-api&lang=ru#messages) · [NT 4.0](https://github.com/michael0xf/LMX/blob/main/dev/k3-work/astra-web/x86/nt/python24/README.TXT) · [FreeDOS](https://github.com/michael0xf/LMX/blob/main/dev/k3-work/astra-web/x86/dos/mpy/README.TXT)
- **C#** · [Context.cs](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/dotnet/Lmx/Context.cs) · [Подключение](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/dotnet/README.md) · [Пример](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/dotnet/CSharp/Program.cs)
- **JavaScript · Node.js** · [index.js](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/node/index.js) · [Подключение](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/node/README.md) · [Пример](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/node/test.js)
- **TypeScript · Node.js** · [index.d.ts](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/node/index.d.ts) · [Подключение](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/node/README.md) · [Пример](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/node/test.ts)
- **Java** · [Lmx.java](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/jvm/src/lmx/Lmx.java) · [Подключение](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/jvm/README.md) · [Пример](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/jvm/Example.java)
- **PowerShell** · [Context.cs](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/dotnet/Lmx/Context.cs) · [Подключение](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/dotnet/README.md) · [Пример](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/dotnet/Example.ps1)
- **Go** · [lmx.go](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/go/lmx.go) · [Подключение](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/go/README.md) · [Пример](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/go/lmx_test.go)
- **PHP** · [Lmx.php](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/php/Lmx.php) · [Подключение](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/php/README.md) · [Пример](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/php/test.php)
- **Rust** · [lib.rs](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/rust/src/lib.rs) · [Подключение](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/rust/README.md) · [Пример](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/rust/src/lib.rs#L323)
- **Kotlin · JVM** · [Lmx.java](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/jvm/src/lmx/Lmx.java) · [Подключение](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/jvm/README.md) · [Пример](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/jvm/Example.kt)
- **LuaJIT** · [lmx.lua](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/luajit/lmx.lua) · [Подключение](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/luajit/README.md) · [Пример](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/luajit/test.lua)
- **Swift** · [LMX.swift](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/swift/LMX.swift) · [Подключение](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/swift/README.md) · [Пример](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/swift/main.swift)
- **Ruby** · [lmx.rb](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/ruby/lmx.rb) · [Подключение](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/ruby/README.md) · [Пример](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/ruby/test.rb)
- **Dart · Flutter Native** · [lmx.dart](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/dart/lib/lmx.dart) · [Подключение](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/dart/README.md) · [Пример](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/dart/example/check.dart)
- **Visual Basic .NET** · [Context.cs](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/dotnet/Lmx/Context.cs) · [Подключение](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/dotnet/README.md) · [Пример](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/dotnet/VisualBasic/Program.vb)
- **Zig** · [lmx.zig](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/zig/lmx.zig) · [Подключение](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/zig/README.md) · [Пример](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/zig/check.zig)
- **Julia** · [LMX.jl](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/julia/LMX.jl) · [Подключение](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/julia/README.md) · [Пример](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/julia/test.jl)
- **Free Pascal** · [lmx.pas](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/pascal/lmx.pas) · [Подключение](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/pascal/README.md) · [Пример](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/pascal/checkpas.pas)
- **Fortran** · [lmx.f90](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/fortran/lmx.f90) · [Подключение](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/fortran/README.md) · [Пример](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/fortran/example.f90)

<a id="compact"></a>
## Компактные сборки

[С окном](#compact-window) · [Для терминала](#compact-terminal) · [SDK для встраивания](#compact-sdk) · [Полные сборки](index.html?lang=ru#downloads)

[Адаптеры](#embedded) · [Результаты проверок](#adapter-tests) · [Как проверить архив по SHA-256](verify-downloads.ru.md#commander)

<a id="compact-files"></a>

- <a id="compact-window"></a>**Графические сборки**
    - [233-r38 · Linux x86-64 · графика](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-233-r38-linux-x86_64.zip) (11,26 МБ для скачивания, 46,03 МБ после распаковки)
    - [233-r38 · Linux ARM64 · графика](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-233-r38-linux-arm64-gnu.zip) (11,36 МБ для скачивания, 46,90 МБ после распаковки)
    - [233-r38 · Linux RISC-V 64 musl · графика](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-233-r38-linux-riscv64-musl.zip) (11,78 МБ для скачивания, 45,63 МБ после распаковки)
    - [233-r38 · Windows x64 · графика](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-233-r38-windows-x64.zip) (11,16 МБ для скачивания, 46,18 МБ после распаковки)
    - [233-r34 · Windows NT x86 · графика GDI · NT 4.0 SP6a · i686](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-233-r34-windows-nt4-x86.zip) (11,71 МБ для скачивания, 40,88 МБ после распаковки)
    - [233-r38 · macOS arm64 · графика](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-233-r38-macos-arm64.zip) (11,52 МБ для скачивания, 47,58 МБ после распаковки)
    - [233-r38 · macOS Intel · графика](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-233-r38-macos-x86_64.zip) (11,47 МБ для скачивания, 47,42 МБ после распаковки)
    - [233-r38 · Android 11+ arm64 · графика](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-233-r38-android.apk) (19,93 МБ для скачивания, 78,71 МБ после распаковки)
    - [233-r38 · Android 11+ x86-64 · графика](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-233-r38-android.apk) (19,93 МБ для скачивания, 78,71 МБ после распаковки)
    - [233-r36 · FreeDOS x86 · графика VGA/VESA](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-233-r36-freedos-x86.zip) (15,47 МБ для скачивания, 52,13 МБ после распаковки)
- <a id="compact-terminal"></a>**Терминальные сборки**
    - [233-r38 · Linux x86-64 · терминал](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-Terminal-233-r38-linux-x86_64.zip) (11,26 МБ для скачивания, 46,03 МБ после распаковки)
    - [233-r38 · Linux ARM64 · терминал](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-Terminal-233-r38-linux-arm64-gnu.zip) (11,36 МБ для скачивания, 46,89 МБ после распаковки)
    - [233-r38 · Linux RISC-V 64 musl · терминал](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-Terminal-233-r38-linux-riscv64-musl.zip) (11,78 МБ для скачивания, 45,63 МБ после распаковки)
    - [233-r38 · Windows x64 · терминал](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-Terminal-233-r38-windows-x64.zip) (11,15 МБ для скачивания, 46,16 МБ после распаковки)
    - [233-r34 · Windows NT x86 · терминал Win32 Console · NT 4.0 SP6a · i686](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-Terminal-233-r34-windows-nt4-x86.zip) (11,71 МБ для скачивания, 40,87 МБ после распаковки)
    - [233-r38 · macOS arm64 · терминал](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-Terminal-233-r38-macos-arm64.zip) (11,52 МБ для скачивания, 47,58 МБ после распаковки)
    - [233-r38 · macOS Intel · терминал](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-Terminal-233-r38-macos-x86_64.zip) (11,47 МБ для скачивания, 47,42 МБ после распаковки)
    - [233-r38 · Android 11+ arm64 · терминал](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-Terminal-233-r38-android-arm64.zip) (11,50 МБ для скачивания, 47,05 МБ после распаковки) · нужна оболочка
    - [233-r38 · Android 11+ x86-64 · терминал](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-Terminal-233-r38-android-x86_64.zip) (11,62 МБ для скачивания, 46,82 МБ после распаковки) · нужна оболочка
    - [233-r36 · FreeDOS x86 · терминал 80×25](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-Terminal-233-r36-freedos-x86.zip) (15,46 МБ для скачивания, 52,13 МБ после распаковки)

<a id="compact-sdk"></a>**SDK для встраивания**

- [233-abi1-r38 · Linux x86-64](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r38-linux-x86_64.zip) (7,97 МБ для скачивания, 34,24 МБ после распаковки)
- [233-abi1-r38 · Linux ARM64](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r38-linux-arm64-gnu.zip) (7,98 МБ для скачивания, 34,43 МБ после распаковки)
- [233-abi1-r38 · Linux RISC-V 64 musl](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r38-linux-riscv64-musl.zip) (7,78 МБ для скачивания, 33,42 МБ после распаковки)
- [233-abi1-r38 · Windows x64](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r38-windows-x64.zip) (8,01 МБ для скачивания, 34,78 МБ после распаковки)
- [233-abi1-r38 · macOS arm64](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r38-macos-arm64.zip) (8,08 МБ для скачивания, 34,75 МБ после распаковки)
- [233-abi1-r38 · macOS Intel](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r38-macos-x86_64.zip) (8,02 МБ для скачивания, 34,65 МБ после распаковки)
- [233-abi1-r38 · Android 11+ arm64 / Android 11+ x86-64](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r38-android.zip) (32,11 МБ для скачивания, 72,65 МБ после распаковки)

<a id="access"></a>В промышленности до сих пор обслуживают оборудование под управлением Windows 3.11. У миллионов студентов сто долларов в кармане бывают примерно так же часто, как день рождения. Все эти люди должны иметь возможность писать и дорабатывать программы без дорогих подписок и новейшего железа, подстраховывая свой мир от случайного разрушения передовых технологий.

<a id="author"></a>[Страница автора](https://michael0xf.github.io/lastcontact/michael0xf.html)
