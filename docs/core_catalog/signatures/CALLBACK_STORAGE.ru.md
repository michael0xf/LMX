# Callback и адрес ячейки с callback

Нативный function pointer, адрес ячейки с ним и массив таких ячеек имеют
разные C-типы. Прямой L2-адаптер сохраняет эти различия. Исходный declarator
и typedef определяют тип; имя параметра и общий признак `callback` его
не заменяют.

| C-договор | Нативный тип в L2 | Что передаётся |
|---|---|---|
| `json_malloc_t` — typedef function pointer | `c.json_malloc_t` | Значение указателя на функцию |
| `json_malloc_t *` | `@c.json_malloc_t` | Адрес ячейки с таким значением |
| `json_malloc_t **` | `@@c.json_malloc_t` | Дополнительный уровень косвенности |
| Массив ячеек function pointer в параметре | Точный нативный тип с обычным C parameter adjustment | Адрес соответствующего элемента/массива с сохранёнными внутренними размерностями |
| `typedef void F(int);` и параметр `F *` | `@c.F` | Указатель на функцию, поскольку `F` обозначает функцию |

Для сложных qualifiers и declarators именованный typedef выдаётся из
[bindings/native/](../bindings/native/). Его исходный C-тип хранится в обычных
LMX-данных. Выбор размера, выравнивания и calling convention остаётся за
нативным заголовком и C-компилятором выбранного профиля.

## Пример Jansson

[Исходный getter](../../../third_party/lmx_c99_compact/vendor/jansson/src/memory.c)
записывает сохранённые function pointers по двум переданным адресам:

```c
void json_get_alloc_funcs(json_malloc_t *malloc_fn, json_free_t *free_fn);
void json_set_alloc_funcs(json_malloc_t malloc_fn, json_free_t free_fn);
```

В [callback_cells.lm2](examples/callback_cells.lm2) сначала создаются две
нативные ячейки точного типа, инициализированные нулевыми значениями своих
типов. Getter получает `@malloc_fn` и `@free_fn` и заполняет эти ячейки.
Его C-результат — `void`; после вызова полученные function pointers находятся
в самих ячейках. Для setter нужны их значения, поэтому дополнительный `@`
в таком вызове менял бы тип аргумента.

Нулевой внешний указатель и нулевое значение внутри ячейки различаются.
Первый означает отсутствие места записи, если конкретный API это допускает.
Второй — значение собственного C function-pointer типа. Нативный null
не предполагает совместимость function pointer с `void *` или обязательное
представление нулевыми байтами.

## Срок жизни

Ячейка должна существовать и быть доступной для записи в течение вызова.
Если конкретный C API сохраняет её адрес, место должно жить до завершения
всего такого использования. Правило определяется документацией операции;
звёздочка в типе сама по себе не означает передачу владения.

Полученный function pointer также требует живой библиотеки или trampoline.
Для обычного C callback уже существует нативное значение точного типа.
Чтобы передать произвольное тело LMX в C, нужен отдельный преобразователь
с подходящей сигнатурой, ABI, сроком жизни и политикой ошибок. Именованная
LMX-сигнатура описывает вызов, но не создаёт machine-code trampoline.

## Сохранённый проект управляемых callbacks

[bridge/callback_slots.lm2](../bridge/callback_slots.lm2) и
[signature_adapters/](../signature_adapters/) сохраняют прежние конструкторы
управляемых дескрипторов. Они принадлежат отдельному проекту bridge.
Прямые методы `bindings/*.lm2` передают нативные значения через `c.*`.

[Миграция callback-параметров 30 ноября](../validation/callback_slot_migration_20261130.json)
сохраняет исходные доказательства различий function-pointer value и cell.
Её старые количества и пути относятся к тому снимку; актуальные пути
деклараций находятся в [bindings/source/](../bindings/source/).

## Проверка

```sh
python3 -B docs/core_catalog/tools/migrate_callback_slots.py --check
python3 -B docs/core_catalog/tools/check_callback_slot_adapters.py \
  --report build2/adapter-consolidation/callback-slots.json
```

Это проверки сохранённых source facts и классификатора. Опция
`--jansson-include` второго скрипта позволяет отдельно скомпилировать C-пробу
с `jansson_config.h` выбранной сборки. Проверка C-прототипа и getter/setter
не является исполнением приведённого LMX-примера.
