# `->` и `::`: сигнатуры после уточнения единственного right

`->` сохраняет прежний порядок: сначала входные TYPE, **последний TYPE — результат**. Новая форма оператора получает один left и один right, поэтому несколько TYPE справа записываются одной группой. Потребитель TYPE читает элементы этой группы по своему договору; группировщик не превращает её в несколько аргументов оператора.

`::` объявляет имя по одному DATA-описанию. Имена переменных и инициализаторы не входят в тождество сигнатуры. Вычисляемое объявление `x :int f()` по-прежнему добавляет вход int; обычное определение структуры не добавляет входа. Чтение описания не вызывает f.

## 1. Простые и составные требования

Все строки таблицы — самостоятельные примеры. Model — доступная структурная модель.

| Объявление | Входы | Результат |
| --- | --- | --- |
| `` readValue :: `->`(int) `` | Нет | int |
| `` readValues :: `->`([]int) `` | Нет | []int |
| `` reset :: `->`(void) `` | Нет | void |
| `doubleValue :: int -> int` | int | int |
| `scale :: double -> double` | double | double |
| `add :: int -> (int int)` | int, int | int |
| `add3 :: int -> (int int int)` | int, int, int | int |
| `blend :: int -> (double double double)` | int, double, double | double |
| `textSize :: []char -> int` | []char | int |
| `joinText :: []char -> ([]char []char)` | []char, []char | []char |
| `combine :: []int -> ([]int []int)` | []int, []int | []int |
| `scaled :: []int -> (int []int)` | []int, int | []int |
| `inspect :: @Model -> int` | @Model | int |
| `change :: @Model -> (int void)` | @Model, int | void |
| `writeCell :: @int -> (int void)` | @int, int | void |

Полное требование массива/указателя остаётся одним TYPE. В TYPE-позиции `@Model` описывает тип указателя на модель; в VALUE-позиции `@Object` явно передаёт адрес существующей структуры. Это разные договоры потребления одного общего графа.

Упоминание Array TYPE в любой такой сигнатуре создаёт/интернирует его общее каноническое описание, в том числе для `@[]int`. Оно не создаёт экземпляр массива и не исполняет инициализатор. При последующем объявлении Array-формала возникает собственный дескриптор экземпляра; дальнейший actual в уже активный DATA копирует элементы в storage по [правилу длин](ARRAY_STORAGE.ru.md#array-lengths), не заменяя дескриптор и TYPE. Для alias существующего массива нужен указательный формал, например `readExisting :: @[]int -> int`. Полные длины всех осей выбирают fixed без capacity; неполные — dynamic. [Присваивание и DATA](LMX_semantics.ru.md#pointer-assignment).

## 2. Callable как один TYPE

```lmx
makeAdder :: int -> (int -> int)
invoke :: (int -> int) -> (int int)
compose :: (int -> int) -> ((int -> int) (int -> int))
transform :: (int -> int) -> ([]int []int)
thunkFactory :: int -> (`->`(int))
acceptThunk :: (`->`(int)) -> int
curried3 :: int -> (int -> (int -> int))
```

У makeAdder один вход int и callable-результат. У invoke два входа — callable и int. У compose два callable-входа и один callable-результат. Вложенный конструктор создаёт один полный TYPE; его служебные поля не превращаются в дополнительные внешние входы. Скобки обозначают реальные границы группы, не команду рекурсивно раскрывать описание типа.

## 3. Приоритет и равнозначные описания

Следующие записи — альтернативы одной сигнатуры, не последовательные переобъявления:

```lmx
f :: int -> (int int)
```

```lmx
f :: (int -> (int int))
```

```lmx
f :: `->`(int int int)
```

Приоритет `::` равен `sys.priority(":=")`, приоритет `->` — `sys.priority("+")`. Поэтому внешний конструктор группируется справа от `::`. Явный вызов ресивера `->` сохраняет свой вызовный договор; ограничение одного right относится к операндной форме. Порядок TYPE не меняется.

```lmx
Binary :: (int: a b; return: int)
AlsoBinary :: (int: first := 7, second := makeDefault(); return: int)
WithHelper :: (item :int makeDefault(); Helper: extra :int 3; return: int)
```

Binary и AlsoBinary совпадают по типовой сигнатуре. WithHelper имеет только один int-вход. Имена и defaults сохраняют собственные декларационные роли, но не выбирают реализацию и не участвуют в тождестве. makeDefault при извлечении типов не исполняется.

## 4. От сигнатуры к вызову

```lmx
Binary :: int -> (int int)

Addition:
    int: first second
    return: int
    apply:
        return: first + second

add :@Binary @(Addition\apply)
answer :int add(2 3)
```

Нормативный результат answer — 5. Имена first/second не должны совпадать с именами иной совместимой сигнатуры. Если существуют одноимённые структуры, нужная выбирается явно по индексу, а не по сигнатуре аргументов. Заполняются уже определённые DATA-места выбранной цели.

Источники нормы: [семантика](LMX_semantics.ru.md#fn-signature), [общая группировка](EXPRESSION_ALGORITHM.md), [конструктор](patterns/LMX_Fn_Receivers/src/fn_operand.lmx). Эти примеры задают ожидаемое поведение; исполнение настоящим ядром для этой редакции не заявляется.
