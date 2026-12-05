# Дифференциальные уравнения

[Все группы операторов](../operators.ru.md)

Группа: `math\ode`.

<a id="library-science-extra-liblsoda"></a>
## liblsoda

Адаптивное интегрирование обыкновенных дифференциальных уравнений с автоматическим выбором метода для жёстких и нежёстких задач.

[Справка библиотеки](../../docs/core_catalog/bindings/science_extra_liblsoda.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/science_extra_liblsoda.lm3) · [Каталог операций](../../docs/core_catalog/catalog/science_extra_liblsoda.lmx)

### Пример

Интегрирование y'=-y от y(0)=1 до t=1 для одного уравнения и проверка кода завершения 2.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_science_extra_liblsoda\capi_beaed5e4b0c57a46(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_ctx` | A prepared lsoda\_context\_t with neq=1, state=1, synchronous derivative callback ydot\[0\]=-y\[0\], and a successfully prepared option block. |
| `arg_y` | A writable one-double array initially containing 1.0. |
| `arg_t` | A writable native double initially containing 0.0. |
| `arg_tout` | `1.0` — Requested endpoint. |

Условия примера:

- Set itask=1, rtol\[0\]=1e-9 and atol\[0\]=1e-12 in live arrays; zero-initialize remaining option fields and check lsoda\_prepare.
- The derivative callback writes its output and returns during the C call; it cannot depend on an asynchronous Message result.
- The fixture keeps the context, callback, option block and arrays live, then calls lsoda\_free. The callback receives borrowed y and ydot arrays.

В проверке примера ожидается: `2`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/science_extra_liblsoda.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\ode\lsoda`](../../third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L39) | `int lsoda ( struct lsoda_context_t * ctx , double * y , double * t , double tout )` |
| [`math\ode\lsoda_create_ctx`](../../third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L43) | `struct lsoda_context_t * lsoda_create_ctx ( )` |
| [`math\ode\lsoda_create_opt`](../../third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L44) | `struct lsoda_opt_t * lsoda_create_opt ( )` |
| [`math\ode\lsoda_free`](../../third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L40) | `void lsoda_free ( struct lsoda_context_t * ctx )` |
| [`math\ode\lsoda_free_opt`](../../third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L41) | `void lsoda_free_opt ( struct lsoda_opt_t * opt )` |
| [`math\ode\lsoda_prepare`](../../third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L37) | `int lsoda_prepare ( struct lsoda_context_t * ctx , struct lsoda_opt_t * opt )` |
| [`math\ode\lsoda_reset`](../../third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L38) | `void lsoda_reset ( struct lsoda_context_t * ctx )` |

[Все группы операторов](../operators.ru.md)
