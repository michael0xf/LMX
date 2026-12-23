# Массив присвоен массиву другой длины: слова автора, книга, код

Запрос fable_pc (Поиск 2). Только чтение; решений не принимаю.

**Короткий ответ на вопрос:** нет. Ни одно предложение книги или автора не говорит, что делает native L2, когда длина источника известна только во время выполнения и больше длины получателя фиксированной длины. Книга говорит, что native L2 ничего не проверяет автоматически (`LMX_semantics.en.md:1435`), и что проверку индекса делают только L3 и интерпретатор (`:2029`), но для присваивания массивов такой фразы нет.

## A. Слова автора

- **23.12, `LMX_blog/2026-12-23-array-lengths-of-receiver-and-source.md`** (целиком, строки 1–11):
  - Вопрос Opus: «при присваивании массивов разной длины ядро молча копирует столько элементов, сколько есть в более коротком.» (это пересказ Opus, не автора).
  - Ответ автора, дословно (строки 5–8): «не понял что значит  меньшая. Если принимающий тип с фиксированной длиной то OK если он равен либо больше, если не фиксированной то capacity позволяет любую принять»
  - Итог агента (строка 11, не слова автора): «получатель с фиксированной длиной принимает массив, если его длина равна длине источника или больше… Правило одно для присваивания, для входа метода и для результата.»
- **02.12, `LMX_blog/2026-12-02-arrays-lmx-link.md:9`**: «присваивание массивов это именно копирование в storage, без изменения дескриптора того кому присваивают (иначе мы получим плохую ситуацию с length). Если нужно передавать ссылку -- есть указатели» (подтверждено; «плохая ситуация с length» — дословно).
- **02.12, там же, строка 11**: «все массивы, которые объявлены без указания точного размера -- динамические (там где указаны отдельные оси -- capacity выделяется пропорционально им). Память под массивы, у которых при создании указана вся длина осей, выделяется сразу и capacity у них нет -- они не меняют…» (подтверждено; обрезано в конце строки, полный текст — в файле).
- **14.12, `LMX_blog/2026-12-14-native-l2-checks-nothing.md`** (целиком): «1 -- нативный L2 пишет что хочет, это язык низкого уровня. Проверки по максимум в L3 и в интерпертаторе L2-L3» (строка 8, про запись через адрес в константу); «да, ничего не проверяет, это язык низкого уровня» (строка 14, про все защиты, включая модификаторы и инициализацию). Про длину массива в этой записи ничего нет.
- **16.12, `LMX_blog/2026-12-16-checks-no-more-than-jvm.md:7`**: «L2 интерп и L3 проверяют не больше чем проверяет JVM. Это и есть максимум» (подтверждено). Строка 15: «Там есть произвольные адреса -- почитай про обёртки, просто они есть как произвольные индексы массива» (подтверждено).
- **`sys.resize`, `sys.reserve`, capacity, «динамическ», запись за конец**: в `LMX_blog/` слов автора о `sys.resize` и `sys.reserve` не найдено; «динамическ» — только в записи 02.12 (выше). Запись за конец массива автор отдельно не разбирал.
- Журнал до 2 декабря: `git grep` по `sys.resize`, `resize`, `reserve`, `capacity` в `LMX_blog/` не дал новых слов автора (только q/-файлы агентов).

## B. Книга (`html/LMX_semantics.en.md`, раздел 12 «Arrays, storage and indexing», строки 1900–)

- `:1903` (12.1) — «A dynamic Array may allocate extra storage: its capacity is at least its length.» (строка 3 раздела)
- `:2008–2011`, «Storage and capacity» (строки 2005–2011):
  - «When all extents are specified, including zero extents, the descriptor and fixed storage are allocated when the instance is created. The length is immutable. The instance has no capacity, so `sys.capacity` and `sys.reserve` do not apply.»
  - «When any extent is unspecified, storage is dynamic. Its reserve is proportional to the written axes without a prescribed multiplier. Capacity is at least length; `sys.capacity` returns its current value.»
  - «`sys.reserve(S,n)` changes dynamic reserve alone. An admitted `sys.resize(S,n)` separately changes dynamic length/backing while retaining descriptor identity and respecting the written extents. It does not turn fixed storage into dynamic storage. Array assignment changes only elements.»
  - «Known or uniquely derivable dimensions come from TYPE and current length; capacity is never an access bound.»
- `:2008` (прямой текст о присваивании) — «Assignment checks the destination shape.» (строка 2005 раздела, про `@[]int` и `[2][3]int`)
- `:1524–1526` (9.2.11 Resize): «`sys.resize` preserves the descriptor address and moves storage when necessary.» Про отказ — ничего.
- `:1441`-ишный раздел 9.2 — «Assignment to a typed Array checks the type, shape and length and saves the required source values before writing. Resizing is a separate operation.» (таблица «Array place and Array value», строка 1848 в исходнике; отдельная строка таблицы в разделе 6.x)
- Про отказ (неудачное `sys.resize`/`sys.reserve`): в книге имени отказа для них нет; общий механизм отказа — `:1710`: «When the interpreter detects an operation error in a correctly constructed graph, it uses the implicit failure name `interpreter`.»
- **Индекс за концом в native L2**: `:2029` — «L3 and interpreted L2 check the final index once against `0 <= k < length(array)`. … index 6 fails with the implicit `interpreter` failure.» Про native L2 здесь нет.
- Общие строки о native L2: `:1435` — «**The limit of automatic checks.** Native L2 checks nothing automatically.»; `:1448` — «Once compiled, L2 operates on addresses, offsets and ready values. It performs no runtime name lookup, modifier handling or automatic checks.»; `:2317` — «Native L2 uses its machine contract.»
- Рост по политике: `:2009` — «Its reserve is proportional to the written axes without a prescribed multiplier.»

## C. Код

- **`sys.reserve`** — `lmx-dev/kernel-3/kernel/arrays.lm2:197–232`: «sys\reserve(S, n): the capacity of a dynamic Array becomes at least count; its length and its elements stay». Отказы — `return: 1` (`:199`, `:203`, `:207`), успех — `return: 0`. Исключения нет; отказ — код возврата `1`.
- **`sys.resize`** — `arrays.lm2:233–255`:
  - `:238`: `if: ... arena_description_count\admits(arena description count) = 0` → `return: 1`.
  - `:244`: «growth reserves the capacity first (the length stays)»; `if: count > old_capacity && reserve() != 0` → `return: 1`.
  - `:252–253`: `item\length := count`, `return: 0`.
  - Отказ — код возврата `1`, без имени отказа и без исключения.
- **Присваивание массивов** — `arrays.lm2:430–451` (метод с `destination` и `source`):
  - `:437` — `count :size_t length(destination)`;
  - `:438–439` — `if: length(source) < count` → `count := length(source)`: **копируется столько, сколько в более коротком**, и отказа при более длинном источнике здесь нет;
  - `:445–450` — копирование `count` элементов в storage, `return: 0`.
  - Сравнения двух длин в методе есть (`:438`), но результат только сокращает `count`, отказа по длине нет.
- Копия элементов в другом месте (`arrays.lm2:405–415`): `while: index < length(destination) && index < length(source)` — тот же приём: минимум из двух длин.

## Одна строка

Нет предложения, которое говорит, что делает native L2, когда источник длиннее получателя фиксированной длины: книга говорит только, что native L2 ничего не проверяет (`LMX_semantics.en.md:1435`), а код `arrays.lm2:438–439` (интерпретированный путь ядра) копирует минимум длин без отказа — это факт кода, не правило языка.
