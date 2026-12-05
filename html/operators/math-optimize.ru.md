# Оптимизация

Оптимизация — библиотека libLBFGS.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\optimize`.

L-BFGS минимизирует функцию нескольких переменных, используя её значение и градиент. Задайте начальный вектор и параметры, передайте синхронный метод вычисления функции и градиента, затем прочитайте найденный вектор и код завершения.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libLBFGS | [Справка](../../docs/core_catalog/bindings/knowledge_extra_liblbfgs.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/knowledge_extra_liblbfgs.lm3) | Минимизация дифференцируемой функции через синхронную функцию вычисления значения и градиента. |

<a id="purpose-operations"></a>
## Минимизация и поиск оптимума

| Аргументы | Назначение и использование |
| --- | --- |
| `n`, `x` | Размер и изменяемый вектор параметров: начальная точка на входе, найденный минимум на выходе. |
| `proc_evaluate`, `instance` | Callback вычисляет значение функции и градиент из n элементов; `instance` передаёт ему данные задачи. |
| `proc_progress` | Необязательный callback прогресса, вызываемый после итераций. |
| `param`, `ptr_fx` | Параметры остановки/поиска шага и место для итогового значения функции. |
| `err` | Код завершения для получения текстового описания. |

- [`math\optimize\lbfgs`](../../docs/core_catalog/bindings/knowledge_extra_liblbfgs.lm3#L54) — Запустить оптимизацию L-BFGS.
- [`math\optimize\lbfgs_free`](../../docs/core_catalog/bindings/knowledge_extra_liblbfgs.lm3#L72) — Освободить массив переменных.
- [`math\optimize\lbfgs_malloc`](../../docs/core_catalog/bindings/knowledge_extra_liblbfgs.lm3#L84) — Выделить массив переменных.
- [`math\optimize\lbfgs_parameter_init`](../../docs/core_catalog/bindings/knowledge_extra_liblbfgs.lm3#L96) — Инициализировать параметры L-BFGS значениями по умолчанию.
- [`math\optimize\lbfgs_strerror`](../../docs/core_catalog/bindings/knowledge_extra_liblbfgs.lm3#L108) — Получить строковое описание кода результата `lbfgs()`.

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

[Пример на LMX](../../docs/core_catalog/bindings/knowledge_extra_liblbfgs.help.lmx#L68) · [Тест на LMX](../../docs/core_catalog/bindings/knowledge_extra_liblbfgs.help.lmx#L90)


[Все группы операторов](../operators.ru.md)
