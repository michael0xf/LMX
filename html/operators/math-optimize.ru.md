# Оптимизация

[Все группы операторов](../operators.ru.md)

Группа: `math\optimize`.

<a id="library-knowledge-extra-liblbfgs"></a>
## liblbfgs

Минимизация дифференцируемой функции через синхронный callback значения и градиента и необязательный callback хода вычислений.

[Справка библиотеки](../../docs/core_catalog/bindings/knowledge_extra_liblbfgs.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/knowledge_extra_liblbfgs.lm3) · [Каталог операций](../../docs/core_catalog/catalog/knowledge_extra_liblbfgs.lmx)

### Пример

Распознавание нулевого вектора как минимума sum(x[i]*x[i]) с возвратом LBFGS_ALREADY_MINIMIZED.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_knowledge_extra_liblbfgs\capi_3269b6dba5e31cab(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `n` | `16` — Number of variables, also compatible with the retained SSE alignment/count rules. |
| `x` | Sixteen zero lbfgsfloatval\_t values allocated with lbfgs\_malloc and kept suitably aligned. |
| `ptr_fx` | Writable lbfgsfloatval\_t initialized to a sentinel. |
| `proc_evaluate` | Admitted synchronous callback returning sum(x\[i\]\*x\[i\]) and writing g\[i\]=2\*x\[i\] for all n entries; no asynchronous Message exchange is used to produce its return. |
| `proc_progress` | Admitted null progress callback; no progress notifications are requested. |
| `instance` | Admitted null user pointer; the stated objective needs no external state. |
| `param` | Live parameter struct initialized with lbfgs\_parameter\_init, leaving default epsilon and orthantwise\_c=0. |

Условия примера:

- Use the actual configured lbfgsfloatval\_t representation in all buffers and callbacks; release x with lbfgs\_free.

В проверке примера ожидается: `2`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/knowledge_extra_liblbfgs.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`math\optimize\lbfgs`](../../third_party/lmx_c99_compact/vendor/liblbfgs/include/lbfgs.h#L477) | Start a L-BFGS optimization. `int lbfgs ( int n , lbfgsfloatval_t * x , lbfgsfloatval_t * ptr_fx , lbfgs_evaluate_t proc_evaluate , lbfgs_progress_t proc_progress , void * instance , lbfgs_parameter_t * param )` |
| [`math\optimize\lbfgs_free`](../../third_party/lmx_c99_compact/vendor/liblbfgs/include/lbfgs.h#L516) | Free an array of variables. `void lbfgs_free ( lbfgsfloatval_t * x )` |
| [`math\optimize\lbfgs_malloc`](../../third_party/lmx_c99_compact/vendor/liblbfgs/include/lbfgs.h#L508) | Allocate an array for variables. `lbfgsfloatval_t * lbfgs_malloc ( int n )` |
| [`math\optimize\lbfgs_parameter_init`](../../third_party/lmx_c99_compact/vendor/liblbfgs/include/lbfgs.h#L495) | Initialize L-BFGS parameters to the default values. `void lbfgs_parameter_init ( lbfgs_parameter_t * param )` |
| [`math\optimize\lbfgs_strerror`](../../third_party/lmx_c99_compact/vendor/liblbfgs/include/lbfgs.h#L523) | Get string description of an lbfgs() return code. `const char * lbfgs_strerror ( int err )` |

[Все группы операторов](../operators.ru.md)
