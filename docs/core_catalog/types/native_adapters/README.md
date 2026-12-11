# Типизированные преобразователи целых C99

В этой директории собраны преобразования между каноническим целым LMX и
конкретными целыми типами C. Каждому типу соответствует файл с двумя методами:
read получает значение C, write возвращает его в представление LMX.
Всего здесь 45 таких пар. Каждый read вызывает
`c.lmx_abi_read_*` либо `c.lmx_abi_parse_*`; каждый write вызывает
`c.lmx_abi_write_*` либо `c.lmx_abi_format_*` из
[abi_value_bridge.c](../abi_value_bridge.c).

У каждого метода есть именованная `::`-сигнатура рядом с его DATA:
`BridgeAbiIntReadSignature :: BridgeAbiIntRead` и
`BridgeAbiIntWriteSignature :: BridgeAbiIntWrite` — пример для `int`.
Сигнатуры расположены в том же `L2:` исходной единицы, поэтому сохраняют точный
parent, публичные метки и выбранные C-типы. Генератор `build_abi_types.py`
воспроизводит объявления; загрузка по target-профилю остаётся обязательной.
[Общий договор и примеры](../../signatures/HANDWRITTEN.ru.md).

## Общая схема

1. `BridgeAbiIntegerMake\make` из [abi_types.lmx](../abi_types.lmx) проверяет
   строгую десятичную запись и создаёт обычный `BridgeAbi\Integer`.
2. Конкретный read повторно проверяет текст и диапазон **реального C типа**.
   Для `ptrdiff_t` это `PTRDIFF_MIN..PTRDIFF_MAX`, для `size_t` — `0..SIZE_MAX`.
   Сохранённая строка может быть обычной mutable строкой LMX; предварительная
   проверка не считается вечным сертификатом её будущего содержания.
3. Только внутри L2 находится временный native value точного типа. Он
   инициализирован до взятия адреса; адрес uninit payload не выдумывается.
4. Write выделяет временный буфер, немедленно регистрирует `finally: c.free`,
   форматирует число и копирует символы в новый обычный `[]char`. В L3 не
   возвращается адрес временного C буфера.

| Семейство | Файлы | Условие загрузки |
| --- | --- | --- |
| `char`, signed/unsigned char, short, int, long, long long | `abi_char`, `abi_schar`, `abi_uchar`, `abi_short`, `abi_ushort`, `abi_int`, `abi_uint`, `abi_long`, `abi_ulong`, `abi_llong`, `abi_ullong` | Точный C99 профиль; signedness plain `char` определяется целью |
| `_Bool`, `size_t`, `ptrdiff_t`, `intmax_t`, `uintmax_t` | `abi_bool`, `abi_size`, `abi_ptrdiff`, `abi_intmax`, `abi_uintmax` | Требуемые стандартные заголовки |
| `wchar_t`, `wint_t`, `sig_atomic_t` | `abi_wchar`, `abi_wint`, `abi_sig_atomic` | Заголовки выбранной libc; численный диапазон не заменяет семантику символа/сигнала |
| Минимальная и быстрая ширина 8/16/32/64 | `abi_least*`, `abi_uleast*`, `abi_fast*`, `abi_ufast*` | Настоящие typedef выбранного `stdint.h` |
| Точная ширина 8/16/32/64 | `abi_i*`, `abi_u*` | Соответствующий `INTn_MAX`/`UINTn_MAX` действительно объявлен |
| Целое для преобразования object pointer | `abi_intptr`, `abi_uintptr` | `INTPTR_MAX`/`UINTPTR_MAX`; типы опциональны |

Полный машиночитаемый список, реальные native spelling, имена файлов и
capability macros находятся в [abi_registry.json](../abi_registry.json),
LMX-проекция — [abi_registry.lmx](../abi_registry.lmx).

Файлы — самостоятельные L2-единицы с явным `L2:`. Подключаются только
единицы допущенного target-профиля. Нельзя объединять опциональные файлы
без проверки наличия их C типов. Include path должен содержать
`docs/core_catalog/types`; при native сборке подключается `abi_value_bridge.c`.
Сначала доступны обычные модели `BridgeData` и `BridgeAbi`; эти объявления
не устанавливают новую систему импортов или универсальный string-dispatch.

<a id="что-проверено"></a>
## Проверка преобразований

[check_abi_types.py](../check_abi_types.py) компилирует C reference с
`-std=c99 -Wall -Wextra -Werror -pedantic`, запускает граничные сценарии и
проверяет ограниченное лексическое подмножество LMX. Отдельно проверяются
оба режима signedness plain `char` и сборка без complex helpers.
[Отчёт](../abi_verification.json) разделяет эти проверки.

Для подключения этих методов профиль исполнения должен предоставлять
`sys\descriptor`, `sys\resize`, передачу скалярных C-значений и освобождение
ресурсов через `finally`. Размеры и диапазоны целых берутся из выбранной
платформы, поэтому граничные проверки выполняют для каждого её профиля.
