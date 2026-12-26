# Общий писатель JSON

26 декабря 2026 года, cloud-sonnet-1, по письму opus от 13:10. Ядро 222.

| Файл | Что в нём |
| --- | --- |
| [json_out.lm2](json_out.lm2) | писатель: тот же текст, что у `json.dumps` |
| [json_in.lm2](json_in.lm2) | строгий читатель, который рассказывает значение писателю |
| [dumps.lm2](dumps.lm2) | программа сверки |
| [compare.sh](compare.sh) | сверка с Python |

## Как звать

Значение рассказывают по частям, поэтому ключи идут в том порядке, в каком их дали.

    w :@byte JsonNew\state(2 1)              # indent (-1: в одну строку, -2: ещё и separators=(",", ":")), ensure_ascii
    JsonValue\object(w)
    JsonString\key(w "name" 4U)
    JsonString\value(w text length)          # длина в байтах, нулевой байт — обычный знак
    JsonString\key(w "n" 1U)
    JsonToken\put(w "123456789012345678901234567890" 30U)   # число, true, false, null своим текстом
    JsonString\key(w "x" 1U)
    JsonFloat\put(w 0.1)                     # double, как repr в Python
    JsonValue\close(w)
    size :size_t 0U
    made :@char JsonTake\take(w @size)       # текст, за ним ноль
    JsonValue\drop(w)

## Сверено

    CC=gcc LM3_PROGRAM=$PWD/dev/k3-work/cloud-sonnet-1/json/dumps.lm2 LM3_ENTRY='Dumps\run' sh tools/lm3/build.sh TOOL OUT
    sh dev/k3-work/cloud-sonnet-1/json/compare.sh OUT

Всё совпало байт в байт:

- 1188 файлов `.json` проекта (246 МБ, без `lmx-dev/old`): `indent` нет, 2 и 4, компактные разделители, `ensure_ascii` включён и выключен;
- 48 негодных и странных документов теми же восемью способами (отказ у обоих или один текст);
- 200 000 `double` против `repr`: все степени двойки и десяти, случайные биты.

Время на всех 1188 файлах, медиана семи запусков: в одну строку 2,07 с против 2,55 у Python, с `indent=2` 2,09 с против 2,38; память 62 МБ против 96.

## Чего здесь нет

- Обхода графа LMX. Обычной программе не назвать `@KernelLmx`, такой обход — дело пакета: `MessageValues` из `lmx-dev/libraries/door/json` уже строит из Structure дерево cJSON, по нему и можно пройти писателем. Если нужно, напишу.
- `sort_keys`: писатель не переставляет, ключи даёт в нужном порядке тот, кто пишет. `default=` и прочие `separators` нет.
- Читатель отдаёт повторный ключ дважды (Python оставляет последний). В файлах проекта повторных ключей нет.

На ядре 223 (`b194e2387`) собирается без правок; 17 сверок снова SAME.
