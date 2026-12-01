# TinyMidiLoader: выбранный C99 профиль

`LMX::tml`, `LMX::tinysoundfont` и `LMX::tsf` указывают на одну статическую
библиотеку. Отдельный translation unit `adapters/tinymidiloader.c` подключает
`TML_IMPLEMENTATION`; повторно определять этот макрос в приложении не нужно.
Собраны все семь публичных функций: `tml_load`, `tml_load_memory`,
`tml_load_filename`, `tml_load_tsf_stream`, `tml_get_info`,
`tml_get_tempo_value`, `tml_free`.

## Общий заголовок библиотеки и потребителя

Подключать `#include "tml.h"` нужно через include directories CMake target.
Первым выбирается `generated/tinysoundfont/tml.h`; исходный
`vendor/tinysoundfont/tml.h` сохранён неизменённым, но содержит anonymous
struct/union, несовместимые со строгим C99. Generated view заменяет их
именованными членами. Глобальные макросы `key`, `program` и подобные не вводятся.

| Содержимое MIDI события | Поле в общем C99 заголовке |
| --- | --- |
| Клавиша / скорость | `message->data.bytes.first.key` / `message->data.bytes.second.velocity` |
| Контроллер / значение | `message->data.bytes.first.control` / `message->data.bytes.second.control_value` |
| Программа | `message->data.bytes.first.program` |
| Давление клавиши | `message->data.bytes.first.key` / `message->data.bytes.second.key_pressure` |
| Давление канала | `message->data.bytes.first.channel_pressure` |
| Pitch bend | `message->data.pitch_bend` |
| Tempo | `tml_get_tempo_value(message)`; возвращает микросекунды на четверть |

LMX adapter должен пользоваться этим заголовком и явным преобразованием полей;
он не может предполагать исходное написание anonymous members или объявлять
свою копию C layout. Время `message->time` выражено в миллисекундах. Tempo
хранится без приведения к несовместимой структуре. `tml_load_tsf_stream`
копирует `data` и `read` в локальную `tml_stream`, не приводит указатель одной
структуры к другой. Callback `read` синхронно возвращает фактическое число
прочитанных байтов; асинхронный `Message` не заменяет этот возврат.

## Владение и границы

`tml_load*` возвращает голову связанного списка или `NULL`. Сохранить исходную
голову; обходить через `next`; вызвать `tml_free(head)` один раз после всех
обращений. Узлы и указатели внутри списка принадлежат этой загрузке: отдельно
их не освобождать и после `tml_free` не использовать. Память входного MIDI
нужна до завершения синхронной загрузки. Никакого SoundFont, звукового устройства
или сетевого доступа для разбора MIDI не требуется.

Generated view проверяет NULL/отрицательную длину memory input, обязательные
поля заголовка, результат выделения памяти и длины meta/SysEx до арифметики
указателей. Неуспешный `realloc` сохраняет исходную allocation. Это не превращает
upstream parser в валидатор всего MIDI: для ряда повреждений после уже
прочитанных событий upstream может вернуть частичный список. Приложение
должно устанавливать собственные лимиты размера входа, памяти и числа событий.
При выходе времени за `INT_MAX` миллисекунд или переполнении счётчика тиков
загрузка освобождает промежуточную память и возвращает `NULL`. Проверка
выполняется до преобразования floating-point времени в integer. Running status
сбрасывается на границе каждого MIDI track.

Native regression `media.midi_load_and_release` включается через
`LMX_BUILD_CATALOG_CHECKS=ON` (также `LMX_ARCHIVE_VERIFY=ON`). Он использует
встроенный MIDI format 0 и проверяет memory/file/stream входы, program,
controller, pitch bend, note-on/off, tempo 500000, длительность 500 ms,
освобождение и выбранные повреждённые входы. Проверка native C не подтверждает
исполнение LMX adapter: его статус остаётся `NOT_RUN`.

Исходный `tml.h` содержит собственную zlib-лицензию; она сохраняется в vendor
и generated header вместе с уведомлением об изменённом C99 представлении.

## Повторение проверки отказов выделения памяти

`tests/midi_lifetime_check.c` сохраняет инструментированный allocator probe.
Он повторяет общий MIDI regression и проверяет освобождение памяти при
24 позициях отказа malloc/realloc, включая отказ из-за времени и ticks.
Из корня LMX после конфигурации обычной сборки:

```sh
cc -std=c99 -pedantic-errors -Wall -Wextra -Werror \
  -I build-c99-headless/extensions/media/generated/tinysoundfont \
  -I third_party/lmx_c99_compact/vendor/tinysoundfont \
  third_party/lmx_c99_compact/extensions/media/tests/midi_lifetime_check.c \
  -o build-c99-headless/midi_lifetime_check
build-c99-headless/midi_lifetime_check build-c99-headless/midi-lifetime.mid
```

Этот тест сам определяет `TML_IMPLEMENTATION` с тестовым allocator и поэтому
не линкуется с production archive. Путь `build-c99-headless` заменяют своим
каталогом сборки. Он проверен отдельно от CTest; баланс allocation/free
не выдаётся за выполненный LeakSanitizer.
