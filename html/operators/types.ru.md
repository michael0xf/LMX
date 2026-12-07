# Типы и реализации

[Базовые операторы](basic.ru.md) · [Все группы операторов](../operators.ru.md) · [Каталог документов](../catalog.ru.md)

Справочник связывает типы LMX из DATA адаптеров с их нативным представлением и кодом реализации. Машинные значения C99 сохраняют представление целевой платформы. Внешние объявления сохраняют точный тип из заголовка, а библиотечные числа используют указанные ниже реализации. Полные контракты описаны в [реестре типов](../../docs/core_catalog/types/README.ru.md#type-registry) и [интерфейсе L2 с C](../../docs/spec/L2_spec_ru.md#c-argument-types).

`c.T` обозначает нативное имя `T`. Запись `c.lmx_…` ниже обозначает имя сгенерированного алиаса: DATA и справка конкретного метода содержат его полное имя с компонентом и хешем. Алиас сохраняет объявление C и не вводит новый примитив.

<a id="machine-types"></a>
## Значения C99 и нативные имена

| Тип LMX | Нативное представление или преобразование | Назначение | Конкретная библиотека и код реализации |
| --- | --- | --- | --- |
| `int` | C `int`. | Машинное целое с диапазоном целевой платформы. | Целевой компилятор C99; `SCALARS` и `type_requirement` в [native_bindings.py][native-generator]. |
| `unsigned` | C `unsigned int`. | Беззнаковое машинное целое. | Целевой компилятор C99; тот же [генератор нативных объявлений][native-generator]. |
| `char` | C `char`, включая знаковость на целевой платформе. | Хранение символов или байтов по контракту API. | Целевой компилятор C99; [native_bindings.py][native-generator]. |
| `float`, `double` | C `float`, `double`. | Машинные числа с плавающей точкой в выбранном представлении C. | Целевой компилятор C99; [native_bindings.py][native-generator]. |
| `size_t` | C `size_t` из нативных заголовков. | Размеры объектов, количества элементов и длины буферов. | `<stddef.h>` целевой библиотеки C и заголовок выбранного API; [native_bindings.py][native-generator]. |
| `c._Bool`, `c.short`, `c.long`, `c.ptrdiff_t`, `c.uint32_t`, `c.wchar_t` | Точный тип C или typedef с одним именем; сохраняются требования стандартного заголовка и доступности на целевой платформе. | Остальные машинные значения без угадывания размера и подмены другим typedef. | Целевой компилятор C99 и заголовки; `type_requirement` в [native_bindings.py][native-generator] сохраняет нативное имя. |
| `c.lmx_…` для составного имени скаляра | Сгенерированный typedef C сохраняет, например, `signed char`, `unsigned long long` или `long double`. | Сохранить полную запись нативного скалярного типа. | Целевой компилятор C99; `alias_declaration` и `emit_header` в [native_bindings.py][native-generator]. |
| `c.T`, например `c.LIBSSH2_SESSION` | Библиотечный typedef, запись или enum с точным исходным объявлением. | Значение конкретного нативного API и варианта сборки. | Заголовок библиотеки, определяющий тип; в данном примере [libssh2/include/libssh2.h][libssh2-header]. [Генератор][native-generator] подключает выбранный заголовок. |

Это формы, которые использует генератор нативных адаптеров. В обычном исходном коде L2 доступны также машинные имена выбранного профиля компилятора; их список и соответствие C записаны в [model.py][bootstrap-model] и `SCALAR_C` в [compiler.py][bootstrap-compiler]. Для конкретного адаптера точную запись определяет его DATA.

<a id="compound-types"></a>
## Указатели, массивы и callbacks

| Тип LMX | Нативное представление или преобразование | Назначение | Конкретная библиотека и код реализации |
| --- | --- | --- | --- |
| `@`, `@int`, `@c.T`, `@@char` | Соответственно `void *`, `int *`, `T *`, `char **` для этих форм без квалификаторов. | Нативные адреса с направлением доступа, границами и временем жизни по контракту API. | Целевой C ABI; `type_requirement` в [native_bindings.py][native-generator]. |
| `c.lmx_…` для квалифицированного указателя | Точный typedef сохраняет `const`, `volatile`, `restrict` и каждый уровень указателя, например `const char *` или `char * const *`. | Сохранить права чтения, квалификацию указателей и нативные требования к aliasing. | `type_source`, `alias_declaration` и `emit_header` в [native_bindings.py][native-generator] вместе с исходным заголовком. |
| `c.lmx_…` для нативного параметра-массива | Правило C преобразует в указатель только внешнее измерение массива; внутренние измерения и квалификаторы сохраняются. | Передать нативное хранилище массива с объявленной формой. | `alias_declaration` в [native_bindings.py][native-generator]. Массив языка `[]T` или `[N]T` сохраняет собственный дескриптор; [преобразование нативного хранилища](../../docs/spec/L2_spec_ru.md#lowlevel-array) учитывает форму и время жизни. |
| `c.SDL_CompareCallback` | Существующий typedef `int (SDLCALL *)(const void *, const void *)` уже содержит указатель. | Нативная функция сравнения с соглашением вызова SDL. | [SDL3/SDL_stdinc.h][sdl-stdinc] определяет typedef, [SDL3/SDL_begin_code.h][sdl-begin] — `SDLCALL`. |
| `@c.T` для функционального typedef; `c.lmx_…` для явного указателя на функцию | Точные результат, аргументы, указатель и соглашение вызова. Функциональный typedef в параметре C получает требуемое преобразование в указатель. | Нативные callbacks с полностью сохранённой сигнатурой. | Исходный заголовок и `type_requirement` / `alias_declaration` в [native_bindings.py][native-generator]. |

Квалификаторы C в нативном typedef сохраняют смысл C. Собственные правила языка для `const` и `immutable` описаны в разделе [квалификации](../LMX_semantics.ru.md#qualification).

### Конкретные библиотечные объявления

| Тип LMX | Нативное представление или преобразование | Назначение | Конкретная библиотека и код реализации |
| --- | --- | --- | --- |
| `@char` либо точный квалифицированный `c.lmx_…` для аннотированного буфера SDL | Например, `SDL_OUT_Z_CAP(maxlen) char *` разрешается в `char *`; ёмкость и право записи сохраняются в контракте аргумента. | Входные и выходные буферы SDL. Аннотация анализа сообщает сведения для контракта. | Определения аннотаций и объявления функций в [sdl3/include/SDL3/SDL_stdinc.h][sdl-stdinc]; `resolve_parameter` в [native_type_resolution.py][native-resolver]; выпуск typedef в [native_bindings.py][native-generator]. |
| `c.lmx_systems_libssh2_…` | Макросы callbacks раскрываются в типизированные указатели на функции. Например, `LIBSSH2_ALLOC_FUNC((*callback))` даёт `void *(*callback)(size_t, void **)`. | Выделение, перераспределение и освобождение памяти, подпись публичным ключом, ответы keyboard-interactive, подпись ключом безопасности и смена пароля. | Семь объявлений макросов в [libssh2/include/libssh2.h][libssh2-header]; callbacks памяти сохраняются и вызываются в [libssh2/src/session.c][libssh2-session], callbacks аутентификации — в [libssh2/src/userauth.c][libssh2-userauth]. [Разрешитель исходных типов][native-resolver] раскрывает макросы, [нативный генератор][native-generator] выпускает точные алиасы. |
| `c.lmx_base_mbedtls_unsigned_readonly_char_32_a9d92676e9` | `unsigned const char (*)[32]`: указатель на массив из 32 константных беззнаковых символов. | Буфер идентификатора сеанса, возвращаемый `mbedtls_ssl_session_get_id`. Сохраняются объявленный размер массива и вложенность указателя. | Объявление и inline-реализация в [mbedtls/include/mbedtls/ssl.h][mbedtls-ssl]; `scan_decl` в [extract_inventory.py][declaration-parser] сохраняет вложенный результат, [native_bindings.py][native-generator] выпускает его алиас. |

<a id="numeric-types"></a>
## Библиотечные числа

В таблице указаны конкретные reference-реализации и хранимые ими значения. Числовой контекст, владение и явные преобразования входят в контракт типа; выбранная сборка должна интегрировать реализацию с текущим TypeRef ABI.

| Тип LMX | Нативное представление или преобразование | Назначение | Конкретная библиотека и код реализации |
| --- | --- | --- | --- |
| `bigint` | `LmxRefBigint` владеет `mp_int *` из LibTomMath. Текстовое преобразование и арифметика сохраняют произвольную поддерживаемую точность целого. | Целые за пределами машинного диапазона. | `base:libtommath`, цель `LMX::tommath`; [libtommath/tommath.h][tommath-header] и [bn_mp_add.c][tommath-add]. Связь с LMX: `lmx_ref_bigint_parse`, `lmx_ref_bigint_add`, `lmx_ref_bigint_text` в [numeric_provider.c][numeric-provider], [объявления хранимых значений][numeric-header]. |
| `decimal` | `LmxRefDecimal` владеет `mpd_t *` из MPDecimal; `LmxRefDecimalContext` задаёт точность, округление, пределы экспоненты и требование точности. | Десятичная арифметика с явным квантом и числовым статусом. | `base:mpdecimal`, цель `LMX::mpdec`; [mpdecimal/libmpdec/mpdecimal.c][mpdecimal-source]. Связь с LMX: `lmx_ref_decimal_parse`, `lmx_ref_decimal_add`, `lmx_ref_decimal_text` в [numeric_provider.c][numeric-provider], [хранимое значение и контекст][numeric-header]. |
| `decimal` с преобразованием в/из `decNumber` | Явное преобразование создаёт отдельно принадлежащее нативное хранилище и применяет десятичный контекст. | Работа с десятичным представлением decNumber. | [decnumber/decNumber.c][decnumber-source]; `lmx_ref_decimal_to_decnumber` и `lmx_ref_decimal_from_decnumber` в [numeric_provider.c][numeric-provider]. |
| `real` | `LmxRefReal` содержит LibBF `bf_t` и владельца; `LmxRefRealContext` задаёт точность в битах, округление и пределы экспоненты. | Двоичная арифметика выбранной точности, включая значения за пределами `double`. | `numeric_extra:libbf`, цель `LMX::real`; [libbf/libbf.c][libbf-source] и [libbf.h][libbf-header]. Связь с LMX: `lmx_ref_real_parse`, `lmx_ref_real_add`, `lmx_ref_real_sqrt`, `lmx_ref_real_text` в [real_provider.c][real-provider], [владелец и контекст][real-header]. |
| `real` с преобразованием в `double` | Явное проверяемое сужение через `lmx_ref_real_to_binary64`, с контекстом и статусом. | Передать значение в нативный binary64-интерфейс с принятой политикой потерь. | [real_provider.c][real-provider] вызывает `bf_get_float64` из LibBF; обычные операции `real` сохраняют представление LibBF. |

[Реестр реализаций](../../docs/core_catalog/types/backend_models.lmx) указывает выбранные компоненты. [Реестр преобразований](../../docs/core_catalog/types/converters.lmx) задаёт преобразования и статус их реализации; похожее имя типа C из другой библиотеки требует собственного преобразования.

<a id="c-varargs"></a>
## Дополнительные аргументы C и нативный `va_list`

| Тип LMX | Нативное представление или преобразование | Назначение | Конкретная библиотека и код реализации |
| --- | --- | --- | --- |
| `[]lmx` для хвоста C `...` | Один обычный аргумент-массив, содержащий `lmx`-ссылки на типизированные Structures. Конкретный адаптер подаёт нативные аргументы с обычными повышениями типов C. | Дополнительные аргументы по контракту формата, количества или завершающего значения конкретного API. | Обычный конечный вызов C выпускает `Emitter.door` в [compiler.py][bootstrap-compiler]. Нативные объявления: [native_bindings.py][native-generator]; соответствие записывает [классификатор типов](../../docs/core_catalog/types/c_abi_types.py). |
| `c.va_list` | Нативное состояние обхода переменных аргументов по ABI цели внутри действительной нативной активации. Инициализация, копирование и завершение используют `va_start`, `va_copy` и `va_end`. | Передать или обойти уже действительный нативный список аргументов. | `<stdarg.h>` целевой библиотеки C. [native_bindings.py][native-generator] сохраняет нативный тип; высокоуровневая [модель BridgeAbi\VaList](../../docs/core_catalog/types/abi_types.lmx) записывает состояние владельца и активацию. |

Запись в DATA — `[]lmx: varargs`: один обычный аргумент-массив. Его преобразование в C `...` выполняет конкретный адаптер; существующий генератор конечных вызовов не реализует универсальную динамическую распаковку массива. `c.va_list` сохраняет жизненный цикл нативной активации. См. [аргумент-массив и его преобразование для C](../../docs/core_catalog/types/README.ru.md#c-varargs).

[native-generator]: ../../docs/core_catalog/tools/native_bindings.py
[native-resolver]: ../../docs/core_catalog/tools/native_type_resolution.py
[declaration-parser]: ../../docs/core_catalog/tools/extract_inventory.py
[bootstrap-compiler]: https://github.com/michael0xf/LMX/blob/main/lmx-dev/bootstrap/compiler.py
[bootstrap-model]: https://github.com/michael0xf/LMX/blob/main/lmx-dev/bootstrap/model.py
[numeric-provider]: ../../docs/core_catalog/new_primitives/numeric_provider.c
[numeric-header]: ../../docs/core_catalog/new_primitives/numeric_provider.h
[real-provider]: ../../docs/core_catalog/new_primitives/real_provider.c
[real-header]: ../../docs/core_catalog/new_primitives/real_provider.h
[tommath-header]: https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/libtommath/tommath.h
[tommath-add]: https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_add.c
[mpdecimal-source]: https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c
[decnumber-source]: https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c
[libbf-source]: https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/libbf/libbf.c
[libbf-header]: https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/libbf/libbf.h
[sdl-stdinc]: https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h
[sdl-begin]: https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_begin_code.h
[libssh2-header]: https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h
[libssh2-session]: https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/libssh2/src/session.c
[libssh2-userauth]: https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/libssh2/src/userauth.c
[mbedtls-ssl]: https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h
