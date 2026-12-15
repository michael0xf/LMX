# Оптимизация

Оптимизация — библиотека libLBFGS.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math.optimize`.

L-BFGS минимизирует функцию нескольких переменных, используя её значение и градиент. Задайте начальный вектор и параметры, передайте синхронный метод вычисления функции и градиента, затем прочитайте найденный вектор и код завершения.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libLBFGS | [Справка](../../docs/core_catalog/bindings/knowledge_extra_liblbfgs.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/knowledge_extra_liblbfgs.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L36491) | Минимизация дифференцируемой функции через синхронную функцию вычисления значения и градиента. |

<a id="purpose-operations"></a>
## Минимизация и поиск оптимума

| Аргументы | Назначение и использование |
| --- | --- |
| `n`, `x` | Размер и изменяемый вектор параметров: начальная точка на входе, найденный минимум на выходе. |
| `proc_evaluate`, `instance` | Callback вычисляет значение функции и градиент из n элементов; `instance` передаёт ему данные задачи. |
| `proc_progress` | Необязательный callback прогресса, вызываемый после итераций. |
| `param`, `ptr_fx` | Параметры остановки/поиска шага и место для итогового значения функции. |
| `err` | Код завершения для получения текстового описания. |

- [`math\optimize\lbfgs`](../../docs/core_catalog/bindings/math.lm2#L36547)

  Запустите оптимизацию L-BFGS.

  **Результат:** int status code. Эта function возвращает ноль, если процесс минимизации завершается без ошибки. Ненулевое значение указывает на ошибку.

  **Форма вызова [`lbfgs`](../../docs/core_catalog/bindings/math.lm2#L36547):**

  ```lm2
  math\optimize\liblbfgs\lbfgs(input_n input_x input_ptr_fx input_proc_evaluate input_proc_progress input_instance input_param)
  ```

  **Реализация C:** [lbfgs.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Flib%2Flbfgs.c&lang=ru#line-249)

  Источник: [lbfgs.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=ru#line-440) · [Адаптер LMX: math.lm2:36516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-36516) · [lbfgs.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=ru#line-477) · [Адаптер LMX: math.lm2:36516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-36516)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_liblbfgs.ru.md#method-capi_3269b6dba5e31cab).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Limited-memory BFGS (англ.)](https://en.wikipedia.org/wiki/Limited-memory_BFGS) · [Википедия: Оптимизация (математика)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BF%D1%82%D0%B8%D0%BC%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: lbfgs.h:477 (liblbfgs: lbfgs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=ru#line-477) · [Адаптер LMX: math.lm2:36516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-36516)

  <a id="scenario-more_science_quadratic_minimum"></a>
  **Минимум квадратичной функции**

  Минимизируем (x−3)²+(y+2)² из точки (0,0). Обратный вызов возвращает значение функции и её градиент — направления изменения по каждой координате.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/knowledge_extra_liblbfgs.lm2"

  QuadraticMinimum:
      return: int
      run:
          x :@math\optimize\liblbfgs\lbfgsfloatval_t math\optimize\lbfgs_malloc(2)
          value :math\optimize\liblbfgs\lbfgsfloatval_t
          Standard\assert(x != 0)
          x[0] := 0
          x[1] := 0
          parameters :math\optimize\liblbfgs\lbfgs_parameter_t
          math\optimize\lbfgs_parameter_init(@parameters)
          status :int math\optimize\lbfgs(2 x @value LbfgsNative\quadraticObjective() 0 0 @parameters)
          Standard\assert(status = LbfgsNative\success())
          Standard\assert(math\fabs(x[0] - 3) < 1e-6 && math\fabs(x[1] + 2) < 1e-6)
          Standard\assert(value < 1e-12)
          math\optimize\lbfgs_free(x)
          Standard\puts("minimum = (3, -2); objective < 1e-12")
          return: 0
  ```

  L-BFGS находит (3,−2) с допуском 10⁻⁶, значение функции меньше 10⁻¹². Освободим вектор, выделенный библиотекой.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_quadratic_minimum.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_quadratic_minimum.lm3&lang=ru&ref=main#line-1)

- [`math\optimize\lbfgs_free`](../../docs/core_catalog/bindings/math.lm2#L36567)

  Освободите array переменных.

  **Форма вызова [`lbfgs_free`](../../docs/core_catalog/bindings/math.lm2#L36567):**

  ```lm2
  math\optimize\liblbfgs\lbfgs_free(input_x)
  ```

  **Реализация C:** [lbfgs.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Flib%2Flbfgs.c&lang=ru#line-239)

  Источник: [lbfgs.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=ru#line-510) · [Адаптер LMX: math.lm2:36562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-36562) · [lbfgs.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=ru#line-516) · [Адаптер LMX: math.lm2:36562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-36562)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_liblbfgs.ru.md#method-capi_1dc3cc24d811870c).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Limited-memory BFGS (англ.)](https://en.wikipedia.org/wiki/Limited-memory_BFGS) · [Википедия: Оптимизация (математика)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BF%D1%82%D0%B8%D0%BC%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: lbfgs.h:516 (liblbfgs: lbfgs_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=ru#line-516) · [Адаптер LMX: math.lm2:36562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-36562)

- [`math\optimize\lbfgs_malloc`](../../docs/core_catalog/bindings/math.lm2#L36511)

  Выделите array для переменных.

  **Форма вызова [`lbfgs_malloc`](../../docs/core_catalog/bindings/math.lm2#L36511):**

  ```lm2
  math\optimize\liblbfgs\lbfgs_malloc(input_n)
  ```

  <a id="worked-capi_8e3faacc08ad183c"></a>
  **Пример на LMX · `lbfgs_malloc`**

  Сохраним адрес, возвращённый `lbfgs_malloc`, и проверим его перед обращением к данным.

  ```lm2
  address :@math\optimize\liblbfgs\lbfgsfloatval_t math\optimize\liblbfgs\lbfgs_malloc(n)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function выделяет array переменных для удобства function ::lbfgs; function требует array переменных, когда libLBFGS собирается с помощью процедур оптимизации SSE/SSE2 . Пользователю не обязательно использовать эту function для libLBFGS, созданного без оптимизации SSE/SSE2
  .

  </details>

  **Реализация C:** [lbfgs.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Flib%2Flbfgs.c&lang=ru#line-227)

  Источник: [lbfgs.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=ru#line-497) · [Адаптер LMX: math.lm2:36505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-36505) · [lbfgs.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=ru#line-508) · [Адаптер LMX: math.lm2:36505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-36505)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_liblbfgs.ru.md#method-capi_8e3faacc08ad183c).

  **По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Limited-memory BFGS (англ.)](https://en.wikipedia.org/wiki/Limited-memory_BFGS) · [Википедия: Оптимизация (математика)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BF%D1%82%D0%B8%D0%BC%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: lbfgs.h:508 (liblbfgs: lbfgs_malloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=ru#line-508) · [Адаптер LMX: math.lm2:36505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-36505)

- [`math\optimize\lbfgs_parameter_init`](../../docs/core_catalog/bindings/math.lm2#L36557)

  Инициализируйте parameter L-BFGS значениями по умолчанию.

  **Форма вызова [`lbfgs_parameter_init`](../../docs/core_catalog/bindings/math.lm2#L36557):**

  ```lm2
  math\optimize\liblbfgs\lbfgs_parameter_init(input_param)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызовите эту function, чтобы заполнить structure parameter значениями по умолчанию и при необходимости перезаписать значения parameter.

  </details>

  **Реализация C:** [lbfgs.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Flib%2Flbfgs.c&lang=ru#line-244)

  Источник: [lbfgs.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=ru#line-487) · [Адаптер LMX: math.lm2:36552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-36552) · [lbfgs.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=ru#line-495) · [Адаптер LMX: math.lm2:36552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-36552)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_liblbfgs.ru.md#method-capi_e3835af35a545eca).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Limited-memory BFGS (англ.)](https://en.wikipedia.org/wiki/Limited-memory_BFGS) · [Википедия: Оптимизация (математика)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BF%D1%82%D0%B8%D0%BC%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: lbfgs.h:495 (liblbfgs: lbfgs_parameter_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=ru#line-495) · [Адаптер LMX: math.lm2:36552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-36552)

- [`math\optimize\lbfgs_strerror`](../../docs/core_catalog/bindings/math.lm2#L36501)

  Получите строковое описание кода возврата lbfgs().

  **Форма вызова [`lbfgs_strerror`](../../docs/core_catalog/bindings/math.lm2#L36501):**

  ```lm2
  math\optimize\liblbfgs\lbfgs_strerror(input_err)
  ```

  **Реализация C:** [lbfgs.c:647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Flib%2Flbfgs.c&lang=ru#line-647)

  Источник: [lbfgs.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=ru#line-518) · [Адаптер LMX: math.lm2:36495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-36495) · [lbfgs.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=ru#line-523) · [Адаптер LMX: math.lm2:36495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-36495)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_liblbfgs.ru.md#method-capi_e8f10d24b8998dfb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Limited-memory BFGS (англ.)](https://en.wikipedia.org/wiki/Limited-memory_BFGS) · [Википедия: Оптимизация (математика)](https://ru.wikipedia.org/wiki/%D0%9E%D0%BF%D1%82%D0%B8%D0%BC%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: lbfgs.h:523 (liblbfgs: lbfgs_strerror)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliblbfgs%2Finclude%2Flbfgs.h&lang=ru#line-523) · [Адаптер LMX: math.lm2:36495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-36495)

<a id="example-capi_3269b6dba5e31cab"></a>
### Пример на LMX · `lbfgs`

Минимизируем сумму квадратов 16 чисел. Начальная точка из `lbfgs_malloc` заполнена нулями. Функция `evaluate` возвращает сумму и записывает удвоенные координаты как градиент. Подготовим место под значение и стандартные параметры, необязательные обработчик и контекст оставим пустыми.

```lm2
AtMinimum:
    point :@math\optimize\liblbfgs\lbfgsfloatval_t
    value :@math\optimize\liblbfgs\lbfgsfloatval_t
    evaluate :math\optimize\liblbfgs\lbfgs_evaluate_t
    progress :math\optimize\liblbfgs\lbfgs_progress_t
    context :@
    options :@math\optimize\liblbfgs\lbfgs_parameter_t
    return: int
    run:
        count :int 16
        return: math\optimize\liblbfgs\lbfgs(count point value evaluate progress context options)
```

Код 2 означает, что минимум достигнут уже в начальной точке. Сумма равна нулю. Освободите точку через `lbfgs_free`.

[`lbfgs`](../../docs/core_catalog/bindings/help/knowledge_extra_liblbfgs.ru.md#method-capi_3269b6dba5e31cab) · [Исходные данные](../../docs/core_catalog/bindings/knowledge_extra_liblbfgs.help.lm2#L76) · [Проверка вызова](../../docs/core_catalog/bindings/knowledge_extra_liblbfgs.help.lm2#L100)

**Практические примеры**

- [Минимум квадратичной функции](../../docs/core_catalog/bindings/help/knowledge_extra_liblbfgs.ru.md#scenario-more_science_quadratic_minimum)
