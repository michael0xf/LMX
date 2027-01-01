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

[Compact](#compact) — библиотека языка LMX с ядром, [загрузчиком модулей](verify-downloads.ru.md#installer), libcurl и их зависимостями. Графический и терминальный клиенты обращаются к одной библиотеке. Выберите Compact для своего приложения или Full для работы с панелями Commander. У каждого варианта есть сборка с окном и сборка для терминала.

В настольном Compact откройте папку `LMX`, в SDK — `LMX-Embedded`. Для обновления подписанного каталога модулей выполните `./lmx-cli install list --online --yes` в Linux x86-64 или macOS, в Windows x64 используйте PowerShell и `.\lmx-cli.exe install list --online --yes`. [Команды для Android и RISC-V](verify-downloads.ru.md#abi1).

В **Windows NT x86** подключите `lmx.dll` из Compact к 32-разрядной программе. См. `lmx.h`, `example.c`, `example.py` и `bindings/`. Проверьте библиотеку запуском `check.exe`. Для работы с модулями запустите `lmx.exe`. В GDI выберите Check, в Win32 Console выполните `lmx check`. Для установки Commander сначала обновите подписанный список через Update list online или `lmx install list --online --yes`. Встроенный список создан до публикации этих ZIP.

В **FreeDOS** CWSDPMI уже встроен в `LMX.EXE`. Команда `LMX` открывает графическое или текстовое меню загрузчика. Чтобы проверить подпись встроенного каталога, выполните `LMX check`. Команда `LMX install list` покажет доступные модули.

Чтобы запустить [LMX Commander](commander.ru.md), скачайте [полную сборку LMX](index.html?lang=ru#downloads). В Linux x86-64, Windows x64 и macOS можно также [установить Commander из Compact](verify-downloads.ru.md#commander-modules).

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

**Модульность через C API.** Встраиваемое ядро LMX можно подключить к приложению на любом языке с поддержкой C ABI. При необходимости встроенный установщик развернёт полную рабочую среду.


В Full, Compact и SDK для Linux, Windows x64, macOS и Android исходники ядра лежат в `core/src/kernel` и `core/lmx-dev/kernel-3/kernel`. У каждого дерева свой рецепт. Список файлов и их контрольные суммы находятся в `core/FILES.TSV`. При переносе программы сохраняйте все тексты LMX и структуру папок.

В Full также есть переводчик `LMX-Tool`, сценарии в `core/tools`, модули в `core/lmx-dev/libraries` и исходники приложений в `core/docs`. В архивах MIR и WASI переводчик предназначен для хоста Linux x86-64. Компилятор C и интерпретатор Python загрузчик устанавливает отдельно по запросу, если для вашей платформы есть пакет в каталоге.

После первого запуска приложения Android удерживайте значок и выберите «Исходники», чтобы сохранить ZIP. В самом APK исходники находятся в `assets/core`.

<a id="embedded"></a>
## LMX Embedded · адаптеры для 21 языка

[Скачать Compact для встраивания](#compact) · [Проверить архив](verify-downloads.ru.md#abi1) · [API библиотеки](read.html?doc=c-api&lang=ru)

В распакованном комплекте откройте папку с `lmx.h`. Файл `bindings/files.txt` перечисляет исходники в `bindings/`. Пакет Python лежит в `lmx/`, а в Android Compact Terminal — в `python/lmx/`. Подберите компилятор или среду исполнения под архитектуру библиотеки. Числа в таблице показывают, сколько языков представлено в архиве. Результаты проверок приведены отдельно.

| Платформа | Адаптеры и условия запуска |
| --- | --- |
| Linux x86-64, Windows x64, macOS arm64 и Intel | В комплектах Full, Compact и SDK есть адаптеры для 21 языка, включая Free Pascal (`pascal/lmx.pas`) и Fortran 2008 (`fortran/lmx.f90`). Подключите `liblmx.so` для glibc, `lmx.dll` или `liblmx.dylib` соответственно. |
| Android 11+ | 17 языков. Исключены Julia, PowerShell, Free Pascal и Fortran. В APK исходники лежат в `assets/adapters.zip`, библиотеки — в `lib/arm64-v8a/` и `lib/x86_64/`. В SDK выберите подкаталог `jniLibs/` для своего приложения. Для Java и Kotlin нужна JNA под Android. |
| Linux RISC-V 64 с musl | 15 языков, включая Fortran. Исключены Julia, LuaJIT, Free Pascal, C#, Visual Basic .NET и PowerShell. Соберите клиент для RV64GC с ABI LP64D. Для JVM нужна JNA под musl. |
| MIR и WASI · Preview | Библиотека `abi/liblmx.so` предназначена для программ на хосте Linux x86-64 с glibc. Панели MIR и модуль `lmx.wasm` работают отдельно от этой библиотеки. |

JavaScript и TypeScript используют Node.js с Koffi, Java и Kotlin — JVM с JNA, C#, Visual Basic и PowerShell — .NET 8. Для Dart нужен нативный FFI, для Go — cgo. Для проверки Compact запустите пример счётчика на [C](c-api/example.c) или [Python](c-api/example.py). [Примеры для Compact](https://github.com/michael0xf/LMX/tree/main/tools/embedded/test-compact/clients) показывают, как изменить поле документа и проверить код `LMX_UNAVAILABLE` при вызове `tools/list` без обработчика приложения. Для получения списка методов через `lmx_message` нужен обработчик приложения.

Состав зависит от платформы. Для Windows NT x86 в ZIP включены 19 адаптеров. Пять из них проверены в NT 4.0 SP6a, все 19 — в 32-разрядных процессах Windows 11. Для Free Pascal на NT 4.0 нужна совместимая RTL, см. `pascal/README.md`.

В каждом ZIP Windows NT x86 и FreeDOS лежат два дерева исходников ядра. В `SRC/kernel/` находится рабочая версия, в `SRC/verified/` — исходники проверенной самосборки с рецептом и программой Tool. В `SRC/FILES.TSV` указаны исходные имена и SHA-256. В Compact адаптеры языков уже в архиве рядом с библиотекой.

Full также содержит Commander, переводчик в `TOOL/`, модули в `MODULES/` и архив `SOURCE.ZIP` с полными именами файлов и сценариями сборки. На Windows NT x86 загрузчик и комплект для встраивания находятся в `abi/`, на FreeDOS — в `COMPACT/` и `ABI/`.

**Установка по требованию в Full и Compact 233-r31.** На FreeDOS распакуйте ZIP в корень диска, например в `C:\LMX`. Из папки `LMX` запустите `GET GCC` для установки компилятора или `GET PYTHON` для установки Python. Пакеты загружаются отдельно. Загрузчик проверяет [подписанный каталог](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/install/modules.v2.lmx) и SHA-256 архива. На NT 4.0 он устанавливает MinGW GCC 4.7.2 и CPython 2.4.4, на FreeDOS — DJGPP GCC 9.3.0 и MicroPython 1.24.1. Команда `PYTEST` проверяет работу адаптера на документе LMX. Для ВМ без сети используйте [локальную папку с пакетами](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/install/TOOLS.md).

В Full после установки GCC запустите `REBUILD` из `LMX`. На FreeDOS после каждой из двух перезагрузок вернитесь в `LMX` и повторите `REBUILD`. Перед запуском результата в FreeDOS перезагрузитесь и выполните `GCCENV`. Пересобранное ядро и его граф находятся в `OUT/`.

В Compact для NT 4.0 используйте `python24/` с CPython 2.4.4 x86. В FreeDOS для MicroPython 1.24.1 предназначен `ABI/MPY/`. Оба адаптера читают и изменяют целые поля документа. Интерпретаторы устанавливаются отдельно.

<a id="adapter-tests"></a>
- **Linux x86-64** · проверено адаптеров — 21 · библиотека и клиенты для glibc
- **Windows x64** · запущены все, кроме Swift, Free Pascal, Fortran
- **macOS arm64** · запущены все, кроме Free Pascal, Fortran
- **macOS Intel** · запущены все, кроме Free Pascal, Fortran
- **Android 11+ arm64 / Android 11+ x86-64** · проверена линковка C, C++ · APK в эмуляторе Android x86-64, клиенты arm64 и x86-64 в QEMU
- **FreeDOS x86** · C, C++, MicroPython 1.24.1
- **Linux RISC-V 64 musl** · проверен C · в QEMU
- **Windows NT x86 · NT 4.0 SP6a** · C, C++, CPython 2.4.4, Free Pascal, Fortran
- **Windows 11 · WOW64 (x86)** · C, C++, Python, C#, JavaScript, TypeScript, Java, PowerShell, Go, PHP, Rust, Kotlin, LuaJIT, Ruby, VB.NET, Zig, Julia, Free Pascal, Fortran

<a id="adapters"></a>
### Как подключить LMX к своему приложению

- **C** · [lmx.h](c-api/lmx.h) · [Подключение](read.html?doc=c-api&lang=ru#availability) · [Пример](c-api/message.c)
- **C++** · [lmx.hpp](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/cpp/lmx.hpp) · [Подключение](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/cpp/README.md) · [Пример](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/bindings/cpp/check.cpp)
- **Python** · [пакет lmx](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/api/python/lmx/_api.py) · [Подключение](read.html?doc=c-api&lang=ru#python-client) · [Пример](read.html?doc=c-api&lang=ru#messages) · [NT 4.0](https://github.com/michael0xf/LMX/blob/main/dev/k3-work/astra-web/x86/nt/python24/README.TXT) · [FreeDOS](https://github.com/michael0xf/LMX/blob/main/dev/k3-work/astra-web/x86/dos/mpy/README.TXT)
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

<a id="compact"></a>**Компактные сборки** · [Адаптеры и результаты проверок](#embedded) · [SHA-256](verify-downloads.ru.md#commander)

Compact — библиотека языка LMX с ABI 1 и загрузчиком модулей. Графический и терминальный клиенты используют одну и ту же библиотеку. В Windows NT x86 это `lmx.dll`, в FreeDOS — `LIBLMX.A`. Для встраивания в свою программу выберите комплект SDK с заголовками, адаптерами и примерами.

- <a id="compact-window"></a>**Графические сборки**
    - [233-r31 · Linux x86-64 · графика](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-233-r31-linux-x86_64.zip)
    - [233-r31 · Windows x64 · графика](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-233-r31-windows-x64.zip)
    - [233-r31 · macOS arm64 · графика](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-233-r31-macos-arm64.zip)
    - [233-r31 · macOS Intel · графика](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-233-r31-macos-x86_64.zip)
    - [233-r31 · Android 11+ arm64 · графика](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-233-r31-android.apk)
    - [233-r31 · Android 11+ x86-64 · графика](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-233-r31-android.apk)
    - [233-r31 · FreeDOS x86 · графика VGA/VESA](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-233-r31-freedos-x86.zip) · LIBLMX.A · ABI 1
    - [233-r31 · Linux RISC-V 64 musl · графика](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-233-r31-linux-riscv64-musl.zip)
    - [233-r31 · Windows NT x86 · графика GDI · NT 4.0 SP6a · i686](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-233-r31-windows-nt4-x86.zip) · lmx.dll · ABI 1 · XP SP3 и Windows 7 SP1 в ВМ не проверены
- <a id="compact-terminal"></a>**Терминальные сборки**
    - [233-r31 · Linux x86-64 · терминал](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-Terminal-233-r31-linux-x86_64.zip)
    - [233-r31 · Windows x64 · терминал](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-Terminal-233-r31-windows-x64.zip)
    - [233-r31 · macOS arm64 · терминал](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-Terminal-233-r31-macos-arm64.zip)
    - [233-r31 · macOS Intel · терминал](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-Terminal-233-r31-macos-x86_64.zip)
    - [233-r31 · Android 11+ arm64 · терминал](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-Terminal-233-r31-android-arm64.zip) · нужна оболочка
    - [233-r31 · Android 11+ x86-64 · терминал](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-Terminal-233-r31-android-x86_64.zip) · нужна оболочка
    - [233-r31 · FreeDOS x86 · терминал 80×25](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-Terminal-233-r31-freedos-x86.zip) · LIBLMX.A · ABI 1
    - [233-r31 · Linux RISC-V 64 musl · терминал](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-Terminal-233-r31-linux-riscv64-musl.zip)
    - [233-r31 · Windows NT x86 · терминал Win32 Console · NT 4.0 SP6a · i686](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-Terminal-233-r31-windows-nt4-x86.zip) · lmx.dll · ABI 1 · XP SP3 и Windows 7 SP1 в ВМ не проверены

<a id="compact-sdk"></a>**SDK для встраивания**

- [233-abi1-r31 · Linux x86-64](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r31-linux-x86_64.zip)
- [233-abi1-r31 · Windows x64](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r31-windows-x64.zip)
- [233-abi1-r31 · macOS arm64](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r31-macos-arm64.zip)
- [233-abi1-r31 · macOS Intel](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r31-macos-x86_64.zip)
- [233-abi1-r31 · Android 11+ arm64 / Android 11+ x86-64](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r31-android.zip)
- [233-abi1-r31 · Linux RISC-V 64 musl](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r31-linux-riscv64-musl.zip)

<a id="access"></a>В промышленности до сих пор обслуживают оборудование под управлением Windows 3.11. У миллионов студентов сто долларов в кармане бывают примерно так же часто, как день рождения. И те, кто обслуживает эти машины, и те, кто только учится, должны иметь возможность писать и дорабатывать программы без дорогих подписок и новейшего железа. Причём уже сегодня, не дожидаясь, пока все передовые технологии хором упадут из-за одной опечатки.

<a id="author"></a>[Страница автора](https://michael0xf.github.io/lastcontact/michael0xf.html)
