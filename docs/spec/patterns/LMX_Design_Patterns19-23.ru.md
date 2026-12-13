# Шаблоны проектирования на Lingvamyxa: 19–23

Каждый раздел показывает один способ организовать программу. Прочитайте условие, проследите за вызовами и сопоставьте полученный ответ с числом в таблице. По ссылке рядом с названием можно сравнить решения на восьми языках.

## Правила чтения

Каждый пример — самостоятельная программа. Внешний вызов указан рядом с результатом. Сначала найдите структуру с данными, затем проследите, как методы читают и меняют её поля.

Родительская структура метода называется DATA, его тело — CODE. В DATA находятся общие поля и описание результата `return`. Локальные переменные CODE принадлежат отдельному вызову. Как долго сохраняются общие данные, объясняет [памятка о кадрах](README.md#кадр-data-сохраняется-через-вложенные-data).

Ссылка позволяет выбирать действие во время работы. `@: selected := @twice` сохраняет метод, `selected := @thrice` меняет выбор, а `selected(...)` выполняет вызов. [Ссылки и сигнатуры](../LMX_semantics.ru.md#fn-signature).

Отступы задают вложенность. Пустая строка закрывает открытые обычные блоки до корня; `---` позволяет явно завершить внутреннюю структуру и продолжить внешнюю. Поэтому пустые строки в листинге имеют смысл. [Границы блоков](../LMX_grammar.ru.md#levels).

Остальные приёмы объясняются рядом с использующими их примерами. Для общего обзора служит [памятка по структурам, ссылкам и связыванию](README.md#основные-приёмы-в-lmx-примерах).

## Сводная таблица

[Excel с формулами](LMX_Comparison_19-23.xlsx) · [PDF](LMX_Comparison_19-23.pdf)

Измерены непробельные символы основного прикладного листинга, включая объявления, импорты, необходимые оболочки и demo. Внешний запуск, main, печать, тесты и runtime не включены. Имена не нормализованы; Python без необязательных аннотаций. Отношения вычислены из сумм, а не как среднее отношений по отдельным шаблонам. Отдельный поясняющий DATA-фрагмент в Interpreter исключён; строка его использования через `copy` включена.

| Язык | Всего непробельных символов, 19–23 | К размеру LMX |
| --- | ---: | ---: |
| LMX | 1468 | 1,00× |
| Python | 1627 | 1,11× |
| Java | 1970 | 1,34× |
| C++ | 1778 | 1,21× |
| C# | 2144 | 1,46× |
| TypeScript | 1957 | 1,33× |
| Go | 1848 | 1,26× |
| Rust | 2165 | 1,47× |

## 19. Singleton — Одиночка

Одиночка даёт разным частям программы доступ к одному экземпляру.

Дважды запрашиваем настройки. Через первую ссылку записываем 7 в поле `value`, затем читаем его через вторую.

[Сравнить восемь решений](19_singleton_comparison.md)

Один провайдер повторно выдаёт ссылки на один и тот же объект настроек.

```lmx
Settings:
    int: value := 0
    return: @
    get:
        return: @Settings

Demo:
    return: int
    run:
        @:
            first := Settings\get()
            second := Settings\get()
        first\int\value := 7
        return: second\int\value
```
**Вызов:** `Demo\run()`. **Ожидаемый результат: 7.**

Оба вызова get возвращают тот же Settings. Прямая запись first\value меняет его поле, поэтому second\value читает 7. Каждый demo явно записывает 7, так что повторный запуск даёт тот же результат. Проверка дополнительно меняет поле через вторую ссылку и читает его через первую.

В этом сценарии единственный объект предоставляется в пределах одного последовательного контекста; в LMX это один `Message`. Гарантия относится к повторному обращению к тому же провайдеру. Другую структуру настроек по-прежнему можно создать или скопировать явно. Межпроцессная уникальность и одновременная инициализация требуют отдельного решения.

В сравнительном варианте Rust тот же контекст задаёт `thread_local`. Копирование `Rc` создаёт ещё одну ссылку на настройки, а `Cell` позволяет менять их числовое поле без блокировки в этом последовательном сценарии.

**LMX: 154** непробельных символов. [Сравнение на восьми языках](19_singleton_comparison.md).

[Refactoring.Guru — Singleton](https://refactoring.guru/design-patterns/singleton) · [Refactoring.Guru — Singleton in Python](https://refactoring.guru/design-patterns/singleton/python/example)

## 20. Abstract Factory — Абстрактная фабрика

Абстрактная фабрика создаёт семейство объектов, рассчитанных на совместную работу.

Для одной темы нужны кнопка и рамка. Фабрика `Light` даёт им значения 1 и 10, а `Dark` — 2 и 20. Метод `render` передаёт кнопку рамке той же темы. Получаем 11 и 22.

[Сравнить восемь решений](20_abstract_factory_comparison.md)

Один потребитель получает два согласованных продукта от выбранного семейства фабрики.

<!-- counted-lmx: primary -->
```lmx
Button:
    int: value
    return: int
    render:
        return: value

Frame:
    int: value
    @: button
    return: int
    render:
        return: value + button\render()

Light:
    int: theme := 1
    return: @
    button:
        return: derive(@Button, (int: value := theme))
    frame:
        return: derive(@Frame, (int: value := theme * 10))

Dark: merge(@Light, (int: theme := 2))

Client:
    @: factory
    return: int
    render:
        @: button := factory\button(), frame := factory\frame()
        return: frame\render(button := button)
    demo:
        return: render(factory := @Light) + render(factory := @Dark)
```
`derive` создаёт продукт из выбранного прототипа и полей настройки. Для кнопки изменяется `value`, для рамки — её собственное `value`; данные фабрики используются для вычисления этих значений.

**Вызов:** `Client\demo()`. **Ожидаемый результат: 33.**

Client\render(factory := @Light) получает кнопку 1 и рамку 10, затем Frame.render вызывает Button.render и возвращает 11. Тот же Client\render(factory := @Dark) получает 2 и 20 и возвращает 22. Семейство выбирается одним аргументом фабрики, оба продукта создаются через неё. Повторные вызовы фабричных методов создают отдельные продукты.

Совместимость здесь обеспечивает способ создания: потребитель получает оба продукта от одной фабрики. Кнопки и рамки имеют общий формат, а темы отличаются настройками. Если потребитель намеренно смешает продукты разных фабрик, сама эта схема не запретит такое действие.

Поэтому сравнение сосредоточено на выборе семейства во время работы программы. В варианте C++ фабрика представлена двумя указателями на функции; они выполняют ту же роль, что методы `button` и `frame` в LMX.

**LMX: 444** непробельных символов. [Сравнение на восьми языках](20_abstract_factory_comparison.md).

[Refactoring.Guru — Abstract Factory](https://refactoring.guru/design-patterns/abstract-factory) · [Refactoring.Guru — Abstract Factory in Python](https://refactoring.guru/design-patterns/abstract-factory/python/example)

Ниже тот же способ создания записан через `merge`: прототип объединяется с полями настройки, а результат группируется в один возвращаемый продукт. Состав полей и оба семейства остаются теми же. Полное определение `derive` приведено в сравнительном файле.

### Процедурный аналог — вне основного подсчёта

<!-- uncounted-lmx: alternative -->
```lmx
Button:
    int: value
    return: int
    render:
        return: value

Frame:
    int: value
    @: button
    return: int
    render:
        return: value + button\render()

Light:
    return: @
    button:
        return: (merge(@Button, (int: value := 1)))
    frame:
        return: (merge(@Frame, (int: value := 10)))

Dark:
    return: @
    button:
        return: (merge(@Button, (int: value := 2)))
    frame:
        return: (merge(@Frame, (int: value := 20)))

Client:
    @: factory
    return: int
    render:
        @: button := factory\button(), frame := factory\frame()
        return: frame\render()
    demo:
        return: render(factory := @Light) + render(factory := @Dark)
```
## 21. Flyweight — общее состояние глифов

Приспособленец позволяет многим объектам пользоваться общей неизменной частью данных.

Вид знака определяет ширину. По ключу 0 дважды получаем один тонкий знак шириной 2, по ключу 1 — широкий знак шириной 3. Место на строке передаём отдельно. Метод `render` вычисляет `10 * width + position`.

[Сравнить восемь решений](21_flyweight_comparison.md)

Повторные запросы вида возвращают один общий объект, а каждое использование передаёт собственное внешнее состояние.

<!-- counted-lmx: primary -->
```lmx
glyphs:
    int: kind
    return: @
    immutable: thin: int: width := 2
    immutable: thick: int: width := 3
    get:
        if: kind = 0
            return: @thin
        return: @thick
    drawing:
        @: glyph
        int: position
        return: int
        render:
            return: glyph\int\width * 10 + position
        demo:
            @:
                first := get(0)
                second := get(0)
                third := get(1)
            return: render(first 3) + render(second 7) + render(third 1)
```
**Вызов:** `glyphs\drawing\demo()`. **Ожидаемый результат: 81.**

`first` и `second` ссылаются на один `thin`, `third` — на другой объект `thick`. `render` читает именованное поле `width`, а позицию получает отдельно: `23 + 27 + 31 = 81`. В Python используется та же модель именованного поля — `@dataclass(frozen=True)` с `width: int`, а не одноэлементный tuple.

`drawing` вложена в `glyphs`, поэтому `get` виден лексически. DATA методов `render` и `demo` — `drawing`, DATA метода `get` — `glyphs`. Внутри корневого блока нет пустых строк. Последний `return` находится внутри CODE метода `demo` и возвращает его результат; это не trailer, и маркер закрытия не требуется. `render(first 3)` передаёт два позиционных аргумента.

`immutable` защищает общую ширину от изменения; const-имя само по себе не означает неизменяемость содержимого. Во всех восьми версиях пул заранее содержит два глифа. Динамического кэша и вытеснения нет. Поле `width` представляет общий набор свойств, который может быть больше; пример показывает разделение состояния и идентичность, а не измеренный выигрыш памяти. В Go неизменяемость общих данных остаётся контрактом API.

**LMX: 293**, **Python: 309** непробельных символов. [Сравнение на восьми языках](21_flyweight_comparison.md).

[Refactoring.Guru — Flyweight in Python, conceptual example](https://refactoring.guru/design-patterns/flyweight/python/example)

Исправлен отступ последнего return: он принадлежит CODE demo. Непробельный размер не меняется. Прежний исходник сохранён ниже и исключён из подсчёта.

### Прежний вариант LMX — не входит в подсчёт символов

<!-- uncounted-lmx: procedural -->
```lmx
glyphs:
    int: kind
    return: @
    immutable: thin: int: width := 2
    immutable: thick: int: width := 3
    get:
        if: kind = 0
            return: thin
        return: thick
    drawing:
        @: glyph
        int: position
        return: int
        render:
            return: glyph\width * 10 + position
        demo:
            @:
                first := get(0)
                second := get(0)
                third := get(1)
        return: render(first 3) + render(second 7) + render(third 1)
```
## 22. Mediator — согласование двух компонентов

Посредник координирует несколько объектов, которые сообщают ему о своих действиях.

Переключатель включает питание и передаёт событие 1. Метод `notify` включает вентилятор. Когда вентилятор останавливается, событие 2 переводит переключатель в выключенное состояние.

[Сравнить восемь решений](22_mediator_comparison.md)

Два компонента сообщают о своих действиях посреднику; только он определяет реакцию другого компонента.

```lmx
Room:
    control:
        int: enabled := 0
        toggle:
            node\int\enabled := 1 - node\int\enabled
            notify(event := 1)
    ---
    fan:
        int: running := 0
        stop:
            node\int\running := 0
            notify(event := 2)
    ---
    int: event
    notify:
        if: event = 1
            fan\int\running := control\int\enabled
        if: event = 2
            control\int\enabled := 0

Demo:
    return: int
    run:
        @: room := (merge(@Room, ()))
        room\control\toggle()
        int: first := room\fan\int\running
        room\fan\stop()
        return: first * 10 + room\control\int\enabled
```
**Вызов:** `Demo\run()`. **Ожидаемый результат: 10.**

После toggle оба флага равны 1, поэтому first = 1. Вызов stop обнуляет running, а посредник обнуляет enabled. Итог: 1 × 10 + 0 = 10. Обратная реакция показывает, что это двустороннее согласование через посредника.

Синхронный пример с двумя фиксированными компонентами и двумя событиями. Событие задаёт отправителя однозначно; общий реестр подписчиков не нужен. Прямые записи посредника не генерируют новых событий, поэтому цикл уведомлений не возникает. В Rust локальное замыкание посредника и Cell обеспечивают ту же связь без циклического владения. Копирование уже связанного C++ Room и перенос компонентов между посредниками не входят в сценарий.

**LMX: 395** непробельных символов. [Сравнение на восьми языках](22_mediator_comparison.md).

[Refactoring.Guru — Mediator in Python, conceptual example](https://refactoring.guru/design-patterns/mediator/python/example)

## 23. Interpreter — сохранённое выражение и пользовательский операнд

Интерпретатор задаёт смысл выражения и позволяет вычислять его с разными данными.

Операция `add` складывает левое и правое значения. Выражение `(n add 3) add n` при `n = 2` даёт 7, а при `n = 5` даёт 13. Пример возвращает сумму этих результатов.

[Сравнить восемь решений](23_interpreter_comparison.md)

Одно сохранённое выражение `(x + 3) + x` вычисляется при двух значениях переменной. LMX хранит его в графе метода `calculate`, где переменная называется `n`; Python сохраняет ту же композицию в замыкании `tree`.

### Прикладной код — входит в подсчёт

<!-- counted-code: LMX -->
```lmx
operands:
    lmx: T
    T: left
    operatorPriority: "+"
    T: right
    required: left right
    return: T
    add:
        return: left + right
    example:
        int: n
        return: int
        calculate:
            return: (n add 3) add n
        demo:
            return: calculate(2) + calculate(5)
```
**Вызов:** `operands\example\demo()`. **Ожидаемый результат: 20.** Внешний вызов в подсчёт не входит.

`calculate(2)` вычисляет `(2 + 3) + 2 = 7`, `calculate(5)` — `(5 + 3) + 5 = 13`; `demo` складывает результаты. DATA этих двух методов — вложенная группа `example`. Метод `add` виден из неё лексически, поэтому отдельный `import` не нужен. DATA самого `add` — `operands`.

Первый вход `lmx` получает общий тип операции. `operatorPriority` разделяет левую и правую стороны, по одному аргументу с каждой стороны. Способ применения определяется присутствующими сторонами и `required`. Явный `depth` передают последним по имени.

Группа может быть целым аргументом: в `(a b) op (c d)` оператор получает две группы и сам определяет способ их чтения. Сначала выбираются вхождения в выражении, затем вычисляются востребованные значения. Поэтому группировка сохраняет возможность передать и изменяемое место, и ещё не вычисленную форму. [Правила операторов](../EXPRESSION_GROUPING.md).

**LMX: 182** непробельных символа, 314 символов с пробелами и переводами строк, 16 строк. **Python: 185** непробельных символов. [Сравнение на восьми языках](23_interpreter_comparison.md).

[GoF — Interpreter, intent, grammar, participants and sample code (MIT-hosted text)](https://people.csail.mit.edu/addy/pattern/pat5c.htm)
