# Оптимизация

Оптимизация — библиотека libLBFGS.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\optimize`.

L-BFGS минимизирует функцию нескольких переменных, используя её значение и градиент. Задайте начальный вектор и параметры, передайте синхронный метод вычисления функции и градиента, затем прочитайте найденный вектор и код завершения.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libLBFGS | [Справка](../../docs/core_catalog/bindings/knowledge_extra_liblbfgs.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L37659) | Минимизация дифференцируемой функции через синхронную функцию вычисления значения и градиента. |

<a id="purpose-operations"></a>
## Минимизация и поиск оптимума

| Аргументы | Назначение и использование |
| --- | --- |
| `n`, `x` | Размер и изменяемый вектор параметров: начальная точка на входе, найденный минимум на выходе. |
| `proc_evaluate`, `instance` | Callback вычисляет значение функции и градиент из n элементов; `instance` передаёт ему данные задачи. |
| `proc_progress` | Необязательный callback прогресса, вызываемый после итераций. |
| `param`, `ptr_fx` | Параметры остановки/поиска шага и место для итогового значения функции. |
| `err` | Код завершения для получения текстового описания. |

- [`math\optimize\lbfgs`](../../docs/core_catalog/bindings/math.lm2#L37755)

  Запустите оптимизацию L-BFGS.

  **Результат:** int status code. Эта function возвращает ноль, если процесс минимизации завершается без ошибки. Ненулевое значение указывает на ошибку.

  **Форма вызова [`lbfgs`](../../docs/core_catalog/bindings/math.lm2#L37755):**

  ```lm2
  math\optimize\liblbfgs\lbfgs(input_n input_x input_ptr_fx input_proc_evaluate input_proc_progress input_instance input_param)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lbfgs.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Flib%2Flbfgs.c&lang=ru#line-249)

  Источник: [lbfgs.h:440](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L440) · [lbfgs.h:477](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L477)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_liblbfgs.ru.md#method-capi_3269b6dba5e31cab).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Limited-memory BFGS (англ.)](https://en.wikipedia.org/wiki/Limited-memory_BFGS) · [Википедия: Оптимизация (математика)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BF%D1%82%D0%B8%D0%BC%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: liblbfgs: lbfgs](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L477)

- [`math\optimize\lbfgs_free`](../../docs/core_catalog/bindings/math.lm2#L37775)

  Освободите array переменных.

  **Форма вызова [`lbfgs_free`](../../docs/core_catalog/bindings/math.lm2#L37775):**

  ```lm2
  math\optimize\liblbfgs\lbfgs_free(input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lbfgs.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Flib%2Flbfgs.c&lang=ru#line-239)

  Источник: [lbfgs.h:510](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L510) · [lbfgs.h:516](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L516)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_liblbfgs.ru.md#method-capi_1dc3cc24d811870c).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Limited-memory BFGS (англ.)](https://en.wikipedia.org/wiki/Limited-memory_BFGS) · [Википедия: Оптимизация (математика)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BF%D1%82%D0%B8%D0%BC%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: liblbfgs: lbfgs_free](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L516)

- [`math\optimize\lbfgs_malloc`](../../docs/core_catalog/bindings/math.lm2#L37678)

  Выделите array для переменных.

  **Форма вызова [`lbfgs_malloc`](../../docs/core_catalog/bindings/math.lm2#L37678):**

  ```lm2
  math\optimize\liblbfgs\lbfgs_malloc(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lbfgs.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Flib%2Flbfgs.c&lang=ru#line-227)

  Источник: [lbfgs.h:497](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L497) · [lbfgs.h:508](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L508)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_liblbfgs.ru.md#method-capi_8e3faacc08ad183c).

  **По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Limited-memory BFGS (англ.)](https://en.wikipedia.org/wiki/Limited-memory_BFGS) · [Википедия: Оптимизация (математика)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BF%D1%82%D0%B8%D0%BC%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: liblbfgs: lbfgs_malloc](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L508)

- [`math\optimize\lbfgs_parameter_init`](../../docs/core_catalog/bindings/math.lm2#L37765)

  Инициализируйте parameter L-BFGS значениями по умолчанию.

  **Форма вызова [`lbfgs_parameter_init`](../../docs/core_catalog/bindings/math.lm2#L37765):**

  ```lm2
  math\optimize\liblbfgs\lbfgs_parameter_init(input_param)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lbfgs.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Flib%2Flbfgs.c&lang=ru#line-244)

  Источник: [lbfgs.h:487](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L487) · [lbfgs.h:495](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L495)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_liblbfgs.ru.md#method-capi_e3835af35a545eca).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Limited-memory BFGS (англ.)](https://en.wikipedia.org/wiki/Limited-memory_BFGS) · [Википедия: Оптимизация (математика)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BF%D1%82%D0%B8%D0%BC%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: liblbfgs: lbfgs_parameter_init](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L495)

- [`math\optimize\lbfgs_strerror`](../../docs/core_catalog/bindings/math.lm2#L37668)

  Получите строковое описание кода возврата lbfgs().

  **Форма вызова [`lbfgs_strerror`](../../docs/core_catalog/bindings/math.lm2#L37668):**

  ```lm2
  math\optimize\liblbfgs\lbfgs_strerror(input_err)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lbfgs.c:647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Flib%2Flbfgs.c&lang=ru#line-647)

  Источник: [lbfgs.h:518](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L518) · [lbfgs.h:523](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L523)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_liblbfgs.ru.md#method-capi_e8f10d24b8998dfb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Limited-memory BFGS (англ.)](https://en.wikipedia.org/wiki/Limited-memory_BFGS) · [Википедия: Оптимизация (математика)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BF%D1%82%D0%B8%D0%BC%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: liblbfgs: lbfgs_strerror](https://github.com/chokkan/liblbfgs/blob/5ad02fbefefdeff339ab03635e673571055a0644/include/lbfgs.h#L523)

<a id="example-capi_3269b6dba5e31cab"></a>
### Шаблон вызова: `math\optimize\lbfgs`

Распознавание нулевого вектора как минимума sum(x[i]*x[i]) с возвратом LBFGS_ALREADY_MINIMIZED.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        int: n
        @math\optimize\liblbfgs\lbfgsfloatval_t: x
        @math\optimize\liblbfgs\lbfgsfloatval_t: ptr_fx
        math\optimize\liblbfgs\lbfgs_evaluate_t: proc_evaluate
        math\optimize\liblbfgs\lbfgs_progress_t: proc_progress
        @: instance
        @math\optimize\liblbfgs\lbfgs_parameter_t: param
        return: int
        run:
            return: math\optimize\lbfgs(n x ptr_fx proc_evaluate proc_progress instance param)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `n` | `16` — Number of variables, also compatible with the retained SSE alignment/count rules. |
| `x` | Sixteen zero lbfgsfloatval_t values allocated with lbfgs_malloc and kept suitably aligned. |
| `ptr_fx` | Writable lbfgsfloatval_t initialized to a sentinel. |
| `proc_evaluate` | Admitted synchronous callback returning sum(x[i]*x[i]) and writing g[i]=2*x[i] for all n entries; no asynchronous Message exchange is used to produce its return. |
| `proc_progress` | Admitted null progress callback; no progress notifications are requested. |
| `instance` | Admitted null user pointer; the stated objective needs no external state. |
| `param` | Live parameter struct initialized with lbfgs_parameter_init, leaving default epsilon and orthantwise_c=0. |

Условия этого примера:

- Use the actual configured lbfgsfloatval_t representation in all buffers and callbacks; release x with lbfgs_free.

Проверка ожидает нативный результат: `2`.

Проверка наблюдает результат и выходные данные:

| Наблюдение | Ожидается |
| --- | --- |
| Observe ptr_fx through a projection for configured lbfgsfloatval_t; the retained default is double. | `0.0` |

[Пример LMX](../../docs/core_catalog/bindings/knowledge_extra_liblbfgs.help.lm2#L77) · [Проверка LMX](../../docs/core_catalog/bindings/knowledge_extra_liblbfgs.help.lm2#L102)

Статус исполнения проверок: `NOT_RUN`.
