# Машинное обучение

Машинное обучение — библиотеки Genann, KANN, Neural Network (afan0918), NNoM и Tinn.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `ml`.

Работа с моделью состоит из подготовки данных и структуры сети, прямого вычисления, а при обучении — вычисления ошибки и обновления параметров. Формы тензоров, типы значений и память промежуточных результатов задаются конкретной моделью.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Genann | [Справка](../../docs/core_catalog/bindings/genann_genann.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/ml.lm2#L267) | genann реализует небольшие полносвязные нейронные сети с выбираемыми функциями активации. |
| KANN | [Справка](../../docs/core_catalog/bindings/kann_kann.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/ml.lm2#L469) | Построение вычислительных графов нейронных сетей и автоматического дифференцирования с явными размерностями узлов. |
| Neural Network (afan0918) | [Справка](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/ml.lm2#L10) | Построение и обучение полносвязных нейронных сетей. |
| Tinn | [Справка](../../docs/core_catalog/bindings/micro_mlp_tinn.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/ml.lm2#L7679) | Обучение сети с одним скрытым слоем. |
| NNoM | [Справка](../../docs/core_catalog/bindings/nnom_nnom.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/ml.lm2#L3985) | Компактное исполнение нейронных сетей для встраиваемых систем. |

<a id="adapter-examples"></a>
## Примеры адаптеров на LMX

### Линейная активация через именованную сигнатуру

Это шаблон с указателем `ann` на живой нативный `genann` и значением `a`. Именованная сигнатура описывает точные входы и результат; вызов возвращает нативный `double`. Для `a = 3.25` линейная активация возвращает `3.25`.

```lm2
GenannLinearExample:
    @ml\genann\const_genann: ann
    double: a
    return: double
    run:
        @C99Signatures_genann_genann\Facades\genann_act_linear: linear ml\genann\genann_act_linear
        return: linear(ann := ann, a := a)
```

Подключаются `bindings/ml.lm2`, `signatures/components/genann_genann.lmx` и выбранные нативные объявления Genann. Локальное описание `ml\genann\const_genann` сохраняет C-тип `const genann`; знак `@` добавляет уровень указателя, требуемый для `ann`. Внешний вызывающий передаёт `ann` и `a` в DATA примера; пример передаёт их в отдельный DATA адаптера. Статус исполнения: `NOT_RUN`.

[Исходник примера](../../docs/core_catalog/signatures/examples/usage.lm2#L24).

## Связанные группы

- [Векторные представления](ml-embedding.ru.md) — `ml\embedding`.
- [Вычисления нейронных сетей](ml-nnabla.ru.md) — `ml\nnabla`.

## Содержание

- [Тензоры, память и сериализация](#purpose-storage)
- [Формы и перестановки осей](#purpose-shape)
- [Поэлементные и матричные вычисления](#purpose-arithmetic)
- [Активации](#purpose-activation)
- [Свёртки и pooling](#purpose-convolution)
- [Рекуррентные слои](#purpose-recurrent)
- [Построение и выполнение модели](#purpose-model)
- [Обучение и градиенты](#purpose-training)
- [Параметры и служебные операции](#purpose-utilities)

<a id="purpose-storage"></a>
## Тензоры, память и сериализация


<a id="family-nn-pointwise"></a>
### Поэлементные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `inputs`, `hidden_layers`, `hidden`, `outputs` | Размеры genann: число входов, скрытых слоёв, нейронов скрытого слоя и выходов. |
| `ann`, `a` | Исходная сеть при копировании либо сеть, к которой привязывают данные. |
| `shape`, `p_in`, `p_out` | Форма H×W×C и буферы перестановки CHW↔HWC с одинаковым числом элементов. |
| `num_dim`, `n_d`, `dim`, `shape`, `dec_bit`, `bitwidth` | Число осей, размеры, число дробных битов и разрядность элементов создаваемого тензора. |
| `src`, `des`, `offset`, `flag`, `x` | Источник/назначение копирования, смещение и флаги; при привязке входов сети `x` содержит адреса данных. |

- [`ml\chw2hwc_q7`](../../docs/core_catalog/bindings/ml.lm2#L4555)

  (устарело) изменить format с CHW на HWC форму данных, входные данные, выходные данные

  **Форма вызова [`chw2hwc_q7`](../../docs/core_catalog/bindings/ml.lm2#L4555):**

  ```lm2
  ml\nnom\chw2hwc_q7(input_shape input_p_in input_p_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_tensor.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-228)

  Источник: [nnom_tensor.c:225](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_tensor.c#L225) · [nnom_tensor.h:48](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_53abb74e81bf1a55).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\genann_copy`](../../docs/core_catalog/bindings/ml.lm2#L442)

  Возвращает новую копию an.

  **Форма вызова [`genann_copy`](../../docs/core_catalog/bindings/ml.lm2#L442):**

  ```lm2
  ml\genann\genann_copy(input_ann)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [genann.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-181)

  Источник: [genann.h:82](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L82) · [genann.h:83](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_2abeb2ab6b304ac7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: genann: genann_copy](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L83)

- [`ml\genann_init`](../../docs/core_catalog/bindings/ml.lm2#L312)

  Создает и возвращает новую запись.

  **Форма вызова [`genann_init`](../../docs/core_catalog/bindings/ml.lm2#L312):**

  ```lm2
  ml\genann\genann_init(input_inputs input_hidden_layers input_hidden input_outputs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [genann.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-104)

  Источник: [genann.h:73](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L73) · [genann.h:74](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_43af6dcbdac5233e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: genann: genann_init](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L74)

- [`ml\hwc2chw_q7`](../../docs/core_catalog/bindings/ml.lm2#L4563)

  устарел.

  **Форма вызова [`hwc2chw_q7`](../../docs/core_catalog/bindings/ml.lm2#L4563):**

  ```lm2
  ml\nnom\hwc2chw_q7(input_shape input_p_in input_p_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_tensor.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-210)

  Источник: [nnom_tensor.c:207](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_tensor.c#L207) · [nnom_tensor.h:46](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_2509e8fcef52db6d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\kann_clone`](../../docs/core_catalog/bindings/ml.lm2#L1389)

  **Форма вызова [`kann_clone`](../../docs/core_catalog/bindings/ml.lm2#L1389):**

  ```lm2
  ml\kann\kann_clone(input_a input_batch_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-94)

  Источник: [kann.h:95](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_8fb2804d47c5dcac).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_clone](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L95)

- [`ml\kann_copy_mt`](../../docs/core_catalog/bindings/ml.lm2#L1429)

  Скопируйте внутренние значения обратно в узел

  **Форма вызова [`kann_copy_mt`](../../docs/core_catalog/bindings/ml.lm2#L1429):**

  ```lm2
  ml\kann\kann_copy_mt(input_a input_mbs input_i)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-409)

  Источник: [kann.h:139](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L139) · [kann.h:149](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L149)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_82c432d9de452161).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_copy_mt](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L149)

- [`ml\kann_feed_bind`](../../docs/core_catalog/bindings/ml.lm2#L1530)

  Привязка array float к узлам подачи

  **Результат:** количество совпадающих узлов подачи

  **Форма вызова [`kann_feed_bind`](../../docs/core_catalog/bindings/ml.lm2#L1530):**

  ```lm2
  ml\kann\kann_feed_bind(input_a input_ext_flag input_ext_label input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-162)

  Источник: [kann.h:112](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L112) · [kann.h:122](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_643c4425eaf59884).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_feed_bind](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L122)

- [`ml\kann_new`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_bc4f64cd69969f61)

  Создайте сеть из вычислительного графа

  **Результат:** сеть в случае успеха или NULL в противном случае

  **Форма вызова `kann_new`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [kann.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-59)

  Источник: [kann.h:69](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L69) · [kann.h:82](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_bc4f64cd69969f61).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_new](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L82)

- [`ml\kann_new_bias`](../../docs/core_catalog/bindings/ml.lm2#L565)

  **Форма вызова [`kann_new_bias`](../../docs/core_catalog/bindings/ml.lm2#L565):**

  ```lm2
  ml\kann\kann_new_bias(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-671)

  Источник: [kann.h:221](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L221)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_7c10c6d99eb153dc).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_new_bias](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L221)

- [`ml\kann_new_leaf`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_8698b6649c673b7d)

  flag может быть KAD_CONST или KAD_VAR

  **Форма вызова `kann_new_leaf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [kann.c:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-660)

  Источник: [kann.h:218](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L218)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_8698b6649c673b7d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_new_leaf](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L218)

- [`ml\kann_new_leaf2`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_bd684aa8ac206336)

  **Форма вызова `kann_new_leaf2`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [kann.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-560)

  Источник: [kann.h:225](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L225)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_bd684aa8ac206336).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_new_leaf2](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L225)

- [`ml\kann_new_scalar`](../../docs/core_catalog/bindings/ml.lm2#L1542)

  **Форма вызова [`kann_new_scalar`](../../docs/core_catalog/bindings/ml.lm2#L1542):**

  ```lm2
  ml\kann\kann_new_scalar(input_flag input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-668)

  Источник: [kann.h:219](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L219)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_2d3c75130d9276bc).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_new_scalar](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L219)

- [`ml\kann_new_weight`](../../docs/core_catalog/bindings/ml.lm2#L556)

  **Форма вызова [`kann_new_weight`](../../docs/core_catalog/bindings/ml.lm2#L556):**

  ```lm2
  ml\kann\kann_new_weight(input_n_row input_n_col)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann.c:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-669)

  Источник: [kann.h:220](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L220)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_14cc94c50803edbc).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_new_weight](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L220)

- [`ml\new_tensor`](../../docs/core_catalog/bindings/ml.lm2#L4591)

  инициализировать/создать новый тензор

  **Форма вызова [`new_tensor`](../../docs/core_catalog/bindings/ml.lm2#L4591):**

  ```lm2
  ml\nnom\new_tensor(input_type input_num_dim input_num_channel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_tensor.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-53)

  Источник: [nnom_tensor.c:52](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_tensor.c#L52) · [nnom_tensor.h:25](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_a64702b7b31e4b9e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\nnom_mem`](../../docs/core_catalog/bindings/ml.lm2#L7299)

  memory (malloc + memeset 0)

  **Форма вызова [`nnom_mem`](../../docs/core_catalog/bindings/ml.lm2#L7299):**

  ```lm2
  ml\nnom\nnom_mem(input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-58)

  Источник: [nnom.h:384](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L384) · [nnom.h:385](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L385)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_3074294852097c20).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: nnom_mem](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L385)

- [`ml\nnom_mem_stat`](../../docs/core_catalog/bindings/ml.lm2#L6466)

  узнать, сколько memory занято

  **Форма вызова [`nnom_mem_stat`](../../docs/core_catalog/bindings/ml.lm2#L6466):**

  ```lm2
  ml\nnom\nnom_mem_stat()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [nnom.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-70)

  Источник: [nnom.h:387](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L387) · [nnom.h:388](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L388)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_efba9a4bb5a511cf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: nnom_mem_stat](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L388)

- [`ml\tensor_chw2hwc_q7`](../../docs/core_catalog/bindings/ml.lm2#L7211)

  изменить format с CHW на HWC форму данных, входные данные, выходные данные

  **Форма вызова [`tensor_chw2hwc_q7`](../../docs/core_catalog/bindings/ml.lm2#L7211):**

  ```lm2
  ml\nnom\tensor_chw2hwc_q7(input_des input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_tensor.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-183)

  Источник: [nnom_tensor.c:181](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_tensor.c#L181) · [nnom_tensor.h:42](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_ab0516d24f265c71).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\tensor_cpy_attr`](../../docs/core_catalog/bindings/ml.lm2#L7200)

  перед этим этот method копирует атрибуты тензора в новый тензор, для src и des tensor уже должны быть установлены QTYPE и NUM_OF_DIM. Обратите внимание: тензоры должны иметь одинаковую длину. этот method не копирует данные pointer memory (мы назначим memory позже после сборки)

  **Форма вызова [`tensor_cpy_attr`](../../docs/core_catalog/bindings/ml.lm2#L7200):**

  ```lm2
  ml\nnom\tensor_cpy_attr(input_des input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_tensor.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-137)

  Источник: [nnom_tensor.c:134](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_tensor.c#L134) · [nnom_tensor.h:32](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b0639746a6f726cf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\tensor_get_num_channel`](../../docs/core_catalog/bindings/ml.lm2#L7227)

  **Форма вызова [`tensor_get_num_channel`](../../docs/core_catalog/bindings/ml.lm2#L7227):**

  ```lm2
  ml\nnom\tensor_get_num_channel(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_tensor.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-39)

  Источник: [nnom_tensor.h:33](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_fb33e38e53a95107).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\tensor_hwc2chw_q7`](../../docs/core_catalog/bindings/ml.lm2#L7218)

  поддерживает только format изменения 3D-тензора с CHW на HWC форму данных, входные данные, выходные данные

  **Форма вызова [`tensor_hwc2chw_q7`](../../docs/core_catalog/bindings/ml.lm2#L7218):**

  ```lm2
  ml\nnom\tensor_hwc2chw_q7(input_des input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_tensor.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-162)

  Источник: [nnom_tensor.c:160](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_tensor.c#L160) · [nnom_tensor.h:37](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_3c3cc09a99052b75).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\tensor_set_attr`](../../docs/core_catalog/bindings/ml.lm2#L5761)

  установить тензор по pointer для тензора с квантованным type NNOM_QTYPE_PER_AXIS

  **Форма вызова [`tensor_set_attr`](../../docs/core_catalog/bindings/ml.lm2#L5761):**

  ```lm2
  ml\nnom\tensor_set_attr(input_t input_dec_bit input_offset input_dim input_num_dim input_bitwidth)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_tensor.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-111)

  Источник: [nnom_tensor.c:109](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_tensor.c#L109) · [nnom_tensor.h:30](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_4038f098f9a3f9d1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\tensor_set_attr_v`](../../docs/core_catalog/bindings/ml.lm2#L5740)

  установить тензор по значению для тензора с квантованным type NNOM_QTYPE_PER_TENSOR

  **Форма вызова [`tensor_set_attr_v`](../../docs/core_catalog/bindings/ml.lm2#L5740):**

  ```lm2
  ml\nnom\tensor_set_attr_v(input_t input_dec_bit input_offset input_dim input_num_dim input_bitwidth)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_tensor.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-93)

  Источник: [nnom_tensor.c:91](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_tensor.c#L91) · [nnom_tensor.h:26](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_de13283095be87dd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\tensor_size`](../../docs/core_catalog/bindings/ml.lm2#L7233)

  размер тензора

  **Форма вызова [`tensor_size`](../../docs/core_catalog/bindings/ml.lm2#L7233):**

  ```lm2
  ml\nnom\tensor_size(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_tensor.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-22)

  Источник: [nnom_tensor.c:21](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_tensor.c#L21) · [nnom_tensor.h:34](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_5cf3220627d37216).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\tensor_size_byte`](../../docs/core_catalog/bindings/ml.lm2#L7238)

  **Форма вызова [`tensor_size_byte`](../../docs/core_catalog/bindings/ml.lm2#L7238):**

  ```lm2
  ml\nnom\tensor_size_byte(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_tensor.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-33)

  Источник: [nnom_tensor.h:35](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_79ed823b5f4e47dd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

<a id="family-allocate"></a>
### Подготовка и освобождение памяти

| Аргументы | Назначение и использование |
| --- | --- |
| `t`, `ann`, `a`, `d`, `cell` | Тензор, сеть, набор данных или RNN-cell, ресурсы которых освобождаются. |
| `p`, `size` | Освобождаемый блок либо требуемый размер нового блока в байтах. |

- [`ml\delete_tensor`](../../docs/core_catalog/bindings/ml.lm2#L7246)

  **Форма вызова [`delete_tensor`](../../docs/core_catalog/bindings/ml.lm2#L7246):**

  ```lm2
  ml\nnom\delete_tensor(input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_tensor.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-85)

  Источник: [nnom_tensor.h:24](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_f90f53dae7d87561).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\genann_free`](../../docs/core_catalog/bindings/ml.lm2#L425)

  Освобождает memory, используемую ann.

  **Форма вызова [`genann_free`](../../docs/core_catalog/bindings/ml.lm2#L425):**

  ```lm2
  ml\genann\genann_free(input_ann)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [genann.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-207)

  Источник: [genann.h:85](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L85) · [genann.h:86](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_beec36282fb8680b).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: genann: genann_free](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L86)

- [`ml\kann_data_free`](../../docs/core_catalog/bindings/ml.lm2#L1786)

  **Форма вызова [`kann_data_free`](../../docs/core_catalog/bindings/ml.lm2#L1786):**

  ```lm2
  ml\kann\kann_data_free(input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann_data.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann_extra%2Fkann_data.c&lang=ru#line-100)

  Источник: [kann_data.h:16](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann_extra/kann_data.h#L16)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_95ad82ede1496f22).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_data_free](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann_extra/kann_data.h#L16)

- [`ml\kann_delete`](../../docs/core_catalog/bindings/ml.lm2#L1805)

  удалить сеть, созданную kann_new() или kann_layer_final()

  **Форма вызова [`kann_delete`](../../docs/core_catalog/bindings/ml.lm2#L1805):**

  ```lm2
  ml\kann\kann_delete(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-135)

  Источник: [kann.h:96](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_7b2e99f701e84da9).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_delete](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L96)

- [`ml\kann_delete_unrolled`](../../docs/core_catalog/bindings/ml.lm2#L1811)

  удалить сеть, созданную kann_unroll()

  **Форма вызова [`kann_delete_unrolled`](../../docs/core_catalog/bindings/ml.lm2#L1811):**

  ```lm2
  ml\kann\kann_delete_unrolled(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-128)

  Источник: [kann.h:97](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_60df097b606fae6b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_delete_unrolled](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L97)

- [`ml\nnom_free`](../../docs/core_catalog/bindings/ml.lm2#L6495)

  **Форма вызова [`nnom_free`](../../docs/core_catalog/bindings/ml.lm2#L6495):**

  ```lm2
  ml\nnom\nnom_free(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-55)

  Источник: [nnom.h:337](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L337)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_0f1704c0b0e1a48c).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: nnom_free](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L337)

- [`ml\nnom_malloc`](../../docs/core_catalog/bindings/ml.lm2#L7293)

  **Форма вызова [`nnom_malloc`](../../docs/core_catalog/bindings/ml.lm2#L7293):**

  ```lm2
  ml\nnom\nnom_malloc(input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-36)

  Источник: [nnom.h:336](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L336)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_cf61a397c316f11c).

  **По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: nnom_malloc](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L336)

- [`ml\simple_cell_free`](../../docs/core_catalog/bindings/ml.lm2#L7179)

  **Форма вызова [`simple_cell_free`](../../docs/core_catalog/bindings/ml.lm2#L7179):**

  ```lm2
  ml\nnom\simple_cell_free(input_cell)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_simple_cell.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=ru#line-57)

  Источник: [nnom_simple_cell.h:77](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_simple_cell.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b71ac992b3b2e8f9).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\xtfree`](../../docs/core_catalog/bindings/ml.lm2#L7696)

  **Форма вызова [`xtfree`](../../docs/core_catalog/bindings/ml.lm2#L7696):**

  ```lm2
  ml\tinn\xtfree(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [Tinn.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=ru#line-161)

  Источник: [Tinn.h:38](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_tinn.ru.md#method-capi_d55539903135f7aa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: tinn: xtfree](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L38)

<a id="family-data"></a>
### Данные и сериализация

| Аргументы | Назначение и использование |
| --- | --- |
| `ann` | Сеть для сохранения; загрузка возвращает созданную сеть. |
| `fn`, `path`, `fp`, `in`, `out` | Имя файла или открытый поток для чтения/записи модели и данных. |

- [`ml\genann_read`](../../docs/core_catalog/bindings/ml.lm2#L406)

  Создает ANN из файла, сохраненного с помощью genann_write.

  **Форма вызова [`genann_read`](../../docs/core_catalog/bindings/ml.lm2#L406):**

  ```lm2
  ml\genann\genann_read(input_in)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [genann.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-151)

  Источник: [genann.h:76](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L76) · [genann.h:77](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_1065de2c0e707572).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: genann: genann_read](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L77)

- [`ml\genann_write`](../../docs/core_catalog/bindings/ml.lm2#L395)

  Спасает Анну.

  **Форма вызова [`genann_write`](../../docs/core_catalog/bindings/ml.lm2#L395):**

  ```lm2
  ml\genann\genann_write(input_ann input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [genann.c:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-408)

  Источник: [genann.h:94](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L94) · [genann.h:95](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_00abdf2bd40c96b0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: genann: genann_write](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L95)

- [`ml\kann_data_read`](../../docs/core_catalog/bindings/ml.lm2#L477)

  **Форма вызова [`kann_data_read`](../../docs/core_catalog/bindings/ml.lm2#L477):**

  ```lm2
  ml\kann\kann_data_read(input_fn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann_data.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann_extra%2Fkann_data.c&lang=ru#line-15)

  Источник: [kann_data.h:15](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann_extra/kann_data.h#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_415712e1bf7c85a7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_data_read](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann_extra/kann_data.h#L15)

- [`ml\kann_load`](../../docs/core_catalog/bindings/ml.lm2#L486)

  **Форма вызова [`kann_load`](../../docs/core_catalog/bindings/ml.lm2#L486):**

  ```lm2
  ml\kann\kann_load(input_fn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann.c:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-520)

  Источник: [kann.h:243](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L243)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_5d66343a2574c3a1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_load](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L243)

- [`ml\kann_load_fp`](../../docs/core_catalog/bindings/ml.lm2#L1594)

  **Форма вызова [`kann_load_fp`](../../docs/core_catalog/bindings/ml.lm2#L1594):**

  ```lm2
  ml\kann\kann_load_fp(input_fp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann.c:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-496)

  Источник: [kann.h:242](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L242)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_faf96c02ae22a93f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_load_fp](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L242)

- [`ml\kann_save`](../../docs/core_catalog/bindings/ml.lm2#L626)

  **Форма вызова [`kann_save`](../../docs/core_catalog/bindings/ml.lm2#L626):**

  ```lm2
  ml\kann\kann_save(input_fn input_ann)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-488)

  Источник: [kann.h:241](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_a1e473139a105e9e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_save](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L241)

- [`ml\kann_save_fp`](../../docs/core_catalog/bindings/ml.lm2#L935)

  модель ввода-вывода

  **Форма вызова [`kann_save_fp`](../../docs/core_catalog/bindings/ml.lm2#L935):**

  ```lm2
  ml\kann\kann_save_fp(input_fp input_ann)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann.c:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-479)

  Источник: [kann.c:473](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.c#L473) · [kann.h:239](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L239)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_e91d8b60c0874fc6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_save_fp](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L240)

- [`ml\xtload`](../../docs/core_catalog/bindings/ml.lm2#L7706)

  **Форма вызова [`xtload`](../../docs/core_catalog/bindings/ml.lm2#L7706):**

  ```lm2
  ml\tinn\xtload(input_path)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [Tinn.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=ru#line-143)

  Источник: [Tinn.h:36](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_tinn.ru.md#method-capi_eca9a9b4dece9642).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: tinn: xtload](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L36)

- [`ml\xtsave`](../../docs/core_catalog/bindings/ml.lm2#L7731)

  **Форма вызова [`xtsave`](../../docs/core_catalog/bindings/ml.lm2#L7731):**

  ```lm2
  ml\tinn\xtsave(input_arg1 input_path)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [Tinn.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=ru#line-131)

  Источник: [Tinn.h:34](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_tinn.ru.md#method-capi_9fbc28e9544b86e3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: tinn: xtsave](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L34)

<a id="purpose-shape"></a>
## Формы и перестановки осей

Форма задаёт размеры осей. Перестановка осей меняет их порядок; reshape задаёт другую форму с согласованным числом элементов. Конкатенация и выделение среза используют явно выбранную ось.


<a id="family-nn-shape"></a>
### Преобразования формы

| Аргументы | Назначение и использование |
| --- | --- |
| `Im_in`, `Im_out` | Входной и выходной массивы изображения; CHW/HWC в имени задаёт порядок осей. |
| `dim_im_in_x`, `dim_im_in_y`, `ch_im_in`, `dim_im_out_x`, `dim_im_out_y` | Ширина, высота и число каналов входа, ширина/высота выхода. Буферы вмещают произведение своих размеров. |
| `padding_top`, `padding_bottom`, `padding_left`, `padding_right`, `pad` | Число элементов на каждой границе при дополнении или обрезке изображения. |
| `layer`, `config`, `axis` | Слой, его конфигурация и выбранная ось при преобразовании формы. |

- [`ml\Concat`](../../docs/core_catalog/bindings/ml.lm2#L4368)

  Для method concate требуется более одного входного модуля. дополнительный вход будет выделен в model.merge()

  **Форма вызова [`Concat`](../../docs/core_catalog/bindings/ml.lm2#L4368):**

  ```lm2
  ml\nnom\Concat(input_axis)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_concat.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_concat.c&lang=ru#line-32)

  Источник: [nnom_concat.c:30](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_concat.c#L30) · [nnom_concat.h:48](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_concat.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_cd38bc96115c1273).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\Cropping`](../../docs/core_catalog/bindings/ml.lm2#L6283)

  Слой обрезки

  **Форма вызова [`Cropping`](../../docs/core_catalog/bindings/ml.lm2#L6283):**

  ```lm2
  ml\nnom\Cropping(input_pad)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_cropping.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_cropping.c&lang=ru#line-31)

  Источник: [nnom_cropping.c:30](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_cropping.c#L30) · [nnom_cropping.h:42](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_cropping.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_774afaf17e7441c2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\Flatten`](../../docs/core_catalog/bindings/ml.lm2#L6432)

  **Форма вызова [`Flatten`](../../docs/core_catalog/bindings/ml.lm2#L6432):**

  ```lm2
  ml\nnom\Flatten()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [nnom_flatten.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_flatten.c&lang=ru#line-30)

  Источник: [nnom_flatten.h:40](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_flatten.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_51337c7719d132d8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\ZeroPadding`](../../docs/core_catalog/bindings/ml.lm2#L6289)

  Нулевой слой заполнения

  **Форма вызова [`ZeroPadding`](../../docs/core_catalog/bindings/ml.lm2#L6289):**

  ```lm2
  ml\nnom\ZeroPadding(input_pad)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_zero_padding.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_zero_padding.c&lang=ru#line-31)

  Источник: [nnom_zero_padding.c:30](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_zero_padding.c#L30) · [nnom_zero_padding.h:44](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_zero_padding.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_40274caf359f8e2e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\concat_build`](../../docs/core_catalog/bindings/ml.lm2#L6835)

  method

  **Форма вызова [`concat_build`](../../docs/core_catalog/bindings/ml.lm2#L6835):**

  ```lm2
  ml\nnom\concat_build(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_concat.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_concat.c&lang=ru#line-66)

  Источник: [nnom_concat.h:42](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_concat.h#L42) · [nnom_concat.h:43](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_concat.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_4e8eafbeb45ef2ef).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\concat_run`](../../docs/core_catalog/bindings/ml.lm2#L6840)

  **Форма вызова [`concat_run`](../../docs/core_catalog/bindings/ml.lm2#L6840):**

  ```lm2
  ml\nnom\concat_run(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_concat.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_concat.c&lang=ru#line-149)

  Источник: [nnom_concat.h:44](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_concat.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_3577cf86ce9b28dc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\concat_s`](../../docs/core_catalog/bindings/ml.lm2#L6506)

  API

  **Форма вызова [`concat_s`](../../docs/core_catalog/bindings/ml.lm2#L6506):**

  ```lm2
  ml\nnom\concat_s(input_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_concat.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_concat.c&lang=ru#line-22)

  Источник: [nnom_concat.h:46](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_concat.h#L46) · [nnom_concat.h:47](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_concat.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_ad8643fc0145c62b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\cropping_build`](../../docs/core_catalog/bindings/ml.lm2#L6873)

  method

  **Форма вызова [`cropping_build`](../../docs/core_catalog/bindings/ml.lm2#L6873):**

  ```lm2
  ml\nnom\cropping_build(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_cropping.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_cropping.c&lang=ru#line-45)

  Источник: [nnom_cropping.h:36](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_cropping.h#L36) · [nnom_cropping.h:37](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_cropping.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_15131f2ec5ae3064).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\cropping_run`](../../docs/core_catalog/bindings/ml.lm2#L6878)

  **Форма вызова [`cropping_run`](../../docs/core_catalog/bindings/ml.lm2#L6878):**

  ```lm2
  ml\nnom\cropping_run(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_cropping.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_cropping.c&lang=ru#line-69)

  Источник: [nnom_cropping.h:38](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_cropping.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b65e910468dec551).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\cropping_s`](../../docs/core_catalog/bindings/ml.lm2#L6540)

  API

  **Форма вызова [`cropping_s`](../../docs/core_catalog/bindings/ml.lm2#L6540):**

  ```lm2
  ml\nnom\cropping_s(input_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_cropping.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_cropping.c&lang=ru#line-22)

  Источник: [nnom_cropping.h:40](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_cropping.h#L40) · [nnom_cropping.h:41](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_cropping.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_ab820ce61400cb08).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\flatten_build`](../../docs/core_catalog/bindings/ml.lm2#L6923)

  method

  **Форма вызова [`flatten_build`](../../docs/core_catalog/bindings/ml.lm2#L6923):**

  ```lm2
  ml\nnom\flatten_build(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_flatten.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_flatten.c&lang=ru#line-63)

  Источник: [nnom_flatten.h:34](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_flatten.h#L34) · [nnom_flatten.h:35](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_flatten.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_ec8152a0fb950fe3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\flatten_run`](../../docs/core_catalog/bindings/ml.lm2#L6928)

  **Форма вызова [`flatten_run`](../../docs/core_catalog/bindings/ml.lm2#L6928):**

  ```lm2
  ml\nnom\flatten_run(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_flatten.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_flatten.c&lang=ru#line-77)

  Источник: [nnom_flatten.h:36](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_flatten.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_18270a31582363bd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\flatten_s`](../../docs/core_catalog/bindings/ml.lm2#L6562)

  API

  **Форма вызова [`flatten_s`](../../docs/core_catalog/bindings/ml.lm2#L6562):**

  ```lm2
  ml\nnom\flatten_s(input_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_flatten.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_flatten.c&lang=ru#line-22)

  Источник: [nnom_flatten.h:38](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_flatten.h#L38) · [nnom_flatten.h:39](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_flatten.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_8fd626948dd258df).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\local_cropping_CHW_q15`](../../docs/core_catalog/bindings/ml.lm2#L4833)

  **Форма вызова [`local_cropping_CHW_q15`](../../docs/core_catalog/bindings/ml.lm2#L4833):**

  ```lm2
  ml\nnom\local_cropping_CHW_q15(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local_q15.c:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-985)

  Источник: [nnom_local.h:800](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L800) · [nnom_local.h:800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L800)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_5567691e640b7c7b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_cropping_CHW_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L800)

- [`ml\local_cropping_CHW_q7`](../../docs/core_catalog/bindings/ml.lm2#L5330)

  **Форма вызова [`local_cropping_CHW_q7`](../../docs/core_catalog/bindings/ml.lm2#L5330):**

  ```lm2
  ml\nnom\local_cropping_CHW_q7(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local.c:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-985)

  Источник: [nnom_local.h:341](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L341) · [nnom_local.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L341)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_662a5b23e56c19ef).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_cropping_CHW_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L341)

- [`ml\local_cropping_HWC_q15`](../../docs/core_catalog/bindings/ml.lm2#L4848)

  **Форма вызова [`local_cropping_HWC_q15`](../../docs/core_catalog/bindings/ml.lm2#L4848):**

  ```lm2
  ml\nnom\local_cropping_HWC_q15(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local_q15.c:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-952)

  Источник: [nnom_local.h:788](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L788) · [nnom_local.h:788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L788)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_766c3d1b6c398061).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_cropping_HWC_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L788)

- [`ml\local_cropping_HWC_q7`](../../docs/core_catalog/bindings/ml.lm2#L5345)

  **Форма вызова [`local_cropping_HWC_q7`](../../docs/core_catalog/bindings/ml.lm2#L5345):**

  ```lm2
  ml\nnom\local_cropping_HWC_q7(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local.c:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-952)

  Источник: [nnom_local.h:329](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L329) · [nnom_local.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L329)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_a69114c43f0fb0a3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_cropping_HWC_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L329)

- [`ml\local_zero_padding_CHW_q15`](../../docs/core_catalog/bindings/ml.lm2#L4863)

  **Форма вызова [`local_zero_padding_CHW_q15`](../../docs/core_catalog/bindings/ml.lm2#L4863):**

  ```lm2
  ml\nnom\local_zero_padding_CHW_q15(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local_q15.c:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-909)

  Источник: [nnom_local.h:776](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L776) · [nnom_local.h:776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L776)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_e5f9854b4ca84c6a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_zero_padding_CHW_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L776)

- [`ml\local_zero_padding_CHW_q7`](../../docs/core_catalog/bindings/ml.lm2#L5360)

  **Форма вызова [`local_zero_padding_CHW_q7`](../../docs/core_catalog/bindings/ml.lm2#L5360):**

  ```lm2
  ml\nnom\local_zero_padding_CHW_q7(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local.c:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-908)

  Источник: [nnom_local.h:317](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L317) · [nnom_local.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L317)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_4c50973bce36f336).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_zero_padding_CHW_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L317)

- [`ml\local_zero_padding_HWC_q15`](../../docs/core_catalog/bindings/ml.lm2#L4878)

  **Форма вызова [`local_zero_padding_HWC_q15`](../../docs/core_catalog/bindings/ml.lm2#L4878):**

  ```lm2
  ml\nnom\local_zero_padding_HWC_q15(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local_q15.c:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-869)

  Источник: [nnom_local.h:764](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L764) · [nnom_local.h:764](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L764)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_443afb356b10bdfc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_zero_padding_HWC_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L764)

- [`ml\local_zero_padding_HWC_q7`](../../docs/core_catalog/bindings/ml.lm2#L5375)

  **Форма вызова [`local_zero_padding_HWC_q7`](../../docs/core_catalog/bindings/ml.lm2#L5375):**

  ```lm2
  ml\nnom\local_zero_padding_HWC_q7(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local.c:868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-868)

  Источник: [nnom_local.h:305](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L305) · [nnom_local.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L305)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_630f6b16dab37e85).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_zero_padding_HWC_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L305)

- [`ml\reshape_build`](../../docs/core_catalog/bindings/ml.lm2#L6972)

  **Форма вызова [`reshape_build`](../../docs/core_catalog/bindings/ml.lm2#L6972):**

  ```lm2
  ml\nnom\reshape_build(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_reshape.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_reshape.c&lang=ru#line-59)

  Источник: [nnom_reshape.h:46](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_reshape.h#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_520f62a5e1aca955).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\reshape_free`](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_c71e432e90c94d8a)

  **Форма вызова `reshape_free`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [nnom_reshape.h:47](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_reshape.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_c71e432e90c94d8a).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\reshape_run`](../../docs/core_catalog/bindings/ml.lm2#L6978)

  method

  **Форма вызова [`reshape_run`](../../docs/core_catalog/bindings/ml.lm2#L6978):**

  ```lm2
  ml\nnom\reshape_run(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_reshape.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_reshape.c&lang=ru#line-73)

  Источник: [nnom_reshape.h:44](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_reshape.h#L44) · [nnom_reshape.h:45](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_reshape.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_ee4259afcffc6d5c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\reshape_s`](../../docs/core_catalog/bindings/ml.lm2#L6688)

  API

  **Форма вызова [`reshape_s`](../../docs/core_catalog/bindings/ml.lm2#L6688):**

  ```lm2
  ml\nnom\reshape_s(input_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_reshape.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_reshape.c&lang=ru#line-23)

  Источник: [nnom_reshape.h:49](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_reshape.h#L49) · [nnom_reshape.h:50](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_reshape.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_be97084b8b6e6f7e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\zero_padding_build`](../../docs/core_catalog/bindings/ml.lm2#L7039)

  method

  **Форма вызова [`zero_padding_build`](../../docs/core_catalog/bindings/ml.lm2#L7039):**

  ```lm2
  ml\nnom\zero_padding_build(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_zero_padding.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_zero_padding.c&lang=ru#line-64)

  Источник: [nnom_zero_padding.h:46](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_zero_padding.h#L46) · [nnom_zero_padding.h:47](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_zero_padding.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_d461d5fe332ab85e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\zero_padding_run`](../../docs/core_catalog/bindings/ml.lm2#L7044)

  **Форма вызова [`zero_padding_run`](../../docs/core_catalog/bindings/ml.lm2#L7044):**

  ```lm2
  ml\nnom\zero_padding_run(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_zero_padding.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_zero_padding.c&lang=ru#line-87)

  Источник: [nnom_zero_padding.h:48](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_zero_padding.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_aef3c1c3d0d1164b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\zeropadding_s`](../../docs/core_catalog/bindings/ml.lm2#L6732)

  API

  **Форма вызова [`zeropadding_s`](../../docs/core_catalog/bindings/ml.lm2#L6732):**

  ```lm2
  ml\nnom\zeropadding_s(input_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_zero_padding.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_zero_padding.c&lang=ru#line-22)

  Источник: [nnom_zero_padding.h:42](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_zero_padding.h#L42) · [nnom_zero_padding.h:43](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_zero_padding.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_7f33310a0587c26f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

<a id="family-nn-pointwise-2"></a>
### Поэлементные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `Im_in`, `Im_out` | Входной и выходной массивы изображения; CHW/HWC в имени задаёт порядок осей. |
| `dim_im_in_x`, `dim_im_in_y`, `ch_im_in`, `dim_im_out_x`, `dim_im_out_y` | Ширина, высота и число каналов входа, ширина/высота выхода. Буферы вмещают произведение своих размеров. |
| `dim_kernel_x`, `dim_kernel_y` | Коэффициенты повторения по ширине и высоте при upsampling. |
| `bufferA` | Рабочая память low-level операции; размер соответствует выбранной форме q7/q15 и форме изображения. |

- [`ml\local_up_sampling_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4737)

  **Форма вызова [`local_up_sampling_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4737):**

  ```lm2
  ml\nnom\local_up_sampling_q15_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local_q15.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-386)

  Источник: [nnom_local.h:632](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L632) · [nnom_local.h:632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L632)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_5175b80c9264e0ba).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_up_sampling_q15_CHW](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L632)

- [`ml\local_up_sampling_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4751)

  **Форма вызова [`local_up_sampling_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4751):**

  ```lm2
  ml\nnom\local_up_sampling_q15_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local_q15.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-354)

  Источник: [nnom_local.h:621](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L621) · [nnom_local.h:621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L621)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_cf06dbd33f931166).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_up_sampling_q15_HWC](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L621)

- [`ml\local_up_sampling_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L5286)

  **Форма вызова [`local_up_sampling_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L5286):**

  ```lm2
  ml\nnom\local_up_sampling_q7_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-387)

  Источник: [nnom_local.h:172](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L172) · [nnom_local.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L172)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b8aac59256ded00d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_up_sampling_q7_CHW](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L172)

- [`ml\local_up_sampling_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L5301)

  настроенное объединение образцов

  **Форма вызова [`local_up_sampling_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L5301):**

  ```lm2
  ml\nnom\local_up_sampling_q7_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-355)

  Источник: [nnom_local.h:160](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L160) · [nnom_local.h:161](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_681bd15372495969).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_up_sampling_q7_HWC](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L161)

<a id="purpose-arithmetic"></a>
## Поэлементные и матричные вычисления

Поэлементные операции сопоставляют значения по координатам. Матричное умножение суммирует произведения по внутренней оси; условия совместимости размеров определяются выбранной операцией.

| Аргументы | Назначение и использование |
| --- | --- |
| `pSrcA`, `pSrcB`, `p_src`, `pV`, `pM` | Входные массивы; в fully-connected/vect-mat формах `pV` имеет `dim_vec` элементов, `pM` — `num_of_rows × dim_vec`. |
| `pDst`, `p_dst`, `pOut` | Буфер результата; матрично-векторная форма пишет `num_of_rows` значений. |
| `blockSize`, `block_size`, `num_block` | Число элементов одного блока и число блоков. |
| `out_shift`, `oshift` | Правый сдвиг результата для выбранного fixed-point масштаба. |
| `layer`, `config` | Слой и его конфигурация в высокоуровневых формах. |

- [`ml\Add`](../../docs/core_catalog/bindings/ml.lm2#L4308)

  **Форма вызова [`Add`](../../docs/core_catalog/bindings/ml.lm2#L4308):**

  ```lm2
  ml\nnom\Add(input_oshift)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_matrix.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=ru#line-54)

  Источник: [nnom_matrix.h:55](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_matrix.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_bd3ce125abd069a8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\Mult`](../../docs/core_catalog/bindings/ml.lm2#L4313)

  **Форма вызова [`Mult`](../../docs/core_catalog/bindings/ml.lm2#L4313):**

  ```lm2
  ml\nnom\Mult(input_oshift)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_matrix.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=ru#line-78)

  Источник: [nnom_matrix.h:57](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_matrix.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_74ff5ca3067b0c2e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\Sub`](../../docs/core_catalog/bindings/ml.lm2#L4318)

  **Форма вызова [`Sub`](../../docs/core_catalog/bindings/ml.lm2#L4318):**

  ```lm2
  ml\nnom\Sub(input_oshift)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_matrix.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=ru#line-66)

  Источник: [nnom_matrix.h:56](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_matrix.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_462830a70a9a29d8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\add_run`](../../docs/core_catalog/bindings/ml.lm2#L6819)

  **Форма вызова [`add_run`](../../docs/core_catalog/bindings/ml.lm2#L6819):**

  ```lm2
  ml\nnom\add_run(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_matrix.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=ru#line-145)

  Источник: [nnom_matrix.h:47](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_matrix.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_cd9e5d4fa18598d3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\add_s`](../../docs/core_catalog/bindings/ml.lm2#L6644)

  API

  **Форма вызова [`add_s`](../../docs/core_catalog/bindings/ml.lm2#L6644):**

  ```lm2
  ml\nnom\add_s(input_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_matrix.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=ru#line-30)

  Источник: [nnom_matrix.h:51](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_matrix.h#L51) · [nnom_matrix.h:52](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_matrix.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_198fe1634901afc1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\io_add_aux`](../../docs/core_catalog/bindings/ml.lm2#L6796)

  эта function предназначена для добавления нового IO к текущему инициированному входу IO, целевому IO, к выходу которого будет добавлен новый IO, новому IO.

  **Форма вызова [`io_add_aux`](../../docs/core_catalog/bindings/ml.lm2#L6796):**

  ```lm2
  ml\nnom\io_add_aux(input_targeted_io)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_layers.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=ru#line-70)

  Источник: [nnom_layers.c:67](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_layers.c#L67) · [nnom_layers.h:36](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_bb2833491776c71f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\kann_layer_layernorm`](../../docs/core_catalog/bindings/ml.lm2#L1614)

  **Форма вызова [`kann_layer_layernorm`](../../docs/core_catalog/bindings/ml.lm2#L1614):**

  ```lm2
  ml\kann\kann_layer_layernorm(input_in)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann.c:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-684)

  Источник: [kann.h:210](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L210)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_51ca3601f1e5b66a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_layer_layernorm](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L210)

- [`ml\kann_layer_layernorm2`](../../docs/core_catalog/bindings/ml.lm2#L1045)

  **Форма вызова [`kann_layer_layernorm2`](../../docs/core_catalog/bindings/ml.lm2#L1045):**

  ```lm2
  ml\kann\kann_layer_layernorm2(input_offset input_par input_in)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann.c:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-586)

  Источник: [kann.h:228](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L228)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_a2070c4394c638ea).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_layer_layernorm2](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L228)

- [`ml\local_1_minor_z_q15`](../../docs/core_catalog/bindings/ml.lm2#L5883)

  у = 1 - х

  **Форма вызова [`local_1_minor_z_q15`](../../docs/core_catalog/bindings/ml.lm2#L5883):**

  ```lm2
  ml\nnom\local_1_minor_z_q15(input_src input_des input_dec_bit input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local_q15.c:1582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1582)

  Источник: [nnom_local_q15.c:1581](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local_q15.c#L1581) · [nnom_local.h:886](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L886)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_e6e93ebbba0b6e9a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_1_minor_z_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L887)

- [`ml\local_add_q15`](../../docs/core_catalog/bindings/ml.lm2#L5847)

  добавить

  **Форма вызова [`local_add_q15`](../../docs/core_catalog/bindings/ml.lm2#L5847):**

  ```lm2
  ml\nnom\local_add_q15(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local_q15.c:1496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1496)

  Источник: [nnom_local.h:873](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L873) · [nnom_local.h:874](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L874)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_35ce1457cd6db1f8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_add_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L874)

- [`ml\local_add_q7`](../../docs/core_catalog/bindings/ml.lm2#L6022)

  добавить

  **Форма вызова [`local_add_q7`](../../docs/core_catalog/bindings/ml.lm2#L6022):**

  ```lm2
  ml\nnom\local_add_q7(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local.c:1552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1552)

  Источник: [nnom_local.h:424](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L424) · [nnom_local.h:425](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L425)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_25f0f68781d0f970).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_add_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L425)

- [`ml\local_dot_q15`](../../docs/core_catalog/bindings/ml.lm2#L5047)

  **Форма вызова [`local_dot_q15`](../../docs/core_catalog/bindings/ml.lm2#L5047):**

  ```lm2
  ml\nnom\local_dot_q15(input_pV input_pM input_dim_vec input_num_of_rows input_out_shift input_pOut)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local_q15.c:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1016)

  Источник: [nnom_local.h:813](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L813) · [nnom_local.h:815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L815)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_133c764da66c1ea2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_dot_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L813)

- [`ml\local_dot_q15_opt`](../../docs/core_catalog/bindings/ml.lm2#L5057)

  **Форма вызова [`local_dot_q15_opt`](../../docs/core_catalog/bindings/ml.lm2#L5057):**

  ```lm2
  ml\nnom\local_dot_q15_opt(input_pV input_pM input_dim_vec input_num_of_rows input_out_shift input_pOut)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local_q15.c:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1034)

  Источник: [nnom_local.h:820](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L820)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_d189fe571d39b18f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_dot_q15_opt](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L820)

- [`ml\local_dot_q7`](../../docs/core_catalog/bindings/ml.lm2#L5541)

  **Форма вызова [`local_dot_q7`](../../docs/core_catalog/bindings/ml.lm2#L5541):**

  ```lm2
  ml\nnom\local_dot_q7(input_pV input_pM input_dim_vec input_num_of_rows input_out_shift input_pOut)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local.c:1120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1120)

  Источник: [nnom_local.h:381](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L381) · [nnom_local.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L383)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_e465bd1f2dd310f1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_dot_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L381)

- [`ml\local_dot_q7_opt`](../../docs/core_catalog/bindings/ml.lm2#L5553)

  матрица точка, в качестве входных данных принимает переупорядоченный вес (подробнее см. Плотный слой. По сути, это плотный выбор без смещения)

  **Форма вызова [`local_dot_q7_opt`](../../docs/core_catalog/bindings/ml.lm2#L5553):**

  ```lm2
  ml\nnom\local_dot_q7_opt(input_pV input_pM input_dim_vec input_num_of_rows input_out_shift input_pOut)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local.c:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1016)

  Источник: [nnom_local.h:372](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L372) · [nnom_local.h:374](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L374)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_0066e4d819140266).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_dot_q7_opt](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L374)

- [`ml\local_mult_q15`](../../docs/core_catalog/bindings/ml.lm2#L5857)

  матричные операции q15

  **Форма вызова [`local_mult_q15`](../../docs/core_catalog/bindings/ml.lm2#L5857):**

  ```lm2
  ml\nnom\local_mult_q15(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local_q15.c:1481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1481)

  Источник: [nnom_local_q15.c:1480](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local_q15.c#L1480) · [nnom_local.h:871](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L871)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_ab994b9a68ea22f5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_mult_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L871)

- [`ml\local_mult_q7`](../../docs/core_catalog/bindings/ml.lm2#L6032)

  матричные операции

  **Форма вызова [`local_mult_q7`](../../docs/core_catalog/bindings/ml.lm2#L6032):**

  ```lm2
  ml\nnom\local_mult_q7(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local.c:1537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1537)

  Источник: [nnom_local.c:1536](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local.c#L1536) · [nnom_local.h:421](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L421)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_12671a65615b7f43).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_mult_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L422)

- [`ml\local_multiple_add_q15`](../../docs/core_catalog/bindings/ml.lm2#L5779)

  матричная операция Q15

  **Форма вызова [`local_multiple_add_q15`](../../docs/core_catalog/bindings/ml.lm2#L5779):**

  ```lm2
  ml\nnom\local_multiple_add_q15(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local_q15.c:1527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1527)

  Источник: [nnom_local.h:852](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L852) · [nnom_local.h:853](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L853)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_c3de18ac2dffebc1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_multiple_add_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L853)

- [`ml\local_multiple_add_q7`](../../docs/core_catalog/bindings/ml.lm2#L5954)

  принять несколько блоков (>2) в качестве входных данных

  **Форма вызова [`local_multiple_add_q7`](../../docs/core_catalog/bindings/ml.lm2#L5954):**

  ```lm2
  ml\nnom\local_multiple_add_q7(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local.c:1584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1584)

  Источник: [nnom_local.h:430](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L430) · [nnom_local.h:431](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L431)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_e400495a2f4b932d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_multiple_add_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L431)

- [`ml\local_multiple_mult_q15`](../../docs/core_catalog/bindings/ml.lm2#L5788)

  **Форма вызова [`local_multiple_mult_q15`](../../docs/core_catalog/bindings/ml.lm2#L5788):**

  ```lm2
  ml\nnom\local_multiple_mult_q15(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local_q15.c:1545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1545)

  Источник: [nnom_local.h:859](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L859)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_7b41d6f7cb8a8d1a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_multiple_mult_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L859)

- [`ml\local_multiple_mult_q7`](../../docs/core_catalog/bindings/ml.lm2#L5963)

  **Форма вызова [`local_multiple_mult_q7`](../../docs/core_catalog/bindings/ml.lm2#L5963):**

  ```lm2
  ml\nnom\local_multiple_mult_q7(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local.c:1602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1602)

  Источник: [nnom_local.h:437](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L437)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_26ca8bca21f5b1b0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_multiple_mult_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L437)

- [`ml\local_multiple_sub_q15`](../../docs/core_catalog/bindings/ml.lm2#L5797)

  **Форма вызова [`local_multiple_sub_q15`](../../docs/core_catalog/bindings/ml.lm2#L5797):**

  ```lm2
  ml\nnom\local_multiple_sub_q15(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local_q15.c:1563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1563)

  Источник: [nnom_local.h:865](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L865)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_a95edd4ff8d33653).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_multiple_sub_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L865)

- [`ml\local_multiple_sub_q7`](../../docs/core_catalog/bindings/ml.lm2#L5972)

  **Форма вызова [`local_multiple_sub_q7`](../../docs/core_catalog/bindings/ml.lm2#L5972):**

  ```lm2
  ml\nnom\local_multiple_sub_q7(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local.c:1620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1620)

  Источник: [nnom_local.h:443](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L443)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_5a6a737658dea3b3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_multiple_sub_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L443)

- [`ml\local_sub_q15`](../../docs/core_catalog/bindings/ml.lm2#L5867)

  суб

  **Форма вызова [`local_sub_q15`](../../docs/core_catalog/bindings/ml.lm2#L5867):**

  ```lm2
  ml\nnom\local_sub_q15(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local_q15.c:1511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1511)

  Источник: [nnom_local.h:876](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L876) · [nnom_local.h:877](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L877)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_194e08b040fb2252).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_sub_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L877)

- [`ml\local_sub_q7`](../../docs/core_catalog/bindings/ml.lm2#L6042)

  суб

  **Форма вызова [`local_sub_q7`](../../docs/core_catalog/bindings/ml.lm2#L6042):**

  ```lm2
  ml\nnom\local_sub_q7(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local.c:1567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1567)

  Источник: [nnom_local.h:427](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L427) · [nnom_local.h:428](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L428)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_8674fc489d694411).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_sub_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L428)

- [`ml\mult_run`](../../docs/core_catalog/bindings/ml.lm2#L6962)

  **Форма вызова [`mult_run`](../../docs/core_catalog/bindings/ml.lm2#L6962):**

  ```lm2
  ml\nnom\mult_run(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_matrix.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=ru#line-209)

  Источник: [nnom_matrix.h:49](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_matrix.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_a827a95ea21df106).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\mult_s`](../../docs/core_catalog/bindings/ml.lm2#L6649)

  **Форма вызова [`mult_s`](../../docs/core_catalog/bindings/ml.lm2#L6649):**

  ```lm2
  ml\nnom\mult_s(input_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_matrix.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=ru#line-46)

  Источник: [nnom_matrix.h:54](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_matrix.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_ed91d9abe44bc978).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\prediction_summary`](../../docs/core_catalog/bindings/ml.lm2#L7124)

  эта function предназначена для печати сводки

  **Форма вызова [`prediction_summary`](../../docs/core_catalog/bindings/ml.lm2#L7124):**

  ```lm2
  ml\nnom\prediction_summary(input_pre)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_utils.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-227)

  Источник: [nnom_utils.c:226](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_utils.c#L226) · [nnom_utils.h:72](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_046bd9d5bc5d9112).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\sub_run`](../../docs/core_catalog/bindings/ml.lm2#L7009)

  **Форма вызова [`sub_run`](../../docs/core_catalog/bindings/ml.lm2#L7009):**

  ```lm2
  ml\nnom\sub_run(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_matrix.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=ru#line-177)

  Источник: [nnom_matrix.h:48](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_matrix.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_554a1cd4c69ddf83).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\sub_s`](../../docs/core_catalog/bindings/ml.lm2#L6654)

  **Форма вызова [`sub_s`](../../docs/core_catalog/bindings/ml.lm2#L6654):**

  ```lm2
  ml\nnom\sub_s(input_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_matrix.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=ru#line-38)

  Источник: [nnom_matrix.h:53](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_matrix.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_a134d4333d7a7cac).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

<a id="purpose-activation"></a>
## Активации

Активация преобразует выход нейрона или слоя. Для обучения соответствующая производная участвует в распространении градиента.


<a id="family-nn-pointwise-3"></a>
### Поэлементные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `data`, `size` | Массив из `size` значений; low-level activation меняет их на месте. |
| `x`, `a`, `ann` | Скалярный аргумент activation либо сеть для activation callback genann. |
| `dec_bit`, `int_width` | Положение двоичной точки: число дробных либо целых битов fixed-point входа. |
| `alpha`, `negative_slope`, `max`, `threshold` | Наклон отрицательной части ReLU, верхний предел и порог. |
| `act`, `layer`, `tensor` | Объект activation, слой или тензор, к которому её применяют. |

- [`ml\Activation`](../../docs/core_catalog/bindings/ml.lm2#L6754)

  Активация

  **Форма вызова [`Activation`](../../docs/core_catalog/bindings/ml.lm2#L6754):**

  ```lm2
  ml\nnom\Activation(input_act)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_activation.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-30)

  Источник: [nnom_layers.h:90](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L90) · [nnom_activation.h:73](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_57e713cb0d2363b0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: Activation](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L73)

- [`ml\AdvReLU`](../../docs/core_catalog/bindings/ml.lm2#L4267)

  **Форма вызова [`AdvReLU`](../../docs/core_catalog/bindings/ml.lm2#L4267):**

  ```lm2
  ml\nnom\AdvReLU(input_alpha input_max input_threshold)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_activation.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-87)

  Источник: [nnom_activation.h:76](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_96aa3375eee406f5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Репозиторий: nnom: AdvReLU](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L76)

- [`ml\LeakyReLU`](../../docs/core_catalog/bindings/ml.lm2#L4285)

  **Форма вызова [`LeakyReLU`](../../docs/core_catalog/bindings/ml.lm2#L4285):**

  ```lm2
  ml\nnom\LeakyReLU(input_alpha)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_activation.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-76)

  Источник: [nnom_activation.h:75](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_f0c6fb462b668c3f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Репозиторий: nnom: LeakyReLU](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L75)

- [`ml\ReLU`](../../docs/core_catalog/bindings/ml.lm2#L6452)

  **Форма вызова [`ReLU`](../../docs/core_catalog/bindings/ml.lm2#L6452):**

  ```lm2
  ml\nnom\ReLU()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [nnom_activation.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-65)

  Источник: [nnom_activation.h:74](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_81822521dc0bb300).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Репозиторий: nnom: ReLU](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L74)

- [`ml\Sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L4352)

  **Форма вызова [`Sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L4352):**

  ```lm2
  ml\nnom\Sigmoid(input_dec_bit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_activation.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-98)

  Источник: [nnom_activation.h:77](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_631bb4434c300d55).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: Sigmoid](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L77)

- [`ml\TanH`](../../docs/core_catalog/bindings/ml.lm2#L4357)

  **Форма вызова [`TanH`](../../docs/core_catalog/bindings/ml.lm2#L4357):**

  ```lm2
  ml\nnom\TanH(input_dec_bit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_activation.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-109)

  Источник: [nnom_activation.h:78](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_af9166d408ecf37e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: TanH](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L78)

- [`ml\act_adv_relu`](../../docs/core_catalog/bindings/ml.lm2#L4298)

  **Форма вызова [`act_adv_relu`](../../docs/core_catalog/bindings/ml.lm2#L4298):**

  ```lm2
  ml\nnom\act_adv_relu(input_negative_slope input_max input_threshold)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_activation.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-301)

  Источник: [nnom_activation.h:83](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_ffc3592989af783c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Репозиторий: nnom: act_adv_relu](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L83)

- [`ml\act_get_dec_bit`](../../docs/core_catalog/bindings/ml.lm2#L4576)

  утилиты

  **Форма вызова [`act_get_dec_bit`](../../docs/core_catalog/bindings/ml.lm2#L4576):**

  ```lm2
  ml\nnom\act_get_dec_bit(input_type input_dec_bit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_activation.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-364)

  Источник: [nnom_activation.c:363](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_activation.c#L363) · [nnom_activation.h:89](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_3a6ee1d1e020d8f3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: act_get_dec_bit](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L90)

- [`ml\act_hard_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L4328)

  **Форма вызова [`act_hard_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L4328):**

  ```lm2
  ml\nnom\act_hard_sigmoid(input_dec_bit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_activation.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-351)

  Источник: [nnom_activation.h:87](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_5779c65283fd1d8d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: act_hard_sigmoid](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L87)

- [`ml\act_hard_tanh`](../../docs/core_catalog/bindings/ml.lm2#L4333)

  **Форма вызова [`act_hard_tanh`](../../docs/core_catalog/bindings/ml.lm2#L4333):**

  ```lm2
  ml\nnom\act_hard_tanh(input_dec_bit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_activation.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-339)

  Источник: [nnom_activation.h:86](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_e78f1ca0ec9f4899).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: act_hard_tanh](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L86)

- [`ml\act_leaky_relu`](../../docs/core_catalog/bindings/ml.lm2#L4276)

  **Форма вызова [`act_leaky_relu`](../../docs/core_catalog/bindings/ml.lm2#L4276):**

  ```lm2
  ml\nnom\act_leaky_relu(input_alpha)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_activation.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-289)

  Источник: [nnom_activation.h:82](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_070df2774fa92636).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Репозиторий: nnom: act_leaky_relu](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L82)

- [`ml\act_relu`](../../docs/core_catalog/bindings/ml.lm2#L6419)

  API активации Softmax не считается активацией в NNoM, Softmax находится на уровне API.

  **Форма вызова [`act_relu`](../../docs/core_catalog/bindings/ml.lm2#L6419):**

  ```lm2
  ml\nnom\act_relu()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [nnom_activation.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-278)

  Источник: [nnom_layers.h:180](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L180) · [nnom_activation.h:81](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_50ec4b260ac8d5fc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Репозиторий: nnom: act_relu](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L81)

- [`ml\act_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L4338)

  **Форма вызова [`act_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L4338):**

  ```lm2
  ml\nnom\act_sigmoid(input_dec_bit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_activation.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-327)

  Источник: [nnom_activation.h:85](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_a2a55bc5bae98281).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: act_sigmoid](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L85)

- [`ml\act_tanh`](../../docs/core_catalog/bindings/ml.lm2#L4343)

  **Форма вызова [`act_tanh`](../../docs/core_catalog/bindings/ml.lm2#L4343):**

  ```lm2
  ml\nnom\act_tanh(input_dec_bit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_activation.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-315)

  Источник: [nnom_activation.h:84](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_43e77e2491ef2a2c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: act_tanh](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L84)

- [`ml\act_tensor_run`](../../docs/core_catalog/bindings/ml.lm2#L5625)

  прямой API на тензоре

  **Форма вызова [`act_tensor_run`](../../docs/core_catalog/bindings/ml.lm2#L5625):**

  ```lm2
  ml\nnom\act_tensor_run(input_act input_tensor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_activation.c:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-383)

  Источник: [nnom_activation.c:382](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_activation.c#L382) · [nnom_activation.h:68](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_13f3e328c1d7bf1b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: act_tensor_run](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L69)

- [`ml\activation_function`](../../docs/core_catalog/bindings/ml.lm2#L72)

  **Форма вызова [`activation_function`](../../docs/core_catalog/bindings/ml.lm2#L72):**

  ```lm2
  ml\afan_neural_network\activation_function(input_x input_func)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [neural_network.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-65)

  Источник: [neural_network.h:52](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#method-capi_4740df7b22b29d1d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: afan_neural_network](https://github.com/afan0918/Neural-Network)

- [`ml\activation_function_derivative`](../../docs/core_catalog/bindings/ml.lm2#L78)

  **Форма вызова [`activation_function_derivative`](../../docs/core_catalog/bindings/ml.lm2#L78):**

  ```lm2
  ml\afan_neural_network\activation_function_derivative(input_x input_func)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [neural_network.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-82)

  Источник: [neural_network.h:53](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#method-capi_2e329ad92dbc0d2c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: afan_neural_network](https://github.com/afan0918/Neural-Network)

- [`ml\activation_run`](../../docs/core_catalog/bindings/ml.lm2#L6814)

  method

  **Форма вызова [`activation_run`](../../docs/core_catalog/bindings/ml.lm2#L6814):**

  ```lm2
  ml\nnom\activation_run(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_activation.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-132)

  Источник: [nnom_activation.h:61](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L61) · [nnom_activation.h:62](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_914f42324f2871c1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: activation_run](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L62)

- [`ml\genann_act_linear`](../../docs/core_catalog/bindings/ml.lm2#L324)

  **Форма вызова [`genann_act_linear`](../../docs/core_catalog/bindings/ml.lm2#L324):**

  ```lm2
  ml\genann\genann_act_linear(input_ann input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [genann.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-88)

  Источник: [genann.h:101](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_44616543c9845426).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: genann: genann_act_linear](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L101)

- [`ml\genann_act_relu`](../../docs/core_catalog/bindings/ml.lm2#L330)

  **Форма вызова [`genann_act_relu`](../../docs/core_catalog/bindings/ml.lm2#L330):**

  ```lm2
  ml\genann\genann_act_relu(input_ann input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [genann.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-100)

  Источник: [genann.h:103](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_2d8e8e01ac4b3902).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Репозиторий: genann: genann_act_relu](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L103)

- [`ml\genann_act_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L336)

  **Форма вызова [`genann_act_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L336):**

  ```lm2
  ml\genann\genann_act_sigmoid(input_ann input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [genann.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-58)

  Источник: [genann.h:98](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_4d937a0997541b3b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: genann: genann_act_sigmoid](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L98)

- [`ml\genann_act_sigmoid_cached`](../../docs/core_catalog/bindings/ml.lm2#L342)

  **Форма вызова [`genann_act_sigmoid_cached`](../../docs/core_catalog/bindings/ml.lm2#L342):**

  ```lm2
  ml\genann\genann_act_sigmoid_cached(input_ann input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [genann.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-74)

  Источник: [genann.h:99](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_bb1da0ca84abfe93).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: genann: genann_act_sigmoid_cached](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L99)

- [`ml\genann_act_tanh`](../../docs/core_catalog/bindings/ml.lm2#L348)

  **Форма вызова [`genann_act_tanh`](../../docs/core_catalog/bindings/ml.lm2#L348):**

  ```lm2
  ml\genann\genann_act_tanh(input_ann input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [genann.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-96)

  Источник: [genann.h:102](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_6160f40b0554ee01).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: genann: genann_act_tanh](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L102)

- [`ml\genann_act_threshold`](../../docs/core_catalog/bindings/ml.lm2#L354)

  **Форма вызова [`genann_act_threshold`](../../docs/core_catalog/bindings/ml.lm2#L354):**

  ```lm2
  ml\genann\genann_act_threshold(input_ann input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [genann.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-92)

  Источник: [genann.h:100](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_e22b8ec1b9ecb5b1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: genann: genann_act_threshold](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L100)

- [`ml\genann_init_sigmoid_lookup`](../../docs/core_catalog/bindings/ml.lm2#L415)

  **Форма вызова [`genann_init_sigmoid_lookup`](../../docs/core_catalog/bindings/ml.lm2#L415):**

  ```lm2
  ml\genann\genann_init_sigmoid_lookup(input_ann)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [genann.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-64)

  Источник: [genann.h:97](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_8a2901250e3e59f5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: genann: genann_init_sigmoid_lookup](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L97)

- [`ml\local_adv_relu_q15`](../../docs/core_catalog/bindings/ml.lm2#L5815)

  альфа в format q7 с dec_bit=7 max и порогом имеет тот же format Q с активацией

  **Форма вызова [`local_adv_relu_q15`](../../docs/core_catalog/bindings/ml.lm2#L5815):**

  ```lm2
  ml\nnom\local_adv_relu_q15(input_data input_negative_slope input_max input_threshold input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local_q15.c:1424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1424)

  Источник: [nnom_local_q15.c:1422](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local_q15.c#L1422) · [nnom_local.h:894](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L894)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_5662552879bc013e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Репозиторий: nnom: local_adv_relu_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L894)

- [`ml\local_adv_relu_q7`](../../docs/core_catalog/bindings/ml.lm2#L5990)

  альфа в format q7 с dec_bit=7 max и порогом имеет тот же format Q с активацией

  **Форма вызова [`local_adv_relu_q7`](../../docs/core_catalog/bindings/ml.lm2#L5990):**

  ```lm2
  ml\nnom\local_adv_relu_q7(input_data input_alpha input_max input_threshold input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local.c:1520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1520)

  Источник: [nnom_local.c:1518](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local.c#L1518) · [nnom_local.h:405](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L405)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_d6b156f6fa4bf2d5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Репозиторий: nnom: local_adv_relu_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L407)

- [`ml\local_hard_sigmoid_q15`](../../docs/core_catalog/bindings/ml.lm2#L5908)

  жесткая сигмовидная, y=-1, если x < -2.5 y=1, если x > 2.5 в противном случае y = 0.2 * x + 0.5 (y=0.20315 * x + 0.5)

  **Форма вызова [`local_hard_sigmoid_q15`](../../docs/core_catalog/bindings/ml.lm2#L5908):**

  ```lm2
  ml\nnom\local_hard_sigmoid_q15(input_data input_size input_dec_bit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local_q15.c:1337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1337)

  Источник: [nnom_local_q15.c:1333](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local_q15.c#L1333) · [nnom_local.h:890](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L890)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_f4e2f9cb4d15b702).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_hard_sigmoid_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L890)

- [`ml\local_hard_sigmoid_q7`](../../docs/core_catalog/bindings/ml.lm2#L6068)

  жесткая сигмовидная, y=-1, если x < -2.5 y=1, если x > 2.5 в противном случае y = 0.2 * x + 0.5 (y=0.20315 * x + 0.5)

  **Форма вызова [`local_hard_sigmoid_q7`](../../docs/core_catalog/bindings/ml.lm2#L6068):**

  ```lm2
  ml\nnom\local_hard_sigmoid_q7(input_data input_size input_dec_bit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local.c:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1363)

  Источник: [nnom_local.c:1359](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local.c#L1359) · [nnom_local.h:409](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L409)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_dcf8fd45aefc8217).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_hard_sigmoid_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L413)

- [`ml\local_hard_tanh_q15`](../../docs/core_catalog/bindings/ml.lm2#L5916)

  жесткий tanh y=-1, если x < -1 y=1, если x > 1, в противном случае y = x

  **Форма вызова [`local_hard_tanh_q15`](../../docs/core_catalog/bindings/ml.lm2#L5916):**

  ```lm2
  ml\nnom\local_hard_tanh_q15(input_data input_size input_dec_bit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local_q15.c:1361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1361)

  Источник: [nnom_local_q15.c:1357](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local_q15.c#L1357) · [nnom_local.h:891](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L891)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_78619ad717deac22).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_hard_tanh_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L891)

- [`ml\local_hard_tanh_q7`](../../docs/core_catalog/bindings/ml.lm2#L6076)

  жесткий tanh y=-1, если x < -1 y=1, если x > 1, в противном случае y = x

  **Форма вызова [`local_hard_tanh_q7`](../../docs/core_catalog/bindings/ml.lm2#L6076):**

  ```lm2
  ml\nnom\local_hard_tanh_q7(input_data input_size input_dec_bit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local.c:1387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1387)

  Источник: [nnom_local.c:1383](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local.c#L1383) · [nnom_local.h:415](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L415)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_cfb7cef443388be2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_hard_tanh_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L419)

- [`ml\local_leaky_relu_q15`](../../docs/core_catalog/bindings/ml.lm2#L5829)

  альфа в format q7 с dec_bit=7

  **Форма вызова [`local_leaky_relu_q15`](../../docs/core_catalog/bindings/ml.lm2#L5829):**

  ```lm2
  ml\nnom\local_leaky_relu_q15(input_data input_alpha input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local_q15.c:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1409)

  Источник: [nnom_local_q15.c:1408](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local_q15.c#L1408) · [nnom_local.h:893](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L893)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b2ed661f65366bdc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Репозиторий: nnom: local_leaky_relu_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L893)

- [`ml\local_leaky_relu_q7`](../../docs/core_catalog/bindings/ml.lm2#L6004)

  дырявый релу

  **Форма вызова [`local_leaky_relu_q7`](../../docs/core_catalog/bindings/ml.lm2#L6004):**

  ```lm2
  ml\nnom\local_leaky_relu_q7(input_data input_alpha input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local.c:1505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1505)

  Источник: [nnom_local.c:1504](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local.c#L1504) · [nnom_local.h:402](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L402)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_dc063375ee6308c8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Репозиторий: nnom: local_leaky_relu_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L403)

- [`ml\local_relu_q15`](../../docs/core_catalog/bindings/ml.lm2#L5894)

  **Форма вызова [`local_relu_q15`](../../docs/core_catalog/bindings/ml.lm2#L5894):**

  ```lm2
  ml\nnom\local_relu_q15(input_data input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local_q15.c:1397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1397)

  Источник: [nnom_local.h:892](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L892)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_4ead1e2c9459960c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Репозиторий: nnom: local_relu_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L892)

- [`ml\local_relu_q7`](../../docs/core_catalog/bindings/ml.lm2#L6054)

  релю

  **Форма вызова [`local_relu_q7`](../../docs/core_catalog/bindings/ml.lm2#L6054):**

  ```lm2
  ml\nnom\local_relu_q7(input_data input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local.c:1493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1493)

  Источник: [nnom_local.h:399](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L399) · [nnom_local.h:400](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L400)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b200530f3662577b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Репозиторий: nnom: local_relu_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L400)

- [`ml\local_sigmoid_q15`](../../docs/core_catalog/bindings/ml.lm2#L5929)

  **Форма вызова [`local_sigmoid_q15`](../../docs/core_catalog/bindings/ml.lm2#L5929):**

  ```lm2
  ml\nnom\local_sigmoid_q15(input_data input_size input_int_width)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local_q15.c:1470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1470)

  Источник: [nnom_local.h:895](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L895)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_65b0a0ed56fddd45).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_sigmoid_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L895)

- [`ml\local_sigmoid_q7`](../../docs/core_catalog/bindings/ml.lm2#L6089)

  сигмовидная

  **Форма вызова [`local_sigmoid_q7`](../../docs/core_catalog/bindings/ml.lm2#L6089):**

  ```lm2
  ml\nnom\local_sigmoid_q7(input_data input_size input_int_width)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local.c:1423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1423)

  Источник: [nnom_local.h:393](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L393) · [nnom_local.h:394](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L394)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_adc607277fd0289a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_sigmoid_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L394)

- [`ml\local_tanh_q15`](../../docs/core_catalog/bindings/ml.lm2#L5936)

  **Форма вызова [`local_tanh_q15`](../../docs/core_catalog/bindings/ml.lm2#L5936):**

  ```lm2
  ml\nnom\local_tanh_q15(input_data input_size input_int_width)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local_q15.c:1475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1475)

  Источник: [nnom_local.h:896](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L896)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_847018e101398e20).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_tanh_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L896)

- [`ml\local_tanh_q7`](../../docs/core_catalog/bindings/ml.lm2#L6097)

  Тань

  **Форма вызова [`local_tanh_q7`](../../docs/core_catalog/bindings/ml.lm2#L6097):**

  ```lm2
  ml\nnom\local_tanh_q7(input_data input_size input_int_width)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local.c:1456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1456)

  Источник: [nnom_local.h:396](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L396) · [nnom_local.h:397](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L397)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_06fc2f1eed57e910).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_tanh_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L397)

<a id="example-capi_44616543c9845426"></a>
#### Шаблон вызова: `ml\genann_act_linear`

Линейная активация точно сохраняет значение 3.25.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @ml\genann\const_genann: ann
        double: a
        return: double
        run:
            return: ml\genann_act_linear(ann a)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `ann` | Borrowed pointer to a live genann fixture. The linear activation ignores this argument; no ownership is transferred. |
| `a` | `3.25` — Activation input. |

Проверка ожидает нативный результат: `3.25`.

[Пример LMX](../../docs/core_catalog/bindings/genann_genann.help.lm2#L55) · [Проверка LMX](../../docs/core_catalog/bindings/genann_genann.help.lm2#L69)

Статус исполнения проверок: `NOT_RUN`.

<a id="family-nn-normalize"></a>
### Нормализация

| Аргументы | Назначение и использование |
| --- | --- |
| `vec_in`, `dim_vec`, `p_out` | Входной вектор из `dim_vec` элементов и выход такой же длины для softmax. |
| `layer`, `config` | Слой нормализации и его параметры. |

- [`ml\Softmax`](../../docs/core_catalog/bindings/ml.lm2#L6457)

  **Форма вызова [`Softmax`](../../docs/core_catalog/bindings/ml.lm2#L6457):**

  ```lm2
  ml\nnom\Softmax()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [nnom_softmax.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_softmax.c&lang=ru#line-35)

  Источник: [nnom_softmax.h:41](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_softmax.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_46c5bc5403c19c25).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Многопеременная логистическая функция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%BF%D0%B5%D1%80%D0%B5%D0%BC%D0%B5%D0%BD%D0%BD%D0%B0%D1%8F_%D0%BB%D0%BE%D0%B3%D0%B8%D1%81%D1%82%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\local_softmax_q15`](../../docs/core_catalog/bindings/ml.lm2#L5028)

  Этот softmax является копией реализации ARM CMSIS , поскольку он эффективен и написан на чистом C. исходная реализация: https://github.com/ARM-software/CMSIS_5/blob/develop/CMSIS/NN/Source/SoftmaxFunctions/arm_softmax_q15.c

  **Форма вызова [`local_softmax_q15`](../../docs/core_catalog/bindings/ml.lm2#L5028):**

  ```lm2
  ml\nnom\local_softmax_q15(input_vec_in input_dim_vec input_p_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local_q15.c:1277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1277)

  Источник: [nnom_local_q15.c:1275](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local_q15.c#L1275) · [nnom_local.h:889](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L889)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_542cee777b1c4e32).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Многопеременная логистическая функция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%BF%D0%B5%D1%80%D0%B5%D0%BC%D0%B5%D0%BD%D0%BD%D0%B0%D1%8F_%D0%BB%D0%BE%D0%B3%D0%B8%D1%81%D1%82%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_softmax_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L889)

- [`ml\local_softmax_q7`](../../docs/core_catalog/bindings/ml.lm2#L5522)

  **Форма вызова [`local_softmax_q7`](../../docs/core_catalog/bindings/ml.lm2#L5522):**

  ```lm2
  ml\nnom\local_softmax_q7(input_vec_in input_dim_vec input_p_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local.c:1300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1300)

  Источник: [nnom_local.h:391](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L391)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_c02dcdd3d953a14c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Многопеременная логистическая функция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%BF%D0%B5%D1%80%D0%B5%D0%BC%D0%B5%D0%BD%D0%BD%D0%B0%D1%8F_%D0%BB%D0%BE%D0%B3%D0%B8%D1%81%D1%82%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_softmax_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L391)

- [`ml\softmax_build`](../../docs/core_catalog/bindings/ml.lm2#L6998)

  **Форма вызова [`softmax_build`](../../docs/core_catalog/bindings/ml.lm2#L6998):**

  ```lm2
  ml\nnom\softmax_build(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_softmax.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_softmax.c&lang=ru#line-64)

  Источник: [nnom_softmax.h:37](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_softmax.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_8769ba6aa8761aae).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Многопеременная логистическая функция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%BF%D0%B5%D1%80%D0%B5%D0%BC%D0%B5%D0%BD%D0%BD%D0%B0%D1%8F_%D0%BB%D0%BE%D0%B3%D0%B8%D1%81%D1%82%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\softmax_run`](../../docs/core_catalog/bindings/ml.lm2#L7004)

  method

  **Форма вызова [`softmax_run`](../../docs/core_catalog/bindings/ml.lm2#L7004):**

  ```lm2
  ml\nnom\softmax_run(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_softmax.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_softmax.c&lang=ru#line-76)

  Источник: [nnom_softmax.h:35](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_softmax.h#L35) · [nnom_softmax.h:36](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_softmax.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_a726d091757f257c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Многопеременная логистическая функция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%BF%D0%B5%D1%80%D0%B5%D0%BC%D0%B5%D0%BD%D0%BD%D0%B0%D1%8F_%D0%BB%D0%BE%D0%B3%D0%B8%D1%81%D1%82%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\softmax_s`](../../docs/core_catalog/bindings/ml.lm2#L6710)

  API

  **Форма вызова [`softmax_s`](../../docs/core_catalog/bindings/ml.lm2#L6710):**

  ```lm2
  ml\nnom\softmax_s(input_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_softmax.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_softmax.c&lang=ru#line-27)

  Источник: [nnom_softmax.h:39](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_softmax.h#L39) · [nnom_softmax.h:40](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_softmax.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_894971cd637f7729).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Многопеременная логистическая функция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%BF%D0%B5%D1%80%D0%B5%D0%BC%D0%B5%D0%BD%D0%BD%D0%B0%D1%8F_%D0%BB%D0%BE%D0%B3%D0%B8%D1%81%D1%82%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

<a id="family-allocate-2"></a>
### Подготовка и освобождение памяти

**Аргументы:** `act`, `layer` — Объект activation или слой, выделенные ресурсы которого освобождаются.

- [`ml\act_delete`](../../docs/core_catalog/bindings/ml.lm2#L6763)

  активация удаление

  **Форма вызова [`act_delete`](../../docs/core_catalog/bindings/ml.lm2#L6763):**

  ```lm2
  ml\nnom\act_delete(input_act)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_activation.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-119)

  Источник: [nnom_activation.h:65](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L65) · [nnom_activation.h:66](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_3df1ce437298ca0d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: act_delete](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L66)

- [`ml\activation_free`](../../docs/core_catalog/bindings/ml.lm2#L6808)

  активация принимает instance действия, который создается. поэтому он должен быть бесплатным при удалении активации. это callback в Layer->free

  **Форма вызова [`activation_free`](../../docs/core_catalog/bindings/ml.lm2#L6808):**

  ```lm2
  ml\nnom\activation_free(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_activation.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-125)

  Источник: [nnom_activation.c:123](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_activation.c#L123) · [nnom_activation.h:63](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b56458dbcd3aa42c).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: activation_free](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L63)

<a id="purpose-convolution"></a>
## Свёртки и pooling

Свёртка применяет обучаемое ядро, а pooling собирает значения внутри окна. Размер ядра, шаг и границы определяют форму выходного тензора.


<a id="family-nn-pointwise-4"></a>
### Поэлементные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `Im_in`, `Im_out` | Входной и выходной массивы изображения; CHW/HWC в имени задаёт порядок осей. |
| `dim_im_in_x`, `dim_im_in_y`, `ch_im_in`, `dim_im_out_x`, `dim_im_out_y` | Ширина, высота и число каналов входа, ширина/высота выхода. Буферы вмещают произведение своих размеров. |
| `wt`, `ch_im_out`, `dim_kernel_x`, `dim_kernel_y` | Весовые ядра, число выходных каналов и ширина/высота ядра. |
| `padding_x`, `padding_y`, `stride_x`, `stride_y`, `dilation_x`, `dilation_y` | Дополнение границ, шаг окна и расстояние между элементами ядра по каждой оси. |
| `bias`, `bias_shift`, `out_shift` | Смещения выходных каналов, их левый сдвиг и правый сдвиг результата. |
| `bufferA` | Рабочая память выбранного low-level алгоритма. |

- [`ml\AvgPool`](../../docs/core_catalog/bindings/ml.lm2#L4502)

  **Форма вызова [`AvgPool`](../../docs/core_catalog/bindings/ml.lm2#L4502):**

  ```lm2
  ml\nnom\AvgPool(input_k input_s input_pad_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_avgpool.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_avgpool.c&lang=ru#line-52)

  Источник: [nnom_avgpool.h:40](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_avgpool.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_f4a4d356e5c989d2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\Conv2D`](../../docs/core_catalog/bindings/ml.lm2#L6148)

  -- NN Конструкторы -- conv2d

  **Форма вызова [`Conv2D`](../../docs/core_catalog/bindings/ml.lm2#L6148):**

  ```lm2
  ml\nnom\Conv2D(input_filters input_k input_s input_d input_pad_type input_w input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_conv2d.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=ru#line-108)

  Источник: [nnom_conv2d.c:105](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_conv2d.c#L105) · [nnom_layers.h:105](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_d1bac98886729aeb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\Conv2DTrans`](../../docs/core_catalog/bindings/ml.lm2#L6160)

  deconv2d

  **Форма вызова [`Conv2DTrans`](../../docs/core_catalog/bindings/ml.lm2#L6160):**

  ```lm2
  ml\nnom\Conv2DTrans(input_filters input_k input_s input_d input_pad_type input_w input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_conv2d_trans.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=ru#line-36)

  Источник: [nnom_layers.h:110](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L110) · [nnom_conv2d_trans.h:45](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d_trans.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_d017fa14440f2d0e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\DW_Conv2D`](../../docs/core_catalog/bindings/ml.lm2#L6182)

  depthwise_convolution

  **Форма вызова [`DW_Conv2D`](../../docs/core_catalog/bindings/ml.lm2#L6182):**

  ```lm2
  ml\nnom\DW_Conv2D(input_multiplier input_k input_s input_d input_pad_type input_w input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_dw_conv2d.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dw_conv2d.c&lang=ru#line-40)

  Источник: [nnom_layers.h:114](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L114) · [nnom_dw_conv2d.h:37](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dw_conv2d.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_84f445aaa4dd0370).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\GlobalAvgPool`](../../docs/core_catalog/bindings/ml.lm2#L6437)

  **Форма вызова [`GlobalAvgPool`](../../docs/core_catalog/bindings/ml.lm2#L6437):**

  ```lm2
  ml\nnom\GlobalAvgPool()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [nnom_global_pool.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=ru#line-72)

  Источник: [nnom_global_pool.h:46](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_global_pool.h#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_52283d103261f5b5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\GlobalMaxPool`](../../docs/core_catalog/bindings/ml.lm2#L6442)

  **Форма вызова [`GlobalMaxPool`](../../docs/core_catalog/bindings/ml.lm2#L6442):**

  ```lm2
  ml\nnom\GlobalMaxPool()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [nnom_global_pool.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=ru#line-56)

  Источник: [nnom_global_pool.h:45](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_global_pool.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_e7bdd389c54ea719).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\GlobalSumPool`](../../docs/core_catalog/bindings/ml.lm2#L6447)

  **Форма вызова [`GlobalSumPool`](../../docs/core_catalog/bindings/ml.lm2#L6447):**

  ```lm2
  ml\nnom\GlobalSumPool()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [nnom_global_pool.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=ru#line-89)

  Источник: [nnom_global_pool.h:47](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_global_pool.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_f5a472fcb20d0c81).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\MaxPool`](../../docs/core_catalog/bindings/ml.lm2#L4510)

  Объединение

  **Форма вызова [`MaxPool`](../../docs/core_catalog/bindings/ml.lm2#L4510):**

  ```lm2
  ml\nnom\MaxPool(input_k input_s input_pad_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_maxpool.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_maxpool.c&lang=ru#line-50)

  Источник: [nnom_layers.h:77](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L77) · [nnom_maxpool.h:57](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_maxpool.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_e883d751f3e36176).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\SumPool`](../../docs/core_catalog/bindings/ml.lm2#L4517)

  **Форма вызова [`SumPool`](../../docs/core_catalog/bindings/ml.lm2#L4517):**

  ```lm2
  ml\nnom\SumPool(input_k input_s input_pad_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_sumpool.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_sumpool.c&lang=ru#line-46)

  Источник: [nnom_sumpool.h:40](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_sumpool.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_65ea572fc88567fb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\avgpool_run`](../../docs/core_catalog/bindings/ml.lm2#L6829)

  **Форма вызова [`avgpool_run`](../../docs/core_catalog/bindings/ml.lm2#L6829):**

  ```lm2
  ml\nnom\avgpool_run(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_avgpool.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_avgpool.c&lang=ru#line-82)

  Источник: [nnom_avgpool.h:36](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_avgpool.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b4b6b3f2cea7c431).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\avgpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6665)

  API

  **Форма вызова [`avgpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6665):**

  ```lm2
  ml\nnom\avgpool_s(input_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_avgpool.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_avgpool.c&lang=ru#line-27)

  Источник: [nnom_avgpool.h:38](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_avgpool.h#L38) · [nnom_avgpool.h:39](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_avgpool.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_a7f1d37a6e29cf51).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\conv2d_run`](../../docs/core_catalog/bindings/ml.lm2#L6856)

  method

  **Форма вызова [`conv2d_run`](../../docs/core_catalog/bindings/ml.lm2#L6856):**

  ```lm2
  ml\nnom\conv2d_run(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_conv2d.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=ru#line-250)

  Источник: [nnom_conv2d.h:66](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d.h#L66) · [nnom_conv2d.h:67](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_a93424a245a88ca6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\conv2d_s`](../../docs/core_catalog/bindings/ml.lm2#L6517)

  API

  **Форма вызова [`conv2d_s`](../../docs/core_catalog/bindings/ml.lm2#L6517):**

  ```lm2
  ml\nnom\conv2d_s(input_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_conv2d.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=ru#line-29)

  Источник: [nnom_conv2d.c:28](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_conv2d.c#L28) · [nnom_conv2d.h:74](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_0d261bbe71c3ffac).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\conv2d_trans_run`](../../docs/core_catalog/bindings/ml.lm2#L6867)

  method

  **Форма вызова [`conv2d_trans_run`](../../docs/core_catalog/bindings/ml.lm2#L6867):**

  ```lm2
  ml\nnom\conv2d_trans_run(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_conv2d_trans.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=ru#line-108)

  Источник: [nnom_conv2d_trans.h:36](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d_trans.h#L36) · [nnom_conv2d_trans.h:37](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d_trans.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_5c9a262844cf3f2e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\conv2d_trans_s`](../../docs/core_catalog/bindings/ml.lm2#L6523)

  API

  **Форма вызова [`conv2d_trans_s`](../../docs/core_catalog/bindings/ml.lm2#L6523):**

  ```lm2
  ml\nnom\conv2d_trans_s(input_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_conv2d_trans.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=ru#line-23)

  Источник: [nnom_conv2d_trans.h:43](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d_trans.h#L43) · [nnom_conv2d_trans.h:44](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d_trans.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_9bd9e56452ec791a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\dw_conv2d_run`](../../docs/core_catalog/bindings/ml.lm2#L6917)

  **Форма вызова [`dw_conv2d_run`](../../docs/core_catalog/bindings/ml.lm2#L6917):**

  ```lm2
  ml\nnom\dw_conv2d_run(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_dw_conv2d.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dw_conv2d.c&lang=ru#line-95)

  Источник: [nnom_dw_conv2d.h:33](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dw_conv2d.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_627b5df4b8d7471a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\dw_conv2d_s`](../../docs/core_catalog/bindings/ml.lm2#L6529)

  API

  **Форма вызова [`dw_conv2d_s`](../../docs/core_catalog/bindings/ml.lm2#L6529):**

  ```lm2
  ml\nnom\dw_conv2d_s(input_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_dw_conv2d.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dw_conv2d.c&lang=ru#line-27)

  Источник: [nnom_dw_conv2d.h:35](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dw_conv2d.h#L35) · [nnom_dw_conv2d.h:36](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dw_conv2d.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_107c8e98a8918a2e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\global_avgpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6572)

  **Форма вызова [`global_avgpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6572):**

  ```lm2
  ml\nnom\global_avgpool_s(input_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_global_pool.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=ru#line-33)

  Источник: [nnom_global_pool.h:42](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_global_pool.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_5913414ae700843a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\global_maxpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6578)

  API

  **Форма вызова [`global_maxpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6578):**

  ```lm2
  ml\nnom\global_maxpool_s(input_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_global_pool.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=ru#line-23)

  Источник: [nnom_global_pool.h:40](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_global_pool.h#L40) · [nnom_global_pool.h:41](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_global_pool.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_d037d947e3ca8563).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\global_sumpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6583)

  **Форма вызова [`global_sumpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6583):**

  ```lm2
  ml\nnom\global_sumpool_s(input_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_global_pool.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=ru#line-44)

  Источник: [nnom_global_pool.h:43](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_global_pool.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_916786ad1381f1d6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\kann_new_weight_conv1d`](../../docs/core_catalog/bindings/ml.lm2#L545)

  **Форма вызова [`kann_new_weight_conv1d`](../../docs/core_catalog/bindings/ml.lm2#L545):**

  ```lm2
  ml\kann\kann_new_weight_conv1d(input_n_out input_n_in input_kernel_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann.c:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-673)

  Источник: [kann.h:223](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L223)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_871b7681e5076004).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_new_weight_conv1d](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L223)

- [`ml\kann_new_weight_conv2d`](../../docs/core_catalog/bindings/ml.lm2#L532)

  **Форма вызова [`kann_new_weight_conv2d`](../../docs/core_catalog/bindings/ml.lm2#L532):**

  ```lm2
  ml\kann\kann_new_weight_conv2d(input_n_out input_n_in input_k_row input_k_col)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann.c:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-672)

  Источник: [kann.h:222](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L222)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_cfa57dfb5e831ff7).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_new_weight_conv2d](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L222)

- [`ml\local_avepool_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4653)

  **Форма вызова [`local_avepool_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4653):**

  ```lm2
  ml\nnom\local_avepool_q15_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local_q15.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-65)

  Источник: [nnom_local.h:543](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L543) · [nnom_local.h:543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L543)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_1bed58d69db1baf4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_avepool_q15_CHW](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L543)

- [`ml\local_avepool_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4672)

  **Форма вызова [`local_avepool_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4672):**

  ```lm2
  ml\nnom\local_avepool_q15_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local_q15.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-21)

  Источник: [nnom_local.h:527](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L527) · [nnom_local.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L527)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_5752fc759755568a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_avepool_q15_HWC](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L527)

- [`ml\local_avepool_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L5149)

  **Форма вызова [`local_avepool_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L5149):**

  ```lm2
  ml\nnom\local_avepool_q7_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-67)

  Источник: [nnom_local.h:83](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L83) · [nnom_local.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_f1fee081f3f8de6d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_avepool_q7_CHW](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L83)

- [`ml\local_avepool_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L5169)

  Приведенные ниже function/таблицы частично изменены из CMSIS-NN lib https://github.com/ARM-software/CMSIS_5.

  **Форма вызова [`local_avepool_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L5169):**

  ```lm2
  ml\nnom\local_avepool_q7_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-23)

  Источник: [nnom_local.h:64](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L64) · [nnom_local.h:67](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_fa7b98d5cce8863b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_avepool_q7_HWC](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L67)

- [`ml\local_conv_trans_HWC_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4488)

  **Форма вызова [`local_conv_trans_HWC_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4488):**

  ```lm2
  ml\nnom\local_conv_trans_HWC_q15_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local_q15.c:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-604)

  Источник: [nnom_local.h:692](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L692) · [nnom_local.h:707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L707)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_d856c336749a3fe6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_conv_trans_HWC_q15_nonsquare](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L692)

- [`ml\local_conv_trans_HWC_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4437)

  **Форма вызова [`local_conv_trans_HWC_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4437):**

  ```lm2
  ml\nnom\local_conv_trans_HWC_q7_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-605)

  Источник: [nnom_local.h:233](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L233) · [nnom_local.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L248)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_a270b6ea6a5b79aa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_conv_trans_HWC_q7_nonsquare](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L233)

- [`ml\local_convolve_CHW_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4931)

  **Форма вызова [`local_convolve_CHW_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4931):**

  ```lm2
  ml\nnom\local_convolve_CHW_q15_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local_q15.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-497)

  Источник: [nnom_local.h:667](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L667) · [nnom_local.h:667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L667)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_cfda8a7e6afdaeb4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_convolve_CHW_q15_nonsquare](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L667)

- [`ml\local_convolve_CHW_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5428)

  **Форма вызова [`local_convolve_CHW_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5428):**

  ```lm2
  ml\nnom\local_convolve_CHW_q7_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-497)

  Источник: [nnom_local.h:208](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L208) · [nnom_local.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L208)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_efe2b540a0a51020).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_convolve_CHW_q7_nonsquare](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L208)

- [`ml\local_convolve_HWC_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4958)

  **Форма вызова [`local_convolve_HWC_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4958):**

  ```lm2
  ml\nnom\local_convolve_HWC_q15_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local_q15.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-420)

  Источник: [nnom_local.h:643](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L643) · [nnom_local.h:643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L643)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_aae3cce675cf2043).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_convolve_HWC_q15_nonsquare](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L643)

- [`ml\local_convolve_HWC_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5455)

  **Форма вызова [`local_convolve_HWC_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5455):**

  ```lm2
  ml\nnom\local_convolve_HWC_q7_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-421)

  Источник: [nnom_local.h:183](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L183) · [nnom_local.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L183)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_7a70ab1e9c57dd75).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_convolve_HWC_q7_nonsquare](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L183)

- [`ml\local_depthwise_separable_conv_CHW_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4985)

  **Форма вызова [`local_depthwise_separable_conv_CHW_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4985):**

  ```lm2
  ml\nnom\local_depthwise_separable_conv_CHW_q15_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local_q15.c:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-796)

  Источник: [nnom_local.h:739](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L739) · [nnom_local.h:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L739)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_d2897f108f255f7e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_depthwise_separable_conv_CHW_q15_nonsquare](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L739)

- [`ml\local_depthwise_separable_conv_CHW_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5482)

  **Форма вызова [`local_depthwise_separable_conv_CHW_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5482):**

  ```lm2
  ml\nnom\local_depthwise_separable_conv_CHW_q7_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local.c:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-794)

  Источник: [nnom_local.h:280](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L280) · [nnom_local.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L280)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_7fc4c3d2e3704bf6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_depthwise_separable_conv_CHW_q7_nonsquare](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L280)

- [`ml\local_depthwise_separable_conv_HWC_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5012)

  **Форма вызова [`local_depthwise_separable_conv_HWC_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5012):**

  ```lm2
  ml\nnom\local_depthwise_separable_conv_HWC_q15_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local_q15.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-724)

  Источник: [nnom_local.h:714](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L714) · [nnom_local.h:714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L714)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_21748bc3c4387762).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_depthwise_separable_conv_HWC_q15_nonsquare](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L714)

- [`ml\local_depthwise_separable_conv_HWC_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5509)

  **Форма вызова [`local_depthwise_separable_conv_HWC_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5509):**

  ```lm2
  ml\nnom\local_depthwise_separable_conv_HWC_q7_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local.c:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-722)

  Источник: [nnom_local.h:255](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L255) · [nnom_local.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L255)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_f7c0467fd2f7dc53).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_depthwise_separable_conv_HWC_q7_nonsquare](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L255)

- [`ml\local_maxpool_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4786)

  **Форма вызова [`local_maxpool_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4786):**

  ```lm2
  ml\nnom\local_maxpool_q15_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local_q15.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-156)

  Источник: [nnom_local.h:574](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L574) · [nnom_local.h:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L574)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_408d82f162886641).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_maxpool_q15_CHW](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L574)

- [`ml\local_maxpool_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4804)

  **Форма вызова [`local_maxpool_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4804):**

  ```lm2
  ml\nnom\local_maxpool_q15_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local_q15.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-112)

  Источник: [nnom_local.h:559](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L559) · [nnom_local.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L559)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_f443cabe83bb9114).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_maxpool_q15_HWC](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L559)

- [`ml\local_maxpool_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L5204)

  **Форма вызова [`local_maxpool_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L5204):**

  ```lm2
  ml\nnom\local_maxpool_q7_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-158)

  Источник: [nnom_local.h:115](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L115) · [nnom_local.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_4ffc1ce146e3a577).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_maxpool_q7_CHW](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L115)

- [`ml\local_maxpool_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L5223)

  изменено из CMSIS-NN test_ref

  **Форма вызова [`local_maxpool_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L5223):**

  ```lm2
  ml\nnom\local_maxpool_q7_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-114)

  Источник: [nnom_local.h:99](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L99) · [nnom_local.h:100](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_4adb7d56989960f2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_maxpool_q7_HWC](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L100)

- [`ml\local_sumpool_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4691)

  **Форма вызова [`local_sumpool_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4691):**

  ```lm2
  ml\nnom\local_sumpool_q15_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local_q15.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-277)

  Источник: [nnom_local.h:605](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L605) · [nnom_local.h:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L605)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_40b437190c6ce622).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_sumpool_q15_CHW](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L605)

- [`ml\local_sumpool_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4710)

  **Форма вызова [`local_sumpool_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4710):**

  ```lm2
  ml\nnom\local_sumpool_q15_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local_q15.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-203)

  Источник: [nnom_local.h:589](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L589) · [nnom_local.h:589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L589)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_7a90846fde5fd2d4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_sumpool_q15_HWC](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L589)

- [`ml\local_sumpool_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L5241)

  **Форма вызова [`local_sumpool_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L5241):**

  ```lm2
  ml\nnom\local_sumpool_q7_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-279)

  Источник: [nnom_local.h:145](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L145) · [nnom_local.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_fc4cd25a95722229).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_sumpool_q7_CHW](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L145)

- [`ml\local_sumpool_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L5259)

  **Форма вызова [`local_sumpool_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L5259):**

  ```lm2
  ml\nnom\local_sumpool_q7_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-206)

  Источник: [nnom_local.h:130](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L130) · [nnom_local.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b060a1ac8c5c4e8b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_sumpool_q7_HWC](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L130)

- [`ml\maxpool_run`](../../docs/core_catalog/bindings/ml.lm2#L6957)

  **Форма вызова [`maxpool_run`](../../docs/core_catalog/bindings/ml.lm2#L6957):**

  ```lm2
  ml\nnom\maxpool_run(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_maxpool.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_maxpool.c&lang=ru#line-134)

  Источник: [nnom_maxpool.h:53](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_maxpool.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_a5a2f23e1621dee7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\maxpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6671)

  API

  **Форма вызова [`maxpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6671):**

  ```lm2
  ml\nnom\maxpool_s(input_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_maxpool.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_maxpool.c&lang=ru#line-27)

  Источник: [nnom_maxpool.h:55](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_maxpool.h#L55) · [nnom_maxpool.h:56](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_maxpool.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_0b65c94c7823725a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\sumpool_run`](../../docs/core_catalog/bindings/ml.lm2#L7021)

  объединение сумм, format Q с динамическим изменением, должен использоваться на последнем уровне перед softmax в текущей версии

  **Форма вызова [`sumpool_run`](../../docs/core_catalog/bindings/ml.lm2#L7021):**

  ```lm2
  ml\nnom\sumpool_run(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_sumpool.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_sumpool.c&lang=ru#line-73)

  Источник: [nnom_sumpool.c:72](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_sumpool.c#L72) · [nnom_sumpool.h:36](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_sumpool.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_fdc32026d48dbc88).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\sumpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6677)

  API

  **Форма вызова [`sumpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6677):**

  ```lm2
  ml\nnom\sumpool_s(input_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_sumpool.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_sumpool.c&lang=ru#line-22)

  Источник: [nnom_sumpool.h:38](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_sumpool.h#L38) · [nnom_sumpool.h:39](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_sumpool.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_9ef586fe6bf43d25).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

<a id="family-layer"></a>
### Слои и выполнение модели

| Аргументы | Назначение и использование |
| --- | --- |
| `layer`, `in` | Существующий слой либо входной узел при построении слоя свёртки. |
| `n_flt`, `filter_size`, `k_size`, `k_rows`, `k_cols`, `input_length` | Число фильтров, размеры ядра и длина входа. |
| `stride`, `stride_r`, `stride_c`, `padding`, `pad`, `pad_r`, `pad_c`, `dilation` | Шаг, дополнение границ и dilation по соответствующим осям. |

- [`ml\avgpool_build`](../../docs/core_catalog/bindings/ml.lm2#L6824)

  **Форма вызова [`avgpool_build`](../../docs/core_catalog/bindings/ml.lm2#L6824):**

  ```lm2
  ml\nnom\avgpool_build(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_avgpool.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_avgpool.c&lang=ru#line-65)

  Источник: [nnom_layers.h:143](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b315f5ec8287d934).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\avgpooling_build`](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_700b76a322c16251)

  method

  **Форма вызова `avgpooling_build`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [nnom_avgpool.h:34](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_avgpool.h#L34) · [nnom_avgpool.h:35](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_avgpool.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_700b76a322c16251).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\conv2d_build`](../../docs/core_catalog/bindings/ml.lm2#L6845)

  **Форма вызова [`conv2d_build`](../../docs/core_catalog/bindings/ml.lm2#L6845):**

  ```lm2
  ml\nnom\conv2d_build(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_conv2d.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=ru#line-196)

  Источник: [nnom_conv2d.h:68](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_bc35a819feb51921).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\conv2d_trans_build`](../../docs/core_catalog/bindings/ml.lm2#L6861)

  **Форма вызова [`conv2d_trans_build`](../../docs/core_catalog/bindings/ml.lm2#L6861):**

  ```lm2
  ml\nnom\conv2d_trans_build(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_conv2d_trans.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=ru#line-60)

  Источник: [nnom_conv2d_trans.h:38](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d_trans.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_8bd5c8a849d86c56).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\conv_output_length`](../../docs/core_catalog/bindings/ml.lm2#L6201)

  утилиты

  **Форма вызова [`conv_output_length`](../../docs/core_catalog/bindings/ml.lm2#L6201):**

  ```lm2
  ml\nnom\conv_output_length(input_input_length input_filter_size input_padding input_stride input_dilation)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_conv2d.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=ru#line-183)

  Источник: [nnom_conv2d.c:181](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_conv2d.c#L181) · [nnom_conv2d.h:71](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_032f6e5c78f77aff).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\conv_trans_output_length`](../../docs/core_catalog/bindings/ml.lm2#L6211)

  утилиты

  **Форма вызова [`conv_trans_output_length`](../../docs/core_catalog/bindings/ml.lm2#L6211):**

  ```lm2
  ml\nnom\conv_trans_output_length(input_input_length input_filter_size input_padding input_stride input_dilation)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_conv2d_trans.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=ru#line-52)

  Источник: [nnom_conv2d_trans.c:49](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_conv2d_trans.c#L49) · [nnom_conv2d_trans.h:40](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d_trans.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_5effbaa04c5f3e97).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\dw_conv2d_build`](../../docs/core_catalog/bindings/ml.lm2#L6912)

  method

  **Форма вызова [`dw_conv2d_build`](../../docs/core_catalog/bindings/ml.lm2#L6912):**

  ```lm2
  ml\nnom\dw_conv2d_build(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_dw_conv2d.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dw_conv2d.c&lang=ru#line-53)

  Источник: [nnom_dw_conv2d.h:31](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dw_conv2d.h#L31) · [nnom_dw_conv2d.h:32](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dw_conv2d.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_6b140c4bff2eac4a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\global_pool_build`](../../docs/core_catalog/bindings/ml.lm2#L6934)

  method

  **Форма вызова [`global_pool_build`](../../docs/core_catalog/bindings/ml.lm2#L6934):**

  ```lm2
  ml\nnom\global_pool_build(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_global_pool.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=ru#line-106)

  Источник: [nnom_global_pool.h:37](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_global_pool.h#L37) · [nnom_global_pool.h:38](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_global_pool.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_905a1895b075a791).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\kann_layer_conv1d`](../../docs/core_catalog/bindings/ml.lm2#L1222)

  **Форма вызова [`kann_layer_conv1d`](../../docs/core_catalog/bindings/ml.lm2#L1222):**

  ```lm2
  ml\kann\kann_layer_conv1d(input_in input_n_flt input_k_size input_stride input_pad)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann.c:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-756)

  Источник: [kann.h:215](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L215)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_ebe1036791aff840).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_layer_conv1d](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L215)

- [`ml\kann_layer_conv2d`](../../docs/core_catalog/bindings/ml.lm2#L1269)

  **Форма вызова [`kann_layer_conv2d`](../../docs/core_catalog/bindings/ml.lm2#L1269):**

  ```lm2
  ml\kann\kann_layer_conv2d(input_in input_n_flt input_k_rows input_k_cols input_stride_r input_stride_c input_pad_r input_pad_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann.c:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-749)

  Источник: [kann.h:214](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L214)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_7d31f94c2ec246a4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_layer_conv2d](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L214)

- [`ml\maxpool_build`](../../docs/core_catalog/bindings/ml.lm2#L6952)

  method

  **Форма вызова [`maxpool_build`](../../docs/core_catalog/bindings/ml.lm2#L6952):**

  ```lm2
  ml\nnom\maxpool_build(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_maxpool.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_maxpool.c&lang=ru#line-101)

  Источник: [nnom_maxpool.h:51](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_maxpool.h#L51) · [nnom_maxpool.h:52](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_maxpool.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_a220b2beb5d5ba6c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\sumpool_build`](../../docs/core_catalog/bindings/ml.lm2#L7015)

  method

  **Форма вызова [`sumpool_build`](../../docs/core_catalog/bindings/ml.lm2#L7015):**

  ```lm2
  ml\nnom\sumpool_build(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_sumpool.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_sumpool.c&lang=ru#line-60)

  Источник: [nnom_sumpool.h:34](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_sumpool.h#L34) · [nnom_sumpool.h:35](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_sumpool.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_d48fceb1a8b718ef).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

<a id="family-allocate-3"></a>
### Подготовка и освобождение памяти

**Аргументы:** `layer` — Слой свёртки, рабочая память которого освобождается.

- [`ml\conv2d_free`](../../docs/core_catalog/bindings/ml.lm2#L6850)

  **Форма вызова [`conv2d_free`](../../docs/core_catalog/bindings/ml.lm2#L6850):**

  ```lm2
  ml\nnom\conv2d_free(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_conv2d.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=ru#line-237)

  Источник: [nnom_conv2d.h:69](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_ca165b49f3865489).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

<a id="purpose-recurrent"></a>
## Рекуррентные слои

| Аргументы | Назначение и использование |
| --- | --- |
| `cell`, `layer`, `config` | Рекуррентная ячейка/слой и её конфигурация. |
| `in`, `h0`, `n1`, `rnn_flag` | Входной узел, начальное скрытое состояние, число нейронов и режим рекуррентной обработки. |
| `offset`, `par` | Смещение и массив параметров при построении слоя из существующих весов. |

- [`ml\gru_cell_build`](../../docs/core_catalog/bindings/ml.lm2#L7141)

  buffer состояния и форма вычислительного buffer ячейки

  **Форма вызова [`gru_cell_build`](../../docs/core_catalog/bindings/ml.lm2#L7141):**

  ```lm2
  ml\nnom\gru_cell_build(input_cell)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_gru_cell.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=ru#line-59)

  Источник: [nnom_gru_cell.c:58](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_gru_cell.c#L58) · [nnom_gru_cell.h:53](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_gru_cell.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_cead04f548dd7a16).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\gru_cell_free`](../../docs/core_catalog/bindings/ml.lm2#L7146)

  **Форма вызова [`gru_cell_free`](../../docs/core_catalog/bindings/ml.lm2#L7146):**

  ```lm2
  ml\nnom\gru_cell_free(input_cell)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_gru_cell.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=ru#line-53)

  Источник: [nnom_gru_cell.h:52](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_gru_cell.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_4d6be1710260f93d).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\gru_cell_run`](../../docs/core_catalog/bindings/ml.lm2#L7151)

  **Форма вызова [`gru_cell_run`](../../docs/core_catalog/bindings/ml.lm2#L7151):**

  ```lm2
  ml\nnom\gru_cell_run(input_cell)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [nnom_gru_cell.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=ru#line-119) · [nnom_gru_cell.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=ru#line-231)

  Источник: [nnom_gru_cell.h:54](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_gru_cell.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_f6c4ee06d263f9bf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\gru_cell_s`](../../docs/core_catalog/bindings/ml.lm2#L6594)

  грю

  **Форма вызова [`gru_cell_s`](../../docs/core_catalog/bindings/ml.lm2#L6594):**

  ```lm2
  ml\nnom\gru_cell_s(input_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_gru_cell.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=ru#line-27)

  Источник: [nnom_gru_cell.h:49](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_gru_cell.h#L49) · [nnom_gru_cell.h:50](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_gru_cell.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_2b8e9b65e34516af).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\kann_layer_gru`](../../docs/core_catalog/bindings/ml.lm2#L1135)

  **Форма вызова [`kann_layer_gru`](../../docs/core_catalog/bindings/ml.lm2#L1135):**

  ```lm2
  ml\kann\kann_layer_gru(input_in input_n1 input_rnn_flag)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-694)

  Источник: [kann.h:213](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L213)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_ddaf17ea1b0d3ae3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_layer_gru](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L213)

- [`ml\kann_layer_gru2`](../../docs/core_catalog/bindings/ml.lm2#L1063)

  **Форма вызова [`kann_layer_gru2`](../../docs/core_catalog/bindings/ml.lm2#L1063):**

  ```lm2
  ml\kann\kann_layer_gru2(input_offset input_par input_in input_h0 input_rnn_flag)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann.c:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-619)

  Источник: [kann.h:230](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L230)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_cd5a75817eead49e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_layer_gru2](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L230)

- [`ml\kann_layer_lstm`](../../docs/core_catalog/bindings/ml.lm2#L1142)

  **Форма вызова [`kann_layer_lstm`](../../docs/core_catalog/bindings/ml.lm2#L1142):**

  ```lm2
  ml\kann\kann_layer_lstm(input_in input_n1 input_rnn_flag)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann.c:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-707)

  Источник: [kann.h:212](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L212)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_84523910109e65c8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Долгая краткосрочная память](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BB%D0%B3%D0%B0%D1%8F_%D0%BA%D1%80%D0%B0%D1%82%D0%BA%D0%BE%D1%81%D1%80%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_layer_lstm](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L212)

- [`ml\kann_layer_rnn`](../../docs/core_catalog/bindings/ml.lm2#L1149)

  **Форма вызова [`kann_layer_rnn`](../../docs/core_catalog/bindings/ml.lm2#L1149):**

  ```lm2
  ml\kann\kann_layer_rnn(input_in input_n1 input_rnn_flag)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann.c:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-686)

  Источник: [kann.h:211](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L211)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_e9efbc4031a6bc95).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_layer_rnn](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L211)

- [`ml\kann_layer_rnn2`](../../docs/core_catalog/bindings/ml.lm2#L1072)

  **Форма вызова [`kann_layer_rnn2`](../../docs/core_catalog/bindings/ml.lm2#L1072):**

  ```lm2
  ml\kann\kann_layer_rnn2(input_offset input_par input_in input_h0 input_rnn_flag)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann.c:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-601)

  Источник: [kann.h:229](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L229)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_1b39da2d0e0285b7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_layer_rnn2](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L229)

- [`ml\kann_rnn_end`](../../docs/core_catalog/bindings/ml.lm2#L1816)

  **Форма вызова [`kann_rnn_end`](../../docs/core_catalog/bindings/ml.lm2#L1816):**

  ```lm2
  ml\kann\kann_rnn_end(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-218)

  Источник: [kann.h:180](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L180)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_9a5589fb03d23b7d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_rnn_end](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L180)

- [`ml\kann_rnn_start`](../../docs/core_catalog/bindings/ml.lm2#L1822)

  Подготовьте RNN к непрерывной подаче.

  **Форма вызова [`kann_rnn_start`](../../docs/core_catalog/bindings/ml.lm2#L1822):**

  ```lm2
  ml\kann\kann_rnn_start(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-202)

  Источник: [kann.h:173](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L173) · [kann.h:178](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L178)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_93e9f7f09fae7151).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_rnn_start](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L178)

- [`ml\lstm_cell_free`](../../docs/core_catalog/bindings/ml.lm2#L7156)

  **Форма вызова [`lstm_cell_free`](../../docs/core_catalog/bindings/ml.lm2#L7156):**

  ```lm2
  ml\nnom\lstm_cell_free(input_cell)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_lstm_cell.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=ru#line-57)

  Источник: [nnom_lstm_cell.h:56](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_lstm_cell.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_f44b3b92028ee8aa).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Долгая краткосрочная память](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BB%D0%B3%D0%B0%D1%8F_%D0%BA%D1%80%D0%B0%D1%82%D0%BA%D0%BE%D1%81%D1%80%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\lstm_cell_q7_q15_build`](../../docs/core_catalog/bindings/ml.lm2#L7162)

  buffer состояния и форма вычислительного buffer ячейки

  **Форма вызова [`lstm_cell_q7_q15_build`](../../docs/core_catalog/bindings/ml.lm2#L7162):**

  ```lm2
  ml\nnom\lstm_cell_q7_q15_build(input_cell)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_lstm_cell.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=ru#line-87)

  Источник: [nnom_lstm_cell.c:86](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_lstm_cell.c#L86) · [nnom_lstm_cell.h:57](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_lstm_cell.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_bce640b5ca2ea43a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Долгая краткосрочная память](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BB%D0%B3%D0%B0%D1%8F_%D0%BA%D1%80%D0%B0%D1%82%D0%BA%D0%BE%D1%81%D1%80%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\lstm_cell_q7_q15_run`](../../docs/core_catalog/bindings/ml.lm2#L7168)

  Q7 ввод-вывод Q7 веса Q15 состояния и промежуточный buffer

  **Форма вызова [`lstm_cell_q7_q15_run`](../../docs/core_catalog/bindings/ml.lm2#L7168):**

  ```lm2
  ml\nnom\lstm_cell_q7_q15_run(input_cell)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [nnom_lstm_cell.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=ru#line-121) · [nnom_lstm_cell.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=ru#line-230)

  Источник: [nnom_lstm_cell.c:118](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_lstm_cell.c#L118) · [nnom_lstm_cell.h:58](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_lstm_cell.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_44b0f0afab157e7f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Долгая краткосрочная память](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BB%D0%B3%D0%B0%D1%8F_%D0%BA%D1%80%D0%B0%D1%82%D0%BA%D0%BE%D1%81%D1%80%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\lstm_cell_s`](../../docs/core_catalog/bindings/ml.lm2#L6633)

  LSTM

  **Форма вызова [`lstm_cell_s`](../../docs/core_catalog/bindings/ml.lm2#L6633):**

  ```lm2
  ml\nnom\lstm_cell_s(input_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_lstm_cell.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=ru#line-30)

  Источник: [nnom_lstm_cell.c:27](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_lstm_cell.c#L27) · [nnom_lstm_cell.h:53](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_lstm_cell.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_235e70255d7117bf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Долгая краткосрочная память](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BB%D0%B3%D0%B0%D1%8F_%D0%BA%D1%80%D0%B0%D1%82%D0%BA%D0%BE%D1%81%D1%80%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\rnn_build`](../../docs/core_catalog/bindings/ml.lm2#L6983)

  **Форма вызова [`rnn_build`](../../docs/core_catalog/bindings/ml.lm2#L6983):**

  ```lm2
  ml\nnom\rnn_build(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_rnn.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_rnn.c&lang=ru#line-85)

  Источник: [nnom_rnn.h:78](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_rnn.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_5fe943347f07293d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\rnn_free`](../../docs/core_catalog/bindings/ml.lm2#L6988)

  **Форма вызова [`rnn_free`](../../docs/core_catalog/bindings/ml.lm2#L6988):**

  ```lm2
  ml\nnom\rnn_free(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_rnn.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_rnn.c&lang=ru#line-72)

  Источник: [nnom_rnn.h:79](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_rnn.h#L79)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_5db5e62420f1d8c5).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\rnn_run`](../../docs/core_catalog/bindings/ml.lm2#L6993)

  **Форма вызова [`rnn_run`](../../docs/core_catalog/bindings/ml.lm2#L6993):**

  ```lm2
  ml\nnom\rnn_run(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_rnn.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_rnn.c&lang=ru#line-135)

  Источник: [nnom_rnn.h:77](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_rnn.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_9a63beb3031bf751).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\rnn_s`](../../docs/core_catalog/bindings/ml.lm2#L5719)

  слой рнн

  **Форма вызова [`rnn_s`](../../docs/core_catalog/bindings/ml.lm2#L5719):**

  ```lm2
  ml\nnom\rnn_s(input_cell input_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_rnn.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_rnn.c&lang=ru#line-27)

  Источник: [nnom_rnn.c:26](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_rnn.c#L26) · [nnom_rnn.h:74](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_rnn.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_3f3e7ecf1eef7dd3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

<a id="purpose-model"></a>
## Построение и выполнение модели


<a id="family-layer-2"></a>
### Слои и выполнение модели

| Аргументы | Назначение и использование |
| --- | --- |
| `m`, `network`, `layer`, `pre` | Модель, слой и предшествующий слой/узел графа. |
| `input`, `in`, `input_shape`, `output_shape` | Данные/узел входа и формы входного/выходного тензоров. |
| `output_unit`, `n1`, `w`, `b`, `par`, `offset` | Число нейронов, веса, смещения либо блок параметров с указанной начальной позицией. |
| `p_buf` | Предоставленная память для размещения модели/её рабочих данных. |
| `prob` | Вероятность для dropout-слоя. |

- [`ml\BaseLayer`](../../docs/core_catalog/bindings/ml.lm2#L6427)

  **Форма вызова [`BaseLayer`](../../docs/core_catalog/bindings/ml.lm2#L6427):**

  ```lm2
  ml\nnom\BaseLayer()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [nnom_baselayer.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=ru#line-32)

  Источник: [nnom_baselayer.h:37](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_baselayer.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_879a6f3c3a9ac4b5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\Dense`](../../docs/core_catalog/bindings/ml.lm2#L6112)

  полностью связный, плотный

  **Форма вызова [`Dense`](../../docs/core_catalog/bindings/ml.lm2#L6112):**

  ```lm2
  ml\nnom\Dense(input_output_unit input_w input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_dense.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dense.c&lang=ru#line-72)

  Источник: [nnom_layers.h:118](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L118) · [nnom_dense.h:57](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dense.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b5a683238367e985).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\Input`](../../docs/core_catalog/bindings/ml.lm2#L4530)

  API слоев ****** (сводка по файлам каждого отдельного слоя)

  **Форма вызова [`Input`](../../docs/core_catalog/bindings/ml.lm2#L4530):**

  ```lm2
  ml\nnom\Input(input_input_shape input_p_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_input.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_input.c&lang=ru#line-73)

  Источник: [nnom_layers.h:70](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L70) · [nnom_input.h:50](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_input.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b3305d4318f040dc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\Output`](../../docs/core_catalog/bindings/ml.lm2#L4541)

  **Форма вызова [`Output`](../../docs/core_catalog/bindings/ml.lm2#L4541):**

  ```lm2
  ml\nnom\Output(input_output_shape input_p_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_output.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_output.c&lang=ru#line-37)

  Источник: [nnom_output.h:37](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_output.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_7b968485d5f1165c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\baselayer_s`](../../docs/core_catalog/bindings/ml.lm2#L6622)

  API

  **Форма вызова [`baselayer_s`](../../docs/core_catalog/bindings/ml.lm2#L6622):**

  ```lm2
  ml\nnom\baselayer_s(input_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_baselayer.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=ru#line-24)

  Источник: [nnom_baselayer.c:22](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_baselayer.c#L22) · [nnom_baselayer.h:35](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_baselayer.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_85e99524301a214e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\check_model_version`](../../docs/core_catalog/bindings/ml.lm2#L7325)

  проверить версию

  **Форма вызова [`check_model_version`](../../docs/core_catalog/bindings/ml.lm2#L7325):**

  ```lm2
  ml\nnom\check_model_version(input_model_version)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom.c:1091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-1091)

  Источник: [nnom.h:401](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L401) · [nnom.h:402](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L402)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b59815fbe3f89038).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: check_model_version](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L402)

- [`ml\default_build`](../../docs/core_catalog/bindings/ml.lm2#L6884)

  method

  **Форма вызова [`default_build`](../../docs/core_catalog/bindings/ml.lm2#L6884):**

  ```lm2
  ml\nnom\default_build(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_baselayer.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=ru#line-64)

  Источник: [nnom_baselayer.c:61](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_baselayer.c#L61) · [nnom_baselayer.h:31](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_baselayer.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_ec892534d84d7f2d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\dense_build`](../../docs/core_catalog/bindings/ml.lm2#L6895)

  **Форма вызова [`dense_build`](../../docs/core_catalog/bindings/ml.lm2#L6895):**

  ```lm2
  ml\nnom\dense_build(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_dense.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dense.c&lang=ru#line-138)

  Источник: [nnom_dense.h:52](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dense.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_261d3653ea76cab2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\dense_run`](../../docs/core_catalog/bindings/ml.lm2#L6906)

  **Форма вызова [`dense_run`](../../docs/core_catalog/bindings/ml.lm2#L6906):**

  ```lm2
  ml\nnom\dense_run(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_dense.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dense.c&lang=ru#line-190)

  Источник: [nnom_dense.h:53](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dense.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_d88ace2fc91d6e4e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\dense_s`](../../docs/core_catalog/bindings/ml.lm2#L6551)

  API

  **Форма вызова [`dense_s`](../../docs/core_catalog/bindings/ml.lm2#L6551):**

  ```lm2
  ml\nnom\dense_s(input_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_dense.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dense.c&lang=ru#line-27)

  Источник: [nnom_dense.h:55](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dense.h#L55) · [nnom_dense.h:56](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dense.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_17718a848611767f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\forward_propagation`](../../docs/core_catalog/bindings/ml.lm2#L131)

  **Форма вызова [`forward_propagation`](../../docs/core_catalog/bindings/ml.lm2#L131):**

  ```lm2
  ml\afan_neural_network\forward_propagation(input_network input_input)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [neural_network.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-145)

  Источник: [neural_network.h:50](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#method-capi_ed0faad8871e1ca0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: afan_neural_network](https://github.com/afan0918/Neural-Network)

- [`ml\input_build`](../../docs/core_catalog/bindings/ml.lm2#L6940)

  method

  **Форма вызова [`input_build`](../../docs/core_catalog/bindings/ml.lm2#L6940):**

  ```lm2
  ml\nnom\input_build(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_input.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_input.c&lang=ru#line-111)

  Источник: [nnom_input.h:44](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_input.h#L44) · [nnom_input.h:45](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_input.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_eada87de9c55a63c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\input_run`](../../docs/core_catalog/bindings/ml.lm2#L6946)

  бежать

  **Форма вызова [`input_run`](../../docs/core_catalog/bindings/ml.lm2#L6946):**

  ```lm2
  ml\nnom\input_run(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_input.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_input.c&lang=ru#line-126)

  Источник: [nnom_layers.h:151](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L151) · [nnom_input.h:46](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_input.h#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_365637df43c4e0d0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\input_s`](../../docs/core_catalog/bindings/ml.lm2#L6605)

  API

  **Форма вызова [`input_s`](../../docs/core_catalog/bindings/ml.lm2#L6605):**

  ```lm2
  ml\nnom\input_s(input_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_input.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_input.c&lang=ru#line-22)

  Источник: [nnom_input.h:48](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_input.h#L48) · [nnom_input.h:49](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_input.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_797ff6c24f1b6fac).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\kann_layer_dense`](../../docs/core_catalog/bindings/ml.lm2#L1096)

  **Форма вызова [`kann_layer_dense`](../../docs/core_catalog/bindings/ml.lm2#L1096):**

  ```lm2
  ml\kann\kann_layer_dense(input_in input_n1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann.c:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-682)

  Источник: [kann.h:208](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L208)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_5937fef36b75437e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_layer_dense](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L208)

- [`ml\kann_layer_dense2`](../../docs/core_catalog/bindings/ml.lm2#L1031)

  **Форма вызова [`kann_layer_dense2`](../../docs/core_catalog/bindings/ml.lm2#L1031):**

  ```lm2
  ml\kann\kann_layer_dense2(input_offset input_par input_in input_n1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann.c:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-568)

  Источник: [kann.h:226](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L226)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_f1ef295ef8008cfc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_layer_dense2](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L226)

- [`ml\kann_layer_dropout`](../../docs/core_catalog/bindings/ml.lm2#L1084)

  **Форма вызова [`kann_layer_dropout`](../../docs/core_catalog/bindings/ml.lm2#L1084):**

  ```lm2
  ml\kann\kann_layer_dropout(input_t input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann.c:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-683)

  Источник: [kann.h:209](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L209)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_9fa3884abd5fdc76).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_layer_dropout](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L209)

- [`ml\kann_layer_dropout2`](../../docs/core_catalog/bindings/ml.lm2#L1015)

  **Форма вызова [`kann_layer_dropout2`](../../docs/core_catalog/bindings/ml.lm2#L1015):**

  ```lm2
  ml\kann\kann_layer_dropout2(input_offset input_par input_t input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann.c:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-578)

  Источник: [kann.h:227](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L227)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_d785943dd9d0e262).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_layer_dropout2](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L227)

- [`ml\kann_layer_input`](../../docs/core_catalog/bindings/ml.lm2#L517)

  общие слои

  **Форма вызова [`kann_layer_input`](../../docs/core_catalog/bindings/ml.lm2#L517):**

  ```lm2
  ml\kann\kann_layer_input(input_n1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann.c:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-675)

  Источник: [kann.h:206](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L206) · [kann.h:207](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L207)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_3b7ed1a0529eb21b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_layer_input](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L207)

- [`ml\model_compile`](../../docs/core_catalog/bindings/ml.lm2#L5673)

  скомпилировать как функциональную модель

  **Форма вызова [`model_compile`](../../docs/core_catalog/bindings/ml.lm2#L5673):**

  ```lm2
  ml\nnom\model_compile(input_m input_input input_output)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom.c:923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-923)

  Источник: [nnom.c:920](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom.c#L920) · [nnom.h:395](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L395)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_6f9957fd5ab7ac5b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: model_compile](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L396)

- [`ml\model_io_format`](../../docs/core_catalog/bindings/ml.lm2#L7091)

  **Форма вызова [`model_io_format`](../../docs/core_catalog/bindings/ml.lm2#L7091):**

  ```lm2
  ml\nnom\model_io_format(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_utils.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-376)

  Источник: [nnom_utils.h:85](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_4af639a35d49546d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\model_run`](../../docs/core_catalog/bindings/ml.lm2#L7065)

  сделать прогноз

  **Форма вызова [`model_run`](../../docs/core_catalog/bindings/ml.lm2#L7065):**

  ```lm2
  ml\nnom\model_run(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom.c:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-1070)

  Источник: [nnom.c:1069](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom.c#L1069) · [nnom.h:397](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L397)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_bfc2dba0cdc0c6c2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: model_run](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L398)

- [`ml\model_set_callback`](../../docs/core_catalog/bindings/ml.lm2#L5640)

  callback, вызываемый после завершения вычислений каждого слоя. этот callback должен возвращать NN_SUCCESS для непрерывного запуска модели. в противном случае модель будет возвращена с кодом ERROR. эта function возвращает NN_LENGTH_ERROR, если callback уже установлен на другое.

  **Форма вызова [`model_set_callback`](../../docs/core_catalog/bindings/ml.lm2#L5640):**

  ```lm2
  ml\nnom\model_set_callback(input_m input_layer_callback)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom.c:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-1076)

  Источник: [nnom.c:1075](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom.c#L1075) · [nnom.h:404](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L404)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_cfe9fa3a0141f2d4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: model_set_callback](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L407)

- [`ml\model_stat`](../../docs/core_catalog/bindings/ml.lm2#L7096)

  **Форма вызова [`model_stat`](../../docs/core_catalog/bindings/ml.lm2#L7096):**

  ```lm2
  ml\nnom\model_stat(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_utils.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-338)

  Источник: [nnom_utils.h:83](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_32bbf2f276fc0b62).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\new_model`](../../docs/core_catalog/bindings/ml.lm2#L7055)

  API модели создают или инициализируют модель

  **Форма вызова [`new_model`](../../docs/core_catalog/bindings/ml.lm2#L7055):**

  ```lm2
  ml\nnom\new_model(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-271)

  Источник: [nnom.c:270](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom.c#L270) · [nnom.h:390](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L390)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_498bf0d217341b38).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: new_model](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L392)

- [`ml\nnom_predict`](../../docs/core_catalog/bindings/ml.lm2#L5688)

  -------------------------------

  **Форма вызова [`nnom_predict`](../../docs/core_catalog/bindings/ml.lm2#L5688):**

  ```lm2
  ml\nnom\nnom_predict(input_m input_label input_prob)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_utils.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-258)

  Источник: [nnom_utils.c:256](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_utils.c#L256) · [nnom_utils.h:75](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_9bb8b97fe73956c4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\output_build`](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_f75e4129521a3dce)

  method

  **Форма вызова `output_build`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [nnom_output.h:31](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_output.h#L31) · [nnom_output.h:32](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_output.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_f75e4129521a3dce).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\output_run`](../../docs/core_catalog/bindings/ml.lm2#L6967)

  **Форма вызова [`output_run`](../../docs/core_catalog/bindings/ml.lm2#L6967):**

  ```lm2
  ml\nnom\output_run(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_output.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_output.c&lang=ru#line-51)

  Источник: [nnom_output.h:33](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_output.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_a9a3ade886a2bd94).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\output_s`](../../docs/core_catalog/bindings/ml.lm2#L6611)

  API

  **Форма вызова [`output_s`](../../docs/core_catalog/bindings/ml.lm2#L6611):**

  ```lm2
  ml\nnom\output_s(input_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_output.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_output.c&lang=ru#line-23)

  Источник: [nnom_output.h:35](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_output.h#L35) · [nnom_output.h:36](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_output.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_ecbc3275ff6b24d8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\prediction_create`](../../docs/core_catalog/bindings/ml.lm2#L5658)

  создать модель входных данных прогнозирования, pointer buf на выходные данные softwmax (временно, это можно извлечь из модели), размер выходных данных softmax (количество меток), верхний k, который необходимо записать.

  **Форма вызова [`prediction_create`](../../docs/core_catalog/bindings/ml.lm2#L5658):**

  ```lm2
  ml\nnom\prediction_create(input_m input_buf_prediction input_label_num input_top_k_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_utils.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-64)

  Источник: [nnom_utils.c:60](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_utils.c#L60) · [nnom_utils.h:47](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b25a2c00478f9bf8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\prediction_end`](../../docs/core_catalog/bindings/ml.lm2#L7112)

  отметить завершение прогноза

  **Форма вызова [`prediction_end`](../../docs/core_catalog/bindings/ml.lm2#L7112):**

  ```lm2
  ml\nnom\prediction_end(input_pre)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_utils.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-166)

  Источник: [nnom_utils.h:60](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L60) · [nnom_utils.h:61](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_3089477e869b9d37).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\prediction_matrix`](../../docs/core_catalog/bindings/ml.lm2#L7118)

  распечатать матрицу

  **Форма вызова [`prediction_matrix`](../../docs/core_catalog/bindings/ml.lm2#L7118):**

  ```lm2
  ml\nnom\prediction_matrix(input_pre)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_utils.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-178)

  Источник: [nnom_utils.h:66](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L66) · [nnom_utils.h:67](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_184b12dbf19edc84).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\prediction_run`](../../docs/core_catalog/bindings/ml.lm2#L5706)

  после того, как новые данные установлены во входных данных канала для прогнозирования, введите текущую метку (диапазон от 0 до общего количества меток -1) (текущие входные данные должны быть установлены пользователем вручную во input buffer модели.)

  **Форма вызова [`prediction_run`](../../docs/core_catalog/bindings/ml.lm2#L5706):**

  ```lm2
  ml\nnom\prediction_run(input_pre input_true_label input_predict_label input_prob)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_utils.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-88)

  Источник: [nnom_utils.c:84](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_utils.c#L84) · [nnom_utils.h:58](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_9d79686e9c412ecd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\prediction_top_k`](../../docs/core_catalog/bindings/ml.lm2#L7130)

  распечатать топ-к

  **Форма вызова [`prediction_top_k`](../../docs/core_catalog/bindings/ml.lm2#L7130):**

  ```lm2
  ml\nnom\prediction_top_k(input_pre)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_utils.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-209)

  Источник: [nnom_utils.c:208](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_utils.c#L208) · [nnom_utils.h:69](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_ab902d08ea3043b2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\xtpredict`](../../docs/core_catalog/bindings/ml.lm2#L7743)

  **Форма вызова [`xtpredict`](../../docs/core_catalog/bindings/ml.lm2#L7743):**

  ```lm2
  ml\tinn\xtpredict(input_arg1 input_in)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [Tinn.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=ru#line-97)

  Источник: [Tinn.h:28](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_tinn.ru.md#method-capi_443aee4db27f1894).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: tinn: xtpredict](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L28)

<a id="family-nn-pointwise-5"></a>
### Поэлементные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `ann`, `inputs` | Сеть genann и входной массив длины `ann.inputs`; результат `genann_run` относится к внутреннему буферу сети. |
| `pV`, `pM`, `dim_vec`, `num_of_rows` | Вектор длины `dim_vec` и матрица весов `num_of_rows × dim_vec`. |
| `bias`, `bias_shift`, `out_shift`, `pOut`, `vec_buffer` | Смещения и fixed-point сдвиги, выход из `num_of_rows` значений и рабочий буфер. |
| `run`, `build`, `free`, `parameters` | Callback выполнения, подготовки и освобождения пользовательского слоя Lambda и его данные. |
| `top`, `bottom`, `left`, `right`, `h`, `w` | Размеры границ или пространственных осей, задаваемые конструкторами параметров. |
| `output`, `expected_output` | Полученный и ожидаемый скалярные результаты при вычислении ошибки. |

- [`ml\Lambda`](../../docs/core_catalog/bindings/ml.lm2#L4386)

  Лямбда-слои

  **Форма вызова [`Lambda`](../../docs/core_catalog/bindings/ml.lm2#L4386):**

  ```lm2
  ml\nnom\Lambda(input_run input_build input_free input_parameters)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_lambda.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lambda.c&lang=ru#line-35)

  Источник: [nnom_lambda.c:34](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_lambda.c#L34) · [nnom_layers.h:122](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_777da4b86c1089c7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\border`](../../docs/core_catalog/bindings/ml.lm2#L7314)

  **Форма вызова [`border`](../../docs/core_catalog/bindings/ml.lm2#L7314):**

  ```lm2
  ml\nnom\border(input_top input_bottom input_left input_right)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_layers.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=ru#line-49)

  Источник: [nnom_layers.h:32](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_0a0a3d75f0798008).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\compute_error`](../../docs/core_catalog/bindings/ml.lm2#L60)

  **Пример LMX:**

  ```lm2
  ml\afan_neural_network\compute_error(3.0 1.0)
  ```

  Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 2.0. Пример не запускался (NOT_RUN).

  **Форма вызова [`compute_error`](../../docs/core_catalog/bindings/ml.lm2#L60):**

  ```lm2
  ml\afan_neural_network\compute_error(input_output input_expected_output)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [neural_network.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-141)

  Источник: [neural_network.h:56](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#method-capi_c55981e6d1e00d43).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: afan_neural_network](https://github.com/afan0918/Neural-Network)

- [`ml\create_network`](../../docs/core_catalog/bindings/ml.lm2#L109)

  Создано afan на 2024/7/6.

  **Форма вызова [`create_network`](../../docs/core_catalog/bindings/ml.lm2#L109):**

  ```lm2
  ml\afan_neural_network\create_network(input_num_layers input_neurons_per_layer input_activation input_lossFunction)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [neural_network.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-7)

  Источник: [neural_network.c:1](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.c#L1) · [neural_network.h:47](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#method-capi_f72c89f5c15a80d2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: afan_neural_network](https://github.com/afan0918/Neural-Network)

- [`ml\default_run`](../../docs/core_catalog/bindings/ml.lm2#L6890)

  просто скопируйте ввод в вывод

  **Форма вызова [`default_run`](../../docs/core_catalog/bindings/ml.lm2#L6890):**

  ```lm2
  ml\nnom\default_run(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_baselayer.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=ru#line-83)

  Источник: [nnom_baselayer.c:82](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_baselayer.c#L82) · [nnom_baselayer.h:33](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_baselayer.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_ed2c8d1a532ba749).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\dilation`](../../docs/core_catalog/bindings/ml.lm2#L7258)

  **Форма вызова [`dilation`](../../docs/core_catalog/bindings/ml.lm2#L7258):**

  ```lm2
  ml\nnom\dilation(input_h input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_layers.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=ru#line-44)

  Источник: [nnom_layers.h:31](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_2a1530d01bb3eea1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\genann_run`](../../docs/core_catalog/bindings/ml.lm2#L367)

  Запускает алгоритм прямой связи для вычисления выходных данных ann.

  **Форма вызова [`genann_run`](../../docs/core_catalog/bindings/ml.lm2#L367):**

  ```lm2
  ml\genann\genann_run(input_ann input_inputs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [genann.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-213)

  Источник: [genann.h:88](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L88) · [genann.h:89](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_572c79736224574c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: genann: genann_run](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L89)

- [`ml\initialize_weights`](../../docs/core_catalog/bindings/ml.lm2#L144)

  **Форма вызова [`initialize_weights`](../../docs/core_catalog/bindings/ml.lm2#L144):**

  ```lm2
  ml\afan_neural_network\initialize_weights(input_network input_min input_max)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [neural_network.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-47)

  Источник: [neural_network.h:49](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L49) · [neural_network.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/afan_neural_network/neural_network.c#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#method-capi_6a8dea120ad65df6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: afan_neural_network](https://github.com/afan0918/Neural-Network)

- [`ml\io_init`](../../docs/core_catalog/bindings/ml.lm2#L4604)

  эту function необходимо использовать при назначении ввода-вывода для слоя. потому что io должен знать, кто его владелец.

  **Форма вызова [`io_init`](../../docs/core_catalog/bindings/ml.lm2#L4604):**

  ```lm2
  ml\nnom\io_init(input_owner_layer input_io)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_layers.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=ru#line-61)

  Источник: [nnom_layers.c:59](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_layers.c#L59) · [nnom_layers.h:40](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_5b1bb39781799f1d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\kann_eval`](../../docs/core_catalog/bindings/ml.lm2#L1512)

  **Форма вызова [`kann_eval`](../../docs/core_catalog/bindings/ml.lm2#L1512):**

  ```lm2
  ml\kann\kann_eval(input_a input_ext_flag input_ext_label)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-192)

  Источник: [kann.h:135](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_fefcdd6be914f756).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_eval](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L135)

- [`ml\kann_eval_out`](../../docs/core_catalog/bindings/ml.lm2#L1796)

  **Форма вызова [`kann_eval_out`](../../docs/core_catalog/bindings/ml.lm2#L1796):**

  ```lm2
  ml\kann\kann_eval_out(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [kann.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-427) · [kann.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-468)

  Источник: [kann.h:136](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_56a585a92fab5895).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_eval_out](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L136)

- [`ml\kernel`](../../docs/core_catalog/bindings/ml.lm2#L7264)

  **Форма вызова [`kernel`](../../docs/core_catalog/bindings/ml.lm2#L7264):**

  ```lm2
  ml\nnom\kernel(input_h input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_layers.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=ru#line-36)

  Источник: [nnom_layers.h:29](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_1556cf05071b30c1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\local_fully_connected_mat_q7_vec_q15`](../../docs/core_catalog/bindings/ml.lm2#L5083)

  оригинальная реализация не поддерживает никаких предвзятостей, она будет работать как точка. настроить `bias=NULL` на работу

  **Форма вызова [`local_fully_connected_mat_q7_vec_q15`](../../docs/core_catalog/bindings/ml.lm2#L5083):**

  ```lm2
  ml\nnom\local_fully_connected_mat_q7_vec_q15(input_pV input_pM input_dim_vec input_num_of_rows input_bias_shift input_out_shift input_bias input_pOut input_vec_buffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local_q15.c:1236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1236)

  Источник: [nnom_local.h:827](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L827) · [nnom_local.h:830](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L830)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_8afbdfa0d3fbb5bd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_fully_connected_mat_q7_vec_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L830)

- [`ml\local_fully_connected_mat_q7_vec_q15_opt`](../../docs/core_catalog/bindings/ml.lm2#L5096)

  **Форма вызова [`local_fully_connected_mat_q7_vec_q15_opt`](../../docs/core_catalog/bindings/ml.lm2#L5096):**

  ```lm2
  ml\nnom\local_fully_connected_mat_q7_vec_q15_opt(input_pV input_pM input_dim_vec input_num_of_rows input_bias_shift input_out_shift input_bias input_pOut input_vec_buffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local_q15.c:1118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1118)

  Источник: [nnom_local.h:842](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L842) · [nnom_local.c:1264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/src/backends/nnom_local.c#L1264)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_68d40c0480e847a0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_fully_connected_mat_q7_vec_q15_opt](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L842)

- [`ml\local_fully_connected_q7`](../../docs/core_catalog/bindings/ml.lm2#L5578)

  **Форма вызова [`local_fully_connected_q7`](../../docs/core_catalog/bindings/ml.lm2#L5578):**

  ```lm2
  ml\nnom\local_fully_connected_q7(input_pV input_pM input_dim_vec input_num_of_rows input_bias_shift input_out_shift input_bias input_pOut input_vec_buffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local.c:1264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1264)

  Источник: [nnom_local.h:363](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L363) · [nnom_local.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L367)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_2a6f974d7f1c7032).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_fully_connected_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L363)

- [`ml\local_fully_connected_q7_opt`](../../docs/core_catalog/bindings/ml.lm2#L5591)

  **Форма вызова [`local_fully_connected_q7_opt`](../../docs/core_catalog/bindings/ml.lm2#L5591):**

  ```lm2
  ml\nnom\local_fully_connected_q7_opt(input_pV input_pM input_dim_vec input_num_of_rows input_bias_shift input_out_shift input_bias input_pOut input_vec_buffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local.c:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1138)

  Источник: [nnom_local.h:353](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L353) · [nnom_local.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L357)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_befe592940661307).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_fully_connected_q7_opt](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L353)

- [`ml\sequencial_compile`](../../docs/core_catalog/bindings/ml.lm2#L7071)

  скомпилировать как последовательную модель

  **Форма вызова [`sequencial_compile`](../../docs/core_catalog/bindings/ml.lm2#L7071):**

  ```lm2
  ml\nnom\sequencial_compile(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom.c:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-999)

  Источник: [nnom.c:997](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom.c#L997) · [nnom.h:393](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L393)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_faa7662c5e79e3f4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: sequencial_compile](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L394)

- [`ml\simple_cell_run`](../../docs/core_catalog/bindings/ml.lm2#L7185)

  def call(self, inputs,states,training=None): prev_output =states[0], если гнездо.is_sequence(states) else

  **Форма вызова [`simple_cell_run`](../../docs/core_catalog/bindings/ml.lm2#L7185):**

  ```lm2
  ml\nnom\simple_cell_run(input_cell)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_simple_cell.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=ru#line-115)

  Источник: [nnom_simple_cell.c:100](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_simple_cell.c#L100) · [nnom_simple_cell.h:79](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_simple_cell.h#L79)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_dc6075cbe9470eea).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\stride`](../../docs/core_catalog/bindings/ml.lm2#L7270)

  **Форма вызова [`stride`](../../docs/core_catalog/bindings/ml.lm2#L7270):**

  ```lm2
  ml\nnom\stride(input_h input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_layers.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=ru#line-40)

  Источник: [nnom_layers.h:30](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_6eac59a1f4032499).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\upsample_run`](../../docs/core_catalog/bindings/ml.lm2#L7033)

  выборка, или так называемая развязка

  **Форма вызова [`upsample_run`](../../docs/core_catalog/bindings/ml.lm2#L7033):**

  ```lm2
  ml\nnom\upsample_run(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_upsample.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_upsample.c&lang=ru#line-88)

  Источник: [nnom_upsample.c:87](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_upsample.c#L87) · [nnom_upsample.h:48](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_upsample.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_43c8894fda28ba9b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

<a id="example-capi_c55981e6d1e00d43"></a>
#### Пример: `ml\compute_error`

Для выходов 3 и 1 ошибка равна 2; для одинаковых выходов — нулю.

```lm2
Examples:
    usage:
        double: output 3.0
        double: expected_output 1.0
        return: double
        run:
            return: ml\compute_error(output expected_output)
```

С этими начальными значениями вызов в CODE:

```lm2
C99Help_micro_mlp_afan_neural_network\Examples\usage\run()
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `output` | `3.0` — Actual output. |
| `expected_output` | `1.0` — Desired output. |

Проверка ожидает нативный результат: `2.0`.

[Пример LMX](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.help.lm2#L51) · [Проверка LMX](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.help.lm2#L63)

Статус исполнения проверок: `NOT_RUN`.

В исходниках проверок заданы следующие варианты:

| Аргументы | Результат |
| --- | --- |
| `3.0 1.0` | `2.0` |
| `0.5 0.5` | `0.0` |

<a id="family-allocate-4"></a>
### Подготовка и освобождение памяти

**Аргументы:** `m`, `layer`, `network`, `pre` — Модель, слой или связанное состояние для завершения работы и освобождения памяти.

- [`ml\dense_free`](../../docs/core_catalog/bindings/ml.lm2#L6901)

  method

  **Форма вызова [`dense_free`](../../docs/core_catalog/bindings/ml.lm2#L6901):**

  ```lm2
  ml\nnom\dense_free(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_dense.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dense.c&lang=ru#line-177)

  Источник: [nnom_dense.h:50](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dense.h#L50) · [nnom_dense.h:51](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dense.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_20b4e6c59593f34b).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\free_network`](../../docs/core_catalog/bindings/ml.lm2#L182)

  **Форма вызова [`free_network`](../../docs/core_catalog/bindings/ml.lm2#L182):**

  ```lm2
  ml\afan_neural_network\free_network(input_network)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [neural_network.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-188)

  Источник: [neural_network.h:48](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#method-capi_c8c0c1b569cb694b).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: afan_neural_network](https://github.com/afan0918/Neural-Network)

- [`ml\model_delete`](../../docs/core_catalog/bindings/ml.lm2#L7080)

  удалить модель.

  **Форма вызова [`model_delete`](../../docs/core_catalog/bindings/ml.lm2#L7080):**

  ```lm2
  ml\nnom\model_delete(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-374)

  Источник: [nnom.h:399](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L399) · [nnom.h:400](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L400)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_4189e7286b35f95d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: model_delete](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L400)

- [`ml\model_delete_callback`](../../docs/core_catalog/bindings/ml.lm2#L7086)

  удалить обратный звонок.

  **Форма вызова [`model_delete_callback`](../../docs/core_catalog/bindings/ml.lm2#L7086):**

  ```lm2
  ml\nnom\model_delete_callback(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom.c:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-1086)

  Источник: [nnom.c:1085](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom.c#L1085) · [nnom.h:408](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L408)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_1c37a8f442aa98db).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: model_delete_callback](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L409)

- [`ml\prediction_delete`](../../docs/core_catalog/bindings/ml.lm2#L7106)

  освободить все ресурсы

  **Форма вызова [`prediction_delete`](../../docs/core_catalog/bindings/ml.lm2#L7106):**

  ```lm2
  ml\nnom\prediction_delete(input_pre)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_utils.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-173)

  Источник: [nnom_utils.h:63](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L63) · [nnom_utils.h:64](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L64)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_212adfbffe9e46c0).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

<a id="family-data-2"></a>
### Данные и сериализация

**Аргументы:** `network`, `filename` — Сеть и имя файла; сохранение читает сеть, загрузка создаёт её из файла.

- [`ml\load_network`](../../docs/core_catalog/bindings/ml.lm2#L48)

  **Форма вызова [`load_network`](../../docs/core_catalog/bindings/ml.lm2#L48):**

  ```lm2
  ml\afan_neural_network\load_network(input_filename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [neural_network.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-231)

  Источник: [neural_network.h:58](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#method-capi_6dd628d2b2abb103).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: afan_neural_network](https://github.com/afan0918/Neural-Network)

- [`ml\save_network`](../../docs/core_catalog/bindings/ml.lm2#L120)

  **Форма вызова [`save_network`](../../docs/core_catalog/bindings/ml.lm2#L120):**

  ```lm2
  ml\afan_neural_network\save_network(input_network input_filename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [neural_network.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-201)

  Источник: [neural_network.h:57](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#method-capi_f698e816fb4822c1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: afan_neural_network](https://github.com/afan0918/Neural-Network)

<a id="family-nn-shape-2"></a>
### Преобразования формы

| Аргументы | Назначение и использование |
| --- | --- |
| `h`, `w`, `c` | Высота, ширина и число каналов; размер тензора равен `h × w × c`. |
| `s` | Структура формы, для которой вычисляется число элементов. |

- [`ml\shape`](../../docs/core_catalog/bindings/ml.lm2#L7284)

  недвижимость

  **Форма вызова [`shape`](../../docs/core_catalog/bindings/ml.lm2#L7284):**

  ```lm2
  ml\nnom\shape(input_h input_w input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_layers.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=ru#line-28)

  Источник: [nnom_layers.h:27](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L27) · [nnom_layers.h:28](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_273b1942fcbf1f15).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\shape_size`](../../docs/core_catalog/bindings/ml.lm2#L6743)

  nnom_qformat_t qformat(int8_t m, int8_t n);

  **Форма вызова [`shape_size`](../../docs/core_catalog/bindings/ml.lm2#L6743):**

  ```lm2
  ml\nnom\shape_size(input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_layers.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=ru#line-21)

  Источник: [nnom_layers.h:33](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L33) · [nnom_layers.h:34](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_dc6db9b05e593795).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

<a id="example-capi_dc6db9b05e593795"></a>
#### Шаблон вызова: `ml\shape_size`

Вычисление числа скалярных элементов при высоте 2, ширине 3 и четырёх каналах.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @ml\nnom\nnom_3d_shape_t: s
        return: size_t
        run:
            return: ml\shape_size(s)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `s` | A live native nnom_3d_shape_t with h=2, w=3, c=4, created with shape(2,3,4) or the equivalent admitted native initializer. |

Условия этого примера:

- All dimensions are small enough that their product fits size_t.
- shape_size borrows the shape and does not allocate a tensor.

Проверка ожидает нативный результат: `24`.

[Пример LMX](../../docs/core_catalog/bindings/nnom_nnom.help.lm2#L48) · [Проверка LMX](../../docs/core_catalog/bindings/nnom_nnom.help.lm2#L61)

Статус исполнения проверок: `NOT_RUN`.

<a id="purpose-training"></a>
## Обучение и градиенты

Прямой проход вычисляет результат модели, функция ошибки сравнивает его с целью, а обратный проход получает градиенты. Обновление параметров использует выбранный алгоритм и его состояние.


<a id="family-train"></a>
### Вычисление ошибки и обучение

| Аргументы | Назначение и использование |
| --- | --- |
| `ann`, `network` | Обучаемая сеть; вызов изменяет её веса. |
| `inputs`, `desired_outputs`, `_x`, `_y`, `n`, `length` | Входные примеры, целевые выходы и число примеров; длина каждого вектора соответствует входу/выходу сети. |
| `learning_rate`, `lr`, `mini_size` | Шаг обучения и размер mini-batch. |
| `min_epoch`, `max_epoch`, `max_drop_streak`, `frac_val` | Границы числа эпох, предел ухудшений для остановки и доля validation-выборки. |
| `output`, `expected_output`, `loss_function` | Фактический/ожидаемый выход и выбранная функция ошибки. |

- [`ml\backward_propagation`](../../docs/core_catalog/bindings/ml.lm2#L157)

  **Форма вызова [`backward_propagation`](../../docs/core_catalog/bindings/ml.lm2#L157):**

  ```lm2
  ml\afan_neural_network\backward_propagation(input_network input_expected_output input_learning_rate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [neural_network.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-160)

  Источник: [neural_network.h:51](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#method-capi_e56fc63f281e8470).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: afan_neural_network](https://github.com/afan0918/Neural-Network)

- [`ml\compute_loss`](../../docs/core_catalog/bindings/ml.lm2#L173)

  **Форма вызова [`compute_loss`](../../docs/core_catalog/bindings/ml.lm2#L173):**

  ```lm2
  ml\afan_neural_network\compute_loss(input_output input_expected_output input_length input_loss_function)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [neural_network.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-99)

  Источник: [neural_network.h:54](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L54) · [neural_network.c:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/afan_neural_network/neural_network.c#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#method-capi_4c5c719b086d7fe8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: afan_neural_network](https://github.com/afan0918/Neural-Network)

- [`ml\compute_loss_derivative`](../../docs/core_catalog/bindings/ml.lm2#L92)

  **Форма вызова [`compute_loss_derivative`](../../docs/core_catalog/bindings/ml.lm2#L92):**

  ```lm2
  ml\afan_neural_network\compute_loss_derivative(input_output input_expected_output input_loss_function)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [neural_network.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-127)

  Источник: [neural_network.h:55](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#method-capi_abaccd0c59cda47f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: afan_neural_network](https://github.com/afan0918/Neural-Network)

- [`ml\genann_train`](../../docs/core_catalog/bindings/ml.lm2#L383)

  Выполняет одно резервное обновление.

  **Форма вызова [`genann_train`](../../docs/core_catalog/bindings/ml.lm2#L383):**

  ```lm2
  ml\genann\genann_train(input_ann input_inputs input_desired_outputs input_learning_rate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [genann.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-291)

  Источник: [genann.h:91](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L91) · [genann.h:92](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_eccad1895adfca02).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Метод обратного распространения ошибки](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D0%BE%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D0%BE%D0%B3%D0%BE_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%BE%D1%81%D1%82%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F_%D0%BE%D1%88%D0%B8%D0%B1%D0%BA%D0%B8) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: genann: genann_train](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L92)

- [`ml\kann_train_fnn1`](../../docs/core_catalog/bindings/ml.lm2#L1348)

  **Форма вызова [`kann_train_fnn1`](../../docs/core_catalog/bindings/ml.lm2#L1348):**

  ```lm2
  ml\kann\kann_train_fnn1(input_ann input_lr input_mini_size input_max_epoch input_max_drop_streak input_frac_val input_n input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann.c:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-944)

  Источник: [kann.h:234](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L234)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_a12f82b2fd77319c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Метод обратного распространения ошибки](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D0%BE%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D0%BE%D0%B3%D0%BE_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%BE%D1%81%D1%82%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F_%D0%BE%D1%88%D0%B8%D0%B1%D0%BA%D0%B8) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_train_fnn1](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L234)

- [`ml\kann_train_fnn1b`](../../docs/core_catalog/bindings/ml.lm2#L1377)

  операции в сети с одним входным узлом и одним выходным узлом

  **Форма вызова [`kann_train_fnn1b`](../../docs/core_catalog/bindings/ml.lm2#L1377):**

  ```lm2
  ml\kann\kann_train_fnn1b(input_ann input_lr input_mini_size input_max_epoch input_min_epoch input_max_drop_streak input_frac_val input_n input__x input__y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann.c:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-854)

  Источник: [kann.c:850](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.c#L850) · [kann.h:232](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L232)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_768441b83edb91f6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Метод обратного распространения ошибки](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D0%BE%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D0%BE%D0%B3%D0%BE_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%BE%D1%81%D1%82%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F_%D0%BE%D1%88%D0%B8%D0%B1%D0%BA%D0%B8) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_train_fnn1b](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L233)

- [`ml\xttrain`](../../docs/core_catalog/bindings/ml.lm2#L7759)

  **Форма вызова [`xttrain`](../../docs/core_catalog/bindings/ml.lm2#L7759):**

  ```lm2
  ml\tinn\xttrain(input_arg1 input_in input_tg input_rate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [Tinn.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=ru#line-104)

  Источник: [Tinn.h:30](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_tinn.ru.md#method-capi_4fb2d4d5251fa733).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Метод обратного распространения ошибки](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D0%BE%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D0%BE%D0%B3%D0%BE_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%BE%D1%81%D1%82%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F_%D0%BE%D1%88%D0%B8%D0%B1%D0%BA%D0%B8) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: tinn: xttrain](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L30)

<a id="example-capi_4fb2d4d5251fa733"></a>
#### Шаблон вызова: `ml\xttrain`

Сеть 1-1-1 с нулевыми весами и смещениями предсказывает 0.5; для цели 0.5 ошибка нулевая.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        ml\tinn\Tinn: arg1
        const_float_ptr: in
        const_float_ptr: tg
        float: rate
        return: float
        run:
            return: ml\xttrain(arg1 in tg rate)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg1` | By-value Tinn for nips=1,nhid=1,nops=1,nb=2,nw=2; live float buffers w=[0,0], x=w+1, b=[0,0], h=[0],o=[0]. The fixture admits the real pointer-containing struct layout. |
| `in` | Readable one-element float array [0]. |
| `tg` | Readable one-element float array [0.5]. |
| `rate` | `0.0` — Use zero learning rate so this check does not update weights. |

Условия этого примера:

- Initialize the fixture deterministically; xtbuild randomizes weights and biases, so an unmodified random network does not satisfy this test.
- By-value Tinn copies do not clone its backing arrays; retain and release their ownership once.

Проверка ожидает нативный результат: `0.0`.

Проверка наблюдает результат и выходные данные:

| Наблюдение | Ожидается |
| --- | --- |
| Observe the output buffer o[0] written by forward propagation. | `0.5` |

[Пример LMX](../../docs/core_catalog/bindings/micro_mlp_tinn.help.lm2#L66) · [Проверка LMX](../../docs/core_catalog/bindings/micro_mlp_tinn.help.lm2#L88)

Статус исполнения проверок: `NOT_RUN`.

<a id="family-graph"></a>
### Построение графа вычислений

| Аргументы | Назначение и использование |
| --- | --- |
| `x`, `y`, `a`, `w` | Входные узлы графа, включая операнды и веса. |
| `n`, `n_d`, `d`, `n_node`, `n_roots`, `batch_size` | Число операндов, осей и их размеры, узлов/корней графа либо примеров batch согласно конструктору. |
| `stride`, `pad`, `kernel_size`, `r_stride`, `c_stride`, `r_pad`, `c_pad` | Шаги, размеры окон и дополнение границ пространственных операций. |
| `v` | Массив данных листового узла; размеры берутся из описанной формы. |
| `fp` | Поток сериализации графа. |

- [`ml\kad_1minus`](../../docs/core_catalog/bindings/ml.lm2#L1637)

  f(x) = 1 - х

  **Форма вызова [`kad_1minus`](../../docs/core_catalog/bindings/ml.lm2#L1637):**

  ```lm2
  ml\kann\kad_1minus(input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [kautodiff.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-121) · [тело макроса: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

  Источник: [kautodiff.h:180](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L180)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_493263fca773885a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_1minus](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L180)

- [`ml\kad_add`](../../docs/core_catalog/bindings/ml.lm2#L1721)

  operator, принимающие два операнда

  **Форма вызова [`kad_add`](../../docs/core_catalog/bindings/ml.lm2#L1721):**

  ```lm2
  ml\kann\kad_add(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [kautodiff.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-102) · [тело макроса: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

  Источник: [kautodiff.h:147](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L147) · [kautodiff.h:148](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_80dab22db0aeaf31).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_add](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L148)

- [`ml\kad_avg`](../../docs/core_catalog/bindings/ml.lm2#L776)

  operator, принимающие неопределенное количество операндов (например, объединение в пул)

  **Форма вызова [`kad_avg`](../../docs/core_catalog/bindings/ml.lm2#L776):**

  ```lm2
  ml\kann\kad_avg(input_n input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kautodiff.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-240)

  Источник: [kautodiff.h:187](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L187) · [kautodiff.h:188](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L188)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_6fc5b2ad9b567664).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_avg](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L188)

- [`ml\kad_avg1d`](../../docs/core_catalog/bindings/ml.lm2#L1195)

  Среднее объединение 1D

  **Форма вызова [`kad_avg1d`](../../docs/core_catalog/bindings/ml.lm2#L1195):**

  ```lm2
  ml\kann\kad_avg1d(input_x input_kernel_size input_stride input_pad)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kautodiff.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-216)

  Источник: [kautodiff.h:169](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L169)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_0d27fe4c69897794).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_avg1d](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L169)

- [`ml\kad_ce_bin`](../../docs/core_catalog/bindings/ml.lm2#L1728)

  двоичная кросс-энтропия для (0,1)

  **Форма вызова [`kad_ce_bin`](../../docs/core_catalog/bindings/ml.lm2#L1728):**

  ```lm2
  ml\kann\kad_ce_bin(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [kautodiff.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-108) · [тело макроса: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

  Источник: [kautodiff.h:158](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L158)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_1f4d7d8662a7a2f8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_ce_bin](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L158)

- [`ml\kad_ce_bin_neg`](../../docs/core_catalog/bindings/ml.lm2#L1735)

  двоичная кросс-энтропия для (-1,1)

  **Форма вызова [`kad_ce_bin_neg`](../../docs/core_catalog/bindings/ml.lm2#L1735):**

  ```lm2
  ml\kann\kad_ce_bin_neg(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [kautodiff.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-109) · [тело макроса: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

  Источник: [kautodiff.h:159](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L159)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_d1db985db8c3b958).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_ce_bin_neg](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L159)

- [`ml\kad_ce_multi`](../../docs/core_catalog/bindings/ml.lm2#L1742)

  многоклассовая кросс-энтропия; x — предсказание, а y — истина

  **Форма вызова [`kad_ce_multi`](../../docs/core_catalog/bindings/ml.lm2#L1742):**

  ```lm2
  ml\kann\kad_ce_multi(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [kautodiff.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-107) · [тело макроса: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

  Источник: [kautodiff.h:157](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L157)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_a3b11324a4cc9e7e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_ce_multi](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L157)

- [`ml\kad_ce_multi_weighted`](../../docs/core_catalog/bindings/ml.lm2#L1627)

  **Форма вызова [`kad_ce_multi_weighted`](../../docs/core_catalog/bindings/ml.lm2#L1627):**

  ```lm2
  ml\kann\kad_ce_multi_weighted(input_pred input_truth input_weight)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kautodiff.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-125)

  Источник: [kautodiff.h:160](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L160)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_9d3550c78423a741).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_ce_multi_weighted](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L160)

- [`ml\kad_check_grad`](../../docs/core_catalog/bindings/ml.lm2#L818)

  **Форма вызова [`kad_check_grad`](../../docs/core_catalog/bindings/ml.lm2#L818):**

  ```lm2
  ml\kann\kad_check_grad(input_n input_a input_from)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kautodiff.c:2407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-2407)

  Источник: [kautodiff.h:224](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L224)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_aae615381212e700).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Метод обратного распространения ошибки](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D0%BE%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D0%BE%D0%B3%D0%BE_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%BE%D1%81%D1%82%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F_%D0%BE%D1%88%D0%B8%D0%B1%D0%BA%D0%B8) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_check_grad](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L224)

- [`ml\kad_clone`](../../docs/core_catalog/bindings/ml.lm2#L852)

  **Форма вызова [`kad_clone`](../../docs/core_catalog/bindings/ml.lm2#L852):**

  ```lm2
  ml\kann\kad_clone(input_n input_v input_batch_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kautodiff.c:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-698)

  Источник: [kautodiff.h:140](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_1c6ca95c37cb29f1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_clone](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L140)

- [`ml\kad_cmul`](../../docs/core_catalog/bindings/ml.lm2#L1749)

  f(x,y) = x * y^T (произведение матрицы по столбцу; т.е. y транспонируется)

  **Форма вызова [`kad_cmul`](../../docs/core_catalog/bindings/ml.lm2#L1749):**

  ```lm2
  ml\kann\kad_cmul(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [kautodiff.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-105) · [тело макроса: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

  Источник: [kautodiff.h:153](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L153)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_95a3f31afcb314b8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_cmul](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L153)

- [`ml\kad_compile`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_7e95130378a9b29c)

  альтернатива API выше

  **Форма вызова `kad_compile`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [kautodiff.c:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-481)

  Источник: [kautodiff.h:100](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_7e95130378a9b29c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_compile](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L100)

- [`ml\kad_compile_array`](../../docs/core_catalog/bindings/ml.lm2#L999)

  Скомпилировать/линеаризовать вычислительный граф

  **Результат:** список узлов размером *n_node

  **Форма вызова [`kad_compile_array`](../../docs/core_catalog/bindings/ml.lm2#L999):**

  ```lm2
  ml\kann\kad_compile_array(input_n_node input_n_roots input_roots)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kautodiff.c:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-432)

  Источник: [kautodiff.c:431](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.c#L431) · [kautodiff.h:89](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_edcf4e1e498559b6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_compile_array](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L98)

- [`ml\kad_const`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_146cd3b48f3751fd)

  константа; градиенты не рассчитываются; не развернутый

  **Форма вызова `kad_const`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [kautodiff.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-43)

  Источник: [kautodiff.h:144](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L144)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_146cd3b48f3751fd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_const](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L144)

- [`ml\kad_conv1d`](../../docs/core_catalog/bindings/ml.lm2#L1301)

  1D-свертка с перевернутым весом

  **Форма вызова [`kad_conv1d`](../../docs/core_catalog/bindings/ml.lm2#L1301):**

  ```lm2
  ml\kann\kad_conv1d(input_x input_w input_stride input_pad)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kautodiff.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-194)

  Источник: [kautodiff.h:167](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L167)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_7b3d5a05d701bded).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_conv1d](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L167)

- [`ml\kad_conv2d`](../../docs/core_catalog/bindings/ml.lm2#L1322)

  2D-свертка с перевернутой весовой матрицей

  **Форма вызова [`kad_conv2d`](../../docs/core_catalog/bindings/ml.lm2#L1322):**

  ```lm2
  ml\kann\kad_conv2d(input_x input_w input_r_stride input_c_stride input_r_pad input_c_pad)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kautodiff.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-163)

  Источник: [kautodiff.h:165](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L165)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_8a9b2a5916660091).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_conv2d](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L165)

- [`ml\kad_delete`](../../docs/core_catalog/bindings/ml.lm2#L746)

  освободить скомпилированный/линеаризованный график

  **Форма вызова [`kad_delete`](../../docs/core_catalog/bindings/ml.lm2#L746):**

  ```lm2
  ml\kann\kad_delete(input_n input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kautodiff.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-500)

  Источник: [kautodiff.c:496](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.c#L496) · [kautodiff.h:101](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_7acc2c90845727a8).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_delete](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L101)

- [`ml\kad_drand`](../../docs/core_catalog/bindings/ml.lm2#L1570)

  **Форма вызова [`kad_drand`](../../docs/core_catalog/bindings/ml.lm2#L1570):**

  ```lm2
  ml\kann\kad_drand(input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kautodiff.c:1036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-1036)

  Источник: [kautodiff.h:217](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_183edfa08931b8ec).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_drand](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L217)

- [`ml\kad_drand_normal`](../../docs/core_catalog/bindings/ml.lm2#L1575)

  **Форма вызова [`kad_drand_normal`](../../docs/core_catalog/bindings/ml.lm2#L1575):**

  ```lm2
  ml\kann\kad_drand_normal(input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kautodiff.c:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-1043)

  Источник: [kautodiff.h:218](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L218)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_8ed8aa4bf8d2484a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_drand_normal](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L218)

- [`ml\kad_dropout`](../../docs/core_catalog/bindings/ml.lm2#L1709)

  отсев со скоростью r

  **Форма вызова [`kad_dropout`](../../docs/core_catalog/bindings/ml.lm2#L1709):**

  ```lm2
  ml\kann\kad_dropout(input_x input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kautodiff.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-275)

  Источник: [kautodiff.c:273](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.c#L273) · [kautodiff.h:171](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L171)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_8e7c0206ace0253f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_dropout](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L171)

- [`ml\kad_eval_at`](../../docs/core_catalog/bindings/ml.lm2#L806)

  Вычислить значение в узле

  **Результат:** pointer на значение (указывающий на kad_node_t::x, поэтому не вызывайте для него free()!)

  **Форма вызова [`kad_eval_at`](../../docs/core_catalog/bindings/ml.lm2#L806):**

  ```lm2
  ml\kann\kad_eval_at(input_n input_a input_from)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kautodiff.c:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-564)

  Источник: [kautodiff.h:103](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L103) · [kautodiff.h:113](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_c064cb719c5aec17).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_eval_at](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L113)

- [`ml\kad_eval_marked`](../../docs/core_catalog/bindings/ml.lm2#L752)

  **Форма вызова [`kad_eval_marked`](../../docs/core_catalog/bindings/ml.lm2#L752):**

  ```lm2
  ml\kann\kad_eval_marked(input_n input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kautodiff.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-554)

  Источник: [kautodiff.h:115](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_537e70060657cbbf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_eval_marked](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L115)

- [`ml\kad_exp`](../../docs/core_catalog/bindings/ml.lm2#L1643)

  е(х) = ехр(х)

  **Форма вызова [`kad_exp`](../../docs/core_catalog/bindings/ml.lm2#L1643):**

  ```lm2
  ml\kann\kad_exp(input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [kautodiff.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-115) · [тело макроса: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

  Источник: [kautodiff.h:181](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L181)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_e09e074b7201c279).

  **По теме:** [DevDocs: exp (связанная операция C)](https://devdocs.io/c/numeric/math/exp) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_exp](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L181)

- [`ml\kad_feed`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_e4fc1ecd376b769e)

  ввод/вывод; градиенты не рассчитываются; развернутый

  **Форма вызова `kad_feed`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [kautodiff.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-51)

  Источник: [kautodiff.h:145](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_e4fc1ecd376b769e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_feed](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L145)

- [`ml\kad_grad`](../../docs/core_catalog/bindings/ml.lm2#L826)

  Вычислить градиент

  **Форма вызова [`kad_grad`](../../docs/core_catalog/bindings/ml.lm2#L826):**

  ```lm2
  ml\kann\kad_grad(input_n input_a input_from)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kautodiff.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-573)

  Источник: [kautodiff.h:118](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L118) · [kautodiff.h:125](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L125)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_bf54fd4d9e028445).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Метод обратного распространения ошибки](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D0%BE%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D0%BE%D0%B3%D0%BE_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%BE%D1%81%D1%82%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F_%D0%BE%D1%88%D0%B8%D0%B1%D0%BA%D0%B8) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_grad](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L125)

- [`ml\kad_len`](../../docs/core_catalog/bindings/ml.lm2#L1604)

  **Форма вызова [`kad_len`](../../docs/core_catalog/bindings/ml.lm2#L1604):**

  ```lm2
  ml\kann\kad_len(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [kautodiff.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-239)

  Источник: [kautodiff.h:239](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L239)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_7ad113e4ebee4519).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_len](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L239)

- [`ml\kad_load`](../../docs/core_catalog/bindings/ml.lm2#L923)

  **Форма вызова [`kad_load`](../../docs/core_catalog/bindings/ml.lm2#L923):**

  ```lm2
  ml\kann\kad_load(input_fp input__n_node)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kautodiff.c:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-654)

  Источник: [kautodiff.h:211](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L211)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_1e57c1dc4f7e1a5d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_load](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L211)

- [`ml\kad_log`](../../docs/core_catalog/bindings/ml.lm2#L1649)

  е (х) = журнал (х)

  **Форма вызова [`kad_log`](../../docs/core_catalog/bindings/ml.lm2#L1649):**

  ```lm2
  ml\kann\kad_log(input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [kautodiff.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-114) · [тело макроса: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

  Источник: [kautodiff.h:182](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L182)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_72358cb238599186).

  **По теме:** [DevDocs: log (связанная операция C)](https://devdocs.io/c/numeric/math/log) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_log](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L182)

- [`ml\kad_max1d`](../../docs/core_catalog/bindings/ml.lm2#L1204)

  Максимальный пул 1D

  **Форма вызова [`kad_max1d`](../../docs/core_catalog/bindings/ml.lm2#L1204):**

  ```lm2
  ml\kann\kad_max1d(input_x input_kernel_size input_stride input_pad)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kautodiff.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-205)

  Источник: [kautodiff.h:168](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L168)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_555b84f912adce3d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_max1d](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L168)

- [`ml\kad_max2d`](../../docs/core_catalog/bindings/ml.lm2#L1245)

  2D макс пулинг

  **Форма вызова [`kad_max2d`](../../docs/core_catalog/bindings/ml.lm2#L1245):**

  ```lm2
  ml\kann\kad_max2d(input_x input_kernel_h input_kernel_w input_r_stride input_c_stride input_r_pad input_c_pad)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kautodiff.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-174)

  Источник: [kautodiff.h:166](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L166)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_b7b6ab957e334eed).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_max2d](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L166)

- [`ml\kad_mse`](../../docs/core_catalog/bindings/ml.lm2#L1763)

  function потерь; выходной скаляр

  **Форма вызова [`kad_mse`](../../docs/core_catalog/bindings/ml.lm2#L1763):**

  ```lm2
  ml\kann\kad_mse(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [kautodiff.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-110) · [тело макроса: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

  Источник: [kautodiff.h:155](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L155) · [kautodiff.h:156](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L156)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_397d0229a9f7e297).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_mse](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L156)

- [`ml\kad_mul`](../../docs/core_catalog/bindings/ml.lm2#L1770)

  f(x,y) = x * y (обобщенное поэлементное произведение)

  **Форма вызова [`kad_mul`](../../docs/core_catalog/bindings/ml.lm2#L1770):**

  ```lm2
  ml\kann\kad_mul(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [kautodiff.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-104) · [тело макроса: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

  Источник: [kautodiff.h:150](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L150)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_ce1f500ab4ff820d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_mul](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L150)

- [`ml\kad_n_pivots`](../../docs/core_catalog/bindings/ml.lm2#L735)

  **Форма вызова [`kad_n_pivots`](../../docs/core_catalog/bindings/ml.lm2#L735):**

  ```lm2
  ml\kann\kad_n_pivots(input_n_v input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kautodiff.c:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-785)

  Источник: [kautodiff.h:138](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_b3accdba75eb3d12).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_n_pivots](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L138)

- [`ml\kad_print_graph`](../../docs/core_catalog/bindings/ml.lm2#L911)

  **Форма вызова [`kad_print_graph`](../../docs/core_catalog/bindings/ml.lm2#L911):**

  ```lm2
  ml\kann\kad_print_graph(input_fp input_n input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kautodiff.c:2369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-2369)

  Источник: [kautodiff.h:223](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L223)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_dccb406a03bf0fe2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_print_graph](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L223)

- [`ml\kad_rand`](../../docs/core_catalog/bindings/ml.lm2#L1584)

  **Форма вызова [`kad_rand`](../../docs/core_catalog/bindings/ml.lm2#L1584):**

  ```lm2
  ml\kann\kad_rand(input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kautodiff.c:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-1034)

  Источник: [kautodiff.h:216](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L216)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_54617fea29b749fb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_rand](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L216)

- [`ml\kad_relu`](../../docs/core_catalog/bindings/ml.lm2#L1655)

  f(x) = max{0,x} (поэлементный выпрямитель, он же ReLU)

  **Форма вызова [`kad_relu`](../../docs/core_catalog/bindings/ml.lm2#L1655):**

  ```lm2
  ml\kann\kad_relu(input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [kautodiff.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-120) · [тело макроса: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

  Источник: [kautodiff.h:178](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L178)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_e3ace1753ea180a3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Репозиторий: kann: kad_relu](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L178)

- [`ml\kad_reverse`](../../docs/core_catalog/bindings/ml.lm2#L1121)

  **Форма вызова [`kad_reverse`](../../docs/core_catalog/bindings/ml.lm2#L1121):**

  ```lm2
  ml\kann\kad_reverse(input_x input_axis)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kautodiff.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-346)

  Источник: [kautodiff.h:202](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L202)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_533806aa41edf27e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_reverse](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L202)

- [`ml\kad_rng`](../../docs/core_catalog/bindings/ml.lm2#L1552)

  генератор случайных чисел

  **Форма вызова [`kad_rng`](../../docs/core_catalog/bindings/ml.lm2#L1552):**

  ```lm2
  ml\kann\kad_rng()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [kautodiff.c:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-1025)

  Источник: [kautodiff.h:213](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L213) · [kautodiff.h:214](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L214)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_7ebca89b3babe0f7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_rng](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L214)

- [`ml\kad_sample_normal`](../../docs/core_catalog/bindings/ml.lm2#L1661)

  f(x) = x * r, где r взято из стандартного нормального распределения

  **Форма вызова [`kad_sample_normal`](../../docs/core_catalog/bindings/ml.lm2#L1661):**

  ```lm2
  ml\kann\kad_sample_normal(input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kautodiff.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-283)

  Источник: [kautodiff.h:172](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L172)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_b54805fbdc7aaa3a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_sample_normal](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L172)

- [`ml\kad_save`](../../docs/core_catalog/bindings/ml.lm2#L899)

  графический ввод/вывод

  **Форма вызова [`kad_save`](../../docs/core_catalog/bindings/ml.lm2#L899):**

  ```lm2
  ml\kann\kad_save(input_fp input_n_node input_node)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kautodiff.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-644)

  Источник: [kautodiff.h:209](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L209) · [kautodiff.h:210](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L210)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_8ca04975c53f90b0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_save](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L210)

- [`ml\kad_saxpy`](../../docs/core_catalog/bindings/ml.lm2#L677)

  **Форма вызова [`kad_saxpy`](../../docs/core_catalog/bindings/ml.lm2#L677):**

  ```lm2
  ml\kann\kad_saxpy(input_n input_a input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kautodiff.c:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-941)

  Источник: [kautodiff.h:219](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L219)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_f5acc2ba3448dc12).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_saxpy](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L219)

- [`ml\kad_select`](../../docs/core_catalog/bindings/ml.lm2#L866)

  f(x_1,...,x_n;i) = x_i (выберите пул; -1 для последнего)

  **Форма вызова [`kad_select`](../../docs/core_catalog/bindings/ml.lm2#L866):**

  ```lm2
  ml\kann\kad_select(input_n input_x input_which)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kautodiff.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-244)

  Источник: [kautodiff.h:191](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L191)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_9edc40f460c113ad).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_select](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L191)

- [`ml\kad_sigm`](../../docs/core_catalog/bindings/ml.lm2#L1667)

  f(x) = 1/(1+exp(-x)) (поэлементная сигмоида)

  **Форма вызова [`kad_sigm`](../../docs/core_catalog/bindings/ml.lm2#L1667):**

  ```lm2
  ml\kann\kad_sigm(input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [kautodiff.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-118) · [тело макроса: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

  Источник: [kautodiff.h:176](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L176)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_eef0bca8b0e898ae).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_sigm](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L176)

- [`ml\kad_sin`](../../docs/core_catalog/bindings/ml.lm2#L1673)

  е(х) = грех(х)

  **Форма вызова [`kad_sin`](../../docs/core_catalog/bindings/ml.lm2#L1673):**

  ```lm2
  ml\kann\kad_sin(input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [kautodiff.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-116) · [тело макроса: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

  Источник: [kautodiff.h:183](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L183)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_bd040247e2c7073a).

  **По теме:** [DevDocs: sin (связанная операция C)](https://devdocs.io/c/numeric/math/sin) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_sin](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L183)

- [`ml\kad_size_const`](../../docs/core_catalog/bindings/ml.lm2#L716)

  общий размер всех констант

  **Форма вызова [`kad_size_const`](../../docs/core_catalog/bindings/ml.lm2#L716):**

  ```lm2
  ml\kann\kad_size_const(input_n input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kautodiff.c:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-522)

  Источник: [kautodiff.h:207](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L207)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_487e691987a71e0b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_size_const](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L207)

- [`ml\kad_size_var`](../../docs/core_catalog/bindings/ml.lm2#L723)

  разные операции над скомпилированным графом

  **Форма вызова [`kad_size_var`](../../docs/core_catalog/bindings/ml.lm2#L723):**

  ```lm2
  ml\kann\kad_size_var(input_n input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kautodiff.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-513)

  Источник: [kautodiff.h:205](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L205) · [kautodiff.h:206](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L206)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_227a6b14a1d4413d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_size_var](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L206)

- [`ml\kad_square`](../../docs/core_catalog/bindings/ml.lm2#L1685)

  operator, принимающие один операнд

  **Форма вызова [`kad_square`](../../docs/core_catalog/bindings/ml.lm2#L1685):**

  ```lm2
  ml\kann\kad_square(input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [kautodiff.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-117) · [тело макроса: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

  Источник: [kautodiff.h:174](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L174) · [kautodiff.h:175](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_9124310967e14942).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_square](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L175)

- [`ml\kad_srand`](../../docs/core_catalog/bindings/ml.lm2#L946)

  **Форма вызова [`kad_srand`](../../docs/core_catalog/bindings/ml.lm2#L946):**

  ```lm2
  ml\kann\kad_srand(input_d input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kautodiff.c:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-1017)

  Источник: [kautodiff.h:215](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L215)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_851fa6042ed5b2f6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_srand](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L215)

- [`ml\kad_stack`](../../docs/core_catalog/bindings/ml.lm2#L790)

  f(x_1,...,x_n) = [x_1,...,x_n] (объединение stack)

  **Форма вызова [`kad_stack`](../../docs/core_catalog/bindings/ml.lm2#L790):**

  ```lm2
  ml\kann\kad_stack(input_n input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kautodiff.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-242)

  Источник: [kautodiff.h:190](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L190)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_d2bdf71a24b82150).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_stack](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L190)

- [`ml\kad_stdnorm`](../../docs/core_catalog/bindings/ml.lm2#L1691)

  нормализация слоев; применяется к последнему размеру

  **Форма вызова [`kad_stdnorm`](../../docs/core_catalog/bindings/ml.lm2#L1691):**

  ```lm2
  ml\kann\kad_stdnorm(input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [kautodiff.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-123) · [тело макроса: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

  Источник: [kautodiff.h:185](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L185)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_6b5aa5f227feafa6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_stdnorm](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L185)

- [`ml\kad_sub`](../../docs/core_catalog/bindings/ml.lm2#L1777)

  f(x,y) = x - y (обобщенное поэлементное вычитание)

  **Форма вызова [`kad_sub`](../../docs/core_catalog/bindings/ml.lm2#L1777):**

  ```lm2
  ml\kann\kad_sub(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [kautodiff.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-103) · [тело макроса: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

  Источник: [kautodiff.h:149](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L149)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_1bba56aa1b23597c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_sub](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L149)

- [`ml\kad_switch`](../../docs/core_catalog/bindings/ml.lm2#L764)

  вручную (в качестве гиперпараметра) выберите один вход, по умолчанию 0

  **Форма вызова [`kad_switch`](../../docs/core_catalog/bindings/ml.lm2#L764):**

  ```lm2
  ml\kann\kad_switch(input_n input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kautodiff.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-357)

  Источник: [kautodiff.h:203](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L203)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_d11d46cdc06bf60e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_switch](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L203)

- [`ml\kad_sync_dim`](../../docs/core_catalog/bindings/ml.lm2#L839)

  **Форма вызова [`kad_sync_dim`](../../docs/core_catalog/bindings/ml.lm2#L839):**

  ```lm2
  ml\kann\kad_sync_dim(input_n input_v input_batch_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kautodiff.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-401)

  Источник: [kautodiff.h:116](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_bbe56b2d98652970).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_sync_dim](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L116)

- [`ml\kad_tanh`](../../docs/core_catalog/bindings/ml.lm2#L1697)

  f(x) = (1-exp(-2x)) / (1+exp(-2x)) (поэлементный tanh)

  **Форма вызова [`kad_tanh`](../../docs/core_catalog/bindings/ml.lm2#L1697):**

  ```lm2
  ml\kann\kad_tanh(input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [kautodiff.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-119) · [тело макроса: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

  Источник: [kautodiff.h:177](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L177)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_93e5cb805bbdc6a6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_tanh](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L177)

- [`ml\kad_trap_fe`](../../docs/core_catalog/bindings/ml.lm2#L1560)

  процедуры отладки

  **Форма вызова [`kad_trap_fe`](../../docs/core_catalog/bindings/ml.lm2#L1560):**

  ```lm2
  ml\kann\kad_trap_fe()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [kautodiff.c:2362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-2362)

  Источник: [kautodiff.c:2358](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.c#L2358) · [kautodiff.h:221](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L221)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_19befc21ee3d9778).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_trap_fe](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L222)

- [`ml\kad_unroll`](../../docs/core_catalog/bindings/ml.lm2#L884)

  Разверните граф рекуррентных вычислений

  **Результат:** список узлов в развернутом графе

  **Форма вызова [`kad_unroll`](../../docs/core_catalog/bindings/ml.lm2#L884):**

  ```lm2
  ml\kann\kad_unroll(input_n_v input_v input_new_n input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kautodiff.c:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-793)

  Источник: [kautodiff.h:127](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L127) · [kautodiff.h:137](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L137)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_d66a0ee11268cb80).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_unroll](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L137)

- [`ml\kad_var`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_4955583869d30c7f)

  определить переменную, константу или канал (заполнитель в TensorFlow)

  **Форма вызова `kad_var`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [kautodiff.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-59)

  Источник: [kautodiff.h:142](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L142) · [kautodiff.h:143](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_4955583869d30c7f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_var](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L143)

<a id="example-capi_7ad113e4ebee4519"></a>
#### Шаблон вызова: `ml\kad_len`

Подсчёт шести элементов узла формы [2,3].

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @ml\kann\const_kad_node_t: p
        return: int
        run:
            return: ml\kad_len(p)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `p` | Live kad_node_t with n_d=2 and d[0]=2,d[1]=3, created through the admitted node API or a validated native fixture. |

Проверка ожидает нативный результат: `6`.

[Пример LMX](../../docs/core_catalog/bindings/kann_kann.help.lm2#L50) · [Проверка LMX](../../docs/core_catalog/bindings/kann_kann.help.lm2#L63)

Статус исполнения проверок: `NOT_RUN`.

<a id="family-nn-shape-3"></a>
### Преобразования формы

| Аргументы | Назначение и использование |
| --- | --- |
| `x`, `p` | Входной узел или массив узлов объединения. |
| `axis`, `start`, `end` | Выбранная ось и границы вырезаемого фрагмента. |
| `n`, `n_d`, `d` | Число узлов/осей и массив размеров новой формы. |

- [`ml\kad_concat`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_e381295b3ef30304)

  объединить по оси-го измерения

  **Форма вызова `kad_concat`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [kautodiff.c:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-319)

  Источник: [kautodiff.h:199](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L199)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_e381295b3ef30304).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_concat](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L199)

- [`ml\kad_concat_array`](../../docs/core_catalog/bindings/ml.lm2#L692)

  версия array concat

  **Форма вызова [`kad_concat_array`](../../docs/core_catalog/bindings/ml.lm2#L692):**

  ```lm2
  ml\kann\kad_concat_array(input_axis input_n input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kautodiff.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-306)

  Источник: [kautodiff.h:200](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L200)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_4f0228f3ef56b3f1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_concat_array](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L200)

- [`ml\kad_reshape`](../../docs/core_catalog/bindings/ml.lm2#L1284)

  изменить форму; поведение аналогично функции reshape() TensorFlow

  **Форма вызова [`kad_reshape`](../../docs/core_catalog/bindings/ml.lm2#L1284):**

  ```lm2
  ml\kann\kad_reshape(input_x input_n_d input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kautodiff.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-333)

  Источник: [kautodiff.h:201](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L201)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_4073921fff24b830).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_reshape](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L201)

- [`ml\kad_slice`](../../docs/core_catalog/bindings/ml.lm2#L1179)

  специальные operator

  **Форма вызова [`kad_slice`](../../docs/core_catalog/bindings/ml.lm2#L1179):**

  ```lm2
  ml\kann\kad_slice(input_x input_axis input_start input_end)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kautodiff.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-293)

  Источник: [kautodiff.c:291](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.c#L291) · [kautodiff.h:197](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L197)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_dd6ecbf6637bcea5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_slice](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L198)

<a id="family-nn-matrix"></a>
### Матричные произведения

**Аргументы:** `x`, `y` — Два узла матриц; внутренняя размерность произведения должна совпадать, результатом становится новый узел графа.

- [`ml\kad_matmul`](../../docs/core_catalog/bindings/ml.lm2#L1756)

  f(x,y) = x * y (общее матричное произведение)

  **Форма вызова [`kad_matmul`](../../docs/core_catalog/bindings/ml.lm2#L1756):**

  ```lm2
  ml\kann\kad_matmul(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [kautodiff.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-106) · [тело макроса: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

  Источник: [kautodiff.h:152](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L152)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_16dff0fed62da5a2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_matmul](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L152)

<a id="family-nn-reduce"></a>
### Сведение по осям

| Аргументы | Назначение и использование |
| --- | --- |
| `x`, `axis` | Входной узел и ось, по которой вычисляется сумма или среднее. |
| `n` | Для `kad_max` — число узлов в массиве `x`, среди которых выбирается максимум. |

- [`ml\kad_max`](../../docs/core_catalog/bindings/ml.lm2#L783)

  f(x_1,...,x_n) = max{x_1,...,x_n} (максимальное объединение)

  **Форма вызова [`kad_max`](../../docs/core_catalog/bindings/ml.lm2#L783):**

  ```lm2
  ml\kann\kad_max(input_n input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kautodiff.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-241)

  Источник: [kautodiff.h:189](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L189)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_817b4b6b9a439cb7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_max](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L189)

- [`ml\kad_reduce_mean`](../../docs/core_catalog/bindings/ml.lm2#L1108)

  tf.reduce_mean(x, ось)

  **Форма вызова [`kad_reduce_mean`](../../docs/core_catalog/bindings/ml.lm2#L1108):**

  ```lm2
  ml\kann\kad_reduce_mean(input_x input_axis)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kautodiff.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-271)

  Источник: [kautodiff.h:195](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L195)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_b47aaf864360e49c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_reduce_mean](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L195)

- [`ml\kad_reduce_sum`](../../docs/core_catalog/bindings/ml.lm2#L1115)

  уменьшение размеров

  **Форма вызова [`kad_reduce_sum`](../../docs/core_catalog/bindings/ml.lm2#L1115):**

  ```lm2
  ml\kann\kad_reduce_sum(input_x input_axis)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kautodiff.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-270)

  Источник: [kautodiff.h:193](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L193) · [kautodiff.h:194](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L194)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_5fdf576e49f0284d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_reduce_sum](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L194)

<a id="family-nn-normalize-2"></a>
### Нормализация

**Аргументы:** `x` — Входной узел softmax; нормализация идёт по последнему измерению его формы.

- [`ml\kad_softmax`](../../docs/core_catalog/bindings/ml.lm2#L1679)

  f_i(x_1,...,x_n) = exp(x_i) / \sum_j exp(x_j) (softmax: tf.nn.softmax(x,dim=-1))

  **Форма вызова [`kad_softmax`](../../docs/core_catalog/bindings/ml.lm2#L1679):**

  ```lm2
  ml\kann\kad_softmax(input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [kautodiff.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-122) · [тело макроса: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

  Источник: [kautodiff.h:179](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L179)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_fb101f6e5bfe5032).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Многопеременная логистическая функция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%BF%D0%B5%D1%80%D0%B5%D0%BC%D0%B5%D0%BD%D0%BD%D0%B0%D1%8F_%D0%BB%D0%BE%D0%B3%D0%B8%D1%81%D1%82%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kad_softmax](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kautodiff.h#L179)

<a id="family-nn-pointwise-6"></a>
### Поэлементные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `cost_label`, `cal_grad` | Сеть, метка узла ошибки и признак одновременного вычисления градиентов. |
| `x`, `y`, `n` | Массивы входов/целевых выходов из n примеров для оценки ошибки сети. |
| `g`, `thres` | Массив из n градиентов и порог ограничения их нормы. |

- [`ml\kann_cost`](../../docs/core_catalog/bindings/ml.lm2#L1416)

  Рассчитайте стоимость и, при необходимости, градиенты

  **Результат:** стоимость

  **Форма вызова [`kann_cost`](../../docs/core_catalog/bindings/ml.lm2#L1416):**

  ```lm2
  ml\kann\kann_cost(input_a input_cost_label input_cal_grad)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [kann.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-375) · [kann.c:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-467)

  Источник: [kann.h:124](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L124) · [kann.h:133](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_1fe190d17f88d382).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_cost](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L133)

- [`ml\kann_cost_fnn1`](../../docs/core_catalog/bindings/ml.lm2#L1458)

  **Форма вызова [`kann_cost_fnn1`](../../docs/core_catalog/bindings/ml.lm2#L1458):**

  ```lm2
  ml\kann\kann_cost_fnn1(input_a input_n input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann.c:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-949)

  Источник: [kann.h:235](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L235)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_bff9290feda377d8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_cost_fnn1](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L235)

- [`ml\kann_grad_clip`](../../docs/core_catalog/bindings/ml.lm2#L640)

  **Форма вызова [`kann_grad_clip`](../../docs/core_catalog/bindings/ml.lm2#L640):**

  ```lm2
  ml\kann\kann_grad_clip(input_thres input_n input_g)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann.c:837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-837)

  Источник: [kann.h:204](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L204) · [kann.c:837](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kann/kann.c#L837)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_bbe4ad8e3bc846f9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Метод обратного распространения ошибки](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D0%BE%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D0%BE%D0%B3%D0%BE_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%BE%D1%81%D1%82%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F_%D0%BE%D1%88%D0%B8%D0%B1%D0%BA%D0%B8) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_grad_clip](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L204)

<a id="family-layer-3"></a>
### Слои и выполнение модели

**Аргументы:** `t`, `n_out`, `cost_type` — Входной узел выходного слоя, число выходов и вид функции ошибки.

- [`ml\kann_layer_cost`](../../docs/core_catalog/bindings/ml.lm2#L1162)

  **Форма вызова [`kann_layer_cost`](../../docs/core_catalog/bindings/ml.lm2#L1162):**

  ```lm2
  ml\kann\kann_layer_cost(input_t input_n_out input_cost_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-763)

  Источник: [kann.h:216](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L216)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_b375eb2557b3da84).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_layer_cost](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L216)

<a id="purpose-utilities"></a>
## Параметры и служебные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `ann`, `config` | Сеть или её конфигурация для настройки и запросов свойств. |
| `ext_flag`, `ext_label` | Флаги роли и метка внешнего узла для поиска входов/выходов графа. |
| `src`, `des`, `size`, `base` | Источник/назначение и размер копируемой памяти; `base` — основа области размещения. |
| `n_threads`, `max_batch_size` | Число потоков исполнения и максимальный batch. |
| `h0`, `h`, `decay`, `g` | Предыдущее состояние/накопитель, коэффициент затухания и градиенты в обучающих вспомогательных операциях. |

- [`ml\UpSample`](../../docs/core_catalog/bindings/ml.lm2#L6242)

  отступы, обрезка, повышение разрешения

  **Форма вызова [`UpSample`](../../docs/core_catalog/bindings/ml.lm2#L6242):**

  ```lm2
  ml\nnom\UpSample(input_kernel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_upsample.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_upsample.c&lang=ru#line-31)

  Источник: [nnom_upsample.c:30](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_upsample.c#L30) · [nnom_layers.h:85](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_26eaaf041b5be505).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\genann_randomize`](../../docs/core_catalog/bindings/ml.lm2#L431)

  Устанавливает веса случайным образом. Вызывается init.

  **Форма вызова [`genann_randomize`](../../docs/core_catalog/bindings/ml.lm2#L431):**

  ```lm2
  ml\genann\genann_randomize(input_ann)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [genann.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-197)

  Источник: [genann.h:79](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L79) · [genann.h:80](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_2b9e20c496f495a8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: genann: genann_randomize](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L80)

- [`ml\kann_RMSprop`](../../docs/core_catalog/bindings/ml.lm2#L662)

  Обновление RMSprop

  **Форма вызова [`kann_RMSprop`](../../docs/core_catalog/bindings/ml.lm2#L662):**

  ```lm2
  ml\kann\kann_RMSprop(input_n input_h0 input_h input_decay input_g input_t input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [kann.c:802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-802) · [kann.c:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-826)

  Источник: [kann.c:795](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.c#L795) · [kann.h:190](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L190)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_08c8ddbefc4d01b5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_RMSprop](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L201)

- [`ml\kann_apply1`](../../docs/core_catalog/bindings/ml.lm2#L1470)

  **Форма вызова [`kann_apply1`](../../docs/core_catalog/bindings/ml.lm2#L1470):**

  ```lm2
  ml\kann\kann_apply1(input_a input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann.c:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-989)

  Источник: [kann.h:237](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L237)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_b195ba9b508e75b0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_apply1](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L237)

- [`ml\kann_apply1_to`](../../docs/core_catalog/bindings/ml.lm2#L1486)

  **Форма вызова [`kann_apply1_to`](../../docs/core_catalog/bindings/ml.lm2#L1486):**

  ```lm2
  ml\kann\kann_apply1_to(input_a input_x input_ext_flag input_ext_label)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann.c:978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-978)

  Источник: [kann.h:236](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L236)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_e213f6a3d82e06a9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_apply1_to](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L236)

- [`ml\kann_class_error`](../../docs/core_catalog/bindings/ml.lm2#L958)

  **Форма вызова [`kann_class_error`](../../docs/core_catalog/bindings/ml.lm2#L958):**

  ```lm2
  ml\kann\kann_class_error(input_ann input_base)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [kann.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-442) · [kann.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-469)

  Источник: [kann.h:137](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L137)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_20ff420784bebd54).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_class_error](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L137)

- [`ml\kann_feed_dim`](../../docs/core_catalog/bindings/ml.lm2#L974)

  Получите размер узла подачи, предполагая размер мини-пакета 1.

  **Результат:** размер>=0; -1 если не найден; -2, если обнаружено несколько

  **Форма вызова [`kann_feed_dim`](../../docs/core_catalog/bindings/ml.lm2#L974):**

  ```lm2
  ml\kann\kann_feed_dim(input_a input_ext_flag input_ext_label)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-172)

  Источник: [kann.h:162](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L162) · [kann.h:171](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L171)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_52b5d97be6564da2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_feed_dim](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L171)

- [`ml\kann_find`](../../docs/core_catalog/bindings/ml.lm2#L983)

  Найти узел

  **Результат:** >=0, если найден; -1, если не найден; -2, если обнаружено несколько

  **Форма вызова [`kann_find`](../../docs/core_catalog/bindings/ml.lm2#L983):**

  ```lm2
  ml\kann\kann_find(input_a input_ext_flag input_ext_label)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-153)

  Источник: [kann.h:151](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L151) · [kann.h:160](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L160)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_983d53368a84e5ba).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_find](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L160)

- [`ml\kann_mt`](../../docs/core_catalog/bindings/ml.lm2#L1442)

  Включить/отключить многопоточность (требуется pthread)

  **Форма вызова [`kann_mt`](../../docs/core_catalog/bindings/ml.lm2#L1442):**

  ```lm2
  ml\kann\kann_mt(input_ann input_n_threads input_max_batch_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [kann.c:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-319) · [kann.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-466)

  Источник: [kann.h:99](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L99) · [kann.h:110](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_1745e1d1b7d64741).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_mt](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L110)

- [`ml\kann_shuffle`](../../docs/core_catalog/bindings/ml.lm2#L703)

  **Форма вызова [`kann_shuffle`](../../docs/core_catalog/bindings/ml.lm2#L703):**

  ```lm2
  ml\kann\kann_shuffle(input_n input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann.c:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-785)

  Источник: [kann.h:203](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L203)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_3889aab2e4cf754a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_shuffle](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L203)

- [`ml\kann_switch`](../../docs/core_catalog/bindings/ml.lm2#L1400)

  Переключение между сетями обучения и прогнозирования (эффективно только при наличии узлов переключения)

  **Форма вызова [`kann_switch`](../../docs/core_catalog/bindings/ml.lm2#L1400):**

  ```lm2
  ml\kann\kann_switch(input_a input_is_train)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [kann.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-454) · [kann.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-470)

  Источник: [kann.h:182](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L182) · [kann.h:188](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L188)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_13efd091c3c24235).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_switch](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L188)

- [`ml\kann_unroll`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_2d2a5a75d2d58227)

  Разверните RNN

  **Результат:** развернутая сеть или NULL, если сеть не RNN

  **Форма вызова `kann_unroll`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [kann.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-113)

  Источник: [kann.h:84](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L84) · [kann.h:92](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_2d2a5a75d2d58227).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_unroll](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L92)

- [`ml\kann_unroll_array`](../../docs/core_catalog/bindings/ml.lm2#L1498)

  **Форма вызова [`kann_unroll_array`](../../docs/core_catalog/bindings/ml.lm2#L1498):**

  ```lm2
  ml\kann\kann_unroll_array(input_a input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kann.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-104)

  Источник: [kann.h:94](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L94)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_80de6ae90386b4fc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: kann: kann_unroll_array](https://github.com/attractivechaos/kann/blob/e260712e414e1fae5f57a2da6178b7a8af6bf0af/kann.h#L94)

- [`ml\local_q15_to_q7`](../../docs/core_catalog/bindings/ml.lm2#L5112)

  q15 сдвигается на q7

  **Форма вызова [`local_q15_to_q7`](../../docs/core_catalog/bindings/ml.lm2#L5112):**

  ```lm2
  ml\nnom\local_q15_to_q7(input_src input_des input_shift input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local.c:1680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1680)

  Источник: [nnom_local.c:1679](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local.c#L1679) · [nnom_local.h:883](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L883)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_af565c87001dd118).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_q15_to_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L884)

- [`ml\local_q7_to_q15`](../../docs/core_catalog/bindings/ml.lm2#L5604)

  **Форма вызова [`local_q7_to_q15`](../../docs/core_catalog/bindings/ml.lm2#L5604):**

  ```lm2
  ml\nnom\local_q7_to_q15(input_src input_des input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local.c:1659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1659)

  Источник: [nnom_local.h:881](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L881)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_909686fa87dd70c8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_q7_to_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L881)

- [`ml\local_q7_to_q15_no_shift`](../../docs/core_catalog/bindings/ml.lm2#L5612)

  Конвертировать Q7 в Q15

  **Форма вызова [`local_q7_to_q15_no_shift`](../../docs/core_catalog/bindings/ml.lm2#L5612):**

  ```lm2
  ml\nnom\local_q7_to_q15_no_shift(input_src input_des input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_local.c:1639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1639)

  Источник: [nnom_local.h:879](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L879) · [nnom_local.h:880](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L880)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_6a90022faed36907).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: local_q7_to_q15_no_shift](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L880)

- [`ml\nnom_alignto`](../../docs/core_catalog/bindings/ml.lm2#L6125)

  утилиты

  **Форма вызова [`nnom_alignto`](../../docs/core_catalog/bindings/ml.lm2#L6125):**

  ```lm2
  ml\nnom\nnom_alignto(input_value input_alignment)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-90)

  Источник: [nnom.h:379](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L379) · [nnom.h:380](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L380)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b0bda159d97e663a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: nnom_alignto](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L380)

- [`ml\nnom_hook_length`](../../docs/core_catalog/bindings/ml.lm2#L6774)

  вернуть длину списков крючков

  **Форма вызова [`nnom_hook_length`](../../docs/core_catalog/bindings/ml.lm2#L6774):**

  ```lm2
  ml\nnom\nnom_hook_length(input_hook)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom.c:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-471)

  Источник: [nnom.c:470](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom.c#L470) · [nnom.h:382](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L382)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_eccb218bda9e84a6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: nnom_hook_length](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L382)

- [`ml\nnom_io_length`](../../docs/core_catalog/bindings/ml.lm2#L6785)

  вернуть длину списков ввода-вывода

  **Форма вызова [`nnom_io_length`](../../docs/core_catalog/bindings/ml.lm2#L6785):**

  ```lm2
  ml\nnom\nnom_io_length(input_io)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-457)

  Источник: [nnom.c:456](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom.c#L456) · [nnom.h:381](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L381)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_7a49946b58b65c95).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: nnom_io_length](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L381)

- [`ml\nnom_set_static_buf`](../../docs/core_catalog/bindings/ml.lm2#L4616)

  локальные статические function, когда libc недоступна

  **Форма вызова [`nnom_set_static_buf`](../../docs/core_catalog/bindings/ml.lm2#L4616):**

  ```lm2
  ml\nnom\nnom_set_static_buf(input_buf input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-30)

  Источник: [nnom.h:333](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L333) · [nnom.h:335](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L335)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_6f2c772ed5a15183).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom: nnom_set_static_buf](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L335)

- [`ml\simple_cell_build`](../../docs/core_catalog/bindings/ml.lm2#L7174)

  buffer состояния и форма вычислительного buffer ячейки

  **Форма вызова [`simple_cell_build`](../../docs/core_catalog/bindings/ml.lm2#L7174):**

  ```lm2
  ml\nnom\simple_cell_build(input_cell)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_simple_cell.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=ru#line-63)

  Источник: [nnom_simple_cell.c:62](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_simple_cell.c#L62) · [nnom_simple_cell.h:78](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_simple_cell.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_7fcc9a41c9868f98).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\simple_cell_s`](../../docs/core_catalog/bindings/ml.lm2#L6699)

  Ячейки RNN Форма ввода RNN: (пакет, метка времени, объект), где пакет всегда имеет вид 1.

  **Форма вызова [`simple_cell_s`](../../docs/core_catalog/bindings/ml.lm2#L6699):**

  ```lm2
  ml\nnom\simple_cell_s(input_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_simple_cell.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=ru#line-30)

  Источник: [nnom_simple_cell.c:27](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_simple_cell.c#L27) · [nnom_simple_cell.h:71](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_simple_cell.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_a159e879889e6ce9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\upsample_build`](../../docs/core_catalog/bindings/ml.lm2#L7027)

  method

  **Форма вызова [`upsample_build`](../../docs/core_catalog/bindings/ml.lm2#L7027):**

  ```lm2
  ml\nnom\upsample_build(input_layer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_upsample.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_upsample.c&lang=ru#line-64)

  Источник: [nnom_upsample.h:46](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_upsample.h#L46) · [nnom_upsample.h:47](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_upsample.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_1046bf3cd132517e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\upsample_s`](../../docs/core_catalog/bindings/ml.lm2#L6721)

  API

  **Форма вызова [`upsample_s`](../../docs/core_catalog/bindings/ml.lm2#L6721):**

  ```lm2
  ml\nnom\upsample_s(input_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [nnom_upsample.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_upsample.c&lang=ru#line-22)

  Источник: [nnom_upsample.h:42](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_upsample.h#L42) · [nnom_upsample.h:43](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_upsample.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_c07555b84e2f3e15).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\xtbuild`](../../docs/core_catalog/bindings/ml.lm2#L7720)

  **Форма вызова [`xtbuild`](../../docs/core_catalog/bindings/ml.lm2#L7720):**

  ```lm2
  ml\tinn\xtbuild(input_nips input_nhid input_nops)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [Tinn.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=ru#line-112)

  Источник: [Tinn.h:32](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_tinn.ru.md#method-capi_dc5efa89fe030619).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: tinn: xtbuild](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L32)

- [`ml\xtprint`](../../docs/core_catalog/bindings/ml.lm2#L7771)

  Печатает array чисел с плавающей запятой. Полезно для печати прогнозов.

  **Форма вызова [`xtprint`](../../docs/core_catalog/bindings/ml.lm2#L7771):**

  ```lm2
  ml\tinn\xtprint(input_arr input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [Tinn.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=ru#line-170)

  Источник: [Tinn.c:169](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.c#L169) · [Tinn.h:40](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_tinn.ru.md#method-capi_6e5e534ece637e10).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: tinn: xtprint](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L40)

[Все группы операторов](../operators.ru.md)
