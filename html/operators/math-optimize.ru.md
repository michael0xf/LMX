# Оптимизация

Оптимизация — библиотека libLBFGS.

[Все группы операторов](../operators.ru.md)

Группа: `math\optimize`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| libLBFGS | [Справка](../../docs/core_catalog/bindings/knowledge_extra_liblbfgs.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/knowledge_extra_liblbfgs.lm3) | [Каталог](../../docs/core_catalog/catalog/knowledge_extra_liblbfgs.lmx) |

<a id="purpose-operations"></a>
## Минимизация и поиск оптимума

- [`math\optimize\lbfgs`](../../docs/core_catalog/catalog/knowledge_extra_liblbfgs.lmx#L41) — Запустить оптимизацию L-BFGS.
- [`math\optimize\lbfgs_free`](../../docs/core_catalog/catalog/knowledge_extra_liblbfgs.lmx#L43) — Освободить массив переменных.
- [`math\optimize\lbfgs_malloc`](../../docs/core_catalog/catalog/knowledge_extra_liblbfgs.lmx#L44) — Выделить массив переменных.
- [`math\optimize\lbfgs_parameter_init`](../../docs/core_catalog/catalog/knowledge_extra_liblbfgs.lmx#L45) — Инициализировать параметры L-BFGS значениями по умолчанию.
- [`math\optimize\lbfgs_strerror`](../../docs/core_catalog/catalog/knowledge_extra_liblbfgs.lmx#L47) — Получить строковое описание кода результата `lbfgs()`.

<a id="example-capi_3269b6dba5e31cab"></a>
### Пример: `math\optimize\lbfgs`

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
| `n` | `16` — Число переменных, соответствующее также используемым правилам выравнивания и количества элементов SSE. |
| `x` | Шестнадцать нулевых значений `lbfgsfloatval_t`, выделенных через `lbfgs_malloc` с сохранением требуемого выравнивания. |
| `ptr_fx` | Доступный для записи `lbfgsfloatval_t`, установленный в контрольное значение. |
| `proc_evaluate` | Допустимый синхронный callback возвращает `sum(x[i]*x[i])` и записывает `g[i] = 2*x[i]` для всех `n` элементов. Возвращаемое значение вычисляется без асинхронного обмена Message. |
| `proc_progress` | Допустимый нулевой callback прогресса; уведомления о ходе работы не запрашиваются. |
| `instance` | Допустимый нулевой указатель пользовательских данных; указанной целевой функции внешнее состояние не нужно. |
| `param` | Живая структура параметров, инициализированная через `lbfgs_parameter_init` с сохранением `epsilon` по умолчанию и `orthantwise_c = 0`. |

Условия примера:

- Во всех буферах и callback используйте фактически настроенное представление `lbfgsfloatval_t`. Освободите `x` через `lbfgs_free`.

В проверке примера ожидается: `2`.

[Пример и проверка результата](../../docs/core_catalog/bindings/knowledge_extra_liblbfgs.help.lmx)

[Все группы операторов](../operators.ru.md)
