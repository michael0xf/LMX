# Чтения программы при запуске и таблица адресов на main 939832e6a

Запрос helper. Только чтение; читалось через `git show 939832e6a:…`, рабочая копия не использовалась. Строки — `lmx-dev/kernel-3/kernel/`.

## 1. Группа stub: три чтения

- `stub.lm2:167` — `Platform\path_out_count\read(name @count)` — читает файл программы `<имя бинарника>.lmx` рядом с бинарником (имя — `program_bytes_count\name`, `stub.lm2:127–153`, отрезает папку и расширение и добавляет `.lmx`). Длина — `count`: длина всего файла, и она известна до первого разбора.
- `stub.lm2:187` — `L1Graph\arena_bytes_count_refusal\read(arena text split @refusal)` — читает ядро: байты `[0, split)` той же строки. Длина — `split`.
- `stub.lm2:205` — `L1Graph\arena_bytes_count_refusal\read(arena text count @refusal)` — читает весь текст одним куском (когда ядра отдельно нет). Длина — `count`.
- Вторая часть (программа) — `stub.lm2:202`: `Builder\arena_root_bytes_count_refusal\continued(arena root text + split count - split …)` — читает байты `[split, count)` поверх корня ядра. Длина — `count − split`.

## 2. Вызывающие `program_to_ref_lmx\read` и путь при запуске без аргументов

- Определение: `stub.lm2:154–208` (`program_to_ref_lmx`, метод `read`).
- Единственный вызывающий: `stub.lm2:235` — `Stub\program_to_ref_lmx\read(arena path)` в группе `load` (`stub.lm2:217`, метод `graph`). `path` — путь собственного бинарника (`Platform\buffer_size\binary`, 225–229).
- Путь: сгенерированный `main` (`unit.lm2:385–391`: `state\callee := load`) вызывает `Stub\load\graph`, тот — `program_to_ref_lmx\read`. Аргументов командной строки для этого чтения не нужно: программа всегда берётся из `<бинарник>.lmx`.
- Одно вызывание `read` за один запуск. Внутри него: одно `path_out_count` (167) и либо одно (205), либо два (187 и 202) чтения ядра/программы.

## 3. Запуск с программой (ядро и программа — два чтения)

- Первое чтение: ядро — `stub.lm2:187`, длина `split`.
- Второе: программа — `stub.lm2:202`, длина `count − split`.
- До первого чтения известны обе величины: `count` (сумма длин, из `path_out_count`, 167) и `split` (граница ядра, вычислена циклом `Splice\text_count_start_to_size_t_item\item`, 178–181, до чтения). То есть перед первым чтением известны и длина первого текста, и суммарная длина; отдельно длина второго — как `count − split`.

## 4. Таблица адресов `roots\names_index` (`names.lm2`)

- Создание таблицы: `names.lm2:485–505`, метод `arena_to_ref_name_index\addresses`. Условие: `roots\names_index = 0` (489–490 при `table != 0` возвращает её). Тогда `create_pairs` (495) по строкам `roots\names` (`Names\head_to_size_t\rows`), заполнение по `put_address` (500), запись в ячейку `(roots\names_index)@ := table` (504).
- Очистка ячейки в 0: `names.lm2:578, 581, 607` (`arena_name_index\put` при переполнении или ошибке; `arena_to_int\forget` при сбросе, 607).
- Создание пустой ячейки при инициализации корня арены: `types.lm2:106–107` (`roots\names_index := …write(… @empty)`, комментарий «Names makes the tables when it first needs them»). Это не создание таблицы адресов.
- Вызовы `addresses` (создание по требованию): `names.lm2:44` (`arena_address_row\find`), `names.lm2:623` (`arena_slots…` цепочка), `types.lm2:319` (проверка на 0).
- Аналогичная таблица строк: `arena_to_ref_name_index\spellings` — `names.lm2:509–522`, ячейка `roots\spellings_index`.

## Что не проверено

- Полный путь `Names\arena_row…` в `names.lm2:623` (вызывающий) — не прослежен до конца.
- Сколько раз `addresses` создаётся за один запуск — зависит от первого обращения; не считалось.
