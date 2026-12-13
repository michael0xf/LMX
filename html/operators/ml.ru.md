# Машинное обучение

Машинное обучение — библиотеки Genann, KANN, Neural Network (afan0918), NNoM и Tinn.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `ml`.

Работа с моделью состоит из подготовки данных и структуры сети, прямого вычисления, а при обучении — вычисления ошибки и обновления параметров. Формы тензоров, типы значений и память промежуточных результатов задаются конкретной моделью.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Genann | [Справка](../../docs/core_catalog/bindings/genann_genann.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/genann_genann.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/ml.lm2#L275) | genann реализует небольшие полносвязные нейронные сети с выбираемыми функциями активации. |
| KANN | [Справка](../../docs/core_catalog/bindings/kann_kann.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/kann_kann.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/ml.lm2#L457) | Построение вычислительных графов нейронных сетей и автоматического дифференцирования с явными размерностями узлов. |
| Neural Network (afan0918) | [Справка](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/ml.lm2#L10) | Построение и обучение полносвязных нейронных сетей. |
| Tinn | [Справка](../../docs/core_catalog/bindings/micro_mlp_tinn.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/micro_mlp_tinn.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/ml.lm2#L7680) | Обучение сети с одним скрытым слоем. |
| NNoM | [Справка](../../docs/core_catalog/bindings/nnom_nnom.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/ml.lm2#L3973) | Компактное исполнение нейронных сетей для встраиваемых систем. |

<a id="adapter-examples"></a>
## Примеры адаптеров на LMX

### Линейная активация через именованную сигнатуру

Функция активации преобразует вход нейрона в выход. В Genann линейная функция сохраняет значение. Вызовем её через имя `linear`, связанное с конкретной сигнатурой, то есть с типами аргументов и результата.

```lm2
GenannLinearExample:
    @ml\genann\const_genann: ann
    double: a
    return: double
    run:
        @C99Signatures_genann_genann\Facades\genann_act_linear: linear ml\genann\genann_act_linear
        return: linear(ann := ann, a := a)
```

Для входа `a` со значением 3,25 получим 3,25. Знак `@` у `ann` означает, что метод получает указатель на существующую сеть. Объявления для примера находятся в `bindings/ml.lm2` и `signatures/components/genann_genann.lmx`.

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

- [`ml\chw2hwc_q7`](../../docs/core_catalog/bindings/ml.lm2#L4303)

  (устарело) изменить format с CHW на HWC форму данных, входные данные, выходные данные

  **Форма вызова [`chw2hwc_q7`](../../docs/core_catalog/bindings/ml.lm2#L4303):**

  ```lm2
  ml\nnom\chw2hwc_q7(input_shape input_p_in input_p_out)
  ```

  **Реализация C:** [nnom_tensor.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-228)

  Источник: [nnom_tensor.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-225) · [nnom_tensor.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=ru#line-48) · [Адаптер LMX: ml.lm2:4294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4294)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_53abb74e81bf1a55).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\genann_copy`](../../docs/core_catalog/bindings/ml.lm2#L430)

  Возвращает новую копию an.

  **Форма вызова [`genann_copy`](../../docs/core_catalog/bindings/ml.lm2#L430):**

  ```lm2
  ml\genann\genann_copy(input_ann)
  ```

  **Реализация C:** [genann.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-181)

  Источник: [genann.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-82) · [Адаптер LMX: ml.lm2:424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-424) · [genann.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-83) · [Адаптер LMX: ml.lm2:424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-424)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_2abeb2ab6b304ac7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: genann.h:83 (genann: genann_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-83) · [Адаптер LMX: ml.lm2:424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-424)

  <a id="scenario-genann-independent-copy"></a>
  **Независимая копия нейросети**

  Сеть без скрытых слоёв вычисляет y=2x+1: зададим линейную активацию, входной вес 2 и вес смещения −1, поскольку genann умножает его на −1. Скопируем сеть, а у копии заменим входной вес на 3. Проверим обе на x=3.

  ```lm3
  include: "../bindings/ml.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/genann.lm2"

  GenannIndependentCopy:
      return: int
      run:
          @ml\genann\genann: original := ml\genann_init(1 0 0 1)
          Standard\assert(original != 0)
          GenannNative\useLinearOutput(original)
          original\weight[0] := -1.0
          original\weight[1] := 2.0
          @ml\genann\genann: copied := ml\genann_copy(original)
          Standard\assert(copied != 0)
          Standard\assert(copied\weight != original\weight)
          copied\weight[1] := 3.0
          [1]double: input := [3.0]
          const: @double: originalResult := ml\genann_run(original @input[0])
          double: first := originalResult[0]
          const: @double: copiedResult := ml\genann_run(copied @input[0])
          double: second := copiedResult[0]
          Standard\assert(first = 7.0)
          Standard\assert(second = 10.0)
          Standard\assert(original\weight[1] = 2.0)
          ml\genann_free(copied)
          ml\genann_free(original)
          Standard\puts("original = 7; independent copy = 10")
          return: 0
  ```

  Исходная сеть возвращает 7, копия — 10. Изменение копии не затрагивает веса оригинала; обе сети освобождаются по отдельности.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fgenann-independent-copy.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fgenann-independent-copy.lm3&lang=ru&ref=main#line-1)

- [`ml\genann_init`](../../docs/core_catalog/bindings/ml.lm2#L300)

  Создает и возвращает новую запись.

  **Форма вызова [`genann_init`](../../docs/core_catalog/bindings/ml.lm2#L300):**

  ```lm2
  ml\genann\genann_init(input_inputs input_hidden_layers input_hidden input_outputs)
  ```

  **Реализация C:** [genann.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-104)

  Источник: [genann.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-73) · [Адаптер LMX: ml.lm2:288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-288) · [genann.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-74) · [Адаптер LMX: ml.lm2:288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-288)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_43af6dcbdac5233e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: genann.h:74 (genann: genann_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-74) · [Адаптер LMX: ml.lm2:288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-288)

- [`ml\hwc2chw_q7`](../../docs/core_catalog/bindings/ml.lm2#L4311)

  устарел.

  **Форма вызова [`hwc2chw_q7`](../../docs/core_catalog/bindings/ml.lm2#L4311):**

  ```lm2
  ml\nnom\hwc2chw_q7(input_shape input_p_in input_p_out)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  (устарело в версии tensor_hwc2chw) изменить format с CHW на HWC форму данных, входные данные, выходные данные

  </details>

  **Реализация C:** [nnom_tensor.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-210)

  Источник: [nnom_tensor.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-207) · [nnom_tensor.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=ru#line-46) · [Адаптер LMX: ml.lm2:4294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4294)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_2509e8fcef52db6d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\kann_clone`](../../docs/core_catalog/bindings/ml.lm2#L1375)

  **Форма вызова [`kann_clone`](../../docs/core_catalog/bindings/ml.lm2#L1375):**

  ```lm2
  ml\kann\kann_clone(input_a input_batch_size)
  ```

  **Реализация C:** [kann.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-94)

  Источник: [kann.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-95) · [Адаптер LMX: ml.lm2:1367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1367)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_8fb2804d47c5dcac).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:95 (kann: kann_clone)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-95) · [Адаптер LMX: ml.lm2:1367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1367)

- [`ml\kann_copy_mt`](../../docs/core_catalog/bindings/ml.lm2#L1415)

  Скопируйте внутренние значения обратно в узел

  **Форма вызова [`kann_copy_mt`](../../docs/core_catalog/bindings/ml.lm2#L1415):**

  ```lm2
  ml\kann\kann_copy_mt(input_a input_mbs input_i)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В многопоточном режиме значения узлов сохраняются в kann_t::mt, но не в каждом узле. Эта function копирует значения обратно в указанный узел.

  </details>

  **Реализация C:** [kann.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-409)

  Источник: [kann.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-139) · [Адаптер LMX: ml.lm2:1406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1406) · [kann.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-149) · [Адаптер LMX: ml.lm2:1406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1406)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_82c432d9de452161).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:149 (kann: kann_copy_mt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-149) · [Адаптер LMX: ml.lm2:1406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1406)

- [`ml\kann_feed_bind`](../../docs/core_catalog/bindings/ml.lm2#L1516)

  Привязка array float к узлам подачи

  **Результат:** количество совпадающих узлов подачи

  **Форма вызова [`kann_feed_bind`](../../docs/core_catalog/bindings/ml.lm2#L1516):**

  ```lm2
  ml\kann\kann_feed_bind(input_a input_ext_flag input_ext_label input_x)
  ```

  **Реализация C:** [kann.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-162)

  Источник: [kann.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-112) · [Адаптер LMX: ml.lm2:1503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1503) · [kann.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-122) · [Адаптер LMX: ml.lm2:1503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1503)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_643c4425eaf59884).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:122 (kann: kann_feed_bind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-122) · [Адаптер LMX: ml.lm2:1503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1503)

- [`ml\kann_new`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_bc4f64cd69969f61)

  Создайте сеть из вычислительного графа

  **Результат:** сеть в случае успеха или NULL в противном случае

  **Форма вызова `kann_new`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Сеть должна иметь хотя бы один скалярный узел стоимости (т. е. чей n_d==0). It может опционально содержать другие узлы стоимости или выходные узлы, не ведущие к основному узлу стоимости.

  ... другие узлы (type kad_node_t*) без предшественников

  </details>

  **Реализация C:** [kann.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-59)

  Источник: [kann.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-69) · [Описание LMX: kann_kann.lmx:165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-165) · [kann.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-82) · [Описание LMX: kann_kann.lmx:165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-165)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_bc4f64cd69969f61).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:82 (kann: kann_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-82) · [Описание LMX: kann_kann.lmx:165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-165)

- [`ml\kann_new_bias`](../../docs/core_catalog/bindings/ml.lm2#L533)

  **Форма вызова [`kann_new_bias`](../../docs/core_catalog/bindings/ml.lm2#L533):**

  ```lm2
  ml\kann\kann_new_bias(input_n)
  ```

  **Реализация C:** [kann.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-671)

  Источник: [kann.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-221) · [Адаптер LMX: ml.lm2:528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-528)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_7c10c6d99eb153dc).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:221 (kann: kann_new_bias)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-221) · [Адаптер LMX: ml.lm2:528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-528)

- [`ml\kann_new_leaf`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_8698b6649c673b7d)

  flag может быть KAD_CONST или KAD_VAR

  **Форма вызова `kann_new_leaf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [kann.c:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-660)

  Источник: [kann.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-218) · [Описание LMX: kann_kann.lmx:167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-167)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_8698b6649c673b7d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:218 (kann: kann_new_leaf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-218) · [Описание LMX: kann_kann.lmx:167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-167)

- [`ml\kann_new_leaf2`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_bd684aa8ac206336)

  **Форма вызова `kann_new_leaf2`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [kann.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-560)

  Источник: [kann.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-225) · [Описание LMX: kann_kann.lmx:168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-168)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_bd684aa8ac206336).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:225 (kann: kann_new_leaf2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-225) · [Описание LMX: kann_kann.lmx:168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-168)

- [`ml\kann_new_scalar`](../../docs/core_catalog/bindings/ml.lm2#L1528)

  **Форма вызова [`kann_new_scalar`](../../docs/core_catalog/bindings/ml.lm2#L1528):**

  ```lm2
  ml\kann\kann_new_scalar(input_flag input_x)
  ```

  **Реализация C:** [kann.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-668)

  Источник: [kann.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-219) · [Адаптер LMX: ml.lm2:1521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1521)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_2d3c75130d9276bc).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:219 (kann: kann_new_scalar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-219) · [Адаптер LMX: ml.lm2:1521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1521)

- [`ml\kann_new_weight`](../../docs/core_catalog/bindings/ml.lm2#L524)

  **Форма вызова [`kann_new_weight`](../../docs/core_catalog/bindings/ml.lm2#L524):**

  ```lm2
  ml\kann\kann_new_weight(input_n_row input_n_col)
  ```

  **Реализация C:** [kann.c:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-669)

  Источник: [kann.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-220) · [Адаптер LMX: ml.lm2:517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-517)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_14cc94c50803edbc).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:220 (kann: kann_new_weight)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-220) · [Адаптер LMX: ml.lm2:517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-517)

- [`ml\new_tensor`](../../docs/core_catalog/bindings/ml.lm2#L4339)

  инициализировать/создать новый тензор

  **Форма вызова [`new_tensor`](../../docs/core_catalog/bindings/ml.lm2#L4339):**

  ```lm2
  ml\nnom\new_tensor(input_type input_num_dim input_num_channel)
  ```

  **Реализация C:** [nnom_tensor.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-53)

  Источник: [nnom_tensor.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-52) · [nnom_tensor.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=ru#line-25) · [Адаптер LMX: ml.lm2:4329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4329)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_a64702b7b31e4b9e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\nnom_mem`](../../docs/core_catalog/bindings/ml.lm2#L7300)

  memory (malloc + memeset 0)

  **Форма вызова [`nnom_mem`](../../docs/core_catalog/bindings/ml.lm2#L7300):**

  ```lm2
  ml\nnom\nnom_mem(input_size)
  ```

  **Реализация C:** [nnom.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-58)

  Источник: [nnom.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-384) · [Адаптер LMX: ml.lm2:7289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7289) · [nnom.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-385) · [Адаптер LMX: ml.lm2:7289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7289)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_3074294852097c20).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom.h:385 (nnom: nnom_mem)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-385) · [Адаптер LMX: ml.lm2:7289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7289)

- [`ml\nnom_mem_stat`](../../docs/core_catalog/bindings/ml.lm2#L6445)

  узнать, сколько memory занято

  **Форма вызова [`nnom_mem_stat`](../../docs/core_catalog/bindings/ml.lm2#L6445):**

  ```lm2
  ml\nnom\nnom_mem_stat()
  ```

  **Реализация C:** [nnom.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-70)

  Источник: [nnom.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-387) · [Адаптер LMX: ml.lm2:6439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6439) · [nnom.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-388) · [Адаптер LMX: ml.lm2:6439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6439)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_efba9a4bb5a511cf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom.h:388 (nnom: nnom_mem_stat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-388) · [Адаптер LMX: ml.lm2:6439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6439)

- [`ml\tensor_chw2hwc_q7`](../../docs/core_catalog/bindings/ml.lm2#L7212)

  изменить format с CHW на HWC форму данных, входные данные, выходные данные

  **Форма вызова [`tensor_chw2hwc_q7`](../../docs/core_catalog/bindings/ml.lm2#L7212):**

  ```lm2
  ml\nnom\tensor_chw2hwc_q7(input_des input_src)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  поддерживает только format изменения 3D-тензора с CHW на HWC

  </details>

  **Реализация C:** [nnom_tensor.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-183)

  Источник: [nnom_tensor.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-181) · [nnom_tensor.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=ru#line-42) · [Адаптер LMX: ml.lm2:7205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7205)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_ab0516d24f265c71).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\tensor_cpy_attr`](../../docs/core_catalog/bindings/ml.lm2#L7201)

  перед этим этот method копирует атрибуты тензора в новый тензор, для src и des tensor уже должны быть установлены QTYPE и NUM_OF_DIM. Обратите внимание: тензоры должны иметь одинаковую длину. этот method не копирует данные pointer memory (мы назначим memory позже после сборки)

  **Форма вызова [`tensor_cpy_attr`](../../docs/core_catalog/bindings/ml.lm2#L7201):**

  ```lm2
  ml\nnom\tensor_cpy_attr(input_des input_src)
  ```

  **Реализация C:** [nnom_tensor.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-137)

  Источник: [nnom_tensor.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-134) · [nnom_tensor.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=ru#line-32) · [Адаптер LMX: ml.lm2:7191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7191)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b0639746a6f726cf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\tensor_get_num_channel`](../../docs/core_catalog/bindings/ml.lm2#L7228)

  **Форма вызова [`tensor_get_num_channel`](../../docs/core_catalog/bindings/ml.lm2#L7228):**

  ```lm2
  ml\nnom\tensor_get_num_channel(input_t)
  ```

  **Реализация C:** [nnom_tensor.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-39)

  Источник: [nnom_tensor.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=ru#line-33) · [Адаптер LMX: ml.lm2:7223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7223)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_fb33e38e53a95107).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\tensor_hwc2chw_q7`](../../docs/core_catalog/bindings/ml.lm2#L7219)

  поддерживает только format изменения 3D-тензора с CHW на HWC форму данных, входные данные, выходные данные

  **Форма вызова [`tensor_hwc2chw_q7`](../../docs/core_catalog/bindings/ml.lm2#L7219):**

  ```lm2
  ml\nnom\tensor_hwc2chw_q7(input_des input_src)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  изменить format с CHW на HWC форму данных, входные данные, выходные данные

  </details>

  **Реализация C:** [nnom_tensor.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-162)

  Источник: [nnom_tensor.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-160) · [nnom_tensor.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=ru#line-37) · [Адаптер LMX: ml.lm2:7205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7205)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_3c3cc09a99052b75).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\tensor_set_attr`](../../docs/core_catalog/bindings/ml.lm2#L5534)

  установить тензор по pointer для тензора с квантованным type NNOM_QTYPE_PER_AXIS

  **Форма вызова [`tensor_set_attr`](../../docs/core_catalog/bindings/ml.lm2#L5534):**

  ```lm2
  ml\nnom\tensor_set_attr(input_t input_dec_bit input_offset input_dim input_num_dim input_bitwidth)
  ```

  **Реализация C:** [nnom_tensor.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-111)

  Источник: [nnom_tensor.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-109) · [nnom_tensor.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=ru#line-30) · [Адаптер LMX: ml.lm2:5518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5518)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_4038f098f9a3f9d1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\tensor_set_attr_v`](../../docs/core_catalog/bindings/ml.lm2#L5513)

  установить тензор по значению для тензора с квантованным type NNOM_QTYPE_PER_TENSOR

  **Форма вызова [`tensor_set_attr_v`](../../docs/core_catalog/bindings/ml.lm2#L5513):**

  ```lm2
  ml\nnom\tensor_set_attr_v(input_t input_dec_bit input_offset input_dim input_num_dim input_bitwidth)
  ```

  **Реализация C:** [nnom_tensor.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-93)

  Источник: [nnom_tensor.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-91) · [nnom_tensor.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=ru#line-26) · [Адаптер LMX: ml.lm2:5497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5497)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_de13283095be87dd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\tensor_size`](../../docs/core_catalog/bindings/ml.lm2#L7234)

  размер тензора

  **Форма вызова [`tensor_size`](../../docs/core_catalog/bindings/ml.lm2#L7234):**

  ```lm2
  ml\nnom\tensor_size(input_t)
  ```

  <a id="worked-capi_5cf3220627d37216"></a>
  **Пример на LMX · `tensor_size`**

  Сравним результат `tensor_size` с порогом 16, включая саму границу.

  ```lm2
  size_t: measured := ml\nnom\tensor_size(t)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [nnom_tensor.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-22)

  Источник: [nnom_tensor.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-21) · [nnom_tensor.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=ru#line-34) · [Адаптер LMX: ml.lm2:7223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7223)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_5cf3220627d37216).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\tensor_size_byte`](../../docs/core_catalog/bindings/ml.lm2#L7239)

  **Форма вызова [`tensor_size_byte`](../../docs/core_catalog/bindings/ml.lm2#L7239):**

  ```lm2
  ml\nnom\tensor_size_byte(input_t)
  ```

  **Реализация C:** [nnom_tensor.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-33)

  Источник: [nnom_tensor.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=ru#line-35) · [Адаптер LMX: ml.lm2:7223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7223)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_79ed823b5f4e47dd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

<a id="family-allocate"></a>
### Подготовка и освобождение памяти

| Аргументы | Назначение и использование |
| --- | --- |
| `t`, `ann`, `a`, `d`, `cell` | Тензор, сеть, набор данных или RNN-cell, ресурсы которых освобождаются. |
| `p`, `size` | Освобождаемый блок либо требуемый размер нового блока в байтах. |

- [`ml\delete_tensor`](../../docs/core_catalog/bindings/ml.lm2#L7247)

  **Форма вызова [`delete_tensor`](../../docs/core_catalog/bindings/ml.lm2#L7247):**

  ```lm2
  ml\nnom\delete_tensor(input_t)
  ```

  **Реализация C:** [nnom_tensor.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-85)

  Источник: [nnom_tensor.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=ru#line-24) · [Адаптер LMX: ml.lm2:7243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7243)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_f90f53dae7d87561).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\genann_free`](../../docs/core_catalog/bindings/ml.lm2#L413)

  Освобождает memory, используемую ann.

  **Форма вызова [`genann_free`](../../docs/core_catalog/bindings/ml.lm2#L413):**

  ```lm2
  ml\genann\genann_free(input_ann)
  ```

  <a id="worked-capi_beec36282fb8680b"></a>
  **Пример на LMX · `genann_free`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      ml\genann\genann_free(ann)
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `genann_free`.

  **Реализация C:** [genann.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-207)

  Источник: [genann.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-85) · [Адаптер LMX: ml.lm2:408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-408) · [genann.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-86) · [Адаптер LMX: ml.lm2:408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-408)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_beec36282fb8680b).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: genann.h:86 (genann: genann_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-86) · [Адаптер LMX: ml.lm2:408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-408)

- [`ml\kann_data_free`](../../docs/core_catalog/bindings/ml.lm2#L1772)

  **Форма вызова [`kann_data_free`](../../docs/core_catalog/bindings/ml.lm2#L1772):**

  ```lm2
  ml\kann\kann_data_free(input_d)
  ```

  **Реализация C:** [kann_data.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann_extra%2Fkann_data.c&lang=ru#line-100)

  Источник: [kann_data.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann_extra%2Fkann_data.h&lang=ru#line-16) · [Адаптер LMX: ml.lm2:1768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1768)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_95ad82ede1496f22).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann_data.h:16 (kann: kann_data_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann_extra%2Fkann_data.h&lang=ru#line-16) · [Адаптер LMX: ml.lm2:1768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1768)

- [`ml\kann_delete`](../../docs/core_catalog/bindings/ml.lm2#L1791)

  удалить сеть, созданную kann_new() или kann_layer_final()

  **Форма вызова [`kann_delete`](../../docs/core_catalog/bindings/ml.lm2#L1791):**

  ```lm2
  ml\kann\kann_delete(input_a)
  ```

  **Реализация C:** [kann.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-135)

  Источник: [kann.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-96) · [Адаптер LMX: ml.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1786)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_7b2e99f701e84da9).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:96 (kann: kann_delete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-96) · [Адаптер LMX: ml.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1786)

- [`ml\kann_delete_unrolled`](../../docs/core_catalog/bindings/ml.lm2#L1797)

  удалить сеть, созданную kann_unroll()

  **Форма вызова [`kann_delete_unrolled`](../../docs/core_catalog/bindings/ml.lm2#L1797):**

  ```lm2
  ml\kann\kann_delete_unrolled(input_a)
  ```

  **Реализация C:** [kann.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-128)

  Источник: [kann.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-97) · [Адаптер LMX: ml.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1786)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_60df097b606fae6b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:97 (kann: kann_delete_unrolled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-97) · [Адаптер LMX: ml.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1786)

- [`ml\nnom_free`](../../docs/core_catalog/bindings/ml.lm2#L6474)

  **Форма вызова [`nnom_free`](../../docs/core_catalog/bindings/ml.lm2#L6474):**

  ```lm2
  ml\nnom\nnom_free(input_p)
  ```

  **Реализация C:** [nnom.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-55)

  Источник: [nnom.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-337) · [Адаптер LMX: ml.lm2:6470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6470)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_0f1704c0b0e1a48c).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom.h:337 (nnom: nnom_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-337) · [Адаптер LMX: ml.lm2:6470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6470)

- [`ml\nnom_malloc`](../../docs/core_catalog/bindings/ml.lm2#L7294)

  **Форма вызова [`nnom_malloc`](../../docs/core_catalog/bindings/ml.lm2#L7294):**

  ```lm2
  ml\nnom\nnom_malloc(input_size)
  ```

  **Реализация C:** [nnom.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-36)

  Источник: [nnom.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-336) · [Адаптер LMX: ml.lm2:7289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7289)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_cf61a397c316f11c).

  **По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom.h:336 (nnom: nnom_malloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-336) · [Адаптер LMX: ml.lm2:7289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7289)

- [`ml\simple_cell_free`](../../docs/core_catalog/bindings/ml.lm2#L7180)

  **Форма вызова [`simple_cell_free`](../../docs/core_catalog/bindings/ml.lm2#L7180):**

  ```lm2
  ml\nnom\simple_cell_free(input_cell)
  ```

  **Реализация C:** [nnom_simple_cell.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=ru#line-57)

  Источник: [nnom_simple_cell.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_simple_cell.h&lang=ru#line-77) · [Адаптер LMX: ml.lm2:7136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7136)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b71ac992b3b2e8f9).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\xtfree`](../../docs/core_catalog/bindings/ml.lm2#L7697)

  **Форма вызова [`xtfree`](../../docs/core_catalog/bindings/ml.lm2#L7697):**

  ```lm2
  ml\tinn\xtfree(input_arg1)
  ```

  **Реализация C:** [Tinn.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=ru#line-161)

  Источник: [Tinn.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=ru#line-38) · [Адаптер LMX: ml.lm2:7693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7693)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_tinn.ru.md#method-capi_d55539903135f7aa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: Tinn.h:38 (tinn: xtfree)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=ru#line-38) · [Адаптер LMX: ml.lm2:7693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7693)

<a id="family-data"></a>
### Данные и сериализация

| Аргументы | Назначение и использование |
| --- | --- |
| `ann` | Сеть для сохранения; загрузка возвращает созданную сеть. |
| `fn`, `path`, `fp`, `in`, `out` | Имя файла или открытый поток для чтения/записи модели и данных. |

- [`ml\genann_read`](../../docs/core_catalog/bindings/ml.lm2#L394)

  Создает ANN из файла, сохраненного с помощью genann_write.

  **Форма вызова [`genann_read`](../../docs/core_catalog/bindings/ml.lm2#L394):**

  ```lm2
  ml\genann\genann_read(input_in)
  ```

  <a id="worked-capi_1065de2c0e707572"></a>
  **Пример на LMX · `genann_read`**

  Сохраним адрес, возвращённый `genann_read`, и проверим его перед обращением к данным.

  ```lm2
  @ml\genann\genann: address := ml\genann\genann_read(in)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [genann.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-151)

  Источник: [genann.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-76) · [Адаптер LMX: ml.lm2:388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-388) · [genann.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-77) · [Адаптер LMX: ml.lm2:388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-388)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_1065de2c0e707572).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: genann.h:77 (genann: genann_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-77) · [Адаптер LMX: ml.lm2:388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-388)

- [`ml\genann_write`](../../docs/core_catalog/bindings/ml.lm2#L383)

  Спасает Анну.

  **Форма вызова [`genann_write`](../../docs/core_catalog/bindings/ml.lm2#L383):**

  ```lm2
  ml\genann\genann_write(input_ann input_out)
  ```

  **Реализация C:** [genann.c:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-408)

  Источник: [genann.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-94) · [Адаптер LMX: ml.lm2:376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-376) · [genann.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-95) · [Адаптер LMX: ml.lm2:376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-376)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_00abdf2bd40c96b0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: genann.h:95 (genann: genann_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-95) · [Адаптер LMX: ml.lm2:376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-376)

- [`ml\kann_data_read`](../../docs/core_catalog/bindings/ml.lm2#L465)

  **Форма вызова [`kann_data_read`](../../docs/core_catalog/bindings/ml.lm2#L465):**

  ```lm2
  ml\kann\kann_data_read(input_fn)
  ```

  **Реализация C:** [kann_data.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann_extra%2Fkann_data.c&lang=ru#line-15)

  Источник: [kann_data.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann_extra%2Fkann_data.h&lang=ru#line-15) · [Адаптер LMX: ml.lm2:460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-460)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_415712e1bf7c85a7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann_data.h:15 (kann: kann_data_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann_extra%2Fkann_data.h&lang=ru#line-15) · [Адаптер LMX: ml.lm2:460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-460)

- [`ml\kann_load`](../../docs/core_catalog/bindings/ml.lm2#L474)

  **Форма вызова [`kann_load`](../../docs/core_catalog/bindings/ml.lm2#L474):**

  ```lm2
  ml\kann\kann_load(input_fn)
  ```

  **Реализация C:** [kann.c:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-520)

  Источник: [kann.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-243) · [Адаптер LMX: ml.lm2:469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-469)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_5d66343a2574c3a1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:243 (kann: kann_load)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-243) · [Адаптер LMX: ml.lm2:469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-469)

- [`ml\kann_load_fp`](../../docs/core_catalog/bindings/ml.lm2#L1580)

  **Форма вызова [`kann_load_fp`](../../docs/core_catalog/bindings/ml.lm2#L1580):**

  ```lm2
  ml\kann\kann_load_fp(input_fp)
  ```

  **Реализация C:** [kann.c:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-496)

  Источник: [kann.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-242) · [Адаптер LMX: ml.lm2:1575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1575)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_faf96c02ae22a93f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:242 (kann: kann_load_fp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-242) · [Адаптер LMX: ml.lm2:1575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1575)

- [`ml\kann_save`](../../docs/core_catalog/bindings/ml.lm2#L594)

  **Форма вызова [`kann_save`](../../docs/core_catalog/bindings/ml.lm2#L594):**

  ```lm2
  ml\kann\kann_save(input_fn input_ann)
  ```

  **Реализация C:** [kann.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-488)

  Источник: [kann.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-241) · [Адаптер LMX: ml.lm2:588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-588)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_a1e473139a105e9e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:241 (kann: kann_save)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-241) · [Адаптер LMX: ml.lm2:588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-588)

- [`ml\kann_save_fp`](../../docs/core_catalog/bindings/ml.lm2#L905)

  модель ввода-вывода

  **Форма вызова [`kann_save_fp`](../../docs/core_catalog/bindings/ml.lm2#L905):**

  ```lm2
  ml\kann\kann_save_fp(input_fp input_ann)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ********************
  ** @@IO: модель ввода-вывода ***
  *********************

  </details>

  **Реализация C:** [kann.c:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-479)

  Источник: [kann.c:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-473) · [kann.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-239) · [Адаптер LMX: ml.lm2:898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-898)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_e91d8b60c0874fc6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:240 (kann: kann_save_fp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-240) · [Адаптер LMX: ml.lm2:898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-898)

- [`ml\xtload`](../../docs/core_catalog/bindings/ml.lm2#L7707)

  **Форма вызова [`xtload`](../../docs/core_catalog/bindings/ml.lm2#L7707):**

  ```lm2
  ml\tinn\xtload(input_path)
  ```

  **Реализация C:** [Tinn.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=ru#line-143)

  Источник: [Tinn.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=ru#line-36) · [Адаптер LMX: ml.lm2:7702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7702)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_tinn.ru.md#method-capi_eca9a9b4dece9642).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: Tinn.h:36 (tinn: xtload)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=ru#line-36) · [Адаптер LMX: ml.lm2:7702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7702)

- [`ml\xtsave`](../../docs/core_catalog/bindings/ml.lm2#L7732)

  **Форма вызова [`xtsave`](../../docs/core_catalog/bindings/ml.lm2#L7732):**

  ```lm2
  ml\tinn\xtsave(input_arg1 input_path)
  ```

  **Реализация C:** [Tinn.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=ru#line-131)

  Источник: [Tinn.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=ru#line-34) · [Адаптер LMX: ml.lm2:7726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7726)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_tinn.ru.md#method-capi_9fbc28e9544b86e3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: Tinn.h:34 (tinn: xtsave)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=ru#line-34) · [Адаптер LMX: ml.lm2:7726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7726)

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

- [`ml\Concat`](../../docs/core_catalog/bindings/ml.lm2#L4116)

  Для method concate требуется более одного входного модуля. дополнительный вход будет выделен в model.merge()

  **Форма вызова [`Concat`](../../docs/core_catalog/bindings/ml.lm2#L4116):**

  ```lm2
  ml\nnom\Concat(input_axis)
  ```

  <a id="worked-capi_cd38bc96115c1273"></a>
  **Пример на LMX · `Concat`**

  Сохраним адрес, возвращённый `Concat`, и проверим его перед обращением к данным.

  ```lm2
  @ml\nnom\nnom_layer_t: address := ml\nnom\Concat(axis)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [nnom_concat.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_concat.c&lang=ru#line-32)

  Источник: [nnom_concat.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_concat.c&lang=ru#line-30) · [nnom_concat.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_concat.h&lang=ru#line-48) · [Адаптер LMX: ml.lm2:4110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4110)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_cd38bc96115c1273).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\Cropping`](../../docs/core_catalog/bindings/ml.lm2#L6072)

  Слой обрезки

  **Форма вызова [`Cropping`](../../docs/core_catalog/bindings/ml.lm2#L6072):**

  ```lm2
  ml\nnom\Cropping(input_pad)
  ```

  **Реализация C:** [nnom_cropping.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_cropping.c&lang=ru#line-31)

  Источник: [nnom_cropping.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_cropping.c&lang=ru#line-30) · [nnom_cropping.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_cropping.h&lang=ru#line-42) · [Адаптер LMX: ml.lm2:6066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6066)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_774afaf17e7441c2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\Flatten`](../../docs/core_catalog/bindings/ml.lm2#L6411)

  **Форма вызова [`Flatten`](../../docs/core_catalog/bindings/ml.lm2#L6411):**

  ```lm2
  ml\nnom\Flatten()
  ```

  **Реализация C:** [nnom_flatten.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_flatten.c&lang=ru#line-30)

  Источник: [nnom_flatten.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_flatten.h&lang=ru#line-40) · [Адаптер LMX: ml.lm2:6401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6401)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_51337c7719d132d8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\ZeroPadding`](../../docs/core_catalog/bindings/ml.lm2#L6078)

  Нулевой слой заполнения

  **Форма вызова [`ZeroPadding`](../../docs/core_catalog/bindings/ml.lm2#L6078):**

  ```lm2
  ml\nnom\ZeroPadding(input_pad)
  ```

  **Реализация C:** [nnom_zero_padding.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_zero_padding.c&lang=ru#line-31)

  Источник: [nnom_zero_padding.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_zero_padding.c&lang=ru#line-30) · [nnom_zero_padding.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_zero_padding.h&lang=ru#line-44) · [Адаптер LMX: ml.lm2:6066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6066)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_40274caf359f8e2e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\concat_build`](../../docs/core_catalog/bindings/ml.lm2#L6831)

  method

  **Форма вызова [`concat_build`](../../docs/core_catalog/bindings/ml.lm2#L6831):**

  ```lm2
  ml\nnom\concat_build(input_layer)
  ```

  **Реализация C:** [nnom_concat.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_concat.c&lang=ru#line-66)

  Источник: [nnom_concat.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_concat.h&lang=ru#line-42) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797) · [nnom_concat.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_concat.h&lang=ru#line-43) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_4e8eafbeb45ef2ef).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\concat_run`](../../docs/core_catalog/bindings/ml.lm2#L6836)

  **Форма вызова [`concat_run`](../../docs/core_catalog/bindings/ml.lm2#L6836):**

  ```lm2
  ml\nnom\concat_run(input_layer)
  ```

  **Реализация C:** [nnom_concat.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_concat.c&lang=ru#line-149)

  Источник: [nnom_concat.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_concat.h&lang=ru#line-44) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_3577cf86ce9b28dc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\concat_s`](../../docs/core_catalog/bindings/ml.lm2#L6485)

  API

  **Форма вызова [`concat_s`](../../docs/core_catalog/bindings/ml.lm2#L6485):**

  ```lm2
  ml\nnom\concat_s(input_config)
  ```

  **Реализация C:** [nnom_concat.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_concat.c&lang=ru#line-22)

  Источник: [nnom_concat.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_concat.h&lang=ru#line-46) · [Адаптер LMX: ml.lm2:6479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6479) · [nnom_concat.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_concat.h&lang=ru#line-47) · [Адаптер LMX: ml.lm2:6479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6479)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_ad8643fc0145c62b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\cropping_build`](../../docs/core_catalog/bindings/ml.lm2#L6869)

  method

  **Форма вызова [`cropping_build`](../../docs/core_catalog/bindings/ml.lm2#L6869):**

  ```lm2
  ml\nnom\cropping_build(input_layer)
  ```

  **Реализация C:** [nnom_cropping.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_cropping.c&lang=ru#line-45)

  Источник: [nnom_cropping.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_cropping.h&lang=ru#line-36) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797) · [nnom_cropping.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_cropping.h&lang=ru#line-37) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_15131f2ec5ae3064).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\cropping_run`](../../docs/core_catalog/bindings/ml.lm2#L6874)

  **Форма вызова [`cropping_run`](../../docs/core_catalog/bindings/ml.lm2#L6874):**

  ```lm2
  ml\nnom\cropping_run(input_layer)
  ```

  **Реализация C:** [nnom_cropping.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_cropping.c&lang=ru#line-69)

  Источник: [nnom_cropping.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_cropping.h&lang=ru#line-38) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b65e910468dec551).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\cropping_s`](../../docs/core_catalog/bindings/ml.lm2#L6523)

  API

  **Форма вызова [`cropping_s`](../../docs/core_catalog/bindings/ml.lm2#L6523):**

  ```lm2
  ml\nnom\cropping_s(input_config)
  ```

  **Реализация C:** [nnom_cropping.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_cropping.c&lang=ru#line-22)

  Источник: [nnom_cropping.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_cropping.h&lang=ru#line-40) · [Адаптер LMX: ml.lm2:6516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6516) · [nnom_cropping.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_cropping.h&lang=ru#line-41) · [Адаптер LMX: ml.lm2:6516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6516)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_ab820ce61400cb08).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\flatten_build`](../../docs/core_catalog/bindings/ml.lm2#L6919)

  method

  **Форма вызова [`flatten_build`](../../docs/core_catalog/bindings/ml.lm2#L6919):**

  ```lm2
  ml\nnom\flatten_build(input_layer)
  ```

  **Реализация C:** [nnom_flatten.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_flatten.c&lang=ru#line-63)

  Источник: [nnom_flatten.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_flatten.h&lang=ru#line-34) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797) · [nnom_flatten.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_flatten.h&lang=ru#line-35) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_ec8152a0fb950fe3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\flatten_run`](../../docs/core_catalog/bindings/ml.lm2#L6924)

  **Форма вызова [`flatten_run`](../../docs/core_catalog/bindings/ml.lm2#L6924):**

  ```lm2
  ml\nnom\flatten_run(input_layer)
  ```

  **Реализация C:** [nnom_flatten.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_flatten.c&lang=ru#line-77)

  Источник: [nnom_flatten.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_flatten.h&lang=ru#line-36) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_18270a31582363bd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\flatten_s`](../../docs/core_catalog/bindings/ml.lm2#L6546)

  API

  **Форма вызова [`flatten_s`](../../docs/core_catalog/bindings/ml.lm2#L6546):**

  ```lm2
  ml\nnom\flatten_s(input_config)
  ```

  **Реализация C:** [nnom_flatten.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_flatten.c&lang=ru#line-22)

  Источник: [nnom_flatten.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_flatten.h&lang=ru#line-38) · [Адаптер LMX: ml.lm2:6539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6539) · [nnom_flatten.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_flatten.h&lang=ru#line-39) · [Адаптер LMX: ml.lm2:6539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6539)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_8fd626948dd258df).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\local_cropping_CHW_q15`](../../docs/core_catalog/bindings/ml.lm2#L4590)

  **Форма вызова [`local_cropping_CHW_q15`](../../docs/core_catalog/bindings/ml.lm2#L4590):**

  ```lm2
  ml\nnom\local_cropping_CHW_q15(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
  ```

  **Реализация C:** [nnom_local_q15.c:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-985)

  Источник: [nnom_local.h:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-800) · [Адаптер LMX: ml.lm2:4566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-800) · [Адаптер LMX: ml.lm2:4566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_5567691e640b7c7b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:800 (nnom: local_cropping_CHW_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-800) · [Адаптер LMX: ml.lm2:4566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566)

- [`ml\local_cropping_CHW_q7`](../../docs/core_catalog/bindings/ml.lm2#L5097)

  **Форма вызова [`local_cropping_CHW_q7`](../../docs/core_catalog/bindings/ml.lm2#L5097):**

  ```lm2
  ml\nnom\local_cropping_CHW_q7(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
  ```

  **Реализация C:** [nnom_local.c:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-985)

  Источник: [nnom_local.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-341) · [Адаптер LMX: ml.lm2:5073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-341) · [Адаптер LMX: ml.lm2:5073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_662a5b23e56c19ef).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:341 (nnom: local_cropping_CHW_q7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-341) · [Адаптер LMX: ml.lm2:5073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073)

- [`ml\local_cropping_HWC_q15`](../../docs/core_catalog/bindings/ml.lm2#L4605)

  **Форма вызова [`local_cropping_HWC_q15`](../../docs/core_catalog/bindings/ml.lm2#L4605):**

  ```lm2
  ml\nnom\local_cropping_HWC_q15(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
  ```

  **Реализация C:** [nnom_local_q15.c:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-952)

  Источник: [nnom_local.h:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-788) · [Адаптер LMX: ml.lm2:4566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-788) · [Адаптер LMX: ml.lm2:4566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_766c3d1b6c398061).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:788 (nnom: local_cropping_HWC_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-788) · [Адаптер LMX: ml.lm2:4566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566)

- [`ml\local_cropping_HWC_q7`](../../docs/core_catalog/bindings/ml.lm2#L5112)

  **Форма вызова [`local_cropping_HWC_q7`](../../docs/core_catalog/bindings/ml.lm2#L5112):**

  ```lm2
  ml\nnom\local_cropping_HWC_q7(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
  ```

  **Реализация C:** [nnom_local.c:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-952)

  Источник: [nnom_local.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-329) · [Адаптер LMX: ml.lm2:5073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-329) · [Адаптер LMX: ml.lm2:5073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_a69114c43f0fb0a3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:329 (nnom: local_cropping_HWC_q7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-329) · [Адаптер LMX: ml.lm2:5073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073)

- [`ml\local_zero_padding_CHW_q15`](../../docs/core_catalog/bindings/ml.lm2#L4620)

  **Форма вызова [`local_zero_padding_CHW_q15`](../../docs/core_catalog/bindings/ml.lm2#L4620):**

  ```lm2
  ml\nnom\local_zero_padding_CHW_q15(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
  ```

  **Реализация C:** [nnom_local_q15.c:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-909)

  Источник: [nnom_local.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-776) · [Адаптер LMX: ml.lm2:4566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-776) · [Адаптер LMX: ml.lm2:4566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_e5f9854b4ca84c6a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:776 (nnom: local_zero_padding_CHW_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-776) · [Адаптер LMX: ml.lm2:4566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566)

- [`ml\local_zero_padding_CHW_q7`](../../docs/core_catalog/bindings/ml.lm2#L5127)

  **Форма вызова [`local_zero_padding_CHW_q7`](../../docs/core_catalog/bindings/ml.lm2#L5127):**

  ```lm2
  ml\nnom\local_zero_padding_CHW_q7(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
  ```

  **Реализация C:** [nnom_local.c:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-908)

  Источник: [nnom_local.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-317) · [Адаптер LMX: ml.lm2:5073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-317) · [Адаптер LMX: ml.lm2:5073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_4c50973bce36f336).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:317 (nnom: local_zero_padding_CHW_q7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-317) · [Адаптер LMX: ml.lm2:5073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073)

- [`ml\local_zero_padding_HWC_q15`](../../docs/core_catalog/bindings/ml.lm2#L4635)

  **Форма вызова [`local_zero_padding_HWC_q15`](../../docs/core_catalog/bindings/ml.lm2#L4635):**

  ```lm2
  ml\nnom\local_zero_padding_HWC_q15(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
  ```

  **Реализация C:** [nnom_local_q15.c:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-869)

  Источник: [nnom_local.h:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-764) · [Адаптер LMX: ml.lm2:4566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566) · [nnom_local.h:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-764) · [Адаптер LMX: ml.lm2:4566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_443afb356b10bdfc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:764 (nnom: local_zero_padding_HWC_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-764) · [Адаптер LMX: ml.lm2:4566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4566)

- [`ml\local_zero_padding_HWC_q7`](../../docs/core_catalog/bindings/ml.lm2#L5142)

  **Форма вызова [`local_zero_padding_HWC_q7`](../../docs/core_catalog/bindings/ml.lm2#L5142):**

  ```lm2
  ml\nnom\local_zero_padding_HWC_q7(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
  ```

  **Реализация C:** [nnom_local.c:868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-868)

  Источник: [nnom_local.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-305) · [Адаптер LMX: ml.lm2:5073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073) · [nnom_local.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-305) · [Адаптер LMX: ml.lm2:5073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_630f6b16dab37e85).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:305 (nnom: local_zero_padding_HWC_q7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-305) · [Адаптер LMX: ml.lm2:5073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5073)

- [`ml\reshape_build`](../../docs/core_catalog/bindings/ml.lm2#L6968)

  **Форма вызова [`reshape_build`](../../docs/core_catalog/bindings/ml.lm2#L6968):**

  ```lm2
  ml\nnom\reshape_build(input_layer)
  ```

  **Реализация C:** [nnom_reshape.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_reshape.c&lang=ru#line-59)

  Источник: [nnom_reshape.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_reshape.h&lang=ru#line-46) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_520f62a5e1aca955).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\reshape_free`](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_c71e432e90c94d8a)

  **Форма вызова `reshape_free`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [nnom_reshape.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_reshape.h&lang=ru#line-47) · [Описание LMX: nnom_nnom.lmx:289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnnom_nnom.lmx&lang=ru#line-289)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_c71e432e90c94d8a).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\reshape_run`](../../docs/core_catalog/bindings/ml.lm2#L6974)

  method

  **Форма вызова [`reshape_run`](../../docs/core_catalog/bindings/ml.lm2#L6974):**

  ```lm2
  ml\nnom\reshape_run(input_layer)
  ```

  **Реализация C:** [nnom_reshape.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_reshape.c&lang=ru#line-73)

  Источник: [nnom_reshape.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_reshape.h&lang=ru#line-44) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797) · [nnom_reshape.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_reshape.h&lang=ru#line-45) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_ee4259afcffc6d5c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\reshape_s`](../../docs/core_catalog/bindings/ml.lm2#L6678)

  API

  **Форма вызова [`reshape_s`](../../docs/core_catalog/bindings/ml.lm2#L6678):**

  ```lm2
  ml\nnom\reshape_s(input_config)
  ```

  **Реализация C:** [nnom_reshape.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_reshape.c&lang=ru#line-23)

  Источник: [nnom_reshape.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_reshape.h&lang=ru#line-49) · [Адаптер LMX: ml.lm2:6671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6671) · [nnom_reshape.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_reshape.h&lang=ru#line-50) · [Адаптер LMX: ml.lm2:6671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6671)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_be97084b8b6e6f7e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\zero_padding_build`](../../docs/core_catalog/bindings/ml.lm2#L7035)

  method

  **Форма вызова [`zero_padding_build`](../../docs/core_catalog/bindings/ml.lm2#L7035):**

  ```lm2
  ml\nnom\zero_padding_build(input_layer)
  ```

  **Реализация C:** [nnom_zero_padding.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_zero_padding.c&lang=ru#line-64)

  Источник: [nnom_zero_padding.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_zero_padding.h&lang=ru#line-46) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797) · [nnom_zero_padding.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_zero_padding.h&lang=ru#line-47) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_d461d5fe332ab85e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\zero_padding_run`](../../docs/core_catalog/bindings/ml.lm2#L7040)

  **Форма вызова [`zero_padding_run`](../../docs/core_catalog/bindings/ml.lm2#L7040):**

  ```lm2
  ml\nnom\zero_padding_run(input_layer)
  ```

  **Реализация C:** [nnom_zero_padding.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_zero_padding.c&lang=ru#line-87)

  Источник: [nnom_zero_padding.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_zero_padding.h&lang=ru#line-48) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_aef3c1c3d0d1164b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\zeropadding_s`](../../docs/core_catalog/bindings/ml.lm2#L6726)

  API

  **Форма вызова [`zeropadding_s`](../../docs/core_catalog/bindings/ml.lm2#L6726):**

  ```lm2
  ml\nnom\zeropadding_s(input_config)
  ```

  **Реализация C:** [nnom_zero_padding.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_zero_padding.c&lang=ru#line-22)

  Источник: [nnom_zero_padding.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_zero_padding.h&lang=ru#line-42) · [Адаптер LMX: ml.lm2:6719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6719) · [nnom_zero_padding.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_zero_padding.h&lang=ru#line-43) · [Адаптер LMX: ml.lm2:6719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6719)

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

- [`ml\local_up_sampling_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4491)

  **Форма вызова [`local_up_sampling_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4491):**

  ```lm2
  ml\nnom\local_up_sampling_q15_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  **Реализация C:** [nnom_local_q15.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-386)

  Источник: [nnom_local.h:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-632) · [Адаптер LMX: ml.lm2:4468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4468) · [nnom_local.h:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-632) · [Адаптер LMX: ml.lm2:4468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4468)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_5175b80c9264e0ba).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:632 (nnom: local_up_sampling_q15_CHW)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-632) · [Адаптер LMX: ml.lm2:4468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4468)

- [`ml\local_up_sampling_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4506)

  **Форма вызова [`local_up_sampling_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4506):**

  ```lm2
  ml\nnom\local_up_sampling_q15_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  **Реализация C:** [nnom_local_q15.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-354)

  Источник: [nnom_local.h:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-621) · [Адаптер LMX: ml.lm2:4468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4468) · [nnom_local.h:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-621) · [Адаптер LMX: ml.lm2:4468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4468)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_cf06dbd33f931166).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:621 (nnom: local_up_sampling_q15_HWC)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-621) · [Адаптер LMX: ml.lm2:4468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4468)

- [`ml\local_up_sampling_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L5052)

  **Форма вызова [`local_up_sampling_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L5052):**

  ```lm2
  ml\nnom\local_up_sampling_q7_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  **Реализация C:** [nnom_local.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-387)

  Источник: [nnom_local.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-172) · [Адаптер LMX: ml.lm2:5029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5029) · [nnom_local.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-172) · [Адаптер LMX: ml.lm2:5029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5029)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b8aac59256ded00d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:172 (nnom: local_up_sampling_q7_CHW)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-172) · [Адаптер LMX: ml.lm2:5029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5029)

- [`ml\local_up_sampling_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L5068)

  настроенное объединение образцов

  **Форма вызова [`local_up_sampling_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L5068):**

  ```lm2
  ml\nnom\local_up_sampling_q7_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  <a id="worked-capi_681bd15372495969"></a>
  **Пример на LMX · `local_up_sampling_q7_HWC`**

  Посчитаем вызовы `local_up_sampling_q7_HWC` при обработке очередного элемента.

  ```lm2
  if: hasItem
      ml\nnom\local_up_sampling_q7_HWC(Im_in dim_im_in_x dim_im_in_y ch_im_in dim_kernel_x dim_kernel_y dim_im_out_x dim_im_out_y bufferA Im_out)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация C:** [nnom_local.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-355)

  Источник: [nnom_local.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-160) · [Адаптер LMX: ml.lm2:5029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5029) · [nnom_local.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-161) · [Адаптер LMX: ml.lm2:5029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5029)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_681bd15372495969).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:161 (nnom: local_up_sampling_q7_HWC)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-161) · [Адаптер LMX: ml.lm2:5029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5029)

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

- [`ml\Add`](../../docs/core_catalog/bindings/ml.lm2#L4056)

  **Форма вызова [`Add`](../../docs/core_catalog/bindings/ml.lm2#L4056):**

  ```lm2
  ml\nnom\Add(input_oshift)
  ```

  **Реализация C:** [nnom_matrix.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=ru#line-54)

  Источник: [nnom_matrix.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=ru#line-55) · [Адаптер LMX: ml.lm2:4051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4051)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_bd3ce125abd069a8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\Mult`](../../docs/core_catalog/bindings/ml.lm2#L4061)

  **Форма вызова [`Mult`](../../docs/core_catalog/bindings/ml.lm2#L4061):**

  ```lm2
  ml\nnom\Mult(input_oshift)
  ```

  **Реализация C:** [nnom_matrix.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=ru#line-78)

  Источник: [nnom_matrix.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=ru#line-57) · [Адаптер LMX: ml.lm2:4051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4051)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_74ff5ca3067b0c2e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\Sub`](../../docs/core_catalog/bindings/ml.lm2#L4066)

  **Форма вызова [`Sub`](../../docs/core_catalog/bindings/ml.lm2#L4066):**

  ```lm2
  ml\nnom\Sub(input_oshift)
  ```

  **Реализация C:** [nnom_matrix.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=ru#line-66)

  Источник: [nnom_matrix.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=ru#line-56) · [Адаптер LMX: ml.lm2:4051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4051)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_462830a70a9a29d8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\add_run`](../../docs/core_catalog/bindings/ml.lm2#L6815)

  **Форма вызова [`add_run`](../../docs/core_catalog/bindings/ml.lm2#L6815):**

  ```lm2
  ml\nnom\add_run(input_layer)
  ```

  **Реализация C:** [nnom_matrix.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=ru#line-145)

  Источник: [nnom_matrix.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=ru#line-47) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_cd9e5d4fa18598d3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\add_s`](../../docs/core_catalog/bindings/ml.lm2#L6633)

  API

  **Форма вызова [`add_s`](../../docs/core_catalog/bindings/ml.lm2#L6633):**

  ```lm2
  ml\nnom\add_s(input_config)
  ```

  <a id="worked-capi_198fe1634901afc1"></a>
  **Пример на LMX · `add_s`**

  Сохраним адрес, возвращённый `add_s`, и проверим его перед обращением к данным.

  ```lm2
  @ml\nnom\nnom_layer_t: address := ml\nnom\add_s(config)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [nnom_matrix.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=ru#line-30)

  Источник: [nnom_matrix.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=ru#line-51) · [Адаптер LMX: ml.lm2:6627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6627) · [nnom_matrix.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=ru#line-52) · [Адаптер LMX: ml.lm2:6627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6627)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_198fe1634901afc1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\io_add_aux`](../../docs/core_catalog/bindings/ml.lm2#L6792)

  эта function предназначена для добавления нового IO к текущему инициированному входу IO, целевому IO, к выходу которого будет добавлен новый IO, новому IO.

  **Форма вызова [`io_add_aux`](../../docs/core_catalog/bindings/ml.lm2#L6792):**

  ```lm2
  ml\nnom\io_add_aux(input_targeted_io)
  ```

  **Реализация C:** [nnom_layers.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=ru#line-70)

  Источник: [nnom_layers.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=ru#line-67) · [nnom_layers.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-36) · [Адаптер LMX: ml.lm2:6785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6785)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_bb2833491776c71f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\kann_layer_layernorm`](../../docs/core_catalog/bindings/ml.lm2#L1600)

  **Форма вызова [`kann_layer_layernorm`](../../docs/core_catalog/bindings/ml.lm2#L1600):**

  ```lm2
  ml\kann\kann_layer_layernorm(input_in)
  ```

  **Реализация C:** [kann.c:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-684)

  Источник: [kann.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-210) · [Адаптер LMX: ml.lm2:1595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1595)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_51ca3601f1e5b66a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:210 (kann: kann_layer_layernorm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-210) · [Адаптер LMX: ml.lm2:1595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1595)

- [`ml\kann_layer_layernorm2`](../../docs/core_catalog/bindings/ml.lm2#L1018)

  **Форма вызова [`kann_layer_layernorm2`](../../docs/core_catalog/bindings/ml.lm2#L1018):**

  ```lm2
  ml\kann\kann_layer_layernorm2(input_offset input_par input_in)
  ```

  **Реализация C:** [kann.c:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-586)

  Источник: [kann.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-228) · [Адаптер LMX: ml.lm2:1008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1008)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_a2070c4394c638ea).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:228 (kann: kann_layer_layernorm2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-228) · [Адаптер LMX: ml.lm2:1008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1008)

- [`ml\local_1_minor_z_q15`](../../docs/core_catalog/bindings/ml.lm2#L5659)

  у = 1 - х

  **Форма вызова [`local_1_minor_z_q15`](../../docs/core_catalog/bindings/ml.lm2#L5659):**

  ```lm2
  ml\nnom\local_1_minor_z_q15(input_src input_des input_dec_bit input_size)
  ```

  **Реализация C:** [nnom_local_q15.c:1582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1582)

  Источник: [nnom_local_q15.c:1581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1581) · [nnom_local.h:886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-886) · [Адаптер LMX: ml.lm2:5648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5648)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_e6e93ebbba0b6e9a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:887 (nnom: local_1_minor_z_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-887) · [Адаптер LMX: ml.lm2:5648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5648)

- [`ml\local_add_q15`](../../docs/core_catalog/bindings/ml.lm2#L5623)

  добавить

  **Форма вызова [`local_add_q15`](../../docs/core_catalog/bindings/ml.lm2#L5623):**

  ```lm2
  ml\nnom\local_add_q15(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
  ```

  **Реализация C:** [nnom_local_q15.c:1496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1496)

  Источник: [nnom_local.h:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-873) · [Адаптер LMX: ml.lm2:5610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5610) · [nnom_local.h:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-874) · [Адаптер LMX: ml.lm2:5610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5610)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_35ce1457cd6db1f8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:874 (nnom: local_add_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-874) · [Адаптер LMX: ml.lm2:5610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5610)

- [`ml\local_add_q7`](../../docs/core_catalog/bindings/ml.lm2#L5801)

  добавить

  **Форма вызова [`local_add_q7`](../../docs/core_catalog/bindings/ml.lm2#L5801):**

  ```lm2
  ml\nnom\local_add_q7(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
  ```

  **Реализация C:** [nnom_local.c:1552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1552)

  Источник: [nnom_local.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-424) · [Адаптер LMX: ml.lm2:5788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5788) · [nnom_local.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-425) · [Адаптер LMX: ml.lm2:5788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5788)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_25f0f68781d0f970).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:425 (nnom: local_add_q7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-425) · [Адаптер LMX: ml.lm2:5788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5788)

- [`ml\local_dot_q15`](../../docs/core_catalog/bindings/ml.lm2#L4804)

  **Форма вызова [`local_dot_q15`](../../docs/core_catalog/bindings/ml.lm2#L4804):**

  ```lm2
  ml\nnom\local_dot_q15(input_pV input_pM input_dim_vec input_num_of_rows input_out_shift input_pOut)
  ```

  **Реализация C:** [nnom_local_q15.c:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1016)

  Источник: [nnom_local.h:813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-813) · [Адаптер LMX: ml.lm2:4790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4790) · [nnom_local.h:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-815) · [Адаптер LMX: ml.lm2:4790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4790)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_133c764da66c1ea2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:813 (nnom: local_dot_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-813) · [Адаптер LMX: ml.lm2:4790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4790)

- [`ml\local_dot_q15_opt`](../../docs/core_catalog/bindings/ml.lm2#L4814)

  **Форма вызова [`local_dot_q15_opt`](../../docs/core_catalog/bindings/ml.lm2#L4814):**

  ```lm2
  ml\nnom\local_dot_q15_opt(input_pV input_pM input_dim_vec input_num_of_rows input_out_shift input_pOut)
  ```

  **Реализация C:** [nnom_local_q15.c:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1034)

  Источник: [nnom_local.h:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-820) · [Адаптер LMX: ml.lm2:4790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4790)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_d189fe571d39b18f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:820 (nnom: local_dot_q15_opt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-820) · [Адаптер LMX: ml.lm2:4790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4790)

- [`ml\local_dot_q7`](../../docs/core_catalog/bindings/ml.lm2#L5308)

  **Форма вызова [`local_dot_q7`](../../docs/core_catalog/bindings/ml.lm2#L5308):**

  ```lm2
  ml\nnom\local_dot_q7(input_pV input_pM input_dim_vec input_num_of_rows input_out_shift input_pOut)
  ```

  **Реализация C:** [nnom_local.c:1120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1120)

  Источник: [nnom_local.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-381) · [Адаптер LMX: ml.lm2:5294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5294) · [nnom_local.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-383) · [Адаптер LMX: ml.lm2:5294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5294)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_e465bd1f2dd310f1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:381 (nnom: local_dot_q7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-381) · [Адаптер LMX: ml.lm2:5294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5294)

- [`ml\local_dot_q7_opt`](../../docs/core_catalog/bindings/ml.lm2#L5320)

  матрица точка, в качестве входных данных принимает переупорядоченный вес (подробнее см. Плотный слой. По сути, это плотный выбор без смещения)

  **Форма вызова [`local_dot_q7_opt`](../../docs/core_catalog/bindings/ml.lm2#L5320):**

  ```lm2
  ml\nnom\local_dot_q7_opt(input_pV input_pM input_dim_vec input_num_of_rows input_out_shift input_pOut)
  ```

  **Реализация C:** [nnom_local.c:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1016)

  Источник: [nnom_local.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-372) · [Адаптер LMX: ml.lm2:5294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5294) · [nnom_local.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-374) · [Адаптер LMX: ml.lm2:5294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5294)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_0066e4d819140266).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:374 (nnom: local_dot_q7_opt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-374) · [Адаптер LMX: ml.lm2:5294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5294)

- [`ml\local_mult_q15`](../../docs/core_catalog/bindings/ml.lm2#L5633)

  матричные операции q15

  **Форма вызова [`local_mult_q15`](../../docs/core_catalog/bindings/ml.lm2#L5633):**

  ```lm2
  ml\nnom\local_mult_q15(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
  ```

  **Реализация C:** [nnom_local_q15.c:1481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1481)

  Источник: [nnom_local_q15.c:1480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1480) · [nnom_local.h:871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-871) · [Адаптер LMX: ml.lm2:5610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5610)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_ab994b9a68ea22f5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:871 (nnom: local_mult_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-871) · [Адаптер LMX: ml.lm2:5610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5610)

- [`ml\local_mult_q7`](../../docs/core_catalog/bindings/ml.lm2#L5811)

  матричные операции

  **Форма вызова [`local_mult_q7`](../../docs/core_catalog/bindings/ml.lm2#L5811):**

  ```lm2
  ml\nnom\local_mult_q7(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
  ```

  **Реализация C:** [nnom_local.c:1537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1537)

  Источник: [nnom_local.c:1536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1536) · [nnom_local.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-421) · [Адаптер LMX: ml.lm2:5788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5788)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_12671a65615b7f43).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:422 (nnom: local_mult_q7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-422) · [Адаптер LMX: ml.lm2:5788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5788)

- [`ml\local_multiple_add_q15`](../../docs/core_catalog/bindings/ml.lm2#L5553)

  матричная операция Q15

  **Форма вызова [`local_multiple_add_q15`](../../docs/core_catalog/bindings/ml.lm2#L5553):**

  ```lm2
  ml\nnom\local_multiple_add_q15(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
  ```

  **Реализация C:** [nnom_local_q15.c:1527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1527)

  Источник: [nnom_local.h:852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-852) · [Адаптер LMX: ml.lm2:5539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5539) · [nnom_local.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-853) · [Адаптер LMX: ml.lm2:5539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5539)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_c3de18ac2dffebc1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:853 (nnom: local_multiple_add_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-853) · [Адаптер LMX: ml.lm2:5539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5539)

- [`ml\local_multiple_add_q7`](../../docs/core_catalog/bindings/ml.lm2#L5731)

  принять несколько блоков (>2) в качестве входных данных

  **Форма вызова [`local_multiple_add_q7`](../../docs/core_catalog/bindings/ml.lm2#L5731):**

  ```lm2
  ml\nnom\local_multiple_add_q7(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
  ```

  **Реализация C:** [nnom_local.c:1584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1584)

  Источник: [nnom_local.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-430) · [Адаптер LMX: ml.lm2:5717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5717) · [nnom_local.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-431) · [Адаптер LMX: ml.lm2:5717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5717)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_e400495a2f4b932d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:431 (nnom: local_multiple_add_q7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-431) · [Адаптер LMX: ml.lm2:5717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5717)

- [`ml\local_multiple_mult_q15`](../../docs/core_catalog/bindings/ml.lm2#L5563)

  **Форма вызова [`local_multiple_mult_q15`](../../docs/core_catalog/bindings/ml.lm2#L5563):**

  ```lm2
  ml\nnom\local_multiple_mult_q15(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
  ```

  **Реализация C:** [nnom_local_q15.c:1545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1545)

  Источник: [nnom_local.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-859) · [Адаптер LMX: ml.lm2:5539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5539)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_7b41d6f7cb8a8d1a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:859 (nnom: local_multiple_mult_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-859) · [Адаптер LMX: ml.lm2:5539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5539)

- [`ml\local_multiple_mult_q7`](../../docs/core_catalog/bindings/ml.lm2#L5741)

  **Форма вызова [`local_multiple_mult_q7`](../../docs/core_catalog/bindings/ml.lm2#L5741):**

  ```lm2
  ml\nnom\local_multiple_mult_q7(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
  ```

  **Реализация C:** [nnom_local.c:1602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1602)

  Источник: [nnom_local.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-437) · [Адаптер LMX: ml.lm2:5717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5717)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_26ca8bca21f5b1b0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:437 (nnom: local_multiple_mult_q7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-437) · [Адаптер LMX: ml.lm2:5717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5717)

- [`ml\local_multiple_sub_q15`](../../docs/core_catalog/bindings/ml.lm2#L5573)

  **Форма вызова [`local_multiple_sub_q15`](../../docs/core_catalog/bindings/ml.lm2#L5573):**

  ```lm2
  ml\nnom\local_multiple_sub_q15(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
  ```

  **Реализация C:** [nnom_local_q15.c:1563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1563)

  Источник: [nnom_local.h:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-865) · [Адаптер LMX: ml.lm2:5539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5539)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_a95edd4ff8d33653).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:865 (nnom: local_multiple_sub_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-865) · [Адаптер LMX: ml.lm2:5539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5539)

- [`ml\local_multiple_sub_q7`](../../docs/core_catalog/bindings/ml.lm2#L5751)

  **Форма вызова [`local_multiple_sub_q7`](../../docs/core_catalog/bindings/ml.lm2#L5751):**

  ```lm2
  ml\nnom\local_multiple_sub_q7(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
  ```

  **Реализация C:** [nnom_local.c:1620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1620)

  Источник: [nnom_local.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-443) · [Адаптер LMX: ml.lm2:5717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5717)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_5a6a737658dea3b3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:443 (nnom: local_multiple_sub_q7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-443) · [Адаптер LMX: ml.lm2:5717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5717)

- [`ml\local_sub_q15`](../../docs/core_catalog/bindings/ml.lm2#L5643)

  суб

  **Форма вызова [`local_sub_q15`](../../docs/core_catalog/bindings/ml.lm2#L5643):**

  ```lm2
  ml\nnom\local_sub_q15(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
  ```

  **Реализация C:** [nnom_local_q15.c:1511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1511)

  Источник: [nnom_local.h:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-876) · [Адаптер LMX: ml.lm2:5610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5610) · [nnom_local.h:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-877) · [Адаптер LMX: ml.lm2:5610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5610)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_194e08b040fb2252).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:877 (nnom: local_sub_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-877) · [Адаптер LMX: ml.lm2:5610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5610)

- [`ml\local_sub_q7`](../../docs/core_catalog/bindings/ml.lm2#L5821)

  суб

  **Форма вызова [`local_sub_q7`](../../docs/core_catalog/bindings/ml.lm2#L5821):**

  ```lm2
  ml\nnom\local_sub_q7(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
  ```

  **Реализация C:** [nnom_local.c:1567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1567)

  Источник: [nnom_local.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-427) · [Адаптер LMX: ml.lm2:5788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5788) · [nnom_local.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-428) · [Адаптер LMX: ml.lm2:5788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5788)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_8674fc489d694411).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:428 (nnom: local_sub_q7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-428) · [Адаптер LMX: ml.lm2:5788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5788)

- [`ml\mult_run`](../../docs/core_catalog/bindings/ml.lm2#L6958)

  **Форма вызова [`mult_run`](../../docs/core_catalog/bindings/ml.lm2#L6958):**

  ```lm2
  ml\nnom\mult_run(input_layer)
  ```

  **Реализация C:** [nnom_matrix.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=ru#line-209)

  Источник: [nnom_matrix.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=ru#line-49) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_a827a95ea21df106).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\mult_s`](../../docs/core_catalog/bindings/ml.lm2#L6638)

  **Форма вызова [`mult_s`](../../docs/core_catalog/bindings/ml.lm2#L6638):**

  ```lm2
  ml\nnom\mult_s(input_config)
  ```

  **Реализация C:** [nnom_matrix.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=ru#line-46)

  Источник: [nnom_matrix.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=ru#line-54) · [Адаптер LMX: ml.lm2:6627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6627)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_ed91d9abe44bc978).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\prediction_summary`](../../docs/core_catalog/bindings/ml.lm2#L7124)

  эта function предназначена для печати сводки

  **Форма вызова [`prediction_summary`](../../docs/core_catalog/bindings/ml.lm2#L7124):**

  ```lm2
  ml\nnom\prediction_summary(input_pre)
  ```

  **Реализация C:** [nnom_utils.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-227)

  Источник: [nnom_utils.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-226) · [nnom_utils.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=ru#line-72) · [Адаптер LMX: ml.lm2:7097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7097)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_046bd9d5bc5d9112).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\sub_run`](../../docs/core_catalog/bindings/ml.lm2#L7005)

  **Форма вызова [`sub_run`](../../docs/core_catalog/bindings/ml.lm2#L7005):**

  ```lm2
  ml\nnom\sub_run(input_layer)
  ```

  **Реализация C:** [nnom_matrix.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=ru#line-177)

  Источник: [nnom_matrix.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=ru#line-48) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_554a1cd4c69ddf83).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\sub_s`](../../docs/core_catalog/bindings/ml.lm2#L6643)

  **Форма вызова [`sub_s`](../../docs/core_catalog/bindings/ml.lm2#L6643):**

  ```lm2
  ml\nnom\sub_s(input_config)
  ```

  **Реализация C:** [nnom_matrix.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=ru#line-38)

  Источник: [nnom_matrix.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=ru#line-53) · [Адаптер LMX: ml.lm2:6627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6627)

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

- [`ml\Activation`](../../docs/core_catalog/bindings/ml.lm2#L6749)

  Активация

  **Форма вызова [`Activation`](../../docs/core_catalog/bindings/ml.lm2#L6749):**

  ```lm2
  ml\nnom\Activation(input_act)
  ```

  **Реализация C:** [nnom_activation.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-30)

  Источник: [nnom_layers.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-90) · [Адаптер LMX: ml.lm2:6742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6742) · [nnom_activation.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-73) · [Адаптер LMX: ml.lm2:6742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6742)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_57e713cb0d2363b0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_activation.h:73 (nnom: Activation)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-73) · [Адаптер LMX: ml.lm2:6742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6742)

- [`ml\AdvReLU`](../../docs/core_catalog/bindings/ml.lm2#L4015)

  **Форма вызова [`AdvReLU`](../../docs/core_catalog/bindings/ml.lm2#L4015):**

  ```lm2
  ml\nnom\AdvReLU(input_alpha input_max input_threshold)
  ```

  **Реализация C:** [nnom_activation.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-87)

  Источник: [nnom_activation.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-76) · [Адаптер LMX: ml.lm2:4006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4006)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_96aa3375eee406f5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Исходник C: nnom_activation.h:76 (nnom: AdvReLU)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-76) · [Адаптер LMX: ml.lm2:4006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4006)

- [`ml\LeakyReLU`](../../docs/core_catalog/bindings/ml.lm2#L4033)

  **Форма вызова [`LeakyReLU`](../../docs/core_catalog/bindings/ml.lm2#L4033):**

  ```lm2
  ml\nnom\LeakyReLU(input_alpha)
  ```

  **Реализация C:** [nnom_activation.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-76)

  Источник: [nnom_activation.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-75) · [Адаптер LMX: ml.lm2:4028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4028)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_f0c6fb462b668c3f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Исходник C: nnom_activation.h:75 (nnom: LeakyReLU)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-75) · [Адаптер LMX: ml.lm2:4028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4028)

- [`ml\ReLU`](../../docs/core_catalog/bindings/ml.lm2#L6431)

  **Форма вызова [`ReLU`](../../docs/core_catalog/bindings/ml.lm2#L6431):**

  ```lm2
  ml\nnom\ReLU()
  ```

  **Реализация C:** [nnom_activation.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-65)

  Источник: [nnom_activation.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-74) · [Адаптер LMX: ml.lm2:6401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6401)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_81822521dc0bb300).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Исходник C: nnom_activation.h:74 (nnom: ReLU)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-74) · [Адаптер LMX: ml.lm2:6401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6401)

- [`ml\Sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L4100)

  **Форма вызова [`Sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L4100):**

  ```lm2
  ml\nnom\Sigmoid(input_dec_bit)
  ```

  **Реализация C:** [nnom_activation.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-98)

  Источник: [nnom_activation.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-77) · [Адаптер LMX: ml.lm2:4095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4095)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_631bb4434c300d55).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_activation.h:77 (nnom: Sigmoid)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-77) · [Адаптер LMX: ml.lm2:4095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4095)

- [`ml\TanH`](../../docs/core_catalog/bindings/ml.lm2#L4105)

  **Форма вызова [`TanH`](../../docs/core_catalog/bindings/ml.lm2#L4105):**

  ```lm2
  ml\nnom\TanH(input_dec_bit)
  ```

  **Реализация C:** [nnom_activation.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-109)

  Источник: [nnom_activation.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-78) · [Адаптер LMX: ml.lm2:4095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4095)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_af9166d408ecf37e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_activation.h:78 (nnom: TanH)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-78) · [Адаптер LMX: ml.lm2:4095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4095)

- [`ml\act_adv_relu`](../../docs/core_catalog/bindings/ml.lm2#L4046)

  **Форма вызова [`act_adv_relu`](../../docs/core_catalog/bindings/ml.lm2#L4046):**

  ```lm2
  ml\nnom\act_adv_relu(input_negative_slope input_max input_threshold)
  ```

  **Реализация C:** [nnom_activation.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-301)

  Источник: [nnom_activation.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-83) · [Адаптер LMX: ml.lm2:4037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4037)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_ffc3592989af783c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Исходник C: nnom_activation.h:83 (nnom: act_adv_relu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-83) · [Адаптер LMX: ml.lm2:4037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4037)

- [`ml\act_get_dec_bit`](../../docs/core_catalog/bindings/ml.lm2#L4324)

  утилиты

  **Форма вызова [`act_get_dec_bit`](../../docs/core_catalog/bindings/ml.lm2#L4324):**

  ```lm2
  ml\nnom\act_get_dec_bit(input_type input_dec_bit)
  ```

  <a id="worked-capi_3a6ee1d1e020d8f3"></a>
  **Пример на LMX · `act_get_dec_bit`**

  Сверим ответ `act_get_dec_bit` с контрольным значением `expected` того же типа.

  ```lm2
  int32_t: observed := ml\nnom\act_get_dec_bit(givenType dec_bit)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вернуть десятичный bit, если активация изменит format q слоя.

  </details>

  **Реализация C:** [nnom_activation.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-364)

  Источник: [nnom_activation.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-363) · [nnom_activation.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-89) · [Адаптер LMX: ml.lm2:4316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4316)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_3a6ee1d1e020d8f3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_activation.h:90 (nnom: act_get_dec_bit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-90) · [Адаптер LMX: ml.lm2:4316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4316)

- [`ml\act_hard_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L4076)

  **Форма вызова [`act_hard_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L4076):**

  ```lm2
  ml\nnom\act_hard_sigmoid(input_dec_bit)
  ```

  **Реализация C:** [nnom_activation.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-351)

  Источник: [nnom_activation.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-87) · [Адаптер LMX: ml.lm2:4071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4071)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_5779c65283fd1d8d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_activation.h:87 (nnom: act_hard_sigmoid)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-87) · [Адаптер LMX: ml.lm2:4071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4071)

- [`ml\act_hard_tanh`](../../docs/core_catalog/bindings/ml.lm2#L4081)

  **Форма вызова [`act_hard_tanh`](../../docs/core_catalog/bindings/ml.lm2#L4081):**

  ```lm2
  ml\nnom\act_hard_tanh(input_dec_bit)
  ```

  **Реализация C:** [nnom_activation.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-339)

  Источник: [nnom_activation.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-86) · [Адаптер LMX: ml.lm2:4071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4071)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_e78f1ca0ec9f4899).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_activation.h:86 (nnom: act_hard_tanh)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-86) · [Адаптер LMX: ml.lm2:4071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4071)

- [`ml\act_leaky_relu`](../../docs/core_catalog/bindings/ml.lm2#L4024)

  **Форма вызова [`act_leaky_relu`](../../docs/core_catalog/bindings/ml.lm2#L4024):**

  ```lm2
  ml\nnom\act_leaky_relu(input_alpha)
  ```

  **Реализация C:** [nnom_activation.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-289)

  Источник: [nnom_activation.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-82) · [Адаптер LMX: ml.lm2:4019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4019)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_070df2774fa92636).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Исходник C: nnom_activation.h:82 (nnom: act_leaky_relu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-82) · [Адаптер LMX: ml.lm2:4019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4019)

- [`ml\act_relu`](../../docs/core_catalog/bindings/ml.lm2#L6398)

  API активации Softmax не считается активацией в NNoM, Softmax находится на уровне API.

  **Форма вызова [`act_relu`](../../docs/core_catalog/bindings/ml.lm2#L6398):**

  ```lm2
  ml\nnom\act_relu()
  ```

  **Реализация C:** [nnom_activation.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-278)

  Источник: [nnom_layers.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-180) · [Адаптер LMX: ml.lm2:6392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6392) · [nnom_activation.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-81) · [Адаптер LMX: ml.lm2:6392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6392)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_50ec4b260ac8d5fc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Исходник C: nnom_activation.h:81 (nnom: act_relu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-81) · [Адаптер LMX: ml.lm2:6392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6392)

- [`ml\act_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L4086)

  **Форма вызова [`act_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L4086):**

  ```lm2
  ml\nnom\act_sigmoid(input_dec_bit)
  ```

  **Реализация C:** [nnom_activation.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-327)

  Источник: [nnom_activation.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-85) · [Адаптер LMX: ml.lm2:4071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4071)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_a2a55bc5bae98281).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_activation.h:85 (nnom: act_sigmoid)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-85) · [Адаптер LMX: ml.lm2:4071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4071)

- [`ml\act_tanh`](../../docs/core_catalog/bindings/ml.lm2#L4091)

  **Форма вызова [`act_tanh`](../../docs/core_catalog/bindings/ml.lm2#L4091):**

  ```lm2
  ml\nnom\act_tanh(input_dec_bit)
  ```

  **Реализация C:** [nnom_activation.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-315)

  Источник: [nnom_activation.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-84) · [Адаптер LMX: ml.lm2:4071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4071)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_43e77e2491ef2a2c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_activation.h:84 (nnom: act_tanh)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-84) · [Адаптер LMX: ml.lm2:4071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4071)

- [`ml\act_tensor_run`](../../docs/core_catalog/bindings/ml.lm2#L5395)

  прямой API на тензоре

  **Форма вызова [`act_tensor_run`](../../docs/core_catalog/bindings/ml.lm2#L5395):**

  ```lm2
  ml\nnom\act_tensor_run(input_act input_tensor)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  прямой API для запуска активации тензора

  </details>

  **Реализация C:** [nnom_activation.c:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-383)

  Источник: [nnom_activation.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-382) · [nnom_activation.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-68) · [Адаптер LMX: ml.lm2:5386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5386)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_13f3e328c1d7bf1b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_activation.h:69 (nnom: act_tensor_run)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-69) · [Адаптер LMX: ml.lm2:5386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5386)

- [`ml\activation_function`](../../docs/core_catalog/bindings/ml.lm2#L72)

  **Форма вызова [`activation_function`](../../docs/core_catalog/bindings/ml.lm2#L72):**

  ```lm2
  ml\afan_neural_network\activation_function(input_x input_func)
  ```

  **Реализация C:** [neural_network.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-65)

  Источник: [neural_network.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=ru#line-52) · [Адаптер LMX: ml.lm2:65](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-65)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#method-capi_4740df7b22b29d1d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: afan_neural_network](https://github.com/afan0918/Neural-Network)

- [`ml\activation_function_derivative`](../../docs/core_catalog/bindings/ml.lm2#L78)

  **Форма вызова [`activation_function_derivative`](../../docs/core_catalog/bindings/ml.lm2#L78):**

  ```lm2
  ml\afan_neural_network\activation_function_derivative(input_x input_func)
  ```

  **Реализация C:** [neural_network.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-82)

  Источник: [neural_network.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=ru#line-53) · [Адаптер LMX: ml.lm2:65](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-65)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#method-capi_2e329ad92dbc0d2c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: afan_neural_network](https://github.com/afan0918/Neural-Network)

- [`ml\activation_run`](../../docs/core_catalog/bindings/ml.lm2#L6810)

  method

  **Форма вызова [`activation_run`](../../docs/core_catalog/bindings/ml.lm2#L6810):**

  ```lm2
  ml\nnom\activation_run(input_layer)
  ```

  **Реализация C:** [nnom_activation.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-132)

  Источник: [nnom_activation.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-61) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797) · [nnom_activation.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-62) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_914f42324f2871c1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_activation.h:62 (nnom: activation_run)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-62) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

- [`ml\genann_act_linear`](../../docs/core_catalog/bindings/ml.lm2#L312)

  **Форма вызова [`genann_act_linear`](../../docs/core_catalog/bindings/ml.lm2#L312):**

  ```lm2
  ml\genann\genann_act_linear(input_ann input_a)
  ```

  **Реализация C:** [genann.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-88)

  Источник: [genann.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-101) · [Адаптер LMX: ml.lm2:305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-305)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_44616543c9845426).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: genann.h:101 (genann: genann_act_linear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-101) · [Адаптер LMX: ml.lm2:305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-305)

- [`ml\genann_act_relu`](../../docs/core_catalog/bindings/ml.lm2#L318)

  **Форма вызова [`genann_act_relu`](../../docs/core_catalog/bindings/ml.lm2#L318):**

  ```lm2
  ml\genann\genann_act_relu(input_ann input_a)
  ```

  **Реализация C:** [genann.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-100)

  Источник: [genann.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-103) · [Адаптер LMX: ml.lm2:305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-305)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_2d8e8e01ac4b3902).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Исходник C: genann.h:103 (genann: genann_act_relu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-103) · [Адаптер LMX: ml.lm2:305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-305)

- [`ml\genann_act_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L324)

  **Форма вызова [`genann_act_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L324):**

  ```lm2
  ml\genann\genann_act_sigmoid(input_ann input_a)
  ```

  **Реализация C:** [genann.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-58)

  Источник: [genann.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-98) · [Адаптер LMX: ml.lm2:305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-305)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_4d937a0997541b3b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: genann.h:98 (genann: genann_act_sigmoid)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-98) · [Адаптер LMX: ml.lm2:305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-305)

- [`ml\genann_act_sigmoid_cached`](../../docs/core_catalog/bindings/ml.lm2#L330)

  **Форма вызова [`genann_act_sigmoid_cached`](../../docs/core_catalog/bindings/ml.lm2#L330):**

  ```lm2
  ml\genann\genann_act_sigmoid_cached(input_ann input_a)
  ```

  **Реализация C:** [genann.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-74)

  Источник: [genann.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-99) · [Адаптер LMX: ml.lm2:305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-305)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_bb1da0ca84abfe93).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: genann.h:99 (genann: genann_act_sigmoid_cached)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-99) · [Адаптер LMX: ml.lm2:305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-305)

- [`ml\genann_act_tanh`](../../docs/core_catalog/bindings/ml.lm2#L336)

  **Форма вызова [`genann_act_tanh`](../../docs/core_catalog/bindings/ml.lm2#L336):**

  ```lm2
  ml\genann\genann_act_tanh(input_ann input_a)
  ```

  **Реализация C:** [genann.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-96)

  Источник: [genann.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-102) · [Адаптер LMX: ml.lm2:305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-305)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_6160f40b0554ee01).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: genann.h:102 (genann: genann_act_tanh)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-102) · [Адаптер LMX: ml.lm2:305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-305)

- [`ml\genann_act_threshold`](../../docs/core_catalog/bindings/ml.lm2#L342)

  **Форма вызова [`genann_act_threshold`](../../docs/core_catalog/bindings/ml.lm2#L342):**

  ```lm2
  ml\genann\genann_act_threshold(input_ann input_a)
  ```

  **Реализация C:** [genann.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-92)

  Источник: [genann.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-100) · [Адаптер LMX: ml.lm2:305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-305)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_e22b8ec1b9ecb5b1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: genann.h:100 (genann: genann_act_threshold)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-100) · [Адаптер LMX: ml.lm2:305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-305)

- [`ml\genann_init_sigmoid_lookup`](../../docs/core_catalog/bindings/ml.lm2#L403)

  **Форма вызова [`genann_init_sigmoid_lookup`](../../docs/core_catalog/bindings/ml.lm2#L403):**

  ```lm2
  ml\genann\genann_init_sigmoid_lookup(input_ann)
  ```

  **Реализация C:** [genann.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-64)

  Источник: [genann.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-97) · [Адаптер LMX: ml.lm2:399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-399)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_8a2901250e3e59f5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: genann.h:97 (genann: genann_init_sigmoid_lookup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-97) · [Адаптер LMX: ml.lm2:399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-399)

- [`ml\local_adv_relu_q15`](../../docs/core_catalog/bindings/ml.lm2#L5591)

  альфа в format q7 с dec_bit=7 max и порогом имеет тот же format Q с активацией

  **Форма вызова [`local_adv_relu_q15`](../../docs/core_catalog/bindings/ml.lm2#L5591):**

  ```lm2
  ml\nnom\local_adv_relu_q15(input_data input_negative_slope input_max input_threshold input_size)
  ```

  **Реализация C:** [nnom_local_q15.c:1424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1424)

  Источник: [nnom_local_q15.c:1422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1422) · [nnom_local.h:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-894) · [Адаптер LMX: ml.lm2:5578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5578)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_5662552879bc013e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Исходник C: nnom_local.h:894 (nnom: local_adv_relu_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-894) · [Адаптер LMX: ml.lm2:5578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5578)

- [`ml\local_adv_relu_q7`](../../docs/core_catalog/bindings/ml.lm2#L5769)

  альфа в format q7 с dec_bit=7 max и порогом имеет тот же format Q с активацией

  **Форма вызова [`local_adv_relu_q7`](../../docs/core_catalog/bindings/ml.lm2#L5769):**

  ```lm2
  ml\nnom\local_adv_relu_q7(input_data input_alpha input_max input_threshold input_size)
  ```

  **Реализация C:** [nnom_local.c:1520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1520)

  Источник: [nnom_local.c:1518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1518) · [nnom_local.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-405) · [Адаптер LMX: ml.lm2:5756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5756)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_d6b156f6fa4bf2d5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Исходник C: nnom_local.h:407 (nnom: local_adv_relu_q7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-407) · [Адаптер LMX: ml.lm2:5756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5756)

- [`ml\local_hard_sigmoid_q15`](../../docs/core_catalog/bindings/ml.lm2#L5684)

  жесткая сигмовидная, y=-1, если x < -2.5 y=1, если x > 2.5 в противном случае y = 0.2 * x + 0.5 (y=0.20315 * x + 0.5)

  **Форма вызова [`local_hard_sigmoid_q15`](../../docs/core_catalog/bindings/ml.lm2#L5684):**

  ```lm2
  ml\nnom\local_hard_sigmoid_q15(input_data input_size input_dec_bit)
  ```

  **Реализация C:** [nnom_local_q15.c:1337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1337)

  Источник: [nnom_local_q15.c:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1333) · [nnom_local.h:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-890) · [Адаптер LMX: ml.lm2:5675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5675)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_f4e2f9cb4d15b702).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:890 (nnom: local_hard_sigmoid_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-890) · [Адаптер LMX: ml.lm2:5675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5675)

- [`ml\local_hard_sigmoid_q7`](../../docs/core_catalog/bindings/ml.lm2#L5847)

  жесткая сигмовидная, y=-1, если x < -2.5 y=1, если x > 2.5 в противном случае y = 0.2 * x + 0.5 (y=0.20315 * x + 0.5)

  **Форма вызова [`local_hard_sigmoid_q7`](../../docs/core_catalog/bindings/ml.lm2#L5847):**

  ```lm2
  ml\nnom\local_hard_sigmoid_q7(input_data input_size input_dec_bit)
  ```

  **Реализация C:** [nnom_local.c:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1363)

  Источник: [nnom_local.c:1359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1359) · [nnom_local.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-409) · [Адаптер LMX: ml.lm2:5838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5838)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_dcf8fd45aefc8217).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:413 (nnom: local_hard_sigmoid_q7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-413) · [Адаптер LMX: ml.lm2:5838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5838)

- [`ml\local_hard_tanh_q15`](../../docs/core_catalog/bindings/ml.lm2#L5692)

  жесткий tanh y=-1, если x < -1 y=1, если x > 1, в противном случае y = x

  **Форма вызова [`local_hard_tanh_q15`](../../docs/core_catalog/bindings/ml.lm2#L5692):**

  ```lm2
  ml\nnom\local_hard_tanh_q15(input_data input_size input_dec_bit)
  ```

  **Реализация C:** [nnom_local_q15.c:1361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1361)

  Источник: [nnom_local_q15.c:1357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1357) · [nnom_local.h:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-891) · [Адаптер LMX: ml.lm2:5675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5675)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_78619ad717deac22).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:891 (nnom: local_hard_tanh_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-891) · [Адаптер LMX: ml.lm2:5675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5675)

- [`ml\local_hard_tanh_q7`](../../docs/core_catalog/bindings/ml.lm2#L5855)

  жесткий tanh y=-1, если x < -1 y=1, если x > 1, в противном случае y = x

  **Форма вызова [`local_hard_tanh_q7`](../../docs/core_catalog/bindings/ml.lm2#L5855):**

  ```lm2
  ml\nnom\local_hard_tanh_q7(input_data input_size input_dec_bit)
  ```

  **Реализация C:** [nnom_local.c:1387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1387)

  Источник: [nnom_local.c:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1383) · [nnom_local.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-415) · [Адаптер LMX: ml.lm2:5838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5838)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_cfb7cef443388be2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:419 (nnom: local_hard_tanh_q7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-419) · [Адаптер LMX: ml.lm2:5838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5838)

- [`ml\local_leaky_relu_q15`](../../docs/core_catalog/bindings/ml.lm2#L5605)

  альфа в format q7 с dec_bit=7

  **Форма вызова [`local_leaky_relu_q15`](../../docs/core_catalog/bindings/ml.lm2#L5605):**

  ```lm2
  ml\nnom\local_leaky_relu_q15(input_data input_alpha input_size)
  ```

  **Реализация C:** [nnom_local_q15.c:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1409)

  Источник: [nnom_local_q15.c:1408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1408) · [nnom_local.h:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-893) · [Адаптер LMX: ml.lm2:5596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5596)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b2ed661f65366bdc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Исходник C: nnom_local.h:893 (nnom: local_leaky_relu_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-893) · [Адаптер LMX: ml.lm2:5596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5596)

- [`ml\local_leaky_relu_q7`](../../docs/core_catalog/bindings/ml.lm2#L5783)

  дырявый релу

  **Форма вызова [`local_leaky_relu_q7`](../../docs/core_catalog/bindings/ml.lm2#L5783):**

  ```lm2
  ml\nnom\local_leaky_relu_q7(input_data input_alpha input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  альфа в format q7 с dec_bit=7

  </details>

  **Реализация C:** [nnom_local.c:1505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1505)

  Источник: [nnom_local.c:1504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1504) · [nnom_local.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-402) · [Адаптер LMX: ml.lm2:5774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5774)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_dc063375ee6308c8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Исходник C: nnom_local.h:403 (nnom: local_leaky_relu_q7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-403) · [Адаптер LMX: ml.lm2:5774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5774)

- [`ml\local_relu_q15`](../../docs/core_catalog/bindings/ml.lm2#L5670)

  **Форма вызова [`local_relu_q15`](../../docs/core_catalog/bindings/ml.lm2#L5670):**

  ```lm2
  ml\nnom\local_relu_q15(input_data input_size)
  ```

  **Реализация C:** [nnom_local_q15.c:1397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1397)

  Источник: [nnom_local.h:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-892) · [Адаптер LMX: ml.lm2:5664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5664)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_4ead1e2c9459960c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Исходник C: nnom_local.h:892 (nnom: local_relu_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-892) · [Адаптер LMX: ml.lm2:5664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5664)

- [`ml\local_relu_q7`](../../docs/core_catalog/bindings/ml.lm2#L5833)

  релю

  **Форма вызова [`local_relu_q7`](../../docs/core_catalog/bindings/ml.lm2#L5833):**

  ```lm2
  ml\nnom\local_relu_q7(input_data input_size)
  ```

  **Реализация C:** [nnom_local.c:1493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1493)

  Источник: [nnom_local.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-399) · [Адаптер LMX: ml.lm2:5826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5826) · [nnom_local.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-400) · [Адаптер LMX: ml.lm2:5826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5826)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b200530f3662577b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Исходник C: nnom_local.h:400 (nnom: local_relu_q7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-400) · [Адаптер LMX: ml.lm2:5826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5826)

- [`ml\local_sigmoid_q15`](../../docs/core_catalog/bindings/ml.lm2#L5705)

  **Форма вызова [`local_sigmoid_q15`](../../docs/core_catalog/bindings/ml.lm2#L5705):**

  ```lm2
  ml\nnom\local_sigmoid_q15(input_data input_size input_int_width)
  ```

  **Реализация C:** [nnom_local_q15.c:1470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1470)

  Источник: [nnom_local.h:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-895) · [Адаптер LMX: ml.lm2:5697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5697)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_65b0a0ed56fddd45).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:895 (nnom: local_sigmoid_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-895) · [Адаптер LMX: ml.lm2:5697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5697)

- [`ml\local_sigmoid_q7`](../../docs/core_catalog/bindings/ml.lm2#L5868)

  сигмовидная

  **Форма вызова [`local_sigmoid_q7`](../../docs/core_catalog/bindings/ml.lm2#L5868):**

  ```lm2
  ml\nnom\local_sigmoid_q7(input_data input_size input_int_width)
  ```

  **Реализация C:** [nnom_local.c:1423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1423)

  Источник: [nnom_local.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-393) · [Адаптер LMX: ml.lm2:5859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5859) · [nnom_local.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-394) · [Адаптер LMX: ml.lm2:5859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5859)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_adc607277fd0289a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Сигмоида](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%B3%D0%BC%D0%BE%D0%B8%D0%B4%D0%B0) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:394 (nnom: local_sigmoid_q7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-394) · [Адаптер LMX: ml.lm2:5859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5859)

- [`ml\local_tanh_q15`](../../docs/core_catalog/bindings/ml.lm2#L5712)

  **Форма вызова [`local_tanh_q15`](../../docs/core_catalog/bindings/ml.lm2#L5712):**

  ```lm2
  ml\nnom\local_tanh_q15(input_data input_size input_int_width)
  ```

  **Реализация C:** [nnom_local_q15.c:1475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1475)

  Источник: [nnom_local.h:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-896) · [Адаптер LMX: ml.lm2:5697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5697)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_847018e101398e20).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:896 (nnom: local_tanh_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-896) · [Адаптер LMX: ml.lm2:5697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5697)

- [`ml\local_tanh_q7`](../../docs/core_catalog/bindings/ml.lm2#L5876)

  Тань

  **Форма вызова [`local_tanh_q7`](../../docs/core_catalog/bindings/ml.lm2#L5876):**

  ```lm2
  ml\nnom\local_tanh_q7(input_data input_size input_int_width)
  ```

  **Реализация C:** [nnom_local.c:1456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1456)

  Источник: [nnom_local.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-396) · [Адаптер LMX: ml.lm2:5859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5859) · [nnom_local.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-397) · [Адаптер LMX: ml.lm2:5859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5859)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_06fc2f1eed57e910).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:397 (nnom: local_tanh_q7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-397) · [Адаптер LMX: ml.lm2:5859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5859)

<a id="example-capi_44616543c9845426"></a>
#### Пример на LMX · `genann_act_linear`

Передадим значение 3,25 линейной функции активации нейрона. В `network` передадим действующую сеть Genann.

```lm2
LinearOutput:
    const: @ml\genann\genann: network
    return: double
    run:
        double: signal := 3.25
        return: ml\genann\genann_act_linear(network signal)
```

Линейная функция сохраняет вход. На выходе останется 3,25 даже при значении выше единицы.

[`genann_act_linear`](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_44616543c9845426) · [Исходные данные](../../docs/core_catalog/bindings/genann_genann.help.lm2#L55) · [Проверка вызова](../../docs/core_catalog/bindings/genann_genann.help.lm2#L69)

**Практические примеры**

- [Независимая копия нейросети](../../docs/core_catalog/bindings/help/genann_genann.ru.md#scenario-genann-independent-copy)
- [Один шаг обучения линейного нейрона](../../docs/core_catalog/bindings/help/genann_genann.ru.md#scenario-genann-one-learning-step)

<a id="family-nn-normalize"></a>
### Нормализация

| Аргументы | Назначение и использование |
| --- | --- |
| `vec_in`, `dim_vec`, `p_out` | Входной вектор из `dim_vec` элементов и выход такой же длины для softmax. |
| `layer`, `config` | Слой нормализации и его параметры. |

- [`ml\Softmax`](../../docs/core_catalog/bindings/ml.lm2#L6436)

  **Форма вызова [`Softmax`](../../docs/core_catalog/bindings/ml.lm2#L6436):**

  ```lm2
  ml\nnom\Softmax()
  ```

  **Реализация C:** [nnom_softmax.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_softmax.c&lang=ru#line-35)

  Источник: [nnom_softmax.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_softmax.h&lang=ru#line-41) · [Адаптер LMX: ml.lm2:6401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6401)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_46c5bc5403c19c25).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Многопеременная логистическая функция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%BF%D0%B5%D1%80%D0%B5%D0%BC%D0%B5%D0%BD%D0%BD%D0%B0%D1%8F_%D0%BB%D0%BE%D0%B3%D0%B8%D1%81%D1%82%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\local_softmax_q15`](../../docs/core_catalog/bindings/ml.lm2#L4785)

  Этот softmax является копией реализации ARM CMSIS , поскольку он эффективен и написан на чистом C. исходная реализация: https://github.com/ARM-software/CMSIS_5/blob/develop/CMSIS/NN/Source/SoftmaxFunctions/arm_softmax_q15.c

  **Форма вызова [`local_softmax_q15`](../../docs/core_catalog/bindings/ml.lm2#L4785):**

  ```lm2
  ml\nnom\local_softmax_q15(input_vec_in input_dim_vec input_p_out)
  ```

  **Реализация C:** [nnom_local_q15.c:1277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1277)

  Источник: [nnom_local_q15.c:1275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1275) · [nnom_local.h:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-889) · [Адаптер LMX: ml.lm2:4774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4774)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_542cee777b1c4e32).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Многопеременная логистическая функция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%BF%D0%B5%D1%80%D0%B5%D0%BC%D0%B5%D0%BD%D0%BD%D0%B0%D1%8F_%D0%BB%D0%BE%D0%B3%D0%B8%D1%81%D1%82%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:889 (nnom: local_softmax_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-889) · [Адаптер LMX: ml.lm2:4774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4774)

- [`ml\local_softmax_q7`](../../docs/core_catalog/bindings/ml.lm2#L5289)

  **Форма вызова [`local_softmax_q7`](../../docs/core_catalog/bindings/ml.lm2#L5289):**

  ```lm2
  ml\nnom\local_softmax_q7(input_vec_in input_dim_vec input_p_out)
  ```

  **Реализация C:** [nnom_local.c:1300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1300)

  Источник: [nnom_local.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-391) · [Адаптер LMX: ml.lm2:5281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5281)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_c02dcdd3d953a14c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Многопеременная логистическая функция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%BF%D0%B5%D1%80%D0%B5%D0%BC%D0%B5%D0%BD%D0%BD%D0%B0%D1%8F_%D0%BB%D0%BE%D0%B3%D0%B8%D1%81%D1%82%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:391 (nnom: local_softmax_q7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-391) · [Адаптер LMX: ml.lm2:5281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5281)

- [`ml\softmax_build`](../../docs/core_catalog/bindings/ml.lm2#L6994)

  **Форма вызова [`softmax_build`](../../docs/core_catalog/bindings/ml.lm2#L6994):**

  ```lm2
  ml\nnom\softmax_build(input_layer)
  ```

  **Реализация C:** [nnom_softmax.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_softmax.c&lang=ru#line-64)

  Источник: [nnom_softmax.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_softmax.h&lang=ru#line-37) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_8769ba6aa8761aae).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Многопеременная логистическая функция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%BF%D0%B5%D1%80%D0%B5%D0%BC%D0%B5%D0%BD%D0%BD%D0%B0%D1%8F_%D0%BB%D0%BE%D0%B3%D0%B8%D1%81%D1%82%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\softmax_run`](../../docs/core_catalog/bindings/ml.lm2#L7000)

  method

  **Форма вызова [`softmax_run`](../../docs/core_catalog/bindings/ml.lm2#L7000):**

  ```lm2
  ml\nnom\softmax_run(input_layer)
  ```

  **Реализация C:** [nnom_softmax.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_softmax.c&lang=ru#line-76)

  Источник: [nnom_softmax.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_softmax.h&lang=ru#line-35) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797) · [nnom_softmax.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_softmax.h&lang=ru#line-36) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_a726d091757f257c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Многопеременная логистическая функция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%BF%D0%B5%D1%80%D0%B5%D0%BC%D0%B5%D0%BD%D0%BD%D0%B0%D1%8F_%D0%BB%D0%BE%D0%B3%D0%B8%D1%81%D1%82%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\softmax_s`](../../docs/core_catalog/bindings/ml.lm2#L6702)

  API

  **Форма вызова [`softmax_s`](../../docs/core_catalog/bindings/ml.lm2#L6702):**

  ```lm2
  ml\nnom\softmax_s(input_config)
  ```

  <a id="worked-capi_894971cd637f7729"></a>
  **Пример на LMX · `softmax_s`**

  Сохраним адрес, возвращённый `softmax_s`, и проверим его перед обращением к данным.

  ```lm2
  @ml\nnom\nnom_layer_t: address := ml\nnom\softmax_s(config)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [nnom_softmax.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_softmax.c&lang=ru#line-27)

  Источник: [nnom_softmax.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_softmax.h&lang=ru#line-39) · [Адаптер LMX: ml.lm2:6695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6695) · [nnom_softmax.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_softmax.h&lang=ru#line-40) · [Адаптер LMX: ml.lm2:6695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6695)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_894971cd637f7729).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Многопеременная логистическая функция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%BF%D0%B5%D1%80%D0%B5%D0%BC%D0%B5%D0%BD%D0%BD%D0%B0%D1%8F_%D0%BB%D0%BE%D0%B3%D0%B8%D1%81%D1%82%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

<a id="family-allocate-2"></a>
### Подготовка и освобождение памяти

**Аргументы:** `act`, `layer` — Объект activation или слой, выделенные ресурсы которого освобождаются.

- [`ml\act_delete`](../../docs/core_catalog/bindings/ml.lm2#L6759)

  активация удаление

  **Форма вызова [`act_delete`](../../docs/core_catalog/bindings/ml.lm2#L6759):**

  ```lm2
  ml\nnom\act_delete(input_act)
  ```

  **Реализация C:** [nnom_activation.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-119)

  Источник: [nnom_activation.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-65) · [Адаптер LMX: ml.lm2:6753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6753) · [nnom_activation.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-66) · [Адаптер LMX: ml.lm2:6753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6753)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_3df1ce437298ca0d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_activation.h:66 (nnom: act_delete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-66) · [Адаптер LMX: ml.lm2:6753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6753)

- [`ml\activation_free`](../../docs/core_catalog/bindings/ml.lm2#L6804)

  активация принимает instance действия, который создается. поэтому он должен быть бесплатным при удалении активации. это callback в Layer->free

  **Форма вызова [`activation_free`](../../docs/core_catalog/bindings/ml.lm2#L6804):**

  ```lm2
  ml\nnom\activation_free(input_layer)
  ```

  <a id="worked-capi_b56458dbcd3aa42c"></a>
  **Пример на LMX · `activation_free`**

  Вызовем `activation_free` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  ml\nnom\nnom_status_t: observed := ml\nnom\activation_free(layer)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [nnom_activation.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-125)

  Источник: [nnom_activation.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-123) · [nnom_activation.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-63) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b56458dbcd3aa42c).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_activation.h:63 (nnom: activation_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-63) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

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

- [`ml\AvgPool`](../../docs/core_catalog/bindings/ml.lm2#L4250)

  **Форма вызова [`AvgPool`](../../docs/core_catalog/bindings/ml.lm2#L4250):**

  ```lm2
  ml\nnom\AvgPool(input_k input_s input_pad_type)
  ```

  **Реализация C:** [nnom_avgpool.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_avgpool.c&lang=ru#line-52)

  Источник: [nnom_avgpool.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_avgpool.h&lang=ru#line-40) · [Адаптер LMX: ml.lm2:4241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4241)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_f4a4d356e5c989d2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\Conv2D`](../../docs/core_catalog/bindings/ml.lm2#L5927)

  -- NN Конструкторы -- conv2d

  **Форма вызова [`Conv2D`](../../docs/core_catalog/bindings/ml.lm2#L5927):**

  ```lm2
  ml\nnom\Conv2D(input_filters input_k input_s input_d input_pad_type input_w input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Множитель Conv2D (выходной/входной канал), форма ядра, форма stride, структура веса, структура смещения

  </details>

  **Реализация C:** [nnom_conv2d.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=ru#line-108)

  Источник: [nnom_conv2d.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=ru#line-105) · [nnom_layers.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-105) · [Адаптер LMX: ml.lm2:5909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5909)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_d1bac98886729aeb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\Conv2DTrans`](../../docs/core_catalog/bindings/ml.lm2#L5939)

  deconv2d

  **Форма вызова [`Conv2DTrans`](../../docs/core_catalog/bindings/ml.lm2#L5939):**

  ```lm2
  ml\nnom\Conv2DTrans(input_filters input_k input_s input_d input_pad_type input_w input_b)
  ```

  **Реализация C:** [nnom_conv2d_trans.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=ru#line-36)

  Источник: [nnom_layers.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-110) · [Адаптер LMX: ml.lm2:5909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5909) · [nnom_conv2d_trans.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d_trans.h&lang=ru#line-45) · [Адаптер LMX: ml.lm2:5909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5909)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_d017fa14440f2d0e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\DW_Conv2D`](../../docs/core_catalog/bindings/ml.lm2#L5961)

  depthwise_convolution

  **Форма вызова [`DW_Conv2D`](../../docs/core_catalog/bindings/ml.lm2#L5961):**

  ```lm2
  ml\nnom\DW_Conv2D(input_multiplier input_k input_s input_d input_pad_type input_w input_b)
  ```

  **Реализация C:** [nnom_dw_conv2d.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dw_conv2d.c&lang=ru#line-40)

  Источник: [nnom_layers.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-114) · [Адаптер LMX: ml.lm2:5943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5943) · [nnom_dw_conv2d.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dw_conv2d.h&lang=ru#line-37) · [Адаптер LMX: ml.lm2:5943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5943)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_84f445aaa4dd0370).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\GlobalAvgPool`](../../docs/core_catalog/bindings/ml.lm2#L6416)

  **Форма вызова [`GlobalAvgPool`](../../docs/core_catalog/bindings/ml.lm2#L6416):**

  ```lm2
  ml\nnom\GlobalAvgPool()
  ```

  **Реализация C:** [nnom_global_pool.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=ru#line-72)

  Источник: [nnom_global_pool.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=ru#line-46) · [Адаптер LMX: ml.lm2:6401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6401)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_52283d103261f5b5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\GlobalMaxPool`](../../docs/core_catalog/bindings/ml.lm2#L6421)

  **Форма вызова [`GlobalMaxPool`](../../docs/core_catalog/bindings/ml.lm2#L6421):**

  ```lm2
  ml\nnom\GlobalMaxPool()
  ```

  **Реализация C:** [nnom_global_pool.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=ru#line-56)

  Источник: [nnom_global_pool.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=ru#line-45) · [Адаптер LMX: ml.lm2:6401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6401)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_e7bdd389c54ea719).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\GlobalSumPool`](../../docs/core_catalog/bindings/ml.lm2#L6426)

  **Форма вызова [`GlobalSumPool`](../../docs/core_catalog/bindings/ml.lm2#L6426):**

  ```lm2
  ml\nnom\GlobalSumPool()
  ```

  **Реализация C:** [nnom_global_pool.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=ru#line-89)

  Источник: [nnom_global_pool.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=ru#line-47) · [Адаптер LMX: ml.lm2:6401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6401)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_f5a472fcb20d0c81).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\MaxPool`](../../docs/core_catalog/bindings/ml.lm2#L4258)

  Объединение

  **Форма вызова [`MaxPool`](../../docs/core_catalog/bindings/ml.lm2#L4258):**

  ```lm2
  ml\nnom\MaxPool(input_k input_s input_pad_type)
  ```

  **Реализация C:** [nnom_maxpool.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_maxpool.c&lang=ru#line-50)

  Источник: [nnom_layers.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-77) · [Адаптер LMX: ml.lm2:4241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4241) · [nnom_maxpool.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_maxpool.h&lang=ru#line-57) · [Адаптер LMX: ml.lm2:4241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4241)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_e883d751f3e36176).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\SumPool`](../../docs/core_catalog/bindings/ml.lm2#L4265)

  **Форма вызова [`SumPool`](../../docs/core_catalog/bindings/ml.lm2#L4265):**

  ```lm2
  ml\nnom\SumPool(input_k input_s input_pad_type)
  ```

  **Реализация C:** [nnom_sumpool.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_sumpool.c&lang=ru#line-46)

  Источник: [nnom_sumpool.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_sumpool.h&lang=ru#line-40) · [Адаптер LMX: ml.lm2:4241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4241)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_65ea572fc88567fb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\avgpool_run`](../../docs/core_catalog/bindings/ml.lm2#L6825)

  **Форма вызова [`avgpool_run`](../../docs/core_catalog/bindings/ml.lm2#L6825):**

  ```lm2
  ml\nnom\avgpool_run(input_layer)
  ```

  **Реализация C:** [nnom_avgpool.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_avgpool.c&lang=ru#line-82)

  Источник: [nnom_avgpool.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_avgpool.h&lang=ru#line-36) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b4b6b3f2cea7c431).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\avgpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6654)

  API

  **Форма вызова [`avgpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6654):**

  ```lm2
  ml\nnom\avgpool_s(input_config)
  ```

  **Реализация C:** [nnom_avgpool.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_avgpool.c&lang=ru#line-27)

  Источник: [nnom_avgpool.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_avgpool.h&lang=ru#line-38) · [Адаптер LMX: ml.lm2:6648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6648) · [nnom_avgpool.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_avgpool.h&lang=ru#line-39) · [Адаптер LMX: ml.lm2:6648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6648)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_a7f1d37a6e29cf51).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\conv2d_run`](../../docs/core_catalog/bindings/ml.lm2#L6852)

  method

  **Форма вызова [`conv2d_run`](../../docs/core_catalog/bindings/ml.lm2#L6852):**

  ```lm2
  ml\nnom\conv2d_run(input_layer)
  ```

  **Реализация C:** [nnom_conv2d.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=ru#line-250)

  Источник: [nnom_conv2d.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d.h&lang=ru#line-66) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797) · [nnom_conv2d.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d.h&lang=ru#line-67) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_a93424a245a88ca6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\conv2d_s`](../../docs/core_catalog/bindings/ml.lm2#L6497)

  API

  **Форма вызова [`conv2d_s`](../../docs/core_catalog/bindings/ml.lm2#L6497):**

  ```lm2
  ml\nnom\conv2d_s(input_config)
  ```

  <a id="worked-capi_0d261bbe71c3ffac"></a>
  **Пример на LMX · `conv2d_s`**

  Сохраним адрес, возвращённый `conv2d_s`, и проверим его перед обращением к данным.

  ```lm2
  @ml\nnom\nnom_layer_t: address := ml\nnom\conv2d_s(config)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  машинно-дружественный API с суффиксом _s для структурированной конфигурации.

  </details>

  **Реализация C:** [nnom_conv2d.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=ru#line-29)

  Источник: [nnom_conv2d.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=ru#line-28) · [nnom_conv2d.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d.h&lang=ru#line-74) · [Адаптер LMX: ml.lm2:6490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6490)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_0d261bbe71c3ffac).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\conv2d_trans_run`](../../docs/core_catalog/bindings/ml.lm2#L6863)

  method

  **Форма вызова [`conv2d_trans_run`](../../docs/core_catalog/bindings/ml.lm2#L6863):**

  ```lm2
  ml\nnom\conv2d_trans_run(input_layer)
  ```

  **Реализация C:** [nnom_conv2d_trans.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=ru#line-108)

  Источник: [nnom_conv2d_trans.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d_trans.h&lang=ru#line-36) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797) · [nnom_conv2d_trans.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d_trans.h&lang=ru#line-37) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_5c9a262844cf3f2e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\conv2d_trans_s`](../../docs/core_catalog/bindings/ml.lm2#L6504)

  API

  **Форма вызова [`conv2d_trans_s`](../../docs/core_catalog/bindings/ml.lm2#L6504):**

  ```lm2
  ml\nnom\conv2d_trans_s(input_config)
  ```

  **Реализация C:** [nnom_conv2d_trans.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=ru#line-23)

  Источник: [nnom_conv2d_trans.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d_trans.h&lang=ru#line-43) · [Адаптер LMX: ml.lm2:6490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6490) · [nnom_conv2d_trans.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d_trans.h&lang=ru#line-44) · [Адаптер LMX: ml.lm2:6490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6490)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_9bd9e56452ec791a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\dw_conv2d_run`](../../docs/core_catalog/bindings/ml.lm2#L6913)

  **Форма вызова [`dw_conv2d_run`](../../docs/core_catalog/bindings/ml.lm2#L6913):**

  ```lm2
  ml\nnom\dw_conv2d_run(input_layer)
  ```

  **Реализация C:** [nnom_dw_conv2d.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dw_conv2d.c&lang=ru#line-95)

  Источник: [nnom_dw_conv2d.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dw_conv2d.h&lang=ru#line-33) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_627b5df4b8d7471a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\dw_conv2d_s`](../../docs/core_catalog/bindings/ml.lm2#L6511)

  API

  **Форма вызова [`dw_conv2d_s`](../../docs/core_catalog/bindings/ml.lm2#L6511):**

  ```lm2
  ml\nnom\dw_conv2d_s(input_config)
  ```

  **Реализация C:** [nnom_dw_conv2d.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dw_conv2d.c&lang=ru#line-27)

  Источник: [nnom_dw_conv2d.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dw_conv2d.h&lang=ru#line-35) · [Адаптер LMX: ml.lm2:6490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6490) · [nnom_dw_conv2d.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dw_conv2d.h&lang=ru#line-36) · [Адаптер LMX: ml.lm2:6490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6490)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_107c8e98a8918a2e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\global_avgpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6557)

  **Форма вызова [`global_avgpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6557):**

  ```lm2
  ml\nnom\global_avgpool_s(input_config)
  ```

  **Реализация C:** [nnom_global_pool.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=ru#line-33)

  Источник: [nnom_global_pool.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=ru#line-42) · [Адаптер LMX: ml.lm2:6551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6551)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_5913414ae700843a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\global_maxpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6564)

  API

  **Форма вызова [`global_maxpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6564):**

  ```lm2
  ml\nnom\global_maxpool_s(input_config)
  ```

  **Реализация C:** [nnom_global_pool.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=ru#line-23)

  Источник: [nnom_global_pool.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=ru#line-40) · [Адаптер LMX: ml.lm2:6551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6551) · [nnom_global_pool.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=ru#line-41) · [Адаптер LMX: ml.lm2:6551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6551)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_d037d947e3ca8563).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\global_sumpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6570)

  **Форма вызова [`global_sumpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6570):**

  ```lm2
  ml\nnom\global_sumpool_s(input_config)
  ```

  **Реализация C:** [nnom_global_pool.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=ru#line-44)

  Источник: [nnom_global_pool.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=ru#line-43) · [Адаптер LMX: ml.lm2:6551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6551)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_916786ad1381f1d6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\kann_new_weight_conv1d`](../../docs/core_catalog/bindings/ml.lm2#L513)

  **Форма вызова [`kann_new_weight_conv1d`](../../docs/core_catalog/bindings/ml.lm2#L513):**

  ```lm2
  ml\kann\kann_new_weight_conv1d(input_n_out input_n_in input_kernel_len)
  ```

  **Реализация C:** [kann.c:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-673)

  Источник: [kann.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-223) · [Адаптер LMX: ml.lm2:504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-504)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_871b7681e5076004).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:223 (kann: kann_new_weight_conv1d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-223) · [Адаптер LMX: ml.lm2:504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-504)

- [`ml\kann_new_weight_conv2d`](../../docs/core_catalog/bindings/ml.lm2#L500)

  **Форма вызова [`kann_new_weight_conv2d`](../../docs/core_catalog/bindings/ml.lm2#L500):**

  ```lm2
  ml\kann\kann_new_weight_conv2d(input_n_out input_n_in input_k_row input_k_col)
  ```

  **Реализация C:** [kann.c:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-672)

  Источник: [kann.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-222) · [Адаптер LMX: ml.lm2:489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-489)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_cfa57dfb5e831ff7).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:222 (kann: kann_new_weight_conv2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-222) · [Адаптер LMX: ml.lm2:489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-489)

- [`ml\local_avepool_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4403)

  **Форма вызова [`local_avepool_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4403):**

  ```lm2
  ml\nnom\local_avepool_q15_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
  ```

  **Реализация C:** [nnom_local_q15.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-65)

  Источник: [nnom_local.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-543) · [Адаптер LMX: ml.lm2:4370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-543) · [Адаптер LMX: ml.lm2:4370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_1bed58d69db1baf4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:543 (nnom: local_avepool_q15_CHW)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-543) · [Адаптер LMX: ml.lm2:4370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370)

- [`ml\local_avepool_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4423)

  **Форма вызова [`local_avepool_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4423):**

  ```lm2
  ml\nnom\local_avepool_q15_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
  ```

  **Реализация C:** [nnom_local_q15.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-21)

  Источник: [nnom_local.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-527) · [Адаптер LMX: ml.lm2:4370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-527) · [Адаптер LMX: ml.lm2:4370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_5752fc759755568a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:527 (nnom: local_avepool_q15_HWC)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-527) · [Адаптер LMX: ml.lm2:4370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370)

- [`ml\local_avepool_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4909)

  **Форма вызова [`local_avepool_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4909):**

  ```lm2
  ml\nnom\local_avepool_q7_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
  ```

  **Реализация C:** [nnom_local.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-67)

  Источник: [nnom_local.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-83) · [Адаптер LMX: ml.lm2:4876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4876) · [nnom_local.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-83) · [Адаптер LMX: ml.lm2:4876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4876)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_f1fee081f3f8de6d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:83 (nnom: local_avepool_q7_CHW)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-83) · [Адаптер LMX: ml.lm2:4876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4876)

- [`ml\local_avepool_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4930)

  Приведенные ниже function/таблицы частично изменены из CMSIS-NN lib https://github.com/ARM-software/CMSIS_5.

  **Форма вызова [`local_avepool_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4930):**

  ```lm2
  ml\nnom\local_avepool_q7_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
  ```

  **Реализация C:** [nnom_local.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-23)

  Источник: [nnom_local.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-64) · [Адаптер LMX: ml.lm2:4876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4876) · [nnom_local.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-67) · [Адаптер LMX: ml.lm2:4876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4876)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_fa7b98d5cce8863b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:67 (nnom: local_avepool_q7_HWC)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-67) · [Адаптер LMX: ml.lm2:4876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4876)

- [`ml\local_conv_trans_HWC_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4236)

  **Форма вызова [`local_conv_trans_HWC_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4236):**

  ```lm2
  ml\nnom\local_conv_trans_HWC_q15_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  **Реализация C:** [nnom_local_q15.c:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-604)

  Источник: [nnom_local.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-692) · [Адаптер LMX: ml.lm2:4190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4190) · [nnom_local.h:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-707) · [Адаптер LMX: ml.lm2:4190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_d856c336749a3fe6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:692 (nnom: local_conv_trans_HWC_q15_nonsquare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-692) · [Адаптер LMX: ml.lm2:4190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4190)

- [`ml\local_conv_trans_HWC_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4185)

  **Форма вызова [`local_conv_trans_HWC_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4185):**

  ```lm2
  ml\nnom\local_conv_trans_HWC_q7_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  **Реализация C:** [nnom_local.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-605)

  Источник: [nnom_local.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-233) · [Адаптер LMX: ml.lm2:4139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4139) · [nnom_local.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-248) · [Адаптер LMX: ml.lm2:4139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4139)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_a270b6ea6a5b79aa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:233 (nnom: local_conv_trans_HWC_q7_nonsquare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-233) · [Адаптер LMX: ml.lm2:4139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4139)

- [`ml\local_convolve_CHW_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4688)

  **Форма вызова [`local_convolve_CHW_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4688):**

  ```lm2
  ml\nnom\local_convolve_CHW_q15_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  **Реализация C:** [nnom_local_q15.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-497)

  Источник: [nnom_local.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-667) · [Адаптер LMX: ml.lm2:4640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-667) · [Адаптер LMX: ml.lm2:4640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_cfda8a7e6afdaeb4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:667 (nnom: local_convolve_CHW_q15_nonsquare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-667) · [Адаптер LMX: ml.lm2:4640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640)

- [`ml\local_convolve_CHW_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5195)

  **Форма вызова [`local_convolve_CHW_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5195):**

  ```lm2
  ml\nnom\local_convolve_CHW_q7_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  **Реализация C:** [nnom_local.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-497)

  Источник: [nnom_local.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-208) · [Адаптер LMX: ml.lm2:5147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-208) · [Адаптер LMX: ml.lm2:5147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_efe2b540a0a51020).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:208 (nnom: local_convolve_CHW_q7_nonsquare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-208) · [Адаптер LMX: ml.lm2:5147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147)

- [`ml\local_convolve_HWC_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4715)

  **Форма вызова [`local_convolve_HWC_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4715):**

  ```lm2
  ml\nnom\local_convolve_HWC_q15_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  **Реализация C:** [nnom_local_q15.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-420)

  Источник: [nnom_local.h:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-643) · [Адаптер LMX: ml.lm2:4640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-643) · [Адаптер LMX: ml.lm2:4640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_aae3cce675cf2043).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:643 (nnom: local_convolve_HWC_q15_nonsquare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-643) · [Адаптер LMX: ml.lm2:4640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640)

- [`ml\local_convolve_HWC_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5222)

  **Форма вызова [`local_convolve_HWC_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5222):**

  ```lm2
  ml\nnom\local_convolve_HWC_q7_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  **Реализация C:** [nnom_local.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-421)

  Источник: [nnom_local.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-183) · [Адаптер LMX: ml.lm2:5147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-183) · [Адаптер LMX: ml.lm2:5147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_7a70ab1e9c57dd75).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:183 (nnom: local_convolve_HWC_q7_nonsquare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-183) · [Адаптер LMX: ml.lm2:5147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147)

- [`ml\local_depthwise_separable_conv_CHW_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4742)

  **Форма вызова [`local_depthwise_separable_conv_CHW_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4742):**

  ```lm2
  ml\nnom\local_depthwise_separable_conv_CHW_q15_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  **Реализация C:** [nnom_local_q15.c:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-796)

  Источник: [nnom_local.h:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-739) · [Адаптер LMX: ml.lm2:4640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-739) · [Адаптер LMX: ml.lm2:4640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_d2897f108f255f7e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:739 (nnom: local_depthwise_separable_conv_CHW_q15_nonsquare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-739) · [Адаптер LMX: ml.lm2:4640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640)

- [`ml\local_depthwise_separable_conv_CHW_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5249)

  **Форма вызова [`local_depthwise_separable_conv_CHW_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5249):**

  ```lm2
  ml\nnom\local_depthwise_separable_conv_CHW_q7_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  **Реализация C:** [nnom_local.c:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-794)

  Источник: [nnom_local.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-280) · [Адаптер LMX: ml.lm2:5147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-280) · [Адаптер LMX: ml.lm2:5147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_7fc4c3d2e3704bf6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:280 (nnom: local_depthwise_separable_conv_CHW_q7_nonsquare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-280) · [Адаптер LMX: ml.lm2:5147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147)

- [`ml\local_depthwise_separable_conv_HWC_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4769)

  **Форма вызова [`local_depthwise_separable_conv_HWC_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4769):**

  ```lm2
  ml\nnom\local_depthwise_separable_conv_HWC_q15_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  **Реализация C:** [nnom_local_q15.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-724)

  Источник: [nnom_local.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-714) · [Адаптер LMX: ml.lm2:4640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640) · [nnom_local.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-714) · [Адаптер LMX: ml.lm2:4640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_21748bc3c4387762).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:714 (nnom: local_depthwise_separable_conv_HWC_q15_nonsquare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-714) · [Адаптер LMX: ml.lm2:4640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4640)

- [`ml\local_depthwise_separable_conv_HWC_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5276)

  **Форма вызова [`local_depthwise_separable_conv_HWC_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5276):**

  ```lm2
  ml\nnom\local_depthwise_separable_conv_HWC_q7_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  **Реализация C:** [nnom_local.c:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-722)

  Источник: [nnom_local.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-255) · [Адаптер LMX: ml.lm2:5147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147) · [nnom_local.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-255) · [Адаптер LMX: ml.lm2:5147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_f7c0467fd2f7dc53).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:255 (nnom: local_depthwise_separable_conv_HWC_q7_nonsquare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-255) · [Адаптер LMX: ml.lm2:5147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5147)

- [`ml\local_maxpool_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4542)

  **Форма вызова [`local_maxpool_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4542):**

  ```lm2
  ml\nnom\local_maxpool_q15_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  **Реализация C:** [nnom_local_q15.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-156)

  Источник: [nnom_local.h:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-574) · [Адаптер LMX: ml.lm2:4511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4511) · [nnom_local.h:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-574) · [Адаптер LMX: ml.lm2:4511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4511)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_408d82f162886641).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:574 (nnom: local_maxpool_q15_CHW)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-574) · [Адаптер LMX: ml.lm2:4511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4511)

- [`ml\local_maxpool_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4561)

  **Форма вызова [`local_maxpool_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4561):**

  ```lm2
  ml\nnom\local_maxpool_q15_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  **Реализация C:** [nnom_local_q15.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-112)

  Источник: [nnom_local.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-559) · [Адаптер LMX: ml.lm2:4511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4511) · [nnom_local.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-559) · [Адаптер LMX: ml.lm2:4511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4511)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_f443cabe83bb9114).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:559 (nnom: local_maxpool_q15_HWC)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-559) · [Адаптер LMX: ml.lm2:4511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4511)

- [`ml\local_maxpool_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4966)

  **Форма вызова [`local_maxpool_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4966):**

  ```lm2
  ml\nnom\local_maxpool_q7_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  **Реализация C:** [nnom_local.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-158)

  Источник: [nnom_local.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-115) · [Адаптер LMX: ml.lm2:4935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-115) · [Адаптер LMX: ml.lm2:4935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_4ffc1ce146e3a577).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:115 (nnom: local_maxpool_q7_CHW)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-115) · [Адаптер LMX: ml.lm2:4935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935)

- [`ml\local_maxpool_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4986)

  изменено из CMSIS-NN test_ref

  **Форма вызова [`local_maxpool_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4986):**

  ```lm2
  ml\nnom\local_maxpool_q7_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  **Реализация C:** [nnom_local.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-114)

  Источник: [nnom_local.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-99) · [Адаптер LMX: ml.lm2:4935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-100) · [Адаптер LMX: ml.lm2:4935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_4adb7d56989960f2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:100 (nnom: local_maxpool_q7_HWC)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-100) · [Адаптер LMX: ml.lm2:4935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935)

- [`ml\local_sumpool_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4443)

  **Форма вызова [`local_sumpool_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4443):**

  ```lm2
  ml\nnom\local_sumpool_q15_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
  ```

  **Реализация C:** [nnom_local_q15.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-277)

  Источник: [nnom_local.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-605) · [Адаптер LMX: ml.lm2:4370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-605) · [Адаптер LMX: ml.lm2:4370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_40b437190c6ce622).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:605 (nnom: local_sumpool_q15_CHW)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-605) · [Адаптер LMX: ml.lm2:4370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370)

- [`ml\local_sumpool_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4463)

  **Форма вызова [`local_sumpool_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4463):**

  ```lm2
  ml\nnom\local_sumpool_q15_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
  ```

  **Реализация C:** [nnom_local_q15.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-203)

  Источник: [nnom_local.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-589) · [Адаптер LMX: ml.lm2:4370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-589) · [Адаптер LMX: ml.lm2:4370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_7a90846fde5fd2d4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:589 (nnom: local_sumpool_q15_HWC)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-589) · [Адаптер LMX: ml.lm2:4370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370)

- [`ml\local_sumpool_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L5005)

  **Форма вызова [`local_sumpool_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L5005):**

  ```lm2
  ml\nnom\local_sumpool_q7_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  **Реализация C:** [nnom_local.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-279)

  Источник: [nnom_local.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-145) · [Адаптер LMX: ml.lm2:4935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-145) · [Адаптер LMX: ml.lm2:4935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_fc4cd25a95722229).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:145 (nnom: local_sumpool_q7_CHW)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-145) · [Адаптер LMX: ml.lm2:4935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935)

- [`ml\local_sumpool_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L5024)

  **Форма вызова [`local_sumpool_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L5024):**

  ```lm2
  ml\nnom\local_sumpool_q7_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  **Реализация C:** [nnom_local.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-206)

  Источник: [nnom_local.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-130) · [Адаптер LMX: ml.lm2:4935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935) · [nnom_local.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-130) · [Адаптер LMX: ml.lm2:4935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b060a1ac8c5c4e8b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:130 (nnom: local_sumpool_q7_HWC)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-130) · [Адаптер LMX: ml.lm2:4935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4935)

- [`ml\maxpool_run`](../../docs/core_catalog/bindings/ml.lm2#L6953)

  **Форма вызова [`maxpool_run`](../../docs/core_catalog/bindings/ml.lm2#L6953):**

  ```lm2
  ml\nnom\maxpool_run(input_layer)
  ```

  **Реализация C:** [nnom_maxpool.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_maxpool.c&lang=ru#line-134)

  Источник: [nnom_maxpool.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_maxpool.h&lang=ru#line-53) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_a5a2f23e1621dee7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\maxpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6660)

  API

  **Форма вызова [`maxpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6660):**

  ```lm2
  ml\nnom\maxpool_s(input_config)
  ```

  **Реализация C:** [nnom_maxpool.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_maxpool.c&lang=ru#line-27)

  Источник: [nnom_maxpool.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_maxpool.h&lang=ru#line-55) · [Адаптер LMX: ml.lm2:6648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6648) · [nnom_maxpool.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_maxpool.h&lang=ru#line-56) · [Адаптер LMX: ml.lm2:6648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6648)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_0b65c94c7823725a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\sumpool_run`](../../docs/core_catalog/bindings/ml.lm2#L7017)

  объединение сумм, format Q с динамическим изменением, должен использоваться на последнем уровне перед softmax в текущей версии

  **Форма вызова [`sumpool_run`](../../docs/core_catalog/bindings/ml.lm2#L7017):**

  ```lm2
  ml\nnom\sumpool_run(input_layer)
  ```

  **Реализация C:** [nnom_sumpool.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_sumpool.c&lang=ru#line-73)

  Источник: [nnom_sumpool.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_sumpool.c&lang=ru#line-72) · [nnom_sumpool.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_sumpool.h&lang=ru#line-36) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_fdc32026d48dbc88).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\sumpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6666)

  API

  **Форма вызова [`sumpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6666):**

  ```lm2
  ml\nnom\sumpool_s(input_config)
  ```

  **Реализация C:** [nnom_sumpool.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_sumpool.c&lang=ru#line-22)

  Источник: [nnom_sumpool.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_sumpool.h&lang=ru#line-38) · [Адаптер LMX: ml.lm2:6648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6648) · [nnom_sumpool.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_sumpool.h&lang=ru#line-39) · [Адаптер LMX: ml.lm2:6648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6648)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_9ef586fe6bf43d25).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

<a id="family-layer"></a>
### Слои и выполнение модели

| Аргументы | Назначение и использование |
| --- | --- |
| `layer`, `in` | Существующий слой либо входной узел при построении слоя свёртки. |
| `n_flt`, `filter_size`, `k_size`, `k_rows`, `k_cols`, `input_length` | Число фильтров, размеры ядра и длина входа. |
| `stride`, `stride_r`, `stride_c`, `padding`, `pad`, `pad_r`, `pad_c`, `dilation` | Шаг, дополнение границ и dilation по соответствующим осям. |

- [`ml\avgpool_build`](../../docs/core_catalog/bindings/ml.lm2#L6820)

  **Форма вызова [`avgpool_build`](../../docs/core_catalog/bindings/ml.lm2#L6820):**

  ```lm2
  ml\nnom\avgpool_build(input_layer)
  ```

  **Реализация C:** [nnom_avgpool.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_avgpool.c&lang=ru#line-65)

  Источник: [nnom_layers.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-143) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b315f5ec8287d934).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\avgpooling_build`](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_700b76a322c16251)

  method

  **Форма вызова `avgpooling_build`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [nnom_avgpool.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_avgpool.h&lang=ru#line-34) · [Описание LMX: nnom_nnom.lmx:118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnnom_nnom.lmx&lang=ru#line-118) · [nnom_avgpool.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_avgpool.h&lang=ru#line-35) · [Описание LMX: nnom_nnom.lmx:118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnnom_nnom.lmx&lang=ru#line-118)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_700b76a322c16251).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\conv2d_build`](../../docs/core_catalog/bindings/ml.lm2#L6841)

  **Форма вызова [`conv2d_build`](../../docs/core_catalog/bindings/ml.lm2#L6841):**

  ```lm2
  ml\nnom\conv2d_build(input_layer)
  ```

  **Реализация C:** [nnom_conv2d.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=ru#line-196)

  Источник: [nnom_conv2d.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d.h&lang=ru#line-68) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_bc35a819feb51921).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\conv2d_trans_build`](../../docs/core_catalog/bindings/ml.lm2#L6857)

  **Форма вызова [`conv2d_trans_build`](../../docs/core_catalog/bindings/ml.lm2#L6857):**

  ```lm2
  ml\nnom\conv2d_trans_build(input_layer)
  ```

  **Реализация C:** [nnom_conv2d_trans.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=ru#line-60)

  Источник: [nnom_conv2d_trans.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d_trans.h&lang=ru#line-38) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_8bd5c8a849d86c56).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\conv_output_length`](../../docs/core_catalog/bindings/ml.lm2#L5980)

  утилиты

  **Форма вызова [`conv_output_length`](../../docs/core_catalog/bindings/ml.lm2#L5980):**

  ```lm2
  ml\nnom\conv_output_length(input_input_length input_filter_size input_padding input_stride input_dilation)
  ```

  <a id="worked-capi_032f6e5c78f77aff"></a>
  **Пример на LMX · `conv_output_length`**

  Сравним результат `conv_output_length` с порогом 16, включая саму границу.

  ```lm2
  uint32_t: measured := ml\nnom\conv_output_length(input_length filter_size padding stride dilation)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  реализация кераса.
  источник: https://github.com/keras-team/keras/blob/7a39b6c62d43c25472b2c2476bd2a8983ae4f682/keras/utils/conv_utils.py#L85

  </details>

  **Реализация C:** [nnom_conv2d.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=ru#line-183)

  Источник: [nnom_conv2d.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=ru#line-181) · [nnom_conv2d.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d.h&lang=ru#line-71) · [Адаптер LMX: ml.lm2:5966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5966)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_032f6e5c78f77aff).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\conv_trans_output_length`](../../docs/core_catalog/bindings/ml.lm2#L5990)

  утилиты

  **Форма вызова [`conv_trans_output_length`](../../docs/core_catalog/bindings/ml.lm2#L5990):**

  ```lm2
  ml\nnom\conv_trans_output_length(input_input_length input_filter_size input_padding input_stride input_dilation)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  утилиты, method кераса https://github.com/keras-team/keras/blob/7a39b6c62d43c25472b2c2476bd2a8983ae4f682/keras/utils/conv_utils.py#L114
  https://github.com/tensorflow/tensorflow/blob/2b96f3662bd776e277f86997659e61046b56c315/tensorflow/python/layers/utils.py#L156

  </details>

  **Реализация C:** [nnom_conv2d_trans.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=ru#line-52)

  Источник: [nnom_conv2d_trans.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=ru#line-49) · [nnom_conv2d_trans.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d_trans.h&lang=ru#line-40) · [Адаптер LMX: ml.lm2:5966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5966)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_5effbaa04c5f3e97).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\dw_conv2d_build`](../../docs/core_catalog/bindings/ml.lm2#L6908)

  method

  **Форма вызова [`dw_conv2d_build`](../../docs/core_catalog/bindings/ml.lm2#L6908):**

  ```lm2
  ml\nnom\dw_conv2d_build(input_layer)
  ```

  **Реализация C:** [nnom_dw_conv2d.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dw_conv2d.c&lang=ru#line-53)

  Источник: [nnom_dw_conv2d.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dw_conv2d.h&lang=ru#line-31) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797) · [nnom_dw_conv2d.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dw_conv2d.h&lang=ru#line-32) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_6b140c4bff2eac4a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\global_pool_build`](../../docs/core_catalog/bindings/ml.lm2#L6930)

  method

  **Форма вызова [`global_pool_build`](../../docs/core_catalog/bindings/ml.lm2#L6930):**

  ```lm2
  ml\nnom\global_pool_build(input_layer)
  ```

  **Реализация C:** [nnom_global_pool.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=ru#line-106)

  Источник: [nnom_global_pool.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=ru#line-37) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797) · [nnom_global_pool.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=ru#line-38) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_905a1895b075a791).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\kann_layer_conv1d`](../../docs/core_catalog/bindings/ml.lm2#L1200)

  **Форма вызова [`kann_layer_conv1d`](../../docs/core_catalog/bindings/ml.lm2#L1200):**

  ```lm2
  ml\kann\kann_layer_conv1d(input_in input_n_flt input_k_size input_stride input_pad)
  ```

  **Реализация C:** [kann.c:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-756)

  Источник: [kann.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-215) · [Адаптер LMX: ml.lm2:1186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1186)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_ebe1036791aff840).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:215 (kann: kann_layer_conv1d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-215) · [Адаптер LMX: ml.lm2:1186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1186)

- [`ml\kann_layer_conv2d`](../../docs/core_catalog/bindings/ml.lm2#L1251)

  **Форма вызова [`kann_layer_conv2d`](../../docs/core_catalog/bindings/ml.lm2#L1251):**

  ```lm2
  ml\kann\kann_layer_conv2d(input_in input_n_flt input_k_rows input_k_cols input_stride_r input_stride_c input_pad_r input_pad_c)
  ```

  **Реализация C:** [kann.c:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-749)

  Источник: [kann.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-214) · [Адаптер LMX: ml.lm2:1230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1230)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_7d31f94c2ec246a4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:214 (kann: kann_layer_conv2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-214) · [Адаптер LMX: ml.lm2:1230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1230)

- [`ml\maxpool_build`](../../docs/core_catalog/bindings/ml.lm2#L6948)

  method

  **Форма вызова [`maxpool_build`](../../docs/core_catalog/bindings/ml.lm2#L6948):**

  ```lm2
  ml\nnom\maxpool_build(input_layer)
  ```

  **Реализация C:** [nnom_maxpool.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_maxpool.c&lang=ru#line-101)

  Источник: [nnom_maxpool.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_maxpool.h&lang=ru#line-51) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797) · [nnom_maxpool.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_maxpool.h&lang=ru#line-52) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_a220b2beb5d5ba6c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Pooling layer (англ.)](https://en.wikipedia.org/wiki/Pooling_layer) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\sumpool_build`](../../docs/core_catalog/bindings/ml.lm2#L7011)

  method

  **Форма вызова [`sumpool_build`](../../docs/core_catalog/bindings/ml.lm2#L7011):**

  ```lm2
  ml\nnom\sumpool_build(input_layer)
  ```

  **Реализация C:** [nnom_sumpool.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_sumpool.c&lang=ru#line-60)

  Источник: [nnom_sumpool.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_sumpool.h&lang=ru#line-34) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797) · [nnom_sumpool.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_sumpool.h&lang=ru#line-35) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_d48fceb1a8b718ef).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

<a id="family-allocate-3"></a>
### Подготовка и освобождение памяти

**Аргументы:** `layer` — Слой свёртки, рабочая память которого освобождается.

- [`ml\conv2d_free`](../../docs/core_catalog/bindings/ml.lm2#L6846)

  **Форма вызова [`conv2d_free`](../../docs/core_catalog/bindings/ml.lm2#L6846):**

  ```lm2
  ml\nnom\conv2d_free(input_layer)
  ```

  <a id="worked-capi_ca165b49f3865489"></a>
  **Пример на LMX · `conv2d_free`**

  Вызовем `conv2d_free` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  ml\nnom\nnom_status_t: observed := ml\nnom\conv2d_free(layer)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [nnom_conv2d.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=ru#line-237)

  Источник: [nnom_conv2d.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d.h&lang=ru#line-69) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_ca165b49f3865489).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

<a id="purpose-recurrent"></a>
## Рекуррентные слои

| Аргументы | Назначение и использование |
| --- | --- |
| `cell`, `layer`, `config` | Рекуррентная ячейка/слой и её конфигурация. |
| `in`, `h0`, `n1`, `rnn_flag` | Входной узел, начальное скрытое состояние, число нейронов и режим рекуррентной обработки. |
| `offset`, `par` | Смещение и массив параметров при построении слоя из существующих весов. |

- [`ml\gru_cell_build`](../../docs/core_catalog/bindings/ml.lm2#L7142)

  buffer состояния и форма вычислительного buffer ячейки

  **Форма вызова [`gru_cell_build`](../../docs/core_catalog/bindings/ml.lm2#L7142):**

  ```lm2
  ml\nnom\gru_cell_build(input_cell)
  ```

  **Реализация C:** [nnom_gru_cell.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=ru#line-59)

  Источник: [nnom_gru_cell.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=ru#line-58) · [nnom_gru_cell.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_gru_cell.h&lang=ru#line-53) · [Адаптер LMX: ml.lm2:7136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7136)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_cead04f548dd7a16).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\gru_cell_free`](../../docs/core_catalog/bindings/ml.lm2#L7147)

  **Форма вызова [`gru_cell_free`](../../docs/core_catalog/bindings/ml.lm2#L7147):**

  ```lm2
  ml\nnom\gru_cell_free(input_cell)
  ```

  **Реализация C:** [nnom_gru_cell.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=ru#line-53)

  Источник: [nnom_gru_cell.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_gru_cell.h&lang=ru#line-52) · [Адаптер LMX: ml.lm2:7136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7136)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_4d6be1710260f93d).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\gru_cell_run`](../../docs/core_catalog/bindings/ml.lm2#L7152)

  **Форма вызова [`gru_cell_run`](../../docs/core_catalog/bindings/ml.lm2#L7152):**

  ```lm2
  ml\nnom\gru_cell_run(input_cell)
  ```

  **Реализация C — варианты исходников:** [nnom_gru_cell.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=ru#line-119) · [nnom_gru_cell.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=ru#line-231)

  Источник: [nnom_gru_cell.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_gru_cell.h&lang=ru#line-54) · [Адаптер LMX: ml.lm2:7136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7136)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_f6c4ee06d263f9bf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\gru_cell_s`](../../docs/core_catalog/bindings/ml.lm2#L6582)

  грю

  **Форма вызова [`gru_cell_s`](../../docs/core_catalog/bindings/ml.lm2#L6582):**

  ```lm2
  ml\nnom\gru_cell_s(input_config)
  ```

  <a id="worked-capi_2b8e9b65e34516af"></a>
  **Пример на LMX · `gru_cell_s`**

  Сохраним адрес, возвращённый `gru_cell_s`, и проверим его перед обращением к данным.

  ```lm2
  @ml\nnom\nnom_rnn_cell_t: address := ml\nnom\gru_cell_s(config)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [nnom_gru_cell.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=ru#line-27)

  Источник: [nnom_gru_cell.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_gru_cell.h&lang=ru#line-49) · [Адаптер LMX: ml.lm2:6575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6575) · [nnom_gru_cell.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_gru_cell.h&lang=ru#line-50) · [Адаптер LMX: ml.lm2:6575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6575)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_2b8e9b65e34516af).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\kann_layer_gru`](../../docs/core_catalog/bindings/ml.lm2#L1110)

  **Форма вызова [`kann_layer_gru`](../../docs/core_catalog/bindings/ml.lm2#L1110):**

  ```lm2
  ml\kann\kann_layer_gru(input_in input_n1 input_rnn_flag)
  ```

  **Реализация C:** [kann.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-694)

  Источник: [kann.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-213) · [Адаптер LMX: ml.lm2:1101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1101)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_ddaf17ea1b0d3ae3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:213 (kann: kann_layer_gru)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-213) · [Адаптер LMX: ml.lm2:1101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1101)

- [`ml\kann_layer_gru2`](../../docs/core_catalog/bindings/ml.lm2#L1037)

  **Форма вызова [`kann_layer_gru2`](../../docs/core_catalog/bindings/ml.lm2#L1037):**

  ```lm2
  ml\kann\kann_layer_gru2(input_offset input_par input_in input_h0 input_rnn_flag)
  ```

  **Реализация C:** [kann.c:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-619)

  Источник: [kann.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-230) · [Адаптер LMX: ml.lm2:1023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1023)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_cd5a75817eead49e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:230 (kann: kann_layer_gru2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-230) · [Адаптер LMX: ml.lm2:1023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1023)

- [`ml\kann_layer_lstm`](../../docs/core_catalog/bindings/ml.lm2#L1117)

  **Форма вызова [`kann_layer_lstm`](../../docs/core_catalog/bindings/ml.lm2#L1117):**

  ```lm2
  ml\kann\kann_layer_lstm(input_in input_n1 input_rnn_flag)
  ```

  **Реализация C:** [kann.c:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-707)

  Источник: [kann.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-212) · [Адаптер LMX: ml.lm2:1101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1101)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_84523910109e65c8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Долгая краткосрочная память](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BB%D0%B3%D0%B0%D1%8F_%D0%BA%D1%80%D0%B0%D1%82%D0%BA%D0%BE%D1%81%D1%80%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:212 (kann: kann_layer_lstm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-212) · [Адаптер LMX: ml.lm2:1101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1101)

- [`ml\kann_layer_rnn`](../../docs/core_catalog/bindings/ml.lm2#L1124)

  **Форма вызова [`kann_layer_rnn`](../../docs/core_catalog/bindings/ml.lm2#L1124):**

  ```lm2
  ml\kann\kann_layer_rnn(input_in input_n1 input_rnn_flag)
  ```

  **Реализация C:** [kann.c:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-686)

  Источник: [kann.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-211) · [Адаптер LMX: ml.lm2:1101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1101)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_e9efbc4031a6bc95).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:211 (kann: kann_layer_rnn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-211) · [Адаптер LMX: ml.lm2:1101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1101)

- [`ml\kann_layer_rnn2`](../../docs/core_catalog/bindings/ml.lm2#L1047)

  **Форма вызова [`kann_layer_rnn2`](../../docs/core_catalog/bindings/ml.lm2#L1047):**

  ```lm2
  ml\kann\kann_layer_rnn2(input_offset input_par input_in input_h0 input_rnn_flag)
  ```

  **Реализация C:** [kann.c:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-601)

  Источник: [kann.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-229) · [Адаптер LMX: ml.lm2:1023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1023)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_1b39da2d0e0285b7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:229 (kann: kann_layer_rnn2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-229) · [Адаптер LMX: ml.lm2:1023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1023)

- [`ml\kann_rnn_end`](../../docs/core_catalog/bindings/ml.lm2#L1802)

  **Форма вызова [`kann_rnn_end`](../../docs/core_catalog/bindings/ml.lm2#L1802):**

  ```lm2
  ml\kann\kann_rnn_end(input_a)
  ```

  **Реализация C:** [kann.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-218)

  Источник: [kann.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-180) · [Адаптер LMX: ml.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1786)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_9a5589fb03d23b7d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:180 (kann: kann_rnn_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-180) · [Адаптер LMX: ml.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1786)

- [`ml\kann_rnn_start`](../../docs/core_catalog/bindings/ml.lm2#L1808)

  Подготовьте RNN к непрерывной подаче.

  **Форма вызова [`kann_rnn_start`](../../docs/core_catalog/bindings/ml.lm2#L1808):**

  ```lm2
  ml\kann\kann_rnn_start(input_a)
  ```

  **Реализация C:** [kann.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-202)

  Источник: [kann.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-173) · [Адаптер LMX: ml.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1786) · [kann.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-178) · [Адаптер LMX: ml.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1786)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_93e9f7f09fae7151).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:178 (kann: kann_rnn_start)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-178) · [Адаптер LMX: ml.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1786)

- [`ml\lstm_cell_free`](../../docs/core_catalog/bindings/ml.lm2#L7157)

  **Форма вызова [`lstm_cell_free`](../../docs/core_catalog/bindings/ml.lm2#L7157):**

  ```lm2
  ml\nnom\lstm_cell_free(input_cell)
  ```

  **Реализация C:** [nnom_lstm_cell.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=ru#line-57)

  Источник: [nnom_lstm_cell.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_lstm_cell.h&lang=ru#line-56) · [Адаптер LMX: ml.lm2:7136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7136)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_f44b3b92028ee8aa).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Долгая краткосрочная память](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BB%D0%B3%D0%B0%D1%8F_%D0%BA%D1%80%D0%B0%D1%82%D0%BA%D0%BE%D1%81%D1%80%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\lstm_cell_q7_q15_build`](../../docs/core_catalog/bindings/ml.lm2#L7163)

  buffer состояния и форма вычислительного buffer ячейки

  **Форма вызова [`lstm_cell_q7_q15_build`](../../docs/core_catalog/bindings/ml.lm2#L7163):**

  ```lm2
  ml\nnom\lstm_cell_q7_q15_build(input_cell)
  ```

  **Реализация C:** [nnom_lstm_cell.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=ru#line-87)

  Источник: [nnom_lstm_cell.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=ru#line-86) · [nnom_lstm_cell.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_lstm_cell.h&lang=ru#line-57) · [Адаптер LMX: ml.lm2:7136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7136)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_bce640b5ca2ea43a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Долгая краткосрочная память](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BB%D0%B3%D0%B0%D1%8F_%D0%BA%D1%80%D0%B0%D1%82%D0%BA%D0%BE%D1%81%D1%80%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\lstm_cell_q7_q15_run`](../../docs/core_catalog/bindings/ml.lm2#L7169)

  Q7 ввод-вывод Q7 веса Q15 состояния и промежуточный buffer

  **Форма вызова [`lstm_cell_q7_q15_run`](../../docs/core_catalog/bindings/ml.lm2#L7169):**

  ```lm2
  ml\nnom\lstm_cell_q7_q15_run(input_cell)
  ```

  **Реализация C — варианты исходников:** [nnom_lstm_cell.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=ru#line-121) · [nnom_lstm_cell.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=ru#line-230)

  Источник: [nnom_lstm_cell.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=ru#line-118) · [nnom_lstm_cell.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_lstm_cell.h&lang=ru#line-58) · [Адаптер LMX: ml.lm2:7136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7136)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_44b0f0afab157e7f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Долгая краткосрочная память](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BB%D0%B3%D0%B0%D1%8F_%D0%BA%D1%80%D0%B0%D1%82%D0%BA%D0%BE%D1%81%D1%80%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\lstm_cell_s`](../../docs/core_catalog/bindings/ml.lm2#L6622)

  LSTM

  **Форма вызова [`lstm_cell_s`](../../docs/core_catalog/bindings/ml.lm2#L6622):**

  ```lm2
  ml\nnom\lstm_cell_s(input_config)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LSTM RNN
  unit = форма вывода, type активации

  </details>

  **Реализация C:** [nnom_lstm_cell.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=ru#line-30)

  Источник: [nnom_lstm_cell.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=ru#line-27) · [nnom_lstm_cell.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_lstm_cell.h&lang=ru#line-53) · [Адаптер LMX: ml.lm2:6615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6615)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_235e70255d7117bf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Долгая краткосрочная память](https://ru.wikipedia.org/wiki/%D0%94%D0%BE%D0%BB%D0%B3%D0%B0%D1%8F_%D0%BA%D1%80%D0%B0%D1%82%D0%BA%D0%BE%D1%81%D1%80%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\rnn_build`](../../docs/core_catalog/bindings/ml.lm2#L6979)

  **Форма вызова [`rnn_build`](../../docs/core_catalog/bindings/ml.lm2#L6979):**

  ```lm2
  ml\nnom\rnn_build(input_layer)
  ```

  **Реализация C:** [nnom_rnn.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_rnn.c&lang=ru#line-85)

  Источник: [nnom_rnn.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_rnn.h&lang=ru#line-78) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_5fe943347f07293d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\rnn_free`](../../docs/core_catalog/bindings/ml.lm2#L6984)

  **Форма вызова [`rnn_free`](../../docs/core_catalog/bindings/ml.lm2#L6984):**

  ```lm2
  ml\nnom\rnn_free(input_layer)
  ```

  **Реализация C:** [nnom_rnn.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_rnn.c&lang=ru#line-72)

  Источник: [nnom_rnn.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_rnn.h&lang=ru#line-79) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_5db5e62420f1d8c5).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\rnn_run`](../../docs/core_catalog/bindings/ml.lm2#L6989)

  **Форма вызова [`rnn_run`](../../docs/core_catalog/bindings/ml.lm2#L6989):**

  ```lm2
  ml\nnom\rnn_run(input_layer)
  ```

  **Реализация C:** [nnom_rnn.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_rnn.c&lang=ru#line-135)

  Источник: [nnom_rnn.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_rnn.h&lang=ru#line-77) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_9a63beb3031bf751).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\rnn_s`](../../docs/core_catalog/bindings/ml.lm2#L5492)

  слой рнн

  **Форма вызова [`rnn_s`](../../docs/core_catalog/bindings/ml.lm2#L5492):**

  ```lm2
  ml\nnom\rnn_s(input_cell input_config)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  RNN

  </details>

  **Реализация C:** [nnom_rnn.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_rnn.c&lang=ru#line-27)

  Источник: [nnom_rnn.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_rnn.c&lang=ru#line-26) · [nnom_rnn.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_rnn.h&lang=ru#line-74) · [Адаптер LMX: ml.lm2:5484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5484)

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

- [`ml\BaseLayer`](../../docs/core_catalog/bindings/ml.lm2#L6406)

  **Форма вызова [`BaseLayer`](../../docs/core_catalog/bindings/ml.lm2#L6406):**

  ```lm2
  ml\nnom\BaseLayer()
  ```

  **Реализация C:** [nnom_baselayer.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=ru#line-32)

  Источник: [nnom_baselayer.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_baselayer.h&lang=ru#line-37) · [Адаптер LMX: ml.lm2:6401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6401)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_879a6f3c3a9ac4b5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\Dense`](../../docs/core_catalog/bindings/ml.lm2#L5891)

  полностью связный, плотный

  **Форма вызова [`Dense`](../../docs/core_catalog/bindings/ml.lm2#L5891):**

  ```lm2
  ml\nnom\Dense(input_output_unit input_w input_b)
  ```

  **Реализация C:** [nnom_dense.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dense.c&lang=ru#line-72)

  Источник: [nnom_layers.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-118) · [Адаптер LMX: ml.lm2:5881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5881) · [nnom_dense.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dense.h&lang=ru#line-57) · [Адаптер LMX: ml.lm2:5881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5881)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b5a683238367e985).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\Input`](../../docs/core_catalog/bindings/ml.lm2#L4278)

  API слоев ****** (сводка по файлам каждого отдельного слоя)

  **Форма вызова [`Input`](../../docs/core_catalog/bindings/ml.lm2#L4278):**

  ```lm2
  ml\nnom\Input(input_input_shape input_p_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ввод/вывод

  </details>

  **Реализация C:** [nnom_input.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_input.c&lang=ru#line-73)

  Источник: [nnom_layers.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-70) · [Адаптер LMX: ml.lm2:4270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4270) · [nnom_input.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_input.h&lang=ru#line-50) · [Адаптер LMX: ml.lm2:4270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4270)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b3305d4318f040dc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\Output`](../../docs/core_catalog/bindings/ml.lm2#L4289)

  **Форма вызова [`Output`](../../docs/core_catalog/bindings/ml.lm2#L4289):**

  ```lm2
  ml\nnom\Output(input_output_shape input_p_buf)
  ```

  **Реализация C:** [nnom_output.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_output.c&lang=ru#line-37)

  Источник: [nnom_output.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_output.h&lang=ru#line-37) · [Адаптер LMX: ml.lm2:4282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4282)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_7b968485d5f1165c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\baselayer_s`](../../docs/core_catalog/bindings/ml.lm2#L6610)

  API

  **Форма вызова [`baselayer_s`](../../docs/core_catalog/bindings/ml.lm2#L6610):**

  ```lm2
  ml\nnom\baselayer_s(input_config)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  этот слой копирует входные данные на выходные

  </details>

  **Реализация C:** [nnom_baselayer.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=ru#line-24)

  Источник: [nnom_baselayer.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=ru#line-22) · [nnom_baselayer.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_baselayer.h&lang=ru#line-35) · [Адаптер LMX: ml.lm2:6604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6604)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_85e99524301a214e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\check_model_version`](../../docs/core_catalog/bindings/ml.lm2#L7326)

  проверить версию

  **Форма вызова [`check_model_version`](../../docs/core_catalog/bindings/ml.lm2#L7326):**

  ```lm2
  ml\nnom\check_model_version(input_model_version)
  ```

  <a id="worked-capi_b59815fbe3f89038"></a>
  **Пример на LMX · `check_model_version`**

  Вызовем `check_model_version` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  ml\nnom\nnom_status_t: observed := ml\nnom\check_model_version(model_version)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [nnom.c:1091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-1091)

  Источник: [nnom.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-401) · [Адаптер LMX: ml.lm2:7320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7320) · [nnom.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-402) · [Адаптер LMX: ml.lm2:7320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7320)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b59815fbe3f89038).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom.h:402 (nnom: check_model_version)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-402) · [Адаптер LMX: ml.lm2:7320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7320)

- [`ml\default_build`](../../docs/core_catalog/bindings/ml.lm2#L6880)

  method

  **Форма вызова [`default_build`](../../docs/core_catalog/bindings/ml.lm2#L6880):**

  ```lm2
  ml\nnom\default_build(input_layer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это вызов, пока форма вывода не определена.
  это установит выходную форму так же, как и входную форму, и установит только основной IO, его, конечно, нельзя использовать в качестве первого слоя...

  </details>

  **Реализация C:** [nnom_baselayer.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=ru#line-64)

  Источник: [nnom_baselayer.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=ru#line-61) · [nnom_baselayer.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_baselayer.h&lang=ru#line-31) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_ec892534d84d7f2d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\dense_build`](../../docs/core_catalog/bindings/ml.lm2#L6891)

  **Форма вызова [`dense_build`](../../docs/core_catalog/bindings/ml.lm2#L6891):**

  ```lm2
  ml\nnom\dense_build(input_layer)
  ```

  **Реализация C:** [nnom_dense.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dense.c&lang=ru#line-138)

  Источник: [nnom_dense.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dense.h&lang=ru#line-52) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_261d3653ea76cab2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\dense_run`](../../docs/core_catalog/bindings/ml.lm2#L6902)

  **Форма вызова [`dense_run`](../../docs/core_catalog/bindings/ml.lm2#L6902):**

  ```lm2
  ml\nnom\dense_run(input_layer)
  ```

  **Реализация C:** [nnom_dense.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dense.c&lang=ru#line-190)

  Источник: [nnom_dense.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dense.h&lang=ru#line-53) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_d88ace2fc91d6e4e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\dense_s`](../../docs/core_catalog/bindings/ml.lm2#L6534)

  API

  **Форма вызова [`dense_s`](../../docs/core_catalog/bindings/ml.lm2#L6534):**

  ```lm2
  ml\nnom\dense_s(input_config)
  ```

  **Реализация C:** [nnom_dense.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dense.c&lang=ru#line-27)

  Источник: [nnom_dense.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dense.h&lang=ru#line-55) · [Адаптер LMX: ml.lm2:6528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6528) · [nnom_dense.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dense.h&lang=ru#line-56) · [Адаптер LMX: ml.lm2:6528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6528)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_17718a848611767f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\forward_propagation`](../../docs/core_catalog/bindings/ml.lm2#L133)

  **Форма вызова [`forward_propagation`](../../docs/core_catalog/bindings/ml.lm2#L133):**

  ```lm2
  ml\afan_neural_network\forward_propagation(input_network input_input)
  ```

  **Реализация C:** [neural_network.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-145)

  Источник: [neural_network.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=ru#line-50) · [Адаптер LMX: ml.lm2:126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-126)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#method-capi_ed0faad8871e1ca0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: afan_neural_network](https://github.com/afan0918/Neural-Network)

  <a id="scenario-more_science_linear_neuron"></a>
  **Нейрон с заданными весом и смещением**

  Создадим входной и выходной слои по одному нейрону. Для линейной активации зададим вес 2 и смещение 1, чтобы сеть вычисляла y=2x+1.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/micro_mlp_afan_neural_network.lm2"

  LinearNeuron:
      return: int
      run:
          [2]int: sizes := [1, 1]
          [1]double: input := [3]
          @ml\afan_neural_network\NeuralNetwork: net := ml\create_network(2 @sizes[0] AfanNeuralNetworkNative\linearActivation() AfanNeuralNetworkNative\meanSquaredError())
          Standard\assert(net != 0)
          net\layers[1]\neurons[0]\weights[0] := 2
          net\layers[1]\neurons[0]\bias := 1
          ml\forward_propagation(net @input[0])
          Standard\assert(net\layers[1]\neurons[0]\output = 7)
          ml\free_network(net)
          Standard\puts("linear neuron: 2 * 3 + 1 = 7")
          return: 0
  ```

  На входе 3 сеть возвращает 7. Явные параметры делают результат независимым от случайной инициализации; память сети освобождается.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_linear_neuron.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_linear_neuron.lm3&lang=ru&ref=main#line-1)

- [`ml\input_build`](../../docs/core_catalog/bindings/ml.lm2#L6936)

  method

  **Форма вызова [`input_build`](../../docs/core_catalog/bindings/ml.lm2#L6936):**

  ```lm2
  ml\nnom\input_build(input_layer)
  ```

  **Реализация C:** [nnom_input.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_input.c&lang=ru#line-111)

  Источник: [nnom_input.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_input.h&lang=ru#line-44) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797) · [nnom_input.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_input.h&lang=ru#line-45) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_eada87de9c55a63c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\input_run`](../../docs/core_catalog/bindings/ml.lm2#L6942)

  бежать

  **Форма вызова [`input_run`](../../docs/core_catalog/bindings/ml.lm2#L6942):**

  ```lm2
  ml\nnom\input_run(input_layer)
  ```

  **Реализация C:** [nnom_input.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_input.c&lang=ru#line-126)

  Источник: [nnom_layers.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-151) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797) · [nnom_input.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_input.h&lang=ru#line-46) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_365637df43c4e0d0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\input_s`](../../docs/core_catalog/bindings/ml.lm2#L6593)

  API

  **Форма вызова [`input_s`](../../docs/core_catalog/bindings/ml.lm2#L6593):**

  ```lm2
  ml\nnom\input_s(input_config)
  ```

  **Реализация C:** [nnom_input.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_input.c&lang=ru#line-22)

  Источник: [nnom_input.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_input.h&lang=ru#line-48) · [Адаптер LMX: ml.lm2:6587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6587) · [nnom_input.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_input.h&lang=ru#line-49) · [Адаптер LMX: ml.lm2:6587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6587)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_797ff6c24f1b6fac).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\kann_layer_dense`](../../docs/core_catalog/bindings/ml.lm2#L1071)

  **Форма вызова [`kann_layer_dense`](../../docs/core_catalog/bindings/ml.lm2#L1071):**

  ```lm2
  ml\kann\kann_layer_dense(input_in input_n1)
  ```

  **Реализация C:** [kann.c:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-682)

  Источник: [kann.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-208) · [Адаптер LMX: ml.lm2:1064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1064)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_5937fef36b75437e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:208 (kann: kann_layer_dense)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-208) · [Адаптер LMX: ml.lm2:1064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1064)

- [`ml\kann_layer_dense2`](../../docs/core_catalog/bindings/ml.lm2#L1003)

  **Форма вызова [`kann_layer_dense2`](../../docs/core_catalog/bindings/ml.lm2#L1003):**

  ```lm2
  ml\kann\kann_layer_dense2(input_offset input_par input_in input_n1)
  ```

  **Реализация C:** [kann.c:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-568)

  Источник: [kann.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-226) · [Адаптер LMX: ml.lm2:991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-991)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_f1ef295ef8008cfc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:226 (kann: kann_layer_dense2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-226) · [Адаптер LMX: ml.lm2:991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-991)

- [`ml\kann_layer_dropout`](../../docs/core_catalog/bindings/ml.lm2#L1059)

  **Форма вызова [`kann_layer_dropout`](../../docs/core_catalog/bindings/ml.lm2#L1059):**

  ```lm2
  ml\kann\kann_layer_dropout(input_t input_r)
  ```

  **Реализация C:** [kann.c:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-683)

  Источник: [kann.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-209) · [Адаптер LMX: ml.lm2:1052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1052)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_9fa3884abd5fdc76).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:209 (kann: kann_layer_dropout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-209) · [Адаптер LMX: ml.lm2:1052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1052)

- [`ml\kann_layer_dropout2`](../../docs/core_catalog/bindings/ml.lm2#L986)

  **Форма вызова [`kann_layer_dropout2`](../../docs/core_catalog/bindings/ml.lm2#L986):**

  ```lm2
  ml\kann\kann_layer_dropout2(input_offset input_par input_t input_r)
  ```

  **Реализация C:** [kann.c:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-578)

  Источник: [kann.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-227) · [Адаптер LMX: ml.lm2:974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-974)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_d785943dd9d0e262).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:227 (kann: kann_layer_dropout2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-227) · [Адаптер LMX: ml.lm2:974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-974)

- [`ml\kann_layer_input`](../../docs/core_catalog/bindings/ml.lm2#L485)

  общие слои

  **Форма вызова [`kann_layer_input`](../../docs/core_catalog/bindings/ml.lm2#L485):**

  ```lm2
  ml\kann\kann_layer_input(input_n1)
  ```

  **Реализация C:** [kann.c:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-675)

  Источник: [kann.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-206) · [Адаптер LMX: ml.lm2:479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-479) · [kann.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-207) · [Адаптер LMX: ml.lm2:479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-479)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_3b7ed1a0529eb21b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:207 (kann: kann_layer_input)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-207) · [Адаптер LMX: ml.lm2:479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-479)

- [`ml\model_compile`](../../docs/core_catalog/bindings/ml.lm2#L5445)

  скомпилировать как функциональную модель

  **Форма вызова [`model_compile`](../../docs/core_catalog/bindings/ml.lm2#L5445):**

  ```lm2
  ml\nnom\model_compile(input_m input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  compiler можно использовать как для последовательной, так и для функциональной модели.
  выходной слой является необязательным только тогда, когда модель представляет собой одну выходную модель. В этом случае, если выход = NULL, компиляция сможет найти его самостоятельно.

  </details>

  **Реализация C:** [nnom.c:923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-923)

  Источник: [nnom.c:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-920) · [nnom.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-395) · [Адаптер LMX: ml.lm2:5435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5435)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_6f9957fd5ab7ac5b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom.h:396 (nnom: model_compile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-396) · [Адаптер LMX: ml.lm2:5435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5435)

- [`ml\model_io_format`](../../docs/core_catalog/bindings/ml.lm2#L7087)

  **Форма вызова [`model_io_format`](../../docs/core_catalog/bindings/ml.lm2#L7087):**

  ```lm2
  ml\nnom\model_io_format(input_m)
  ```

  **Реализация C:** [nnom_utils.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-376)

  Источник: [nnom_utils.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=ru#line-85) · [Адаптер LMX: ml.lm2:7071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7071)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_4af639a35d49546d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\model_run`](../../docs/core_catalog/bindings/ml.lm2#L7061)

  сделать прогноз

  **Форма вызова [`model_run`](../../docs/core_catalog/bindings/ml.lm2#L7061):**

  ```lm2
  ml\nnom\model_run(input_m)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  запустить все слои.

  </details>

  **Реализация C:** [nnom.c:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-1070)

  Источник: [nnom.c:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-1069) · [nnom.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-397) · [Адаптер LMX: ml.lm2:7055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7055)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_bfc2dba0cdc0c6c2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom.h:398 (nnom: model_run)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-398) · [Адаптер LMX: ml.lm2:7055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7055)

- [`ml\model_set_callback`](../../docs/core_catalog/bindings/ml.lm2#L5411)

  callback, вызываемый после завершения вычислений каждого слоя. этот callback должен возвращать NN_SUCCESS для непрерывного запуска модели. в противном случае модель будет возвращена с кодом ERROR. эта function возвращает NN_LENGTH_ERROR, если callback уже установлен на другое.

  **Форма вызова [`model_set_callback`](../../docs/core_catalog/bindings/ml.lm2#L5411):**

  ```lm2
  ml\nnom\model_set_callback(input_m input_layer_callback)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  callback, вызываемый после завершения вычислений каждого слоя.

  </details>

  **Реализация C:** [nnom.c:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-1076)

  Источник: [nnom.c:1075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-1075) · [nnom.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-404) · [Адаптер LMX: ml.lm2:5400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5400)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_cfe9fa3a0141f2d4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom.h:407 (nnom: model_set_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-407) · [Адаптер LMX: ml.lm2:5400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5400)

- [`ml\model_stat`](../../docs/core_catalog/bindings/ml.lm2#L7092)

  **Форма вызова [`model_stat`](../../docs/core_catalog/bindings/ml.lm2#L7092):**

  ```lm2
  ml\nnom\model_stat(input_m)
  ```

  **Реализация C:** [nnom_utils.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-338)

  Источник: [nnom_utils.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=ru#line-83) · [Адаптер LMX: ml.lm2:7071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7071)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_32bbf2f276fc0b62).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\new_model`](../../docs/core_catalog/bindings/ml.lm2#L7051)

  API модели создают или инициализируют модель

  **Форма вызова [`new_model`](../../docs/core_catalog/bindings/ml.lm2#L7051):**

  ```lm2
  ml\nnom\new_model(input_m)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  когда model=NULL, создается новая последовательная модель.

  </details>

  **Реализация C:** [nnom.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-271)

  Источник: [nnom.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-270) · [nnom.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-390) · [Адаптер LMX: ml.lm2:7045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7045)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_498bf0d217341b38).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom.h:392 (nnom: new_model)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-392) · [Адаптер LMX: ml.lm2:7045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7045)

- [`ml\nnom_predict`](../../docs/core_catalog/bindings/ml.lm2#L5460)

  -------------------------------

  **Форма вызова [`nnom_predict`](../../docs/core_catalog/bindings/ml.lm2#L5460):**

  ```lm2
  ml\nnom\nnom_predict(input_m input_label input_prob)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  автономное прогнозирование API, этот API проверяет один набор данных, возвращает прогноз, возвращает прогнозируемую метку, возвращает NN_ARGUMENT_ERROR, если ошибка parameter

  автономный прогноз API этот API проверяет один набор данных, возвращает прогноз

  </details>

  **Реализация C:** [nnom_utils.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-258)

  Источник: [nnom_utils.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-256) · [nnom_utils.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=ru#line-75) · [Адаптер LMX: ml.lm2:5450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5450)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_9bb8b97fe73956c4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\output_build`](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_f75e4129521a3dce)

  method

  **Форма вызова `output_build`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [nnom_output.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_output.h&lang=ru#line-31) · [Описание LMX: nnom_nnom.lmx:278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnnom_nnom.lmx&lang=ru#line-278) · [nnom_output.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_output.h&lang=ru#line-32) · [Описание LMX: nnom_nnom.lmx:278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnnom_nnom.lmx&lang=ru#line-278)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_f75e4129521a3dce).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\output_run`](../../docs/core_catalog/bindings/ml.lm2#L6963)

  **Форма вызова [`output_run`](../../docs/core_catalog/bindings/ml.lm2#L6963):**

  ```lm2
  ml\nnom\output_run(input_layer)
  ```

  **Реализация C:** [nnom_output.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_output.c&lang=ru#line-51)

  Источник: [nnom_output.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_output.h&lang=ru#line-33) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_a9a3ade886a2bd94).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\output_s`](../../docs/core_catalog/bindings/ml.lm2#L6599)

  API

  **Форма вызова [`output_s`](../../docs/core_catalog/bindings/ml.lm2#L6599):**

  ```lm2
  ml\nnom\output_s(input_config)
  ```

  **Реализация C:** [nnom_output.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_output.c&lang=ru#line-23)

  Источник: [nnom_output.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_output.h&lang=ru#line-35) · [Адаптер LMX: ml.lm2:6587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6587) · [nnom_output.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_output.h&lang=ru#line-36) · [Адаптер LMX: ml.lm2:6587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6587)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_ecbc3275ff6b24d8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\prediction_create`](../../docs/core_catalog/bindings/ml.lm2#L5430)

  создать модель входных данных прогнозирования, pointer buf на выходные данные softwmax (временно, это можно извлечь из модели), размер выходных данных softmax (количество меток), верхний k, который необходимо записать.

  **Форма вызова [`prediction_create`](../../docs/core_catalog/bindings/ml.lm2#L5430):**

  ```lm2
  ml\nnom\prediction_create(input_m input_buf_prediction input_label_num input_top_k_size)
  ```

  **Реализация C:** [nnom_utils.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-64)

  Источник: [nnom_utils.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-60) · [nnom_utils.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=ru#line-47) · [Адаптер LMX: ml.lm2:5416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5416)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b25a2c00478f9bf8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\prediction_end`](../../docs/core_catalog/bindings/ml.lm2#L7110)

  отметить завершение прогноза

  **Форма вызова [`prediction_end`](../../docs/core_catalog/bindings/ml.lm2#L7110):**

  ```lm2
  ml\nnom\prediction_end(input_pre)
  ```

  **Реализация C:** [nnom_utils.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-166)

  Источник: [nnom_utils.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=ru#line-60) · [Адаптер LMX: ml.lm2:7097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7097) · [nnom_utils.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=ru#line-61) · [Адаптер LMX: ml.lm2:7097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7097)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_3089477e869b9d37).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\prediction_matrix`](../../docs/core_catalog/bindings/ml.lm2#L7117)

  распечатать матрицу

  **Форма вызова [`prediction_matrix`](../../docs/core_catalog/bindings/ml.lm2#L7117):**

  ```lm2
  ml\nnom\prediction_matrix(input_pre)
  ```

  **Реализация C:** [nnom_utils.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-178)

  Источник: [nnom_utils.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=ru#line-66) · [Адаптер LMX: ml.lm2:7097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7097) · [nnom_utils.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=ru#line-67) · [Адаптер LMX: ml.lm2:7097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7097)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_184b12dbf19edc84).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\prediction_run`](../../docs/core_catalog/bindings/ml.lm2#L5479)

  после того, как новые данные установлены во входных данных канала для прогнозирования, введите текущую метку (диапазон от 0 до общего количества меток -1) (текущие входные данные должны быть установлены пользователем вручную во input buffer модели.)

  **Форма вызова [`prediction_run`](../../docs/core_catalog/bindings/ml.lm2#L5479):**

  ```lm2
  ml\nnom\prediction_run(input_pre input_true_label input_predict_label input_prob)
  ```

  **Реализация C:** [nnom_utils.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-88)

  Источник: [nnom_utils.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-84) · [nnom_utils.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=ru#line-58) · [Адаптер LMX: ml.lm2:5465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5465)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_9d79686e9c412ecd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\prediction_top_k`](../../docs/core_catalog/bindings/ml.lm2#L7131)

  распечатать топ-к

  **Форма вызова [`prediction_top_k`](../../docs/core_catalog/bindings/ml.lm2#L7131):**

  ```lm2
  ml\nnom\prediction_top_k(input_pre)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  топ-к

  </details>

  **Реализация C:** [nnom_utils.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-209)

  Источник: [nnom_utils.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-208) · [nnom_utils.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=ru#line-69) · [Адаптер LMX: ml.lm2:7097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7097)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_ab902d08ea3043b2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\xtpredict`](../../docs/core_catalog/bindings/ml.lm2#L7744)

  **Форма вызова [`xtpredict`](../../docs/core_catalog/bindings/ml.lm2#L7744):**

  ```lm2
  ml\tinn\xtpredict(input_arg1 input_in)
  ```

  **Реализация C:** [Tinn.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=ru#line-97)

  Источник: [Tinn.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=ru#line-28) · [Адаптер LMX: ml.lm2:7737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7737)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_tinn.ru.md#method-capi_443aee4db27f1894).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: Tinn.h:28 (tinn: xtpredict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=ru#line-28) · [Адаптер LMX: ml.lm2:7737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7737)

  <a id="scenario-more_science_two_stage_sigmoid"></a>
  **Два последовательных сигмоидных нейрона**

  У сети Tinn один вход, один скрытый нейрон и один выход. Зададим веса 0.5 и 2, смещения 0 и −1; каждый нейрон применяет сигмоиду 1/(1+exp(−x)).

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/ml.lm2"
  include: "../bindings/math.lm2"

  TwoStageSigmoid:
      return: int
      run:
          ml\tinn\Tinn: net := ml\xtbuild(1 1 1)
          Standard\assert(net\w != 0 && net\b != 0 && net\h != 0 && net\o != 0)
          net\w[0] := 0.5
          net\x[0] := 2
          net\b[0] := 0
          net\b[1] := -1
          [1]float: input := [2]
          const: @float: out := ml\xtpredict(net @input[0])
          double: hidden := 1 / (1 + math\exp(-1.0))
          double: expected := 1 / (1 + math\exp(-(2 * hidden - 1)))
          Standard\assert(math\fabs(net\h[0] - hidden) < 1e-6)
          Standard\assert(math\fabs(out[0] - expected) < 1e-6)
          ml\xtfree(net)
          Standard\puts("hidden = 0.731059; output = 0.613516")
          return: 0
  ```

  Для входа 2 скрытый ответ равен приблизительно 0.731059, выход — 0.613516. Независимая формула проверяет оба значения с допуском 10⁻⁶.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_two_stage_sigmoid.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_two_stage_sigmoid.lm3&lang=ru&ref=main#line-1)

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

- [`ml\Lambda`](../../docs/core_catalog/bindings/ml.lm2#L4134)

  Лямбда-слои

  **Форма вызова [`Lambda`](../../docs/core_catalog/bindings/ml.lm2#L4134):**

  ```lm2
  ml\nnom\Lambda(input_run input_build input_free input_parameters)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  TODO: расширено до нескольких слоев IO.

  </details>

  **Реализация C:** [nnom_lambda.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lambda.c&lang=ru#line-35)

  Источник: [nnom_lambda.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lambda.c&lang=ru#line-34) · [nnom_layers.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-122) · [Адаптер LMX: ml.lm2:4121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4121)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_777da4b86c1089c7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\border`](../../docs/core_catalog/bindings/ml.lm2#L7315)

  **Форма вызова [`border`](../../docs/core_catalog/bindings/ml.lm2#L7315):**

  ```lm2
  ml\nnom\border(input_top input_bottom input_left input_right)
  ```

  **Реализация C:** [nnom_layers.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=ru#line-49)

  Источник: [nnom_layers.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-32) · [Адаптер LMX: ml.lm2:7304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7304)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_0a0a3d75f0798008).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\compute_error`](../../docs/core_catalog/bindings/ml.lm2#L60)

  **Пример LMX:**

  ```lm2
  ml\afan_neural_network\compute_error(3.0 1.0)
  ```

  Ожидаемый результат — `2.0`.

  **Форма вызова [`compute_error`](../../docs/core_catalog/bindings/ml.lm2#L60):**

  ```lm2
  ml\afan_neural_network\compute_error(input_output input_expected_output)
  ```

  **Реализация C:** [neural_network.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-141)

  Источник: [neural_network.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=ru#line-56) · [Адаптер LMX: ml.lm2:53](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-53)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#method-capi_c55981e6d1e00d43).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: afan_neural_network](https://github.com/afan0918/Neural-Network)

- [`ml\create_network`](../../docs/core_catalog/bindings/ml.lm2#L109)

  Создано afan на 2024/7/6.

  **Форма вызова [`create_network`](../../docs/core_catalog/bindings/ml.lm2#L109):**

  ```lm2
  ml\afan_neural_network\create_network(input_num_layers input_neurons_per_layer input_activation input_lossFunction)
  ```

  **Реализация C:** [neural_network.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-7)

  Источник: [neural_network.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-1) · [neural_network.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=ru#line-47) · [Адаптер LMX: ml.lm2:97](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-97)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#method-capi_f72c89f5c15a80d2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: afan_neural_network](https://github.com/afan0918/Neural-Network)

- [`ml\default_run`](../../docs/core_catalog/bindings/ml.lm2#L6886)

  просто скопируйте ввод в вывод

  **Форма вызова [`default_run`](../../docs/core_catalog/bindings/ml.lm2#L6886):**

  ```lm2
  ml\nnom\default_run(input_layer)
  ```

  **Реализация C:** [nnom_baselayer.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=ru#line-83)

  Источник: [nnom_baselayer.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=ru#line-82) · [nnom_baselayer.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_baselayer.h&lang=ru#line-33) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_ed2c8d1a532ba749).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\dilation`](../../docs/core_catalog/bindings/ml.lm2#L7259)

  **Форма вызова [`dilation`](../../docs/core_catalog/bindings/ml.lm2#L7259):**

  ```lm2
  ml\nnom\dilation(input_h input_w)
  ```

  **Реализация C:** [nnom_layers.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=ru#line-44)

  Источник: [nnom_layers.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-31) · [Адаптер LMX: ml.lm2:7252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7252)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_2a1530d01bb3eea1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\genann_run`](../../docs/core_catalog/bindings/ml.lm2#L355)

  Запускает алгоритм прямой связи для вычисления выходных данных ann.

  **Форма вызова [`genann_run`](../../docs/core_catalog/bindings/ml.lm2#L355):**

  ```lm2
  ml\genann\genann_run(input_ann input_inputs)
  ```

  **Реализация C:** [genann.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-213)

  Источник: [genann.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-88) · [Адаптер LMX: ml.lm2:347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-347) · [genann.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-89) · [Адаптер LMX: ml.lm2:347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-347)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_572c79736224574c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: genann.h:89 (genann: genann_run)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-89) · [Адаптер LMX: ml.lm2:347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-347)

- [`ml\initialize_weights`](../../docs/core_catalog/bindings/ml.lm2#L148)

  **Форма вызова [`initialize_weights`](../../docs/core_catalog/bindings/ml.lm2#L148):**

  ```lm2
  ml\afan_neural_network\initialize_weights(input_network input_min input_max)
  ```

  **Реализация C:** [neural_network.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-47)

  Источник: [neural_network.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=ru#line-49) · [Адаптер LMX: ml.lm2:138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-138) · [neural_network.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#method-capi_6a8dea120ad65df6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: afan_neural_network](https://github.com/afan0918/Neural-Network)

- [`ml\io_init`](../../docs/core_catalog/bindings/ml.lm2#L4353)

  эту function необходимо использовать при назначении ввода-вывода для слоя. потому что io должен знать, кто его владелец.

  **Форма вызова [`io_init`](../../docs/core_catalog/bindings/ml.lm2#L4353):**

  ```lm2
  ml\nnom\io_init(input_owner_layer input_io)
  ```

  **Реализация C:** [nnom_layers.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=ru#line-61)

  Источник: [nnom_layers.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=ru#line-59) · [nnom_layers.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-40) · [Адаптер LMX: ml.lm2:4344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4344)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_5b1bb39781799f1d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\kann_eval`](../../docs/core_catalog/bindings/ml.lm2#L1498)

  **Форма вызова [`kann_eval`](../../docs/core_catalog/bindings/ml.lm2#L1498):**

  ```lm2
  ml\kann\kann_eval(input_a input_ext_flag input_ext_label)
  ```

  **Реализация C:** [kann.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-192)

  Источник: [kann.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-135) · [Адаптер LMX: ml.lm2:1489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1489)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_fefcdd6be914f756).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:135 (kann: kann_eval)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-135) · [Адаптер LMX: ml.lm2:1489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1489)

- [`ml\kann_eval_out`](../../docs/core_catalog/bindings/ml.lm2#L1782)

  **Форма вызова [`kann_eval_out`](../../docs/core_catalog/bindings/ml.lm2#L1782):**

  ```lm2
  ml\kann\kann_eval_out(input_a)
  ```

  **Реализация C — варианты исходников:** [kann.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-427) · [kann.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-468)

  Источник: [kann.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-136) · [Адаптер LMX: ml.lm2:1777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1777)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_56a585a92fab5895).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:136 (kann: kann_eval_out)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-136) · [Адаптер LMX: ml.lm2:1777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1777)

- [`ml\kernel`](../../docs/core_catalog/bindings/ml.lm2#L7265)

  **Форма вызова [`kernel`](../../docs/core_catalog/bindings/ml.lm2#L7265):**

  ```lm2
  ml\nnom\kernel(input_h input_w)
  ```

  **Реализация C:** [nnom_layers.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=ru#line-36)

  Источник: [nnom_layers.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-29) · [Адаптер LMX: ml.lm2:7252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7252)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_1556cf05071b30c1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\local_fully_connected_mat_q7_vec_q15`](../../docs/core_catalog/bindings/ml.lm2#L4841)

  оригинальная реализация не поддерживает никаких предвзятостей, она будет работать как точка. настроить `bias=NULL` на работу

  **Форма вызова [`local_fully_connected_mat_q7_vec_q15`](../../docs/core_catalog/bindings/ml.lm2#L4841):**

  ```lm2
  ml\nnom\local_fully_connected_mat_q7_vec_q15(input_pV input_pM input_dim_vec input_num_of_rows input_bias_shift input_out_shift input_bias input_pOut input_vec_buffer)
  ```

  **Реализация C:** [nnom_local_q15.c:1236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1236)

  Источник: [nnom_local.h:827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-827) · [Адаптер LMX: ml.lm2:4819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4819) · [nnom_local.h:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-830) · [Адаптер LMX: ml.lm2:4819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4819)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_8afbdfa0d3fbb5bd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:830 (nnom: local_fully_connected_mat_q7_vec_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-830) · [Адаптер LMX: ml.lm2:4819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4819)

- [`ml\local_fully_connected_mat_q7_vec_q15_opt`](../../docs/core_catalog/bindings/ml.lm2#L4855)

  **Форма вызова [`local_fully_connected_mat_q7_vec_q15_opt`](../../docs/core_catalog/bindings/ml.lm2#L4855):**

  ```lm2
  ml\nnom\local_fully_connected_mat_q7_vec_q15_opt(input_pV input_pM input_dim_vec input_num_of_rows input_bias_shift input_out_shift input_bias input_pOut input_vec_buffer)
  ```

  **Реализация C:** [nnom_local_q15.c:1118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1118)

  Источник: [nnom_local.h:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-842) · [Адаптер LMX: ml.lm2:4819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4819) · [nnom_local.c:1264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1264)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_68d40c0480e847a0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:842 (nnom: local_fully_connected_mat_q7_vec_q15_opt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-842) · [Адаптер LMX: ml.lm2:4819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4819)

- [`ml\local_fully_connected_q7`](../../docs/core_catalog/bindings/ml.lm2#L5346)

  **Форма вызова [`local_fully_connected_q7`](../../docs/core_catalog/bindings/ml.lm2#L5346):**

  ```lm2
  ml\nnom\local_fully_connected_q7(input_pV input_pM input_dim_vec input_num_of_rows input_bias_shift input_out_shift input_bias input_pOut input_vec_buffer)
  ```

  **Реализация C:** [nnom_local.c:1264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1264)

  Источник: [nnom_local.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-363) · [Адаптер LMX: ml.lm2:5325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5325) · [nnom_local.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-367) · [Адаптер LMX: ml.lm2:5325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5325)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_2a6f974d7f1c7032).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:363 (nnom: local_fully_connected_q7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-363) · [Адаптер LMX: ml.lm2:5325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5325)

  <a id="scenario-more_science_quantized_dense_relu"></a>
  **Квантованный слой и ReLU**

  Для входа [2,4] используем две строки целочисленных весов [3,1] и [−3,−1]. Выходной сдвиг на один бит делит накопленные суммы на 2; затем ReLU заменяет отрицательные значения нулём.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/ml.lm2"

  QuantizedDenseRelu:
      return: int
      run:
          [2]int8_t: input := [2, 4]
          [4]int8_t: weights := [3, 1, -3, -1]
          [2]int8_t: bias := [0, 0]
          [2]int8_t: output
          ml\local_fully_connected_q7(@input[0] @weights[0] 2 2 0 1 @bias[0] @output[0] 0)
          Standard\assert(output[0] = 5 && output[1] = -5)
          ml\local_relu_q7(@output[0] 2)
          Standard\assert(output[0] = 5 && output[1] = 0)
          Standard\puts("quantized dense = [5, -5]; ReLU = [5, 0]")
          return: 0
  ```

  Полносвязный слой даёт [5,−5], после ReLU остаётся [5,0]. Пример показывает обработку целочисленных кодов без загрузки модели.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_quantized_dense_relu.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_quantized_dense_relu.lm3&lang=ru&ref=main#line-1)

- [`ml\local_fully_connected_q7_opt`](../../docs/core_catalog/bindings/ml.lm2#L5360)

  **Форма вызова [`local_fully_connected_q7_opt`](../../docs/core_catalog/bindings/ml.lm2#L5360):**

  ```lm2
  ml\nnom\local_fully_connected_q7_opt(input_pV input_pM input_dim_vec input_num_of_rows input_bias_shift input_out_shift input_bias input_pOut input_vec_buffer)
  ```

  **Реализация C:** [nnom_local.c:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1138)

  Источник: [nnom_local.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-353) · [Адаптер LMX: ml.lm2:5325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5325) · [nnom_local.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-357) · [Адаптер LMX: ml.lm2:5325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5325)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_befe592940661307).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:353 (nnom: local_fully_connected_q7_opt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-353) · [Адаптер LMX: ml.lm2:5325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5325)

- [`ml\sequencial_compile`](../../docs/core_catalog/bindings/ml.lm2#L7067)

  скомпилировать как последовательную модель

  **Форма вызова [`sequencial_compile`](../../docs/core_catalog/bindings/ml.lm2#L7067):**

  ```lm2
  ml\nnom\sequencial_compile(input_m)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это упрощенный API для компиляции моделей с последовательной моделью, только для этого не требуются определенные слои ввода/вывода.

  </details>

  **Реализация C:** [nnom.c:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-999)

  Источник: [nnom.c:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-997) · [nnom.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-393) · [Адаптер LMX: ml.lm2:7055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7055)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_faa7662c5e79e3f4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom.h:394 (nnom: sequencial_compile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-394) · [Адаптер LMX: ml.lm2:7055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7055)

- [`ml\simple_cell_run`](../../docs/core_catalog/bindings/ml.lm2#L7186)

  def call(self, inputs,states,training=None): prev_output =states[0], если гнездо.is_sequence(states) else

  **Форма вызова [`simple_cell_run`](../../docs/core_catalog/bindings/ml.lm2#L7186):**

  ```lm2
  ml\nnom\simple_cell_run(input_cell)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  h = K.dot(входные данные, self.kernel) h = K.bias_add(h, self.bias)

  h2 = K.dot(prev_output, self.recurrent_kernel) вывод = h + H2 вывод = self.activation(выход)

  new_state = [вывод], если гнездо.is_sequence(составляет) иначе вывод, возврат вывода, new_state

  </details>

  **Реализация C:** [nnom_simple_cell.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=ru#line-115)

  Источник: [nnom_simple_cell.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=ru#line-100) · [nnom_simple_cell.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_simple_cell.h&lang=ru#line-79) · [Адаптер LMX: ml.lm2:7136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7136)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_dc6075cbe9470eea).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\stride`](../../docs/core_catalog/bindings/ml.lm2#L7271)

  **Форма вызова [`stride`](../../docs/core_catalog/bindings/ml.lm2#L7271):**

  ```lm2
  ml\nnom\stride(input_h input_w)
  ```

  <a id="worked-capi_6eac59a1f4032499"></a>
  **Пример на LMX · `stride`**

  Соберём входные данные для `stride` в одном описании метода.

  ```lm2
  ReadStride:
      size_t: h
      size_t: w
      return: ml\nnom\nnom_3d_shape_t
      run:
          return: ml\nnom\stride(h w)
  ```

  При вызове `run` получим значение типа `nnom_3d_shape_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [nnom_layers.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=ru#line-40)

  Источник: [nnom_layers.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-30) · [Адаптер LMX: ml.lm2:7252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7252)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_6eac59a1f4032499).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\upsample_run`](../../docs/core_catalog/bindings/ml.lm2#L7029)

  выборка, или так называемая развязка

  **Форма вызова [`upsample_run`](../../docs/core_catalog/bindings/ml.lm2#L7029):**

  ```lm2
  ml\nnom\upsample_run(input_layer)
  ```

  **Реализация C:** [nnom_upsample.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_upsample.c&lang=ru#line-88)

  Источник: [nnom_upsample.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_upsample.c&lang=ru#line-87) · [nnom_upsample.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_upsample.h&lang=ru#line-48) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_43c8894fda28ba9b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

<a id="example-capi_c55981e6d1e00d43"></a>
#### Пример на LMX · `compute_error`

Сеть выдала 3 вместо ожидаемой единицы. Оценим ошибку как половину квадрата разности.

```lm2
PredictionLoss:
    return: double
    run:
        double: prediction := 3.0
        double: target := 1.0
        return: ml\afan_neural_network\compute_error(prediction target)
```

Разность равна 2, а половина её квадрата тоже равна 2. При совпадении прогноза с целью результат был бы нулевым.

[`compute_error`](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#method-capi_c55981e6d1e00d43) · [Исходные данные](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.help.lm2#L51) · [Проверка вызова](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.help.lm2#L63)

**Практические примеры**

- [Нейрон с заданными весом и смещением](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#scenario-more_science_linear_neuron)

<a id="family-allocate-4"></a>
### Подготовка и освобождение памяти

**Аргументы:** `m`, `layer`, `network`, `pre` — Модель, слой или связанное состояние для завершения работы и освобождения памяти.

- [`ml\dense_free`](../../docs/core_catalog/bindings/ml.lm2#L6897)

  method

  **Форма вызова [`dense_free`](../../docs/core_catalog/bindings/ml.lm2#L6897):**

  ```lm2
  ml\nnom\dense_free(input_layer)
  ```

  <a id="worked-capi_20b4e6c59593f34b"></a>
  **Пример на LMX · `dense_free`**

  Вызовем `dense_free` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  ml\nnom\nnom_status_t: observed := ml\nnom\dense_free(layer)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [nnom_dense.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dense.c&lang=ru#line-177)

  Источник: [nnom_dense.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dense.h&lang=ru#line-50) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797) · [nnom_dense.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dense.h&lang=ru#line-51) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_20b4e6c59593f34b).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\free_network`](../../docs/core_catalog/bindings/ml.lm2#L188)

  **Форма вызова [`free_network`](../../docs/core_catalog/bindings/ml.lm2#L188):**

  ```lm2
  ml\afan_neural_network\free_network(input_network)
  ```

  **Реализация C:** [neural_network.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-188)

  Источник: [neural_network.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=ru#line-48) · [Адаптер LMX: ml.lm2:183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-183)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#method-capi_c8c0c1b569cb694b).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: afan_neural_network](https://github.com/afan0918/Neural-Network)

- [`ml\model_delete`](../../docs/core_catalog/bindings/ml.lm2#L7076)

  удалить модель.

  **Форма вызова [`model_delete`](../../docs/core_catalog/bindings/ml.lm2#L7076):**

  ```lm2
  ml\nnom\model_delete(input_m)
  ```

  **Реализация C:** [nnom.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-374)

  Источник: [nnom.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-399) · [Адаптер LMX: ml.lm2:7071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7071) · [nnom.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-400) · [Адаптер LMX: ml.lm2:7071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7071)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_4189e7286b35f95d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom.h:400 (nnom: model_delete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-400) · [Адаптер LMX: ml.lm2:7071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7071)

- [`ml\model_delete_callback`](../../docs/core_catalog/bindings/ml.lm2#L7082)

  удалить обратный звонок.

  **Форма вызова [`model_delete_callback`](../../docs/core_catalog/bindings/ml.lm2#L7082):**

  ```lm2
  ml\nnom\model_delete_callback(input_m)
  ```

  **Реализация C:** [nnom.c:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-1086)

  Источник: [nnom.c:1085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-1085) · [nnom.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-408) · [Адаптер LMX: ml.lm2:7071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7071)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_1c37a8f442aa98db).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom.h:409 (nnom: model_delete_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-409) · [Адаптер LMX: ml.lm2:7071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7071)

- [`ml\prediction_delete`](../../docs/core_catalog/bindings/ml.lm2#L7103)

  освободить все ресурсы

  **Форма вызова [`prediction_delete`](../../docs/core_catalog/bindings/ml.lm2#L7103):**

  ```lm2
  ml\nnom\prediction_delete(input_pre)
  ```

  **Реализация C:** [nnom_utils.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-173)

  Источник: [nnom_utils.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=ru#line-63) · [Адаптер LMX: ml.lm2:7097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7097) · [nnom_utils.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=ru#line-64) · [Адаптер LMX: ml.lm2:7097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7097)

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

  <a id="worked-capi_6dd628d2b2abb103"></a>
  **Пример на LMX · `load_network`**

  Сохраним адрес, возвращённый `load_network`, и проверим его перед обращением к данным.

  ```lm2
  @ml\afan_neural_network\NeuralNetwork: address := ml\afan_neural_network\load_network(filename)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [neural_network.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-231)

  Источник: [neural_network.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=ru#line-58) · [Адаптер LMX: ml.lm2:43](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#method-capi_6dd628d2b2abb103).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: afan_neural_network](https://github.com/afan0918/Neural-Network)

- [`ml\save_network`](../../docs/core_catalog/bindings/ml.lm2#L121)

  **Форма вызова [`save_network`](../../docs/core_catalog/bindings/ml.lm2#L121):**

  ```lm2
  ml\afan_neural_network\save_network(input_network input_filename)
  ```

  **Реализация C:** [neural_network.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-201)

  Источник: [neural_network.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=ru#line-57) · [Адаптер LMX: ml.lm2:114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-114)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#method-capi_f698e816fb4822c1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: afan_neural_network](https://github.com/afan0918/Neural-Network)

<a id="family-nn-shape-2"></a>
### Преобразования формы

| Аргументы | Назначение и использование |
| --- | --- |
| `h`, `w`, `c` | Высота, ширина и число каналов; размер тензора равен `h × w × c`. |
| `s` | Структура формы, для которой вычисляется число элементов. |

- [`ml\shape`](../../docs/core_catalog/bindings/ml.lm2#L7285)

  недвижимость

  **Форма вызова [`shape`](../../docs/core_catalog/bindings/ml.lm2#L7285):**

  ```lm2
  ml\nnom\shape(input_h input_w input_c)
  ```

  <a id="worked-capi_273b1942fcbf1f15"></a>
  **Пример на LMX · `shape`**

  Соберём входные данные для `shape` в одном описании метода.

  ```lm2
  ReadShape:
      size_t: h
      size_t: w
      size_t: c
      return: ml\nnom\nnom_3d_shape_t
      run:
          return: ml\nnom\shape(h w c)
  ```

  При вызове `run` получим значение типа `nnom_3d_shape_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [nnom_layers.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=ru#line-28)

  Источник: [nnom_layers.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-27) · [Адаптер LMX: ml.lm2:7275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7275) · [nnom_layers.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-28) · [Адаптер LMX: ml.lm2:7275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7275)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_273b1942fcbf1f15).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\shape_size`](../../docs/core_catalog/bindings/ml.lm2#L6737)

  nnom_qformat_t qformat(int8_t m, int8_t n);

  **Форма вызова [`shape_size`](../../docs/core_catalog/bindings/ml.lm2#L6737):**

  ```lm2
  ml\nnom\shape_size(input_s)
  ```

  **Реализация C:** [nnom_layers.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=ru#line-21)

  Источник: [nnom_layers.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-33) · [Адаптер LMX: ml.lm2:6731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6731) · [nnom_layers.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-34) · [Адаптер LMX: ml.lm2:6731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6731)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_dc6db9b05e593795).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

<a id="example-capi_dc6db9b05e593795"></a>
#### Пример на LMX · `shape_size`

Форма тензора задаёт высоту 2, ширину 3 и четыре канала. Сколько чисел нужно для всех пикселей?

```lm2
ImageElements:
    @ml\nnom\nnom_3d_shape_t: shape
    return: size_t
    run:
        return: ml\nnom\shape_size(shape)
```

Произведение 2 × 3 × 4 даёт 24 элемента. Для размера в байтах нужно учесть ещё и размер одного числа.

[`shape_size`](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_dc6db9b05e593795) · [Исходные данные](../../docs/core_catalog/bindings/nnom_nnom.help.lm2#L48) · [Проверка вызова](../../docs/core_catalog/bindings/nnom_nnom.help.lm2#L61)

**Практические примеры**

- [Квантованный слой и ReLU](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#scenario-more_science_quantized_dense_relu)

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

- [`ml\backward_propagation`](../../docs/core_catalog/bindings/ml.lm2#L162)

  **Форма вызова [`backward_propagation`](../../docs/core_catalog/bindings/ml.lm2#L162):**

  ```lm2
  ml\afan_neural_network\backward_propagation(input_network input_expected_output input_learning_rate)
  ```

  **Реализация C:** [neural_network.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-160)

  Источник: [neural_network.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=ru#line-51) · [Адаптер LMX: ml.lm2:153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-153)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#method-capi_e56fc63f281e8470).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: afan_neural_network](https://github.com/afan0918/Neural-Network)

- [`ml\compute_loss`](../../docs/core_catalog/bindings/ml.lm2#L178)

  **Форма вызова [`compute_loss`](../../docs/core_catalog/bindings/ml.lm2#L178):**

  ```lm2
  ml\afan_neural_network\compute_loss(input_output input_expected_output input_length input_loss_function)
  ```

  **Реализация C:** [neural_network.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-99)

  Источник: [neural_network.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=ru#line-54) · [Адаптер LMX: ml.lm2:167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-167) · [neural_network.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-99)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#method-capi_4c5c719b086d7fe8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: afan_neural_network](https://github.com/afan0918/Neural-Network)

- [`ml\compute_loss_derivative`](../../docs/core_catalog/bindings/ml.lm2#L92)

  **Форма вызова [`compute_loss_derivative`](../../docs/core_catalog/bindings/ml.lm2#L92):**

  ```lm2
  ml\afan_neural_network\compute_loss_derivative(input_output input_expected_output input_loss_function)
  ```

  <a id="worked-capi_abaccd0c59cda47f"></a>
  **Пример на LMX · `compute_loss_derivative`**

  Измерим отклонение результата `compute_loss_derivative` от опорного значения `reference`.

  ```lm2
  double: observed := ml\afan_neural_network\compute_loss_derivative(output expected_output loss_function)
  double: difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация C:** [neural_network.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-127)

  Источник: [neural_network.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=ru#line-55) · [Адаптер LMX: ml.lm2:83](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-83)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#method-capi_abaccd0c59cda47f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: afan_neural_network](https://github.com/afan0918/Neural-Network)

- [`ml\genann_train`](../../docs/core_catalog/bindings/ml.lm2#L371)

  Выполняет одно резервное обновление.

  **Форма вызова [`genann_train`](../../docs/core_catalog/bindings/ml.lm2#L371):**

  ```lm2
  ml\genann\genann_train(input_ann input_inputs input_desired_outputs input_learning_rate)
  ```

  **Реализация C:** [genann.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-291)

  Источник: [genann.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-91) · [Адаптер LMX: ml.lm2:360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-360) · [genann.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-92) · [Адаптер LMX: ml.lm2:360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-360)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_eccad1895adfca02).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Метод обратного распространения ошибки](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D0%BE%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D0%BE%D0%B3%D0%BE_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%BE%D1%81%D1%82%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F_%D0%BE%D1%88%D0%B8%D0%B1%D0%BA%D0%B8) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: genann.h:92 (genann: genann_train)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-92) · [Адаптер LMX: ml.lm2:360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-360)

  <a id="scenario-genann-one-learning-step"></a>
  **Один шаг обучения линейного нейрона**

  Создадим нейрон с одним входом и одним выходом, без скрытых слоёв. Линейная активация возвращает взвешенную сумму без дополнительного преобразования. Начнём с нулевых весов и обучим его на паре x=2, y=4 с шагом 0,1.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/ml.lm2"
  include: "../bindings/math.lm2"
  include: "../bindings/extensions/genann.lm2"

  GenannOneLearningStep:
      return: int
      run:
          @ml\genann\genann: network := ml\genann_init(1 0 0 1)
          Standard\assert(network != 0)
          GenannNative\useLinearOutput(network)
          network\weight[0] := 0.0
          network\weight[1] := 0.0
          [1]double: input := [2.0]
          [1]double: desired := [4.0]
          @double: prediction := ml\genann_run(network @input[0])
          double: before := prediction[0]
          ml\genann_train(network @input[0] @desired[0] 0.1)
          prediction := ml\genann_run(network @input[0])
          double: after := prediction[0]
          Standard\assert(before = 0.0)
          Standard\assert(math\fabs(after - 2.0) < 1e-12)
          Standard\assert(math\fabs(desired[0] - after) < math\fabs(desired[0] - before))
          ml\genann_free(network)
          Standard\puts("prediction: 0 -> 2; absolute error: 4 -> 2")
          return: 0
  ```

  До обучения ответ равен 0, после одного шага — 2: абсолютная ошибка уменьшается с 4 до 2. Веса заданы явно, поэтому результат не зависит от случайной инициализации; после проверки сеть освобождается.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fgenann-one-learning-step.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fgenann-one-learning-step.lm3&lang=ru&ref=main#line-1)

- [`ml\kann_train_fnn1`](../../docs/core_catalog/bindings/ml.lm2#L1333)

  **Форма вызова [`kann_train_fnn1`](../../docs/core_catalog/bindings/ml.lm2#L1333):**

  ```lm2
  ml\kann\kann_train_fnn1(input_ann input_lr input_mini_size input_max_epoch input_max_drop_streak input_frac_val input_n input__x input__y)
  ```

  **Реализация C:** [kann.c:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-944)

  Источник: [kann.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-234) · [Адаптер LMX: ml.lm2:1312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1312)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_a12f82b2fd77319c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Метод обратного распространения ошибки](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D0%BE%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D0%BE%D0%B3%D0%BE_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%BE%D1%81%D1%82%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F_%D0%BE%D1%88%D0%B8%D0%B1%D0%BA%D0%B8) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:234 (kann: kann_train_fnn1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-234) · [Адаптер LMX: ml.lm2:1312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1312)

- [`ml\kann_train_fnn1b`](../../docs/core_catalog/bindings/ml.lm2#L1362)

  операции в сети с одним входным узлом и одним выходным узлом

  **Форма вызова [`kann_train_fnn1b`](../../docs/core_catalog/bindings/ml.lm2#L1362):**

  ```lm2
  ml\kann\kann_train_fnn1b(input_ann input_lr input_mini_size input_max_epoch input_min_epoch input_max_drop_streak input_frac_val input_n input__x input__y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  **********************************************************
  ** @@XY: более простой API для сети с одним входом/выходом ***
  **************************************************************

  </details>

  **Реализация C:** [kann.c:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-854)

  Источник: [kann.c:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-850) · [kann.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-232) · [Адаптер LMX: ml.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1338)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_768441b83edb91f6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Метод обратного распространения ошибки](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D0%BE%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D0%BE%D0%B3%D0%BE_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%BE%D1%81%D1%82%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F_%D0%BE%D1%88%D0%B8%D0%B1%D0%BA%D0%B8) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:233 (kann: kann_train_fnn1b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-233) · [Адаптер LMX: ml.lm2:1338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1338)

- [`ml\xttrain`](../../docs/core_catalog/bindings/ml.lm2#L7760)

  **Форма вызова [`xttrain`](../../docs/core_catalog/bindings/ml.lm2#L7760):**

  ```lm2
  ml\tinn\xttrain(input_arg1 input_in input_tg input_rate)
  ```

  **Реализация C:** [Tinn.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=ru#line-104)

  Источник: [Tinn.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=ru#line-30) · [Адаптер LMX: ml.lm2:7749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7749)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_tinn.ru.md#method-capi_4fb2d4d5251fa733).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Метод обратного распространения ошибки](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D0%BE%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D0%BE%D0%B3%D0%BE_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%BE%D1%81%D1%82%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F_%D0%BE%D1%88%D0%B8%D0%B1%D0%BA%D0%B8) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: Tinn.h:30 (tinn: xttrain)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=ru#line-30) · [Адаптер LMX: ml.lm2:7749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7749)

<a id="example-capi_4fb2d4d5251fa733"></a>
#### Пример на LMX · `xttrain`

В сети Tinn с одним входом, одним скрытым и одним выходным нейроном обнулим веса и смещения. Вход содержит 0, цель равна 0,5. Нулевая скорость обучения сохраняет веса.

```lm2
FixedPrediction:
    ml\tinn\Tinn: network
    const: @float: inputValues
    const: @float: target
    return: float
    run:
        float: rate := 0.0
        return: ml\tinn\xttrain(network inputValues target rate)
```

Предсказание равно 0,5, поэтому ошибка равна нулю.

[`xttrain`](../../docs/core_catalog/bindings/help/micro_mlp_tinn.ru.md#method-capi_4fb2d4d5251fa733) · [Исходные данные](../../docs/core_catalog/bindings/micro_mlp_tinn.help.lm2#L66) · [Проверка вызова](../../docs/core_catalog/bindings/micro_mlp_tinn.help.lm2#L88)

**Практические примеры**

- [Два последовательных сигмоидных нейрона](../../docs/core_catalog/bindings/help/micro_mlp_tinn.ru.md#scenario-more_science_two_stage_sigmoid)

<a id="family-graph"></a>
### Построение графа вычислений

| Аргументы | Назначение и использование |
| --- | --- |
| `x`, `y`, `a`, `w` | Входные узлы графа, включая операнды и веса. |
| `n`, `n_d`, `d`, `n_node`, `n_roots`, `batch_size` | Число операндов, осей и их размеры, узлов/корней графа либо примеров batch согласно конструктору. |
| `stride`, `pad`, `kernel_size`, `r_stride`, `c_stride`, `r_pad`, `c_pad` | Шаги, размеры окон и дополнение границ пространственных операций. |
| `v` | Массив данных листового узла; размеры берутся из описанной формы. |
| `fp` | Поток сериализации графа. |

- [`ml\kad_1minus`](../../docs/core_catalog/bindings/ml.lm2#L1623)

  f(x) = 1 - х

  **Форма вызова [`kad_1minus`](../../docs/core_catalog/bindings/ml.lm2#L1623):**

  ```lm2
  ml\kann\kad_1minus(input_x)
  ```

  **Реализация через макрос:** [kautodiff.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-121) · [тело макроса: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

  Источник: [kautodiff.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-180) · [Адаптер LMX: ml.lm2:1617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1617)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_493263fca773885a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:180 (kann: kad_1minus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-180) · [Адаптер LMX: ml.lm2:1617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1617)

- [`ml\kad_add`](../../docs/core_catalog/bindings/ml.lm2#L1707)

  operator, принимающие два операнда

  **Форма вызова [`kad_add`](../../docs/core_catalog/bindings/ml.lm2#L1707):**

  ```lm2
  ml\kann\kad_add(input_x input_y)
  ```

  **Реализация через макрос:** [kautodiff.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-102) · [тело макроса: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

  Источник: [kautodiff.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-147) · [Адаптер LMX: ml.lm2:1699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1699) · [kautodiff.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-148) · [Адаптер LMX: ml.lm2:1699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1699)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_80dab22db0aeaf31).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:148 (kann: kad_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-148) · [Адаптер LMX: ml.lm2:1699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1699)

- [`ml\kad_avg`](../../docs/core_catalog/bindings/ml.lm2#L744)

  operator, принимающие неопределенное количество операндов (например, объединение в пул)

  **Форма вызова [`kad_avg`](../../docs/core_catalog/bindings/ml.lm2#L744):**

  ```lm2
  ml\kann\kad_avg(input_n input_x)
  ```

  **Реализация C:** [kautodiff.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-240)

  Источник: [kautodiff.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-187) · [Адаптер LMX: ml.lm2:736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-736) · [kautodiff.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-188) · [Адаптер LMX: ml.lm2:736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-736)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_6fc5b2ad9b567664).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:188 (kann: kad_avg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-188) · [Адаптер LMX: ml.lm2:736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-736)

- [`ml\kad_avg1d`](../../docs/core_catalog/bindings/ml.lm2#L1171)

  Среднее объединение 1D

  **Форма вызова [`kad_avg1d`](../../docs/core_catalog/bindings/ml.lm2#L1171):**

  ```lm2
  ml\kann\kad_avg1d(input_x input_kernel_size input_stride input_pad)
  ```

  **Реализация C:** [kautodiff.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-216)

  Источник: [kautodiff.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-169) · [Адаптер LMX: ml.lm2:1158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1158)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_0d27fe4c69897794).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:169 (kann: kad_avg1d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-169) · [Адаптер LMX: ml.lm2:1158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1158)

- [`ml\kad_ce_bin`](../../docs/core_catalog/bindings/ml.lm2#L1714)

  двоичная кросс-энтропия для (0,1)

  **Форма вызова [`kad_ce_bin`](../../docs/core_catalog/bindings/ml.lm2#L1714):**

  ```lm2
  ml\kann\kad_ce_bin(input_x input_y)
  ```

  **Реализация через макрос:** [kautodiff.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-108) · [тело макроса: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

  Источник: [kautodiff.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-158) · [Адаптер LMX: ml.lm2:1699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1699)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_1f4d7d8662a7a2f8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:158 (kann: kad_ce_bin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-158) · [Адаптер LMX: ml.lm2:1699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1699)

- [`ml\kad_ce_bin_neg`](../../docs/core_catalog/bindings/ml.lm2#L1721)

  двоичная кросс-энтропия для (-1,1)

  **Форма вызова [`kad_ce_bin_neg`](../../docs/core_catalog/bindings/ml.lm2#L1721):**

  ```lm2
  ml\kann\kad_ce_bin_neg(input_x input_y)
  ```

  **Реализация через макрос:** [kautodiff.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-109) · [тело макроса: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

  Источник: [kautodiff.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-159) · [Адаптер LMX: ml.lm2:1699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1699)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_d1db985db8c3b958).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:159 (kann: kad_ce_bin_neg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-159) · [Адаптер LMX: ml.lm2:1699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1699)

- [`ml\kad_ce_multi`](../../docs/core_catalog/bindings/ml.lm2#L1728)

  многоклассовая кросс-энтропия; x — предсказание, а y — истина

  **Форма вызова [`kad_ce_multi`](../../docs/core_catalog/bindings/ml.lm2#L1728):**

  ```lm2
  ml\kann\kad_ce_multi(input_x input_y)
  ```

  **Реализация через макрос:** [kautodiff.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-107) · [тело макроса: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

  Источник: [kautodiff.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-157) · [Адаптер LMX: ml.lm2:1699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1699)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_a3b11324a4cc9e7e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:157 (kann: kad_ce_multi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-157) · [Адаптер LMX: ml.lm2:1699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1699)

- [`ml\kad_ce_multi_weighted`](../../docs/core_catalog/bindings/ml.lm2#L1613)

  **Форма вызова [`kad_ce_multi_weighted`](../../docs/core_catalog/bindings/ml.lm2#L1613):**

  ```lm2
  ml\kann\kad_ce_multi_weighted(input_pred input_truth input_weight)
  ```

  **Реализация C:** [kautodiff.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-125)

  Источник: [kautodiff.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-160) · [Адаптер LMX: ml.lm2:1604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1604)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_9d3550c78423a741).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:160 (kann: kad_ce_multi_weighted)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-160) · [Адаптер LMX: ml.lm2:1604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1604)

- [`ml\kad_check_grad`](../../docs/core_catalog/bindings/ml.lm2#L786)

  **Форма вызова [`kad_check_grad`](../../docs/core_catalog/bindings/ml.lm2#L786):**

  ```lm2
  ml\kann\kad_check_grad(input_n input_a input_from)
  ```

  **Реализация C:** [kautodiff.c:2407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-2407)

  Источник: [kautodiff.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-224) · [Адаптер LMX: ml.lm2:778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-778)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_aae615381212e700).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Метод обратного распространения ошибки](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D0%BE%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D0%BE%D0%B3%D0%BE_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%BE%D1%81%D1%82%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F_%D0%BE%D1%88%D0%B8%D0%B1%D0%BA%D0%B8) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:224 (kann: kad_check_grad)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-224) · [Адаптер LMX: ml.lm2:778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-778)

- [`ml\kad_clone`](../../docs/core_catalog/bindings/ml.lm2#L822)

  **Форма вызова [`kad_clone`](../../docs/core_catalog/bindings/ml.lm2#L822):**

  ```lm2
  ml\kann\kad_clone(input_n input_v input_batch_size)
  ```

  **Реализация C:** [kautodiff.c:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-698)

  Источник: [kautodiff.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-140) · [Адаптер LMX: ml.lm2:812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-812)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_1c6ca95c37cb29f1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:140 (kann: kad_clone)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-140) · [Адаптер LMX: ml.lm2:812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-812)

- [`ml\kad_cmul`](../../docs/core_catalog/bindings/ml.lm2#L1735)

  f(x,y) = x * y^T (произведение матрицы по столбцу; т.е. y транспонируется)

  **Форма вызова [`kad_cmul`](../../docs/core_catalog/bindings/ml.lm2#L1735):**

  ```lm2
  ml\kann\kad_cmul(input_x input_y)
  ```

  **Реализация через макрос:** [kautodiff.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-105) · [тело макроса: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

  Источник: [kautodiff.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-153) · [Адаптер LMX: ml.lm2:1699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1699)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_95a3f31afcb314b8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:153 (kann: kad_cmul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-153) · [Адаптер LMX: ml.lm2:1699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1699)

- [`ml\kad_compile`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_7e95130378a9b29c)

  альтернатива API выше

  **Форма вызова `kad_compile`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [kautodiff.c:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-481)

  Источник: [kautodiff.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-100) · [Описание LMX: kann_kann.lmx:60](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-60)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_7e95130378a9b29c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:100 (kann: kad_compile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-100) · [Описание LMX: kann_kann.lmx:60](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-60)

- [`ml\kad_compile_array`](../../docs/core_catalog/bindings/ml.lm2#L969)

  Скомпилировать/линеаризовать вычислительный граф

  **Результат:** список узлов размером *n_node

  **Форма вызова [`kad_compile_array`](../../docs/core_catalog/bindings/ml.lm2#L969):**

  ```lm2
  ml\kann\kad_compile_array(input_n_node input_n_roots input_roots)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  важно: kad_node_t::tmp должен быть установлен в ноль для BE перед вызовом этой function.

  </details>

  **Реализация C:** [kautodiff.c:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-432)

  Источник: [kautodiff.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-431) · [kautodiff.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-89) · [Адаптер LMX: ml.lm2:958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-958)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_edcf4e1e498559b6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:98 (kann: kad_compile_array)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-98) · [Адаптер LMX: ml.lm2:958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-958)

- [`ml\kad_const`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_146cd3b48f3751fd)

  константа; градиенты не рассчитываются; не развернутый

  **Форма вызова `kad_const`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [kautodiff.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-43)

  Источник: [kautodiff.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-144) · [Описание LMX: kann_kann.lmx:64](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-64)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_146cd3b48f3751fd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:144 (kann: kad_const)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-144) · [Описание LMX: kann_kann.lmx:64](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-64)

- [`ml\kad_conv1d`](../../docs/core_catalog/bindings/ml.lm2#L1284)

  1D-свертка с перевернутым весом

  **Форма вызова [`kad_conv1d`](../../docs/core_catalog/bindings/ml.lm2#L1284):**

  ```lm2
  ml\kann\kad_conv1d(input_x input_w input_stride input_pad)
  ```

  **Реализация C:** [kautodiff.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-194)

  Источник: [kautodiff.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-167) · [Адаптер LMX: ml.lm2:1271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1271)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_7b3d5a05d701bded).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:167 (kann: kad_conv1d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-167) · [Адаптер LMX: ml.lm2:1271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1271)

- [`ml\kad_conv2d`](../../docs/core_catalog/bindings/ml.lm2#L1307)

  2D-свертка с перевернутой весовой матрицей

  **Форма вызова [`kad_conv2d`](../../docs/core_catalog/bindings/ml.lm2#L1307):**

  ```lm2
  ml\kann\kad_conv2d(input_x input_w input_r_stride input_c_stride input_r_pad input_c_pad)
  ```

  **Реализация C:** [kautodiff.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-163)

  Источник: [kautodiff.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-165) · [Адаптер LMX: ml.lm2:1289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1289)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_8a9b2a5916660091).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Свёрточная нейронная сеть](https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%91%D1%80%D1%82%D0%BE%D1%87%D0%BD%D0%B0%D1%8F_%D0%BD%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:165 (kann: kad_conv2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-165) · [Адаптер LMX: ml.lm2:1289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1289)

- [`ml\kad_delete`](../../docs/core_catalog/bindings/ml.lm2#L714)

  освободить скомпилированный/линеаризованный график

  **Форма вызова [`kad_delete`](../../docs/core_catalog/bindings/ml.lm2#L714):**

  ```lm2
  ml\kann\kad_delete(input_n input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ********************************* Разное на скомпилированных графиках *
  **********************************

  </details>

  **Реализация C:** [kautodiff.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-500)

  Источник: [kautodiff.c:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-496) · [kautodiff.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-101) · [Адаптер LMX: ml.lm2:707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-707)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_7acc2c90845727a8).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:101 (kann: kad_delete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-101) · [Адаптер LMX: ml.lm2:707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-707)

- [`ml\kad_drand`](../../docs/core_catalog/bindings/ml.lm2#L1556)

  **Форма вызова [`kad_drand`](../../docs/core_catalog/bindings/ml.lm2#L1556):**

  ```lm2
  ml\kann\kad_drand(input_d)
  ```

  **Реализация C:** [kautodiff.c:1036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-1036)

  Источник: [kautodiff.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-217) · [Адаптер LMX: ml.lm2:1551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1551)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_183edfa08931b8ec).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:217 (kann: kad_drand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-217) · [Адаптер LMX: ml.lm2:1551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1551)

- [`ml\kad_drand_normal`](../../docs/core_catalog/bindings/ml.lm2#L1561)

  **Форма вызова [`kad_drand_normal`](../../docs/core_catalog/bindings/ml.lm2#L1561):**

  ```lm2
  ml\kann\kad_drand_normal(input_d)
  ```

  **Реализация C:** [kautodiff.c:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-1043)

  Источник: [kautodiff.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-218) · [Адаптер LMX: ml.lm2:1551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1551)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_8ed8aa4bf8d2484a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:218 (kann: kad_drand_normal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-218) · [Адаптер LMX: ml.lm2:1551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1551)

- [`ml\kad_dropout`](../../docs/core_catalog/bindings/ml.lm2#L1695)

  отсев со скоростью r

  **Форма вызова [`kad_dropout`](../../docs/core_catalog/bindings/ml.lm2#L1695):**

  ```lm2
  ml\kann\kad_dropout(input_x input_r)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ******* Отбор проб *********

  </details>

  **Реализация C:** [kautodiff.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-275)

  Источник: [kautodiff.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-273) · [kautodiff.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-171) · [Адаптер LMX: ml.lm2:1687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1687)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_8e7c0206ace0253f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:171 (kann: kad_dropout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-171) · [Адаптер LMX: ml.lm2:1687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1687)

- [`ml\kad_eval_at`](../../docs/core_catalog/bindings/ml.lm2#L774)

  Вычислить значение в узле

  **Результат:** pointer на значение (указывающий на kad_node_t::x, поэтому не вызывайте для него free()!)

  **Форма вызова [`kad_eval_at`](../../docs/core_catalog/bindings/ml.lm2#L774):**

  ```lm2
  ml\kann\kad_eval_at(input_n input_a input_from)
  ```

  **Реализация C:** [kautodiff.c:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-564)

  Источник: [kautodiff.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-103) · [Адаптер LMX: ml.lm2:763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-763) · [kautodiff.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-113) · [Адаптер LMX: ml.lm2:763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-763)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_c064cb719c5aec17).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:113 (kann: kad_eval_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-113) · [Адаптер LMX: ml.lm2:763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-763)

- [`ml\kad_eval_marked`](../../docs/core_catalog/bindings/ml.lm2#L720)

  **Форма вызова [`kad_eval_marked`](../../docs/core_catalog/bindings/ml.lm2#L720):**

  ```lm2
  ml\kann\kad_eval_marked(input_n input_a)
  ```

  **Реализация C:** [kautodiff.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-554)

  Источник: [kautodiff.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-115) · [Адаптер LMX: ml.lm2:707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-707)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_537e70060657cbbf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:115 (kann: kad_eval_marked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-115) · [Адаптер LMX: ml.lm2:707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-707)

- [`ml\kad_exp`](../../docs/core_catalog/bindings/ml.lm2#L1629)

  е(х) = ехр(х)

  **Форма вызова [`kad_exp`](../../docs/core_catalog/bindings/ml.lm2#L1629):**

  ```lm2
  ml\kann\kad_exp(input_x)
  ```

  **Реализация через макрос:** [kautodiff.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-115) · [тело макроса: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

  Источник: [kautodiff.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-181) · [Адаптер LMX: ml.lm2:1617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1617)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_e09e074b7201c279).

  **По теме:** [DevDocs: exp (связанная операция C)](https://devdocs.io/c/numeric/math/exp) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:181 (kann: kad_exp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-181) · [Адаптер LMX: ml.lm2:1617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1617)

- [`ml\kad_feed`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_e4fc1ecd376b769e)

  ввод/вывод; градиенты не рассчитываются; развернутый

  **Форма вызова `kad_feed`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [kautodiff.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-51)

  Источник: [kautodiff.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-145) · [Описание LMX: kann_kann.lmx:76](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-76)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_e4fc1ecd376b769e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:145 (kann: kad_feed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-145) · [Описание LMX: kann_kann.lmx:76](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-76)

- [`ml\kad_grad`](../../docs/core_catalog/bindings/ml.lm2#L794)

  Вычислить градиент

  **Форма вызова [`kad_grad`](../../docs/core_catalog/bindings/ml.lm2#L794):**

  ```lm2
  ml\kann\kad_grad(input_n input_a input_from)
  ```

  **Реализация C:** [kautodiff.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-573)

  Источник: [kautodiff.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-118) · [Адаптер LMX: ml.lm2:778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-778) · [kautodiff.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-125) · [Адаптер LMX: ml.lm2:778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-778)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_bf54fd4d9e028445).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Метод обратного распространения ошибки](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D0%BE%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D0%BE%D0%B3%D0%BE_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%BE%D1%81%D1%82%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F_%D0%BE%D1%88%D0%B8%D0%B1%D0%BA%D0%B8) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:125 (kann: kad_grad)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-125) · [Адаптер LMX: ml.lm2:778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-778)

  <a id="scenario-more_science_square_gradient"></a>
  **Производная вычислительного графа**

  Создадим переменную x=3 и граф y=x·x. Прямой проход вычисляет значение, обратный проход накапливает производную по входной переменной.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/kann_kann.lm2"

  SquareGradient:
      return: int
      run:
          @ml\kann\kad_node_t: x := ml\kann_new_scalar(KannNative\variableFlag() 3)
          Standard\assert(x != 0)
          float: gradient := 0
          x\g := @gradient
          @ml\kann\kad_node_t: y := ml\kad_mul(x x)
          [1]@ml\kann\kad_node_t: roots := [y]
          int: count
          @@ml\kann\kad_node_t: graph := ml\kad_compile_array(@count 1 @roots[0])
          Standard\assert(graph != 0)
          const: @float: value := ml\kad_eval_at(count graph count - 1)
          Standard\assert(value[0] = 9)
          ml\kad_grad(count graph count - 1)
          Standard\assert(x\g[0] = 6)
          Standard\free(x\x)
          ml\kad_delete(count graph)
          Standard\puts("y = 9; dy/dx = 6")
          return: 0
  ```

  Получаем y=9 и dy/dx=6. Значение внешнего узла освобождается отдельно; его градиент хранится в локальной переменной до удаления графа.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_square_gradient.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_square_gradient.lm3&lang=ru&ref=main#line-1)

- [`ml\kad_len`](../../docs/core_catalog/bindings/ml.lm2#L1590)

  **Форма вызова [`kad_len`](../../docs/core_catalog/bindings/ml.lm2#L1590):**

  ```lm2
  ml\kann\kad_len(input_p)
  ```

  **Реализация в заголовке:** [kautodiff.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-239) · [Адаптер LMX: ml.lm2:1585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1585)

  Источник: [kautodiff.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-239) · [Адаптер LMX: ml.lm2:1585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1585)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_7ad113e4ebee4519).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:239 (kann: kad_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-239) · [Адаптер LMX: ml.lm2:1585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1585)

- [`ml\kad_load`](../../docs/core_catalog/bindings/ml.lm2#L893)

  **Форма вызова [`kad_load`](../../docs/core_catalog/bindings/ml.lm2#L893):**

  ```lm2
  ml\kann\kad_load(input_fp input__n_node)
  ```

  **Реализация C:** [kautodiff.c:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-654)

  Источник: [kautodiff.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-211) · [Адаптер LMX: ml.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-886)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_1e57c1dc4f7e1a5d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:211 (kann: kad_load)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-211) · [Адаптер LMX: ml.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-886)

- [`ml\kad_log`](../../docs/core_catalog/bindings/ml.lm2#L1635)

  е (х) = журнал (х)

  **Форма вызова [`kad_log`](../../docs/core_catalog/bindings/ml.lm2#L1635):**

  ```lm2
  ml\kann\kad_log(input_x)
  ```

  **Реализация через макрос:** [kautodiff.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-114) · [тело макроса: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

  Источник: [kautodiff.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-182) · [Адаптер LMX: ml.lm2:1617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1617)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_72358cb238599186).

  **По теме:** [DevDocs: log (связанная операция C)](https://devdocs.io/c/numeric/math/log) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:182 (kann: kad_log)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-182) · [Адаптер LMX: ml.lm2:1617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1617)

- [`ml\kad_max1d`](../../docs/core_catalog/bindings/ml.lm2#L1181)

  Максимальный пул 1D

  **Форма вызова [`kad_max1d`](../../docs/core_catalog/bindings/ml.lm2#L1181):**

  ```lm2
  ml\kann\kad_max1d(input_x input_kernel_size input_stride input_pad)
  ```

  **Реализация C:** [kautodiff.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-205)

  Источник: [kautodiff.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-168) · [Адаптер LMX: ml.lm2:1158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1158)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_555b84f912adce3d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:168 (kann: kad_max1d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-168) · [Адаптер LMX: ml.lm2:1158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1158)

- [`ml\kad_max2d`](../../docs/core_catalog/bindings/ml.lm2#L1225)

  2D макс пулинг

  **Форма вызова [`kad_max2d`](../../docs/core_catalog/bindings/ml.lm2#L1225):**

  ```lm2
  ml\kann\kad_max2d(input_x input_kernel_h input_kernel_w input_r_stride input_c_stride input_r_pad input_c_pad)
  ```

  **Реализация C:** [kautodiff.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-174)

  Источник: [kautodiff.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-166) · [Адаптер LMX: ml.lm2:1205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1205)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_b7b6ab957e334eed).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:166 (kann: kad_max2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-166) · [Адаптер LMX: ml.lm2:1205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1205)

- [`ml\kad_mse`](../../docs/core_catalog/bindings/ml.lm2#L1749)

  function потерь; выходной скаляр

  **Форма вызова [`kad_mse`](../../docs/core_catalog/bindings/ml.lm2#L1749):**

  ```lm2
  ml\kann\kad_mse(input_x input_y)
  ```

  **Реализация через макрос:** [kautodiff.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-110) · [тело макроса: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

  Источник: [kautodiff.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-155) · [Адаптер LMX: ml.lm2:1699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1699) · [kautodiff.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-156) · [Адаптер LMX: ml.lm2:1699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1699)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_397d0229a9f7e297).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:156 (kann: kad_mse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-156) · [Адаптер LMX: ml.lm2:1699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1699)

- [`ml\kad_mul`](../../docs/core_catalog/bindings/ml.lm2#L1756)

  f(x,y) = x * y (обобщенное поэлементное произведение)

  **Форма вызова [`kad_mul`](../../docs/core_catalog/bindings/ml.lm2#L1756):**

  ```lm2
  ml\kann\kad_mul(input_x input_y)
  ```

  **Реализация через макрос:** [kautodiff.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-104) · [тело макроса: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

  Источник: [kautodiff.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-150) · [Адаптер LMX: ml.lm2:1699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1699)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_ce1f500ab4ff820d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:150 (kann: kad_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-150) · [Адаптер LMX: ml.lm2:1699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1699)

- [`ml\kad_n_pivots`](../../docs/core_catalog/bindings/ml.lm2#L703)

  **Форма вызова [`kad_n_pivots`](../../docs/core_catalog/bindings/ml.lm2#L703):**

  ```lm2
  ml\kann\kad_n_pivots(input_n_v input_v)
  ```

  **Реализация C:** [kautodiff.c:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-785)

  Источник: [kautodiff.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-138) · [Адаптер LMX: ml.lm2:696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-696)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_b3accdba75eb3d12).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:138 (kann: kad_n_pivots)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-138) · [Адаптер LMX: ml.lm2:696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-696)

- [`ml\kad_print_graph`](../../docs/core_catalog/bindings/ml.lm2#L881)

  **Форма вызова [`kad_print_graph`](../../docs/core_catalog/bindings/ml.lm2#L881):**

  ```lm2
  ml\kann\kad_print_graph(input_fp input_n input_v)
  ```

  **Реализация C:** [kautodiff.c:2369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-2369)

  Источник: [kautodiff.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-223) · [Адаптер LMX: ml.lm2:873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-873)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_dccb406a03bf0fe2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:223 (kann: kad_print_graph)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-223) · [Адаптер LMX: ml.lm2:873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-873)

- [`ml\kad_rand`](../../docs/core_catalog/bindings/ml.lm2#L1570)

  **Форма вызова [`kad_rand`](../../docs/core_catalog/bindings/ml.lm2#L1570):**

  ```lm2
  ml\kann\kad_rand(input_d)
  ```

  **Реализация C:** [kautodiff.c:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-1034)

  Источник: [kautodiff.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-216) · [Адаптер LMX: ml.lm2:1565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1565)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_54617fea29b749fb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:216 (kann: kad_rand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-216) · [Адаптер LMX: ml.lm2:1565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1565)

- [`ml\kad_relu`](../../docs/core_catalog/bindings/ml.lm2#L1641)

  f(x) = max{0,x} (поэлементный выпрямитель, он же ReLU)

  **Форма вызова [`kad_relu`](../../docs/core_catalog/bindings/ml.lm2#L1641):**

  ```lm2
  ml\kann\kad_relu(input_x)
  ```

  **Реализация через макрос:** [kautodiff.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-120) · [тело макроса: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

  Источник: [kautodiff.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-178) · [Адаптер LMX: ml.lm2:1617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1617)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_e3ace1753ea180a3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Rectified linear unit (англ.)](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Википедия: Функция активации](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D0%B0%D0%BA%D1%82%D0%B8%D0%B2%D0%B0%D1%86%D0%B8%D0%B8) · [Исходник C: kautodiff.h:178 (kann: kad_relu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-178) · [Адаптер LMX: ml.lm2:1617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1617)

- [`ml\kad_reverse`](../../docs/core_catalog/bindings/ml.lm2#L1096)

  **Форма вызова [`kad_reverse`](../../docs/core_catalog/bindings/ml.lm2#L1096):**

  ```lm2
  ml\kann\kad_reverse(input_x input_axis)
  ```

  **Реализация C:** [kautodiff.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-346)

  Источник: [kautodiff.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-202) · [Адаптер LMX: ml.lm2:1075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1075)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_533806aa41edf27e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:202 (kann: kad_reverse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-202) · [Адаптер LMX: ml.lm2:1075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1075)

- [`ml\kad_rng`](../../docs/core_catalog/bindings/ml.lm2#L1538)

  генератор случайных чисел

  **Форма вызова [`kad_rng`](../../docs/core_catalog/bindings/ml.lm2#L1538):**

  ```lm2
  ml\kann\kad_rng()
  ```

  **Реализация C:** [kautodiff.c:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-1025)

  Источник: [kautodiff.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-213) · [Адаптер LMX: ml.lm2:1532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1532) · [kautodiff.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-214) · [Адаптер LMX: ml.lm2:1532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1532)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_7ebca89b3babe0f7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:214 (kann: kad_rng)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-214) · [Адаптер LMX: ml.lm2:1532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1532)

- [`ml\kad_sample_normal`](../../docs/core_catalog/bindings/ml.lm2#L1647)

  f(x) = x * r, где r взято из стандартного нормального распределения

  **Форма вызова [`kad_sample_normal`](../../docs/core_catalog/bindings/ml.lm2#L1647):**

  ```lm2
  ml\kann\kad_sample_normal(input_x)
  ```

  **Реализация C:** [kautodiff.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-283)

  Источник: [kautodiff.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-172) · [Адаптер LMX: ml.lm2:1617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1617)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_b54805fbdc7aaa3a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:172 (kann: kad_sample_normal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-172) · [Адаптер LMX: ml.lm2:1617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1617)

- [`ml\kad_save`](../../docs/core_catalog/bindings/ml.lm2#L869)

  графический ввод/вывод

  **Форма вызова [`kad_save`](../../docs/core_catalog/bindings/ml.lm2#L869):**

  ```lm2
  ml\kann\kad_save(input_fp input_n_node input_node)
  ```

  **Реализация C:** [kautodiff.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-644)

  Источник: [kautodiff.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-209) · [Адаптер LMX: ml.lm2:859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-859) · [kautodiff.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-210) · [Адаптер LMX: ml.lm2:859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-859)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_8ca04975c53f90b0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:210 (kann: kad_save)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-210) · [Адаптер LMX: ml.lm2:859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-859)

- [`ml\kad_saxpy`](../../docs/core_catalog/bindings/ml.lm2#L645)

  **Форма вызова [`kad_saxpy`](../../docs/core_catalog/bindings/ml.lm2#L645):**

  ```lm2
  ml\kann\kad_saxpy(input_n input_a input_x input_y)
  ```

  **Реализация C:** [kautodiff.c:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-941)

  Источник: [kautodiff.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-219) · [Адаптер LMX: ml.lm2:635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-635)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_f5acc2ba3448dc12).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:219 (kann: kad_saxpy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-219) · [Адаптер LMX: ml.lm2:635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-635)

- [`ml\kad_select`](../../docs/core_catalog/bindings/ml.lm2#L836)

  f(x_1,...,x_n;i) = x_i (выберите пул; -1 для последнего)

  **Форма вызова [`kad_select`](../../docs/core_catalog/bindings/ml.lm2#L836):**

  ```lm2
  ml\kann\kad_select(input_n input_x input_which)
  ```

  **Реализация C:** [kautodiff.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-244)

  Источник: [kautodiff.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-191) · [Адаптер LMX: ml.lm2:826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-826)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_9edc40f460c113ad).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:191 (kann: kad_select)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-191) · [Адаптер LMX: ml.lm2:826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-826)

- [`ml\kad_sigm`](../../docs/core_catalog/bindings/ml.lm2#L1653)

  f(x) = 1/(1+exp(-x)) (поэлементная сигмоида)

  **Форма вызова [`kad_sigm`](../../docs/core_catalog/bindings/ml.lm2#L1653):**

  ```lm2
  ml\kann\kad_sigm(input_x)
  ```

  **Реализация через макрос:** [kautodiff.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-118) · [тело макроса: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

  Источник: [kautodiff.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-176) · [Адаптер LMX: ml.lm2:1617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1617)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_eef0bca8b0e898ae).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:176 (kann: kad_sigm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-176) · [Адаптер LMX: ml.lm2:1617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1617)

- [`ml\kad_sin`](../../docs/core_catalog/bindings/ml.lm2#L1659)

  е(х) = грех(х)

  **Форма вызова [`kad_sin`](../../docs/core_catalog/bindings/ml.lm2#L1659):**

  ```lm2
  ml\kann\kad_sin(input_x)
  ```

  **Реализация через макрос:** [kautodiff.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-116) · [тело макроса: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

  Источник: [kautodiff.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-183) · [Адаптер LMX: ml.lm2:1617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1617)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_bd040247e2c7073a).

  **По теме:** [DevDocs: sin (связанная операция C)](https://devdocs.io/c/numeric/math/sin) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:183 (kann: kad_sin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-183) · [Адаптер LMX: ml.lm2:1617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1617)

- [`ml\kad_size_const`](../../docs/core_catalog/bindings/ml.lm2#L684)

  общий размер всех констант

  **Форма вызова [`kad_size_const`](../../docs/core_catalog/bindings/ml.lm2#L684):**

  ```lm2
  ml\kann\kad_size_const(input_n input_v)
  ```

  **Реализация C:** [kautodiff.c:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-522)

  Источник: [kautodiff.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-207) · [Адаптер LMX: ml.lm2:676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-676)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_487e691987a71e0b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:207 (kann: kad_size_const)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-207) · [Адаптер LMX: ml.lm2:676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-676)

- [`ml\kad_size_var`](../../docs/core_catalog/bindings/ml.lm2#L691)

  разные операции над скомпилированным графом

  **Форма вызова [`kad_size_var`](../../docs/core_catalog/bindings/ml.lm2#L691):**

  ```lm2
  ml\kann\kad_size_var(input_n input_v)
  ```

  <a id="worked-capi_227a6b14a1d4413d"></a>
  **Пример на LMX · `kad_size_var`**

  Сравним результат `kad_size_var` с порогом 16, включая саму границу.

  ```lm2
  int: measured := ml\kann\kad_size_var(n v)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [kautodiff.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-513)

  Источник: [kautodiff.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-205) · [Адаптер LMX: ml.lm2:676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-676) · [kautodiff.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-206) · [Адаптер LMX: ml.lm2:676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-676)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_227a6b14a1d4413d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:206 (kann: kad_size_var)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-206) · [Адаптер LMX: ml.lm2:676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-676)

- [`ml\kad_square`](../../docs/core_catalog/bindings/ml.lm2#L1671)

  operator, принимающие один операнд

  **Форма вызова [`kad_square`](../../docs/core_catalog/bindings/ml.lm2#L1671):**

  ```lm2
  ml\kann\kad_square(input_x)
  ```

  **Реализация через макрос:** [kautodiff.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-117) · [тело макроса: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

  Источник: [kautodiff.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-174) · [Адаптер LMX: ml.lm2:1617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1617) · [kautodiff.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-175) · [Адаптер LMX: ml.lm2:1617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1617)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_9124310967e14942).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:175 (kann: kad_square)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-175) · [Адаптер LMX: ml.lm2:1617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1617)

- [`ml\kad_srand`](../../docs/core_catalog/bindings/ml.lm2#L916)

  **Форма вызова [`kad_srand`](../../docs/core_catalog/bindings/ml.lm2#L916):**

  ```lm2
  ml\kann\kad_srand(input_d input_seed)
  ```

  **Реализация C:** [kautodiff.c:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-1017)

  Источник: [kautodiff.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-215) · [Адаптер LMX: ml.lm2:910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-910)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_851fa6042ed5b2f6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:215 (kann: kad_srand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-215) · [Адаптер LMX: ml.lm2:910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-910)

- [`ml\kad_stack`](../../docs/core_catalog/bindings/ml.lm2#L758)

  f(x_1,...,x_n) = [x_1,...,x_n] (объединение stack)

  **Форма вызова [`kad_stack`](../../docs/core_catalog/bindings/ml.lm2#L758):**

  ```lm2
  ml\kann\kad_stack(input_n input_x)
  ```

  **Реализация C:** [kautodiff.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-242)

  Источник: [kautodiff.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-190) · [Адаптер LMX: ml.lm2:736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-736)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_d2bdf71a24b82150).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:190 (kann: kad_stack)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-190) · [Адаптер LMX: ml.lm2:736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-736)

- [`ml\kad_stdnorm`](../../docs/core_catalog/bindings/ml.lm2#L1677)

  нормализация слоев; применяется к последнему размеру

  **Форма вызова [`kad_stdnorm`](../../docs/core_catalog/bindings/ml.lm2#L1677):**

  ```lm2
  ml\kann\kad_stdnorm(input_x)
  ```

  **Реализация через макрос:** [kautodiff.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-123) · [тело макроса: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

  Источник: [kautodiff.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-185) · [Адаптер LMX: ml.lm2:1617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1617)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_6b5aa5f227feafa6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:185 (kann: kad_stdnorm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-185) · [Адаптер LMX: ml.lm2:1617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1617)

- [`ml\kad_sub`](../../docs/core_catalog/bindings/ml.lm2#L1763)

  f(x,y) = x - y (обобщенное поэлементное вычитание)

  **Форма вызова [`kad_sub`](../../docs/core_catalog/bindings/ml.lm2#L1763):**

  ```lm2
  ml\kann\kad_sub(input_x input_y)
  ```

  **Реализация через макрос:** [kautodiff.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-103) · [тело макроса: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

  Источник: [kautodiff.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-149) · [Адаптер LMX: ml.lm2:1699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1699)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_1bba56aa1b23597c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:149 (kann: kad_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-149) · [Адаптер LMX: ml.lm2:1699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1699)

- [`ml\kad_switch`](../../docs/core_catalog/bindings/ml.lm2#L732)

  вручную (в качестве гиперпараметра) выберите один вход, по умолчанию 0

  **Форма вызова [`kad_switch`](../../docs/core_catalog/bindings/ml.lm2#L732):**

  ```lm2
  ml\kann\kad_switch(input_n input_p)
  ```

  **Реализация C:** [kautodiff.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-357)

  Источник: [kautodiff.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-203) · [Адаптер LMX: ml.lm2:724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-724)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_d11d46cdc06bf60e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:203 (kann: kad_switch)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-203) · [Адаптер LMX: ml.lm2:724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-724)

- [`ml\kad_sync_dim`](../../docs/core_catalog/bindings/ml.lm2#L808)

  **Форма вызова [`kad_sync_dim`](../../docs/core_catalog/bindings/ml.lm2#L808):**

  ```lm2
  ml\kann\kad_sync_dim(input_n input_v input_batch_size)
  ```

  **Реализация C:** [kautodiff.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-401)

  Источник: [kautodiff.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-116) · [Адаптер LMX: ml.lm2:798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-798)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_bbe56b2d98652970).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:116 (kann: kad_sync_dim)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-116) · [Адаптер LMX: ml.lm2:798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-798)

- [`ml\kad_tanh`](../../docs/core_catalog/bindings/ml.lm2#L1683)

  f(x) = (1-exp(-2x)) / (1+exp(-2x)) (поэлементный tanh)

  **Форма вызова [`kad_tanh`](../../docs/core_catalog/bindings/ml.lm2#L1683):**

  ```lm2
  ml\kann\kad_tanh(input_x)
  ```

  **Реализация через макрос:** [kautodiff.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-119) · [тело макроса: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

  Источник: [kautodiff.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-177) · [Адаптер LMX: ml.lm2:1617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1617)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_93e5cb805bbdc6a6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:177 (kann: kad_tanh)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-177) · [Адаптер LMX: ml.lm2:1617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1617)

- [`ml\kad_trap_fe`](../../docs/core_catalog/bindings/ml.lm2#L1546)

  процедуры отладки

  **Форма вызова [`kad_trap_fe`](../../docs/core_catalog/bindings/ml.lm2#L1546):**

  ```lm2
  ml\kann\kad_trap_fe()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ***********************
  ** Процедуры отладки ***
  ************************

  </details>

  **Реализация C:** [kautodiff.c:2362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-2362)

  Источник: [kautodiff.c:2358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-2358) · [kautodiff.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-221) · [Адаптер LMX: ml.lm2:1541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1541)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_19befc21ee3d9778).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:222 (kann: kad_trap_fe)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-222) · [Адаптер LMX: ml.lm2:1541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1541)

- [`ml\kad_unroll`](../../docs/core_catalog/bindings/ml.lm2#L854)

  Разверните граф рекуррентных вычислений

  **Результат:** список узлов в развернутом графе

  **Форма вызова [`kad_unroll`](../../docs/core_catalog/bindings/ml.lm2#L854):**

  ```lm2
  ml\kann\kad_unroll(input_n_v input_v input_new_n input_len)
  ```

  **Реализация C:** [kautodiff.c:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-793)

  Источник: [kautodiff.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-127) · [Адаптер LMX: ml.lm2:841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-841) · [kautodiff.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-137) · [Адаптер LMX: ml.lm2:841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-841)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_d66a0ee11268cb80).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:137 (kann: kad_unroll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-137) · [Адаптер LMX: ml.lm2:841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-841)

- [`ml\kad_var`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_4955583869d30c7f)

  определить переменную, константу или канал (заполнитель в TensorFlow)

  **Форма вызова `kad_var`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [kautodiff.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-59)

  Источник: [kautodiff.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-142) · [Описание LMX: kann_kann.lmx:125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-125) · [kautodiff.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-143) · [Описание LMX: kann_kann.lmx:125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-125)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_4955583869d30c7f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:143 (kann: kad_var)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-143) · [Описание LMX: kann_kann.lmx:125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-125)

<a id="example-capi_7ad113e4ebee4519"></a>
#### Пример на LMX · `kad_len`

В графе вычислений узел хранит матрицу из двух строк по три значения. Узнаем длину её плоского представления.

```lm2
NodeElements:
    const: @ml\kann\kad_node_t: node
    return: int
    run:
        return: ml\kann\kad_len(node)
```

Произведение размеров равно 6. Именно столько чисел нужно разместить в буфере.

[`kad_len`](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_7ad113e4ebee4519) · [Исходные данные](../../docs/core_catalog/bindings/kann_kann.help.lm2#L50) · [Проверка вызова](../../docs/core_catalog/bindings/kann_kann.help.lm2#L63)

**Практические примеры**

- [Производная вычислительного графа](../../docs/core_catalog/bindings/help/kann_kann.ru.md#scenario-more_science_square_gradient)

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

  Источник: [kautodiff.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-199) · [Описание LMX: kann_kann.lmx:62](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-62)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_e381295b3ef30304).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:199 (kann: kad_concat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-199) · [Описание LMX: kann_kann.lmx:62](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-62)

- [`ml\kad_concat_array`](../../docs/core_catalog/bindings/ml.lm2#L660)

  версия array concat

  **Форма вызова [`kad_concat_array`](../../docs/core_catalog/bindings/ml.lm2#L660):**

  ```lm2
  ml\kann\kad_concat_array(input_axis input_n input_p)
  ```

  <a id="worked-capi_4f0228f3ef56b3f1"></a>
  **Пример на LMX · `kad_concat_array`**

  Сохраним адрес, возвращённый `kad_concat_array`, и проверим его перед обращением к данным.

  ```lm2
  @ml\kann\kad_node_t: address := ml\kann\kad_concat_array(axis n p)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [kautodiff.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-306)

  Источник: [kautodiff.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-200) · [Адаптер LMX: ml.lm2:650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-650)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_4f0228f3ef56b3f1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:200 (kann: kad_concat_array)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-200) · [Адаптер LMX: ml.lm2:650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-650)

- [`ml\kad_reshape`](../../docs/core_catalog/bindings/ml.lm2#L1266)

  изменить форму; поведение аналогично функции reshape() TensorFlow

  **Форма вызова [`kad_reshape`](../../docs/core_catalog/bindings/ml.lm2#L1266):**

  ```lm2
  ml\kann\kad_reshape(input_x input_n_d input_d)
  ```

  **Реализация C:** [kautodiff.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-333)

  Источник: [kautodiff.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-201) · [Адаптер LMX: ml.lm2:1256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1256)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_4073921fff24b830).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Tensor (machine learning) (англ.)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:201 (kann: kad_reshape)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-201) · [Адаптер LMX: ml.lm2:1256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1256)

- [`ml\kad_slice`](../../docs/core_catalog/bindings/ml.lm2#L1154)

  специальные operator

  **Форма вызова [`kad_slice`](../../docs/core_catalog/bindings/ml.lm2#L1154):**

  ```lm2
  ml\kann\kad_slice(input_x input_axis input_start input_end)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ******* Разное *********

  </details>

  **Реализация C:** [kautodiff.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-293)

  Источник: [kautodiff.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-291) · [kautodiff.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-197) · [Адаптер LMX: ml.lm2:1142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1142)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_dd6ecbf6637bcea5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:198 (kann: kad_slice)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-198) · [Адаптер LMX: ml.lm2:1142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1142)

<a id="family-nn-matrix"></a>
### Матричные произведения

**Аргументы:** `x`, `y` — Два узла матриц; внутренняя размерность произведения должна совпадать, результатом становится новый узел графа.

- [`ml\kad_matmul`](../../docs/core_catalog/bindings/ml.lm2#L1742)

  f(x,y) = x * y (общее матричное произведение)

  **Форма вызова [`kad_matmul`](../../docs/core_catalog/bindings/ml.lm2#L1742):**

  ```lm2
  ml\kann\kad_matmul(input_x input_y)
  ```

  <a id="worked-capi_16dff0fed62da5a2"></a>
  **Пример на LMX · `kad_matmul`**

  Сохраним адрес, возвращённый `kad_matmul`, и проверим его перед обращением к данным.

  ```lm2
  @ml\kann\kad_node_t: address := ml\kann\kad_matmul(x y)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация через макрос:** [kautodiff.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-106) · [тело макроса: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

  Источник: [kautodiff.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-152) · [Адаптер LMX: ml.lm2:1699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1699)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_16dff0fed62da5a2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:152 (kann: kad_matmul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-152) · [Адаптер LMX: ml.lm2:1699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1699)

<a id="family-nn-reduce"></a>
### Сведение по осям

| Аргументы | Назначение и использование |
| --- | --- |
| `x`, `axis` | Входной узел и ось, по которой вычисляется сумма или среднее. |
| `n` | Для `kad_max` — число узлов в массиве `x`, среди которых выбирается максимум. |

- [`ml\kad_max`](../../docs/core_catalog/bindings/ml.lm2#L751)

  f(x_1,...,x_n) = max{x_1,...,x_n} (максимальное объединение)

  **Форма вызова [`kad_max`](../../docs/core_catalog/bindings/ml.lm2#L751):**

  ```lm2
  ml\kann\kad_max(input_n input_x)
  ```

  <a id="worked-capi_817b4b6b9a439cb7"></a>
  **Пример на LMX · `kad_max`**

  Сохраним адрес, возвращённый `kad_max`, и проверим его перед обращением к данным.

  ```lm2
  @ml\kann\kad_node_t: address := ml\kann\kad_max(n x)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [kautodiff.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-241)

  Источник: [kautodiff.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-189) · [Адаптер LMX: ml.lm2:736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-736)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_817b4b6b9a439cb7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:189 (kann: kad_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-189) · [Адаптер LMX: ml.lm2:736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-736)

- [`ml\kad_reduce_mean`](../../docs/core_catalog/bindings/ml.lm2#L1083)

  tf.reduce_mean(x, ось)

  **Форма вызова [`kad_reduce_mean`](../../docs/core_catalog/bindings/ml.lm2#L1083):**

  ```lm2
  ml\kann\kad_reduce_mean(input_x input_axis)
  ```

  **Реализация C:** [kautodiff.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-271)

  Источник: [kautodiff.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-195) · [Адаптер LMX: ml.lm2:1075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1075)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_b47aaf864360e49c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:195 (kann: kad_reduce_mean)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-195) · [Адаптер LMX: ml.lm2:1075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1075)

- [`ml\kad_reduce_sum`](../../docs/core_catalog/bindings/ml.lm2#L1090)

  уменьшение размеров

  **Форма вызова [`kad_reduce_sum`](../../docs/core_catalog/bindings/ml.lm2#L1090):**

  ```lm2
  ml\kann\kad_reduce_sum(input_x input_axis)
  ```

  **Реализация C:** [kautodiff.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-270)

  Источник: [kautodiff.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-193) · [Адаптер LMX: ml.lm2:1075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1075) · [kautodiff.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-194) · [Адаптер LMX: ml.lm2:1075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1075)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_5fdf576e49f0284d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:194 (kann: kad_reduce_sum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-194) · [Адаптер LMX: ml.lm2:1075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1075)

<a id="family-nn-normalize-2"></a>
### Нормализация

**Аргументы:** `x` — Входной узел softmax; нормализация идёт по последнему измерению его формы.

- [`ml\kad_softmax`](../../docs/core_catalog/bindings/ml.lm2#L1665)

  f_i(x_1,...,x_n) = exp(x_i) / \sum_j exp(x_j) (softmax: tf.nn.softmax(x,dim=-1))

  **Форма вызова [`kad_softmax`](../../docs/core_catalog/bindings/ml.lm2#L1665):**

  ```lm2
  ml\kann\kad_softmax(input_x)
  ```

  <a id="worked-capi_fb101f6e5bfe5032"></a>
  **Пример на LMX · `kad_softmax`**

  Сохраним адрес, возвращённый `kad_softmax`, и проверим его перед обращением к данным.

  ```lm2
  @ml\kann\kad_node_t: address := ml\kann\kad_softmax(x)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация через макрос:** [kautodiff.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-122) · [тело макроса: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

  Источник: [kautodiff.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-179) · [Адаптер LMX: ml.lm2:1617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1617)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_fb101f6e5bfe5032).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Многопеременная логистическая функция](https://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D0%BF%D0%B5%D1%80%D0%B5%D0%BC%D0%B5%D0%BD%D0%BD%D0%B0%D1%8F_%D0%BB%D0%BE%D0%B3%D0%B8%D1%81%D1%82%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kautodiff.h:179 (kann: kad_softmax)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-179) · [Адаптер LMX: ml.lm2:1617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1617)

<a id="family-nn-pointwise-6"></a>
### Поэлементные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `cost_label`, `cal_grad` | Сеть, метка узла ошибки и признак одновременного вычисления градиентов. |
| `x`, `y`, `n` | Массивы входов/целевых выходов из n примеров для оценки ошибки сети. |
| `g`, `thres` | Массив из n градиентов и порог ограничения их нормы. |

- [`ml\kann_cost`](../../docs/core_catalog/bindings/ml.lm2#L1402)

  Рассчитайте стоимость и, при необходимости, градиенты

  **Результат:** стоимость

  **Форма вызова [`kann_cost`](../../docs/core_catalog/bindings/ml.lm2#L1402):**

  ```lm2
  ml\kann\kann_cost(input_a input_cost_label input_cal_grad)
  ```

  <a id="worked-capi_1fe190d17f88d382"></a>
  **Пример на LMX · `kann_cost`**

  Измерим отклонение результата `kann_cost` от опорного значения `reference`.

  ```lm2
  float: observed := ml\kann\kann_cost(a cost_label cal_grad)
  float: difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация C — варианты исходников:** [kann.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-375) · [kann.c:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-467)

  Источник: [kann.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-124) · [Адаптер LMX: ml.lm2:1391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1391) · [kann.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-133) · [Адаптер LMX: ml.lm2:1391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1391)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_1fe190d17f88d382).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:133 (kann: kann_cost)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-133) · [Адаптер LMX: ml.lm2:1391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1391)

- [`ml\kann_cost_fnn1`](../../docs/core_catalog/bindings/ml.lm2#L1444)

  **Форма вызова [`kann_cost_fnn1`](../../docs/core_catalog/bindings/ml.lm2#L1444):**

  ```lm2
  ml\kann\kann_cost_fnn1(input_a input_n input_x input_y)
  ```

  **Реализация C:** [kann.c:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-949)

  Источник: [kann.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-235) · [Адаптер LMX: ml.lm2:1433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1433)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_bff9290feda377d8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:235 (kann: kann_cost_fnn1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-235) · [Адаптер LMX: ml.lm2:1433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1433)

- [`ml\kann_grad_clip`](../../docs/core_catalog/bindings/ml.lm2#L608)

  **Форма вызова [`kann_grad_clip`](../../docs/core_catalog/bindings/ml.lm2#L608):**

  ```lm2
  ml\kann\kann_grad_clip(input_thres input_n input_g)
  ```

  **Реализация C:** [kann.c:837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-837)

  Источник: [kann.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-204) · [Адаптер LMX: ml.lm2:599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-599) · [kann.c:837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-837)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_bbe4ad8e3bc846f9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Метод обратного распространения ошибки](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D0%BE%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D0%BE%D0%B3%D0%BE_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%BE%D1%81%D1%82%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F_%D0%BE%D1%88%D0%B8%D0%B1%D0%BA%D0%B8) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:204 (kann: kann_grad_clip)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-204) · [Адаптер LMX: ml.lm2:599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-599)

<a id="family-layer-3"></a>
### Слои и выполнение модели

**Аргументы:** `t`, `n_out`, `cost_type` — Входной узел выходного слоя, число выходов и вид функции ошибки.

- [`ml\kann_layer_cost`](../../docs/core_catalog/bindings/ml.lm2#L1137)

  **Форма вызова [`kann_layer_cost`](../../docs/core_catalog/bindings/ml.lm2#L1137):**

  ```lm2
  ml\kann\kann_layer_cost(input_t input_n_out input_cost_type)
  ```

  <a id="worked-capi_b375eb2557b3da84"></a>
  **Пример на LMX · `kann_layer_cost`**

  Сохраним адрес, возвращённый `kann_layer_cost`, и проверим его перед обращением к данным.

  ```lm2
  @ml\kann\kad_node_t: address := ml\kann\kann_layer_cost(t n_out cost_type)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [kann.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-763)

  Источник: [kann.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-216) · [Адаптер LMX: ml.lm2:1128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1128)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_b375eb2557b3da84).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:216 (kann: kann_layer_cost)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-216) · [Адаптер LMX: ml.lm2:1128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1128)

<a id="purpose-utilities"></a>
## Параметры и служебные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `ann`, `config` | Сеть или её конфигурация для настройки и запросов свойств. |
| `ext_flag`, `ext_label` | Флаги роли и метка внешнего узла для поиска входов/выходов графа. |
| `src`, `des`, `size`, `base` | Источник/назначение и размер копируемой памяти; `base` — основа области размещения. |
| `n_threads`, `max_batch_size` | Число потоков исполнения и максимальный batch. |
| `h0`, `h`, `decay`, `g` | Предыдущее состояние/накопитель, коэффициент затухания и градиенты в обучающих вспомогательных операциях. |

- [`ml\UpSample`](../../docs/core_catalog/bindings/ml.lm2#L6021)

  отступы, обрезка, повышение разрешения

  **Форма вызова [`UpSample`](../../docs/core_catalog/bindings/ml.lm2#L6021):**

  ```lm2
  ml\nnom\UpSample(input_kernel)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  верхний слой выборки

  </details>

  **Реализация C:** [nnom_upsample.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_upsample.c&lang=ru#line-31)

  Источник: [nnom_upsample.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_upsample.c&lang=ru#line-30) · [nnom_layers.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-85) · [Адаптер LMX: ml.lm2:6015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6015)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_26eaaf041b5be505).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\genann_randomize`](../../docs/core_catalog/bindings/ml.lm2#L419)

  Устанавливает веса случайным образом. Вызывается init.

  **Форма вызова [`genann_randomize`](../../docs/core_catalog/bindings/ml.lm2#L419):**

  ```lm2
  ml\genann\genann_randomize(input_ann)
  ```

  **Реализация C:** [genann.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-197)

  Источник: [genann.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-79) · [Адаптер LMX: ml.lm2:408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-408) · [genann.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-80) · [Адаптер LMX: ml.lm2:408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-408)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_2b9e20c496f495a8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: genann.h:80 (genann: genann_randomize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-80) · [Адаптер LMX: ml.lm2:408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-408)

- [`ml\kann_RMSprop`](../../docs/core_catalog/bindings/ml.lm2#L630)

  Обновление RMSprop

  **Форма вызова [`kann_RMSprop`](../../docs/core_catalog/bindings/ml.lm2#L630):**

  ```lm2
  ml\kann\kann_RMSprop(input_n input_h0 input_h input_decay input_g input_t input_r)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ************************
  ** @@MIN: минимизация ***
  *************************

  </details>

  **Реализация C — варианты исходников:** [kann.c:802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-802) · [kann.c:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-826)

  Источник: [kann.c:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-795) · [kann.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-190) · [Адаптер LMX: ml.lm2:613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-613)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_08c8ddbefc4d01b5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:201 (kann: kann_RMSprop)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-201) · [Адаптер LMX: ml.lm2:613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-613)

- [`ml\kann_apply1`](../../docs/core_catalog/bindings/ml.lm2#L1456)

  **Форма вызова [`kann_apply1`](../../docs/core_catalog/bindings/ml.lm2#L1456):**

  ```lm2
  ml\kann\kann_apply1(input_a input_x)
  ```

  **Реализация C:** [kann.c:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-989)

  Источник: [kann.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-237) · [Адаптер LMX: ml.lm2:1449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1449)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_b195ba9b508e75b0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:237 (kann: kann_apply1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-237) · [Адаптер LMX: ml.lm2:1449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1449)

- [`ml\kann_apply1_to`](../../docs/core_catalog/bindings/ml.lm2#L1472)

  **Форма вызова [`kann_apply1_to`](../../docs/core_catalog/bindings/ml.lm2#L1472):**

  ```lm2
  ml\kann\kann_apply1_to(input_a input_x input_ext_flag input_ext_label)
  ```

  **Реализация C:** [kann.c:978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-978)

  Источник: [kann.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-236) · [Адаптер LMX: ml.lm2:1461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1461)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_e213f6a3d82e06a9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:236 (kann: kann_apply1_to)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-236) · [Адаптер LMX: ml.lm2:1461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1461)

- [`ml\kann_class_error`](../../docs/core_catalog/bindings/ml.lm2#L928)

  **Форма вызова [`kann_class_error`](../../docs/core_catalog/bindings/ml.lm2#L928):**

  ```lm2
  ml\kann\kann_class_error(input_ann input_base)
  ```

  **Реализация C — варианты исходников:** [kann.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-442) · [kann.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-469)

  Источник: [kann.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-137) · [Адаптер LMX: ml.lm2:921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-921)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_20ff420784bebd54).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:137 (kann: kann_class_error)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-137) · [Адаптер LMX: ml.lm2:921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-921)

- [`ml\kann_feed_dim`](../../docs/core_catalog/bindings/ml.lm2#L944)

  Получите размер узла подачи, предполагая размер мини-пакета 1.

  **Результат:** размер>=0; -1 если не найден; -2, если обнаружено несколько

  **Форма вызова [`kann_feed_dim`](../../docs/core_catalog/bindings/ml.lm2#L944):**

  ```lm2
  ml\kann\kann_feed_dim(input_a input_ext_flag input_ext_label)
  ```

  **Реализация C:** [kann.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-172)

  Источник: [kann.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-162) · [Адаптер LMX: ml.lm2:933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-933) · [kann.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-171) · [Адаптер LMX: ml.lm2:933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-933)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_52b5d97be6564da2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:171 (kann: kann_feed_dim)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-171) · [Адаптер LMX: ml.lm2:933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-933)

- [`ml\kann_find`](../../docs/core_catalog/bindings/ml.lm2#L953)

  Найти узел

  **Результат:** >=0, если найден; -1, если не найден; -2, если обнаружено несколько

  **Форма вызова [`kann_find`](../../docs/core_catalog/bindings/ml.lm2#L953):**

  ```lm2
  ml\kann\kann_find(input_a input_ext_flag input_ext_label)
  ```

  **Реализация C:** [kann.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-153)

  Источник: [kann.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-151) · [Адаптер LMX: ml.lm2:933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-933) · [kann.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-160) · [Адаптер LMX: ml.lm2:933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-933)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_983d53368a84e5ba).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:160 (kann: kann_find)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-160) · [Адаптер LMX: ml.lm2:933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-933)

- [`ml\kann_mt`](../../docs/core_catalog/bindings/ml.lm2#L1428)

  Включить/отключить многопоточность (требуется pthread)

  **Форма вызова [`kann_mt`](../../docs/core_catalog/bindings/ml.lm2#L1428):**

  ```lm2
  ml\kann\kann_mt(input_ann input_n_threads input_max_batch_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  KANN разбивает мини-пакет на мини-мини-пакеты $n_threads и помещает каждый из них в один thread. Пока что только kann_cost() использует преимущества многопоточности.

  </details>

  **Реализация C — варианты исходников:** [kann.c:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-319) · [kann.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-466)

  Источник: [kann.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-99) · [Адаптер LMX: ml.lm2:1419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1419) · [kann.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-110) · [Адаптер LMX: ml.lm2:1419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1419)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_1745e1d1b7d64741).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:110 (kann: kann_mt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-110) · [Адаптер LMX: ml.lm2:1419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1419)

- [`ml\kann_shuffle`](../../docs/core_catalog/bindings/ml.lm2#L671)

  **Форма вызова [`kann_shuffle`](../../docs/core_catalog/bindings/ml.lm2#L671):**

  ```lm2
  ml\kann\kann_shuffle(input_n input_s)
  ```

  **Реализация C:** [kann.c:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-785)

  Источник: [kann.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-203) · [Адаптер LMX: ml.lm2:665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-665)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_3889aab2e4cf754a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:203 (kann: kann_shuffle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-203) · [Адаптер LMX: ml.lm2:665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-665)

- [`ml\kann_switch`](../../docs/core_catalog/bindings/ml.lm2#L1386)

  Переключение между сетями обучения и прогнозирования (эффективно только при наличии узлов переключения)

  **Форма вызова [`kann_switch`](../../docs/core_catalog/bindings/ml.lm2#L1386):**

  ```lm2
  ml\kann\kann_switch(input_a input_is_train)
  ```

  **Реализация C — варианты исходников:** [kann.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-454) · [kann.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-470)

  Источник: [kann.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-182) · [Адаптер LMX: ml.lm2:1379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1379) · [kann.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-188) · [Адаптер LMX: ml.lm2:1379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1379)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_13efd091c3c24235).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:188 (kann: kann_switch)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-188) · [Адаптер LMX: ml.lm2:1379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1379)

- [`ml\kann_unroll`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_2d2a5a75d2d58227)

  Разверните RNN

  **Результат:** развернутая сеть или NULL, если сеть не RNN

  **Форма вызова `kann_unroll`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [kann.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-113)

  Источник: [kann.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-84) · [Описание LMX: kann_kann.lmx:185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-185) · [kann.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-92) · [Описание LMX: kann_kann.lmx:185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-185)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_2d2a5a75d2d58227).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:92 (kann: kann_unroll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-92) · [Описание LMX: kann_kann.lmx:185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-185)

- [`ml\kann_unroll_array`](../../docs/core_catalog/bindings/ml.lm2#L1484)

  **Форма вызова [`kann_unroll_array`](../../docs/core_catalog/bindings/ml.lm2#L1484):**

  ```lm2
  ml\kann\kann_unroll_array(input_a input_len)
  ```

  **Реализация C:** [kann.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-104)

  Источник: [kann.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-94) · [Адаптер LMX: ml.lm2:1477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1477)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_80de6ae90386b4fc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: kann.h:94 (kann: kann_unroll_array)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-94) · [Адаптер LMX: ml.lm2:1477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1477)

- [`ml\local_q15_to_q7`](../../docs/core_catalog/bindings/ml.lm2#L4871)

  q15 сдвигается на q7

  **Форма вызова [`local_q15_to_q7`](../../docs/core_catalog/bindings/ml.lm2#L4871):**

  ```lm2
  ml\nnom\local_q15_to_q7(input_src input_des input_shift input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сдвиг вправо с q15 на q7

  </details>

  **Реализация C:** [nnom_local.c:1680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1680)

  Источник: [nnom_local.c:1679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1679) · [nnom_local.h:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-883) · [Адаптер LMX: ml.lm2:4860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4860)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_af565c87001dd118).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:884 (nnom: local_q15_to_q7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-884) · [Адаптер LMX: ml.lm2:4860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4860)

- [`ml\local_q7_to_q15`](../../docs/core_catalog/bindings/ml.lm2#L5373)

  **Форма вызова [`local_q7_to_q15`](../../docs/core_catalog/bindings/ml.lm2#L5373):**

  ```lm2
  ml\nnom\local_q7_to_q15(input_src input_des input_size)
  ```

  **Реализация C:** [nnom_local.c:1659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1659)

  Источник: [nnom_local.h:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-881) · [Адаптер LMX: ml.lm2:5365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5365)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_909686fa87dd70c8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:881 (nnom: local_q7_to_q15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-881) · [Адаптер LMX: ml.lm2:5365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5365)

- [`ml\local_q7_to_q15_no_shift`](../../docs/core_catalog/bindings/ml.lm2#L5381)

  Конвертировать Q7 в Q15

  **Форма вызова [`local_q7_to_q15_no_shift`](../../docs/core_catalog/bindings/ml.lm2#L5381):**

  ```lm2
  ml\nnom\local_q7_to_q15_no_shift(input_src input_des input_size)
  ```

  **Реализация C:** [nnom_local.c:1639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1639)

  Источник: [nnom_local.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-879) · [Адаптер LMX: ml.lm2:5365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5365) · [nnom_local.h:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-880) · [Адаптер LMX: ml.lm2:5365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5365)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_6a90022faed36907).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom_local.h:880 (nnom: local_q7_to_q15_no_shift)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-880) · [Адаптер LMX: ml.lm2:5365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5365)

- [`ml\nnom_alignto`](../../docs/core_catalog/bindings/ml.lm2#L5904)

  утилиты

  **Форма вызова [`nnom_alignto`](../../docs/core_catalog/bindings/ml.lm2#L5904):**

  ```lm2
  ml\nnom\nnom_alignto(input_value input_alignment)
  ```

  **Реализация C:** [nnom.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-90)

  Источник: [nnom.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-379) · [Адаптер LMX: ml.lm2:5896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5896) · [nnom.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-380) · [Адаптер LMX: ml.lm2:5896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5896)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b0bda159d97e663a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom.h:380 (nnom: nnom_alignto)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-380) · [Адаптер LMX: ml.lm2:5896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5896)

- [`ml\nnom_hook_length`](../../docs/core_catalog/bindings/ml.lm2#L6770)

  вернуть длину списков крючков

  **Форма вызова [`nnom_hook_length`](../../docs/core_catalog/bindings/ml.lm2#L6770):**

  ```lm2
  ml\nnom\nnom_hook_length(input_hook)
  ```

  **Реализация C:** [nnom.c:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-471)

  Источник: [nnom.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-470) · [nnom.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-382) · [Адаптер LMX: ml.lm2:6764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6764)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_eccb218bda9e84a6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom.h:382 (nnom: nnom_hook_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-382) · [Адаптер LMX: ml.lm2:6764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6764)

- [`ml\nnom_io_length`](../../docs/core_catalog/bindings/ml.lm2#L6781)

  вернуть длину списков ввода-вывода

  **Форма вызова [`nnom_io_length`](../../docs/core_catalog/bindings/ml.lm2#L6781):**

  ```lm2
  ml\nnom\nnom_io_length(input_io)
  ```

  <a id="worked-capi_7a49946b58b65c95"></a>
  **Пример на LMX · `nnom_io_length`**

  Сравним результат `nnom_io_length` с порогом 16, включая саму границу.

  ```lm2
  size_t: measured := ml\nnom\nnom_io_length(io)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [nnom.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-457)

  Источник: [nnom.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-456) · [nnom.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-381) · [Адаптер LMX: ml.lm2:6775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6775)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_7a49946b58b65c95).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom.h:381 (nnom: nnom_io_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-381) · [Адаптер LMX: ml.lm2:6775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6775)

- [`ml\nnom_set_static_buf`](../../docs/core_catalog/bindings/ml.lm2#L4365)

  локальные статические function, когда libc недоступна

  **Форма вызова [`nnom_set_static_buf`](../../docs/core_catalog/bindings/ml.lm2#L4365):**

  ```lm2
  ml\nnom\nnom_set_static_buf(input_buf input_size)
  ```

  **Реализация C:** [nnom.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-30)

  Источник: [nnom.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-333) · [Адаптер LMX: ml.lm2:4358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4358) · [nnom.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-335) · [Адаптер LMX: ml.lm2:4358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4358)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_6f2c772ed5a15183).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: nnom.h:335 (nnom: nnom_set_static_buf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-335) · [Адаптер LMX: ml.lm2:4358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4358)

- [`ml\simple_cell_build`](../../docs/core_catalog/bindings/ml.lm2#L7175)

  buffer состояния и форма вычислительного buffer ячейки

  **Форма вызова [`simple_cell_build`](../../docs/core_catalog/bindings/ml.lm2#L7175):**

  ```lm2
  ml\nnom\simple_cell_build(input_cell)
  ```

  **Реализация C:** [nnom_simple_cell.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=ru#line-63)

  Источник: [nnom_simple_cell.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=ru#line-62) · [nnom_simple_cell.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_simple_cell.h&lang=ru#line-78) · [Адаптер LMX: ml.lm2:7136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7136)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_7fcc9a41c9868f98).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\simple_cell_s`](../../docs/core_catalog/bindings/ml.lm2#L6690)

  Ячейки RNN Форма ввода RNN: (пакет, метка времени, объект), где пакет всегда имеет вид 1.

  **Форма вызова [`simple_cell_s`](../../docs/core_catalog/bindings/ml.lm2#L6690):**

  ```lm2
  ml\nnom\simple_cell_s(input_config)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SimpleCell

  Простой блок RNN = форма вывода, type активации

  </details>

  **Реализация C:** [nnom_simple_cell.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=ru#line-30)

  Источник: [nnom_simple_cell.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=ru#line-27) · [nnom_simple_cell.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_simple_cell.h&lang=ru#line-71) · [Адаптер LMX: ml.lm2:6683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6683)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_a159e879889e6ce9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\upsample_build`](../../docs/core_catalog/bindings/ml.lm2#L7023)

  method

  **Форма вызова [`upsample_build`](../../docs/core_catalog/bindings/ml.lm2#L7023):**

  ```lm2
  ml\nnom\upsample_build(input_layer)
  ```

  **Реализация C:** [nnom_upsample.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_upsample.c&lang=ru#line-64)

  Источник: [nnom_upsample.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_upsample.h&lang=ru#line-46) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797) · [nnom_upsample.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_upsample.h&lang=ru#line-47) · [Адаптер LMX: ml.lm2:6797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6797)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_1046bf3cd132517e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\upsample_s`](../../docs/core_catalog/bindings/ml.lm2#L6714)

  API

  **Форма вызова [`upsample_s`](../../docs/core_catalog/bindings/ml.lm2#L6714):**

  ```lm2
  ml\nnom\upsample_s(input_config)
  ```

  **Реализация C:** [nnom_upsample.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_upsample.c&lang=ru#line-22)

  Источник: [nnom_upsample.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_upsample.h&lang=ru#line-42) · [Адаптер LMX: ml.lm2:6707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6707) · [nnom_upsample.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_upsample.h&lang=ru#line-43) · [Адаптер LMX: ml.lm2:6707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6707)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_c07555b84e2f3e15).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: nnom](https://github.com/majianjia/nnom)

- [`ml\xtbuild`](../../docs/core_catalog/bindings/ml.lm2#L7721)

  **Форма вызова [`xtbuild`](../../docs/core_catalog/bindings/ml.lm2#L7721):**

  ```lm2
  ml\tinn\xtbuild(input_nips input_nhid input_nops)
  ```

  **Реализация C:** [Tinn.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=ru#line-112)

  Источник: [Tinn.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=ru#line-32) · [Адаптер LMX: ml.lm2:7712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7712)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_tinn.ru.md#method-capi_dc5efa89fe030619).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: Tinn.h:32 (tinn: xtbuild)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=ru#line-32) · [Адаптер LMX: ml.lm2:7712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7712)

- [`ml\xtprint`](../../docs/core_catalog/bindings/ml.lm2#L7772)

  Печатает array чисел с плавающей запятой. Полезно для печати прогнозов.

  **Форма вызова [`xtprint`](../../docs/core_catalog/bindings/ml.lm2#L7772):**

  ```lm2
  ml\tinn\xtprint(input_arr input_size)
  ```

  **Реализация C:** [Tinn.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=ru#line-170)

  Источник: [Tinn.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=ru#line-169) · [Tinn.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=ru#line-40) · [Адаптер LMX: ml.lm2:7765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7765)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_tinn.ru.md#method-capi_6e5e534ece637e10).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Исходник C: Tinn.h:40 (tinn: xtprint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=ru#line-40) · [Адаптер LMX: ml.lm2:7765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7765)

[Все группы операторов](../operators.ru.md)
