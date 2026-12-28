# Машинное обучение

Машинное обучение — библиотеки Genann, KANN, Neural Network (afan0918), NNoM и Tinn.

[Все группы операторов](../operators.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `ml`.

Работа с моделью состоит из подготовки данных и структуры сети, прямого вычисления, а при обучении — вычисления ошибки и обновления параметров. Формы тензоров, типы значений и память промежуточных результатов задаются конкретной моделью.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| Genann | [Справка](../../docs/core_catalog/bindings/genann_genann.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/genann_genann.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/ml.lm2#L272) | genann реализует небольшие полносвязные нейронные сети с выбираемыми функциями активации. |
| KANN | [Справка](../../docs/core_catalog/bindings/kann_kann.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/kann_kann.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/ml.lm2#L451) | Построение вычислительных графов нейронных сетей и автоматического дифференцирования с явными размерностями узлов. |
| Neural Network (afan0918) | [Справка](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/ml.lm2#L9) | Построение и обучение полносвязных нейронных сетей. |
| Tinn | [Справка](../../docs/core_catalog/bindings/micro_mlp_tinn.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/micro_mlp_tinn.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/ml.lm2#L7455) | Обучение сети с одним скрытым слоем. |
| NNoM | [Справка](../../docs/core_catalog/bindings/nnom_nnom.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/ml.lm2#L3916) | Компактное исполнение нейронных сетей для встраиваемых систем. |

<a id="adapter-examples"></a>
<a id="примеры-адаптеров-на-lmx"></a>

## Примеры adapters на LMX

### Линейная активация через именованную сигнатуру

Функция активации преобразует вход нейрона в выход. В Genann линейная функция сохраняет значение. Вызовем её через имя `linear`, связанное с конкретной сигнатурой, то есть с типами аргументов и результата.

```lm2
include: "../components/genann_genann.lmx"

GenannLinearExample:
    ann :@ml.genann\const_genann
    a :double
    return: double
    run:
        linear :@genann_genann.C99Signatures_genann_genann\Facades\genann_act_linear @(ml.genann\case\mixed_ref_const_genann_double\ann_a_to_double\genann_act_linear)
        return: linear(ann := ann, a := a)
```

Для входа `a` со значением 3,25 получим 3,25. Знак `@` у `ann` означает, что метод получает указатель на существующую сеть. Объявления для примера находятся в `bindings/ml.lm2` и `signatures/components/genann_genann.lmx`.

[Исходник примера](../../docs/core_catalog/signatures/examples/usage.lm2#L25).

## Связанные группы

- [Векторные представления](ml-embedding.ru.md) — `ml.embedding`.
- [Вычисления нейронных сетей](ml-nnabla.ru.md) — `ml.nnabla`.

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

- [`ml.chw2hwc_q7`](../../docs/core_catalog/bindings/ml.lm2#L4217)

  (устарело) изменить format с CHW на HWC форму данных, входные данные, выходные данные

  **Форма вызова [`chw2hwc_q7`](../../docs/core_catalog/bindings/ml.lm2#L4217):**

  ```lm2
  ml.nnom\chw2hwc_q7(input_shape input_p_in input_p_out)
  ```

  **Реализация C:** [nnom_tensor.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-228)

  Источник: [nnom_tensor.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-225) · [nnom_tensor.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=ru#line-48) · [LMX adapter: ml.lm2:4209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4209)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_53abb74e81bf1a55).

  <a id="reading-method-capi_53abb74e81bf1a55"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.genann_copy`](../../docs/core_catalog/bindings/ml.lm2#L414)

  Возвращает новую копию an.

  **Форма вызова [`genann_copy`](../../docs/core_catalog/bindings/ml.lm2#L414):**

  ```lm2
  ml.genann\genann_copy(input_ann)
  ```

  **Реализация C:** [genann.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-181)

  Источник: [genann.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-82) · [LMX adapter: ml.lm2:408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-408) · [genann.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-83) · [LMX adapter: ml.lm2:408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-408)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_2abeb2ab6b304ac7).

  <a id="reading-method-capi_2abeb2ab6b304ac7"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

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
          original :@ml.genann\genann ml.genann_init(1 0 0 1)
          standard.assert(original != 0)
          genann.useLinearOutput(original)
          original\weight[0] := -1.0
          original\weight[1] := 2.0
          copied :@ml.genann\genann ml.genann_copy(original)
          standard.assert(copied != 0)
          standard.assert(copied\weight != original\weight)
          copied\weight[1] := 3.0
          input :[1]double [3.0]
          const: originalResult :@double ml.genann_run(original @input[0])
          first :double originalResult[0]
          const: copiedResult :@double ml.genann_run(copied @input[0])
          second :double copiedResult[0]
          standard.assert(first = 7.0)
          standard.assert(second = 10.0)
          standard.assert(original\weight[1] = 2.0)
          ml.genann_free(copied)
          ml.genann_free(original)
          standard.puts("original = 7; independent copy = 10")
          return: 0
  ```

  Исходная сеть возвращает 7, копия — 10. Изменение копии не затрагивает веса оригинала; обе сети освобождаются по отдельности.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fgenann-independent-copy.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fgenann-independent-copy.lm3&lang=ru&ref=main#line-1)

- [`ml.genann_init`](../../docs/core_catalog/bindings/ml.lm2#L285)

  Создает и возвращает новую запись.

  **Форма вызова [`genann_init`](../../docs/core_catalog/bindings/ml.lm2#L285):**

  ```lm2
  ml.genann\genann_init(input_inputs input_hidden_layers input_hidden input_outputs)
  ```

  **Реализация C:** [genann.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-104)

  Источник: [genann.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-73) · [LMX adapter: ml.lm2:276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-276) · [genann.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-74) · [LMX adapter: ml.lm2:276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-276)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_43af6dcbdac5233e).

  <a id="reading-method-capi_43af6dcbdac5233e"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.hwc2chw_q7`](../../docs/core_catalog/bindings/ml.lm2#L4225)

  устарел.

  **Форма вызова [`hwc2chw_q7`](../../docs/core_catalog/bindings/ml.lm2#L4225):**

  ```lm2
  ml.nnom\hwc2chw_q7(input_shape input_p_in input_p_out)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  (устарело в версии tensor_hwc2chw) изменить format с CHW на HWC форму данных, входные данные, выходные данные

  </details>

  **Реализация C:** [nnom_tensor.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-210)

  Источник: [nnom_tensor.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-207) · [nnom_tensor.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=ru#line-46) · [LMX adapter: ml.lm2:4209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4209)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_2509e8fcef52db6d).

  <a id="reading-method-capi_2509e8fcef52db6d"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_clone`](../../docs/core_catalog/bindings/ml.lm2#L1277)

  **Форма вызова [`kann_clone`](../../docs/core_catalog/bindings/ml.lm2#L1277):**

  ```lm2
  ml.kann\kann_clone(input_a input_batch_size)
  ```

  **Реализация C:** [kann.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-94)

  Источник: [kann.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-95) · [LMX adapter: ml.lm2:1269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1269)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_8fb2804d47c5dcac).

  <a id="reading-method-capi_8fb2804d47c5dcac"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_copy_mt`](../../docs/core_catalog/bindings/ml.lm2#L1315)

  Скопируйте внутренние значения обратно в узел

  **Форма вызова [`kann_copy_mt`](../../docs/core_catalog/bindings/ml.lm2#L1315):**

  ```lm2
  ml.kann\kann_copy_mt(input_a input_mbs input_i)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В многопоточном режиме значения узлов сохраняются в kann_t::mt, но не в каждом узле. Эта function копирует значения обратно в указанный узел.

  </details>

  **Реализация C:** [kann.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-409)

  Источник: [kann.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-139) · [LMX adapter: ml.lm2:1307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1307) · [kann.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-149) · [LMX adapter: ml.lm2:1307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1307)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_82c432d9de452161).

  <a id="reading-method-capi_82c432d9de452161"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_feed_bind`](../../docs/core_catalog/bindings/ml.lm2#L1413)

  Привязка array float к узлам подачи

  **Результат:** количество совпадающих узлов подачи

  **Форма вызова [`kann_feed_bind`](../../docs/core_catalog/bindings/ml.lm2#L1413):**

  ```lm2
  ml.kann\kann_feed_bind(input_a input_ext_flag input_ext_label input_x)
  ```

  **Реализация C:** [kann.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-162)

  Источник: [kann.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-112) · [LMX adapter: ml.lm2:1400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1400) · [kann.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-122) · [LMX adapter: ml.lm2:1400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1400)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_643c4425eaf59884).

  <a id="reading-method-capi_643c4425eaf59884"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_new`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_bc4f64cd69969f61)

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

  <a id="reading-method-capi_bc4f64cd69969f61"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_new_bias`](../../docs/core_catalog/bindings/ml.lm2#L522)

  **Форма вызова [`kann_new_bias`](../../docs/core_catalog/bindings/ml.lm2#L522):**

  ```lm2
  ml.kann\kann_new_bias(input_n)
  ```

  **Реализация C:** [kann.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-671)

  Источник: [kann.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-221) · [LMX adapter: ml.lm2:517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-517)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_7c10c6d99eb153dc).

  <a id="reading-method-capi_7c10c6d99eb153dc"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_new_leaf`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_8698b6649c673b7d)

  flag может быть KAD_CONST или KAD_VAR

  **Форма вызова `kann_new_leaf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [kann.c:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-660)

  Источник: [kann.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-218) · [Описание LMX: kann_kann.lmx:167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-167)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_8698b6649c673b7d).

  <a id="reading-method-capi_8698b6649c673b7d"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_new_leaf2`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_bd684aa8ac206336)

  **Форма вызова `kann_new_leaf2`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [kann.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-560)

  Источник: [kann.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-225) · [Описание LMX: kann_kann.lmx:168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-168)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_bd684aa8ac206336).

  <a id="reading-method-capi_bd684aa8ac206336"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_new_scalar`](../../docs/core_catalog/bindings/ml.lm2#L1425)

  **Форма вызова [`kann_new_scalar`](../../docs/core_catalog/bindings/ml.lm2#L1425):**

  ```lm2
  ml.kann\kann_new_scalar(input_flag input_x)
  ```

  **Реализация C:** [kann.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-668)

  Источник: [kann.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-219) · [LMX adapter: ml.lm2:1418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1418)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_2d3c75130d9276bc).

  <a id="reading-method-capi_2d3c75130d9276bc"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_new_weight`](../../docs/core_catalog/bindings/ml.lm2#L513)

  **Форма вызова [`kann_new_weight`](../../docs/core_catalog/bindings/ml.lm2#L513):**

  ```lm2
  ml.kann\kann_new_weight(input_n_row input_n_col)
  ```

  **Реализация C:** [kann.c:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-669)

  Источник: [kann.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-220) · [LMX adapter: ml.lm2:507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-507)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_14cc94c50803edbc).

  <a id="reading-method-capi_14cc94c50803edbc"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.new_tensor`](../../docs/core_catalog/bindings/ml.lm2#L4252)

  инициализировать/создать новый тензор

  **Форма вызова [`new_tensor`](../../docs/core_catalog/bindings/ml.lm2#L4252):**

  ```lm2
  ml.nnom\new_tensor(input_type input_num_dim input_num_channel)
  ```

  **Реализация C:** [nnom_tensor.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-53)

  Источник: [nnom_tensor.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-52) · [nnom_tensor.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=ru#line-25) · [LMX adapter: ml.lm2:4243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4243)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_a64702b7b31e4b9e).

  <a id="reading-method-capi_a64702b7b31e4b9e"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnom_mem`](../../docs/core_catalog/bindings/ml.lm2#L6688)

  memory (malloc + memeset 0)

  **Форма вызова [`nnom_mem`](../../docs/core_catalog/bindings/ml.lm2#L6688):**

  ```lm2
  ml.nnom\nnom_mem(input_size)
  ```

  **Реализация C:** [nnom.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-58)

  Источник: [nnom.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-384) · [LMX adapter: ml.lm2:6677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6677) · [nnom.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-385) · [LMX adapter: ml.lm2:6677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6677)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_3074294852097c20).

  <a id="reading-method-capi_3074294852097c20"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnom_mem_stat`](../../docs/core_catalog/bindings/ml.lm2#L5858)

  узнать, сколько memory занято

  **Форма вызова [`nnom_mem_stat`](../../docs/core_catalog/bindings/ml.lm2#L5858):**

  ```lm2
  ml.nnom\nnom_mem_stat()
  ```

  **Реализация C:** [nnom.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-70)

  Источник: [nnom.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-387) · [LMX adapter: ml.lm2:5852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5852) · [nnom.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-388) · [LMX adapter: ml.lm2:5852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5852)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_efba9a4bb5a511cf).

  <a id="reading-method-capi_efba9a4bb5a511cf"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.tensor_chw2hwc_q7`](../../docs/core_catalog/bindings/ml.lm2#L6603)

  изменить format с CHW на HWC форму данных, входные данные, выходные данные

  **Форма вызова [`tensor_chw2hwc_q7`](../../docs/core_catalog/bindings/ml.lm2#L6603):**

  ```lm2
  ml.nnom\tensor_chw2hwc_q7(input_des input_src)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  поддерживает только format изменения 3D-тензора с CHW на HWC

  </details>

  **Реализация C:** [nnom_tensor.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-183)

  Источник: [nnom_tensor.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-181) · [nnom_tensor.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=ru#line-42) · [LMX adapter: ml.lm2:6597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6597)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_ab0516d24f265c71).

  <a id="reading-method-capi_ab0516d24f265c71"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.tensor_cpy_attr`](../../docs/core_catalog/bindings/ml.lm2#L6593)

  перед этим этот method копирует атрибуты тензора в новый тензор, для src и des tensor уже должны быть установлены QTYPE и NUM_OF_DIM. Обратите внимание: тензоры должны иметь одинаковую длину. этот method не копирует данные pointer memory (мы назначим memory позже после сборки)

  **Форма вызова [`tensor_cpy_attr`](../../docs/core_catalog/bindings/ml.lm2#L6593):**

  ```lm2
  ml.nnom\tensor_cpy_attr(input_des input_src)
  ```

  **Реализация C:** [nnom_tensor.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-137)

  Источник: [nnom_tensor.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-134) · [nnom_tensor.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=ru#line-32) · [LMX adapter: ml.lm2:6584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6584)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b0639746a6f726cf).

  <a id="reading-method-capi_b0639746a6f726cf"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.tensor_get_num_channel`](../../docs/core_catalog/bindings/ml.lm2#L6619)

  **Форма вызова [`tensor_get_num_channel`](../../docs/core_catalog/bindings/ml.lm2#L6619):**

  ```lm2
  ml.nnom\tensor_get_num_channel(input_t)
  ```

  **Реализация C:** [nnom_tensor.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-39)

  Источник: [nnom_tensor.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=ru#line-33) · [LMX adapter: ml.lm2:6614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6614)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_fb33e38e53a95107).

  <a id="reading-method-capi_fb33e38e53a95107"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.tensor_hwc2chw_q7`](../../docs/core_catalog/bindings/ml.lm2#L6610)

  поддерживает только format изменения 3D-тензора с CHW на HWC форму данных, входные данные, выходные данные

  **Форма вызова [`tensor_hwc2chw_q7`](../../docs/core_catalog/bindings/ml.lm2#L6610):**

  ```lm2
  ml.nnom\tensor_hwc2chw_q7(input_des input_src)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  изменить format с CHW на HWC форму данных, входные данные, выходные данные

  </details>

  **Реализация C:** [nnom_tensor.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-162)

  Источник: [nnom_tensor.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-160) · [nnom_tensor.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=ru#line-37) · [LMX adapter: ml.lm2:6597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6597)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_3c3cc09a99052b75).

  <a id="reading-method-capi_3c3cc09a99052b75"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.tensor_set_attr`](../../docs/core_catalog/bindings/ml.lm2#L5333)

  установить тензор по pointer для тензора с квантованным type NNOM_QTYPE_PER_AXIS

  **Форма вызова [`tensor_set_attr`](../../docs/core_catalog/bindings/ml.lm2#L5333):**

  ```lm2
  ml.nnom\tensor_set_attr(input_t input_dec_bit input_offset input_dim input_num_dim input_bitwidth)
  ```

  **Реализация C:** [nnom_tensor.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-111)

  Источник: [nnom_tensor.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-109) · [nnom_tensor.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=ru#line-30) · [LMX adapter: ml.lm2:5318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5318)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_4038f098f9a3f9d1).

  <a id="reading-method-capi_4038f098f9a3f9d1"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.tensor_set_attr_v`](../../docs/core_catalog/bindings/ml.lm2#L5313)

  установить тензор по значению для тензора с квантованным type NNOM_QTYPE_PER_TENSOR

  **Форма вызова [`tensor_set_attr_v`](../../docs/core_catalog/bindings/ml.lm2#L5313):**

  ```lm2
  ml.nnom\tensor_set_attr_v(input_t input_dec_bit input_offset input_dim input_num_dim input_bitwidth)
  ```

  **Реализация C:** [nnom_tensor.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-93)

  Источник: [nnom_tensor.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-91) · [nnom_tensor.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=ru#line-26) · [LMX adapter: ml.lm2:5298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5298)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_de13283095be87dd).

  <a id="reading-method-capi_de13283095be87dd"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.tensor_size`](../../docs/core_catalog/bindings/ml.lm2#L6625)

  размер тензора

  **Форма вызова [`tensor_size`](../../docs/core_catalog/bindings/ml.lm2#L6625):**

  ```lm2
  ml.nnom\tensor_size(input_t)
  ```

  <a id="worked-capi_5cf3220627d37216"></a>
  **Пример на LMX · `tensor_size`**

  Сравним результат `tensor_size` с порогом 16, включая саму границу.

  ```lm2
  measured :size_t ml.nnom\tensor_size(t)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [nnom_tensor.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-22)

  Источник: [nnom_tensor.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-21) · [nnom_tensor.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=ru#line-34) · [LMX adapter: ml.lm2:6614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6614)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_5cf3220627d37216).

  <a id="reading-method-capi_5cf3220627d37216"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.tensor_size_byte`](../../docs/core_catalog/bindings/ml.lm2#L6630)

  **Форма вызова [`tensor_size_byte`](../../docs/core_catalog/bindings/ml.lm2#L6630):**

  ```lm2
  ml.nnom\tensor_size_byte(input_t)
  ```

  **Реализация C:** [nnom_tensor.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-33)

  Источник: [nnom_tensor.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=ru#line-35) · [LMX adapter: ml.lm2:6614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6614)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_79ed823b5f4e47dd).

  <a id="reading-method-capi_79ed823b5f4e47dd"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="family-allocate"></a>
### Подготовка и освобождение памяти

| Аргументы | Назначение и использование |
| --- | --- |
| `t`, `ann`, `a`, `d`, `cell` | Тензор, сеть, набор данных или RNN-cell, ресурсы которых освобождаются. |
| `p`, `size` | Освобождаемый блок либо требуемый размер нового блока в байтах. |

- [`ml.delete_tensor`](../../docs/core_catalog/bindings/ml.lm2#L6638)

  **Форма вызова [`delete_tensor`](../../docs/core_catalog/bindings/ml.lm2#L6638):**

  ```lm2
  ml.nnom\delete_tensor(input_t)
  ```

  **Реализация C:** [nnom_tensor.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=ru#line-85)

  Источник: [nnom_tensor.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=ru#line-24) · [LMX adapter: ml.lm2:6634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6634)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_f90f53dae7d87561).

  <a id="reading-method-capi_f90f53dae7d87561"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.genann_free`](../../docs/core_catalog/bindings/ml.lm2#L397)

  Освобождает memory, используемую ann.

  **Форма вызова [`genann_free`](../../docs/core_catalog/bindings/ml.lm2#L397):**

  ```lm2
  ml.genann\genann_free(input_ann)
  ```

  <a id="worked-capi_beec36282fb8680b"></a>
  **Пример на LMX · `genann_free`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      ml.genann\genann_free(ann)
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `genann_free`.

  **Реализация C:** [genann.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-207)

  Источник: [genann.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-85) · [LMX adapter: ml.lm2:392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-392) · [genann.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-86) · [LMX adapter: ml.lm2:392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-392)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_beec36282fb8680b).

  <a id="reading-method-capi_beec36282fb8680b"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_data_free`](../../docs/core_catalog/bindings/ml.lm2#L1665)

  **Форма вызова [`kann_data_free`](../../docs/core_catalog/bindings/ml.lm2#L1665):**

  ```lm2
  ml.kann\kann_data_free(input_d)
  ```

  **Реализация C:** [kann_data.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann_extra%2Fkann_data.c&lang=ru#line-100)

  Источник: [kann_data.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann_extra%2Fkann_data.h&lang=ru#line-16) · [LMX adapter: ml.lm2:1661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1661)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_95ad82ede1496f22).

  <a id="reading-method-capi_95ad82ede1496f22"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_delete`](../../docs/core_catalog/bindings/ml.lm2#L1684)

  удалить сеть, созданную kann_new() или kann_layer_final()

  **Форма вызова [`kann_delete`](../../docs/core_catalog/bindings/ml.lm2#L1684):**

  ```lm2
  ml.kann\kann_delete(input_a)
  ```

  **Реализация C:** [kann.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-135)

  Источник: [kann.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-96) · [LMX adapter: ml.lm2:1679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1679)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_7b2e99f701e84da9).

  <a id="reading-method-capi_7b2e99f701e84da9"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_delete_unrolled`](../../docs/core_catalog/bindings/ml.lm2#L1690)

  удалить сеть, созданную kann_unroll()

  **Форма вызова [`kann_delete_unrolled`](../../docs/core_catalog/bindings/ml.lm2#L1690):**

  ```lm2
  ml.kann\kann_delete_unrolled(input_a)
  ```

  **Реализация C:** [kann.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-128)

  Источник: [kann.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-97) · [LMX adapter: ml.lm2:1679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1679)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_60df097b606fae6b).

  <a id="reading-method-capi_60df097b606fae6b"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnom_free`](../../docs/core_catalog/bindings/ml.lm2#L5867)

  **Форма вызова [`nnom_free`](../../docs/core_catalog/bindings/ml.lm2#L5867):**

  ```lm2
  ml.nnom\nnom_free(input_p)
  ```

  **Реализация C:** [nnom.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-55)

  Источник: [nnom.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-337) · [LMX adapter: ml.lm2:5863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5863)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_0f1704c0b0e1a48c).

  <a id="reading-method-capi_0f1704c0b0e1a48c"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnom_malloc`](../../docs/core_catalog/bindings/ml.lm2#L6682)

  **Форма вызова [`nnom_malloc`](../../docs/core_catalog/bindings/ml.lm2#L6682):**

  ```lm2
  ml.nnom\nnom_malloc(input_size)
  ```

  **Реализация C:** [nnom.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-36)

  Источник: [nnom.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-336) · [LMX adapter: ml.lm2:6677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6677)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_cf61a397c316f11c).

  <a id="reading-method-capi_cf61a397c316f11c"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.simple_cell_free`](../../docs/core_catalog/bindings/ml.lm2#L6573)

  **Форма вызова [`simple_cell_free`](../../docs/core_catalog/bindings/ml.lm2#L6573):**

  ```lm2
  ml.nnom\simple_cell_free(input_cell)
  ```

  **Реализация C:** [nnom_simple_cell.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=ru#line-57)

  Источник: [nnom_simple_cell.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_simple_cell.h&lang=ru#line-77) · [LMX adapter: ml.lm2:6529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6529)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b71ac992b3b2e8f9).

  <a id="reading-method-capi_b71ac992b3b2e8f9"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.xtfree`](../../docs/core_catalog/bindings/ml.lm2#L7473)

  **Форма вызова [`xtfree`](../../docs/core_catalog/bindings/ml.lm2#L7473):**

  ```lm2
  ml.tinn\xtfree(input_arg1)
  ```

  **Реализация C:** [Tinn.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=ru#line-161)

  Источник: [Tinn.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=ru#line-38) · [LMX adapter: ml.lm2:7469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7469)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_tinn.ru.md#method-capi_d55539903135f7aa).

  <a id="reading-method-capi_d55539903135f7aa"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="family-data"></a>
### Данные и сериализация

| Аргументы | Назначение и использование |
| --- | --- |
| `ann` | Сеть для сохранения; загрузка возвращает созданную сеть. |
| `fn`, `path`, `fp`, `in`, `out` | Имя файла или открытый поток для чтения/записи модели и данных. |

- [`ml.genann_read`](../../docs/core_catalog/bindings/ml.lm2#L378)

  Создает ANN из файла, сохраненного с помощью genann_write.

  **Форма вызова [`genann_read`](../../docs/core_catalog/bindings/ml.lm2#L378):**

  ```lm2
  ml.genann\genann_read(input_in)
  ```

  <a id="worked-capi_1065de2c0e707572"></a>
  **Пример на LMX · `genann_read`**

  Сохраним адрес, возвращённый `genann_read`, и проверим его перед обращением к данным.

  ```lm2
  address :@ml.genann\genann ml.genann\genann_read(in)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [genann.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-151)

  Источник: [genann.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-76) · [LMX adapter: ml.lm2:372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-372) · [genann.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-77) · [LMX adapter: ml.lm2:372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-372)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_1065de2c0e707572).

  <a id="reading-method-capi_1065de2c0e707572"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.genann_write`](../../docs/core_catalog/bindings/ml.lm2#L367)

  Спасает Анну.

  **Форма вызова [`genann_write`](../../docs/core_catalog/bindings/ml.lm2#L367):**

  ```lm2
  ml.genann\genann_write(input_ann input_out)
  ```

  **Реализация C:** [genann.c:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-408)

  Источник: [genann.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-94) · [LMX adapter: ml.lm2:360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-360) · [genann.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-95) · [LMX adapter: ml.lm2:360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-360)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_00abdf2bd40c96b0).

  <a id="reading-method-capi_00abdf2bd40c96b0"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_data_read`](../../docs/core_catalog/bindings/ml.lm2#L460)

  **Форма вызова [`kann_data_read`](../../docs/core_catalog/bindings/ml.lm2#L460):**

  ```lm2
  ml.kann\kann_data_read(input_fn)
  ```

  **Реализация C:** [kann_data.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann_extra%2Fkann_data.c&lang=ru#line-15)

  Источник: [kann_data.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann_extra%2Fkann_data.h&lang=ru#line-15) · [LMX adapter: ml.lm2:455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-455)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_415712e1bf7c85a7).

  <a id="reading-method-capi_415712e1bf7c85a7"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_load`](../../docs/core_catalog/bindings/ml.lm2#L469)

  **Форма вызова [`kann_load`](../../docs/core_catalog/bindings/ml.lm2#L469):**

  ```lm2
  ml.kann\kann_load(input_fn)
  ```

  **Реализация C:** [kann.c:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-520)

  Источник: [kann.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-243) · [LMX adapter: ml.lm2:464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-464)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_5d66343a2574c3a1).

  <a id="reading-method-capi_5d66343a2574c3a1"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_load_fp`](../../docs/core_catalog/bindings/ml.lm2#L1477)

  **Форма вызова [`kann_load_fp`](../../docs/core_catalog/bindings/ml.lm2#L1477):**

  ```lm2
  ml.kann\kann_load_fp(input_fp)
  ```

  **Реализация C:** [kann.c:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-496)

  Источник: [kann.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-242) · [LMX adapter: ml.lm2:1472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1472)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_faf96c02ae22a93f).

  <a id="reading-method-capi_faf96c02ae22a93f"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_save`](../../docs/core_catalog/bindings/ml.lm2#L533)

  **Форма вызова [`kann_save`](../../docs/core_catalog/bindings/ml.lm2#L533):**

  ```lm2
  ml.kann\kann_save(input_fn input_ann)
  ```

  **Реализация C:** [kann.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-488)

  Источник: [kann.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-241) · [LMX adapter: ml.lm2:527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-527)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_a1e473139a105e9e).

  <a id="reading-method-capi_a1e473139a105e9e"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_save_fp`](../../docs/core_catalog/bindings/ml.lm2#L841)

  модель ввода-вывода

  **Форма вызова [`kann_save_fp`](../../docs/core_catalog/bindings/ml.lm2#L841):**

  ```lm2
  ml.kann\kann_save_fp(input_fp input_ann)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ********************
  ** @@IO: модель ввода-вывода ***
  *********************

  </details>

  **Реализация C:** [kann.c:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-479)

  Источник: [kann.c:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-473) · [kann.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-239) · [LMX adapter: ml.lm2:834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-834)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_e91d8b60c0874fc6).

  <a id="reading-method-capi_e91d8b60c0874fc6"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.xtload`](../../docs/core_catalog/bindings/ml.lm2#L7483)

  **Форма вызова [`xtload`](../../docs/core_catalog/bindings/ml.lm2#L7483):**

  ```lm2
  ml.tinn\xtload(input_path)
  ```

  **Реализация C:** [Tinn.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=ru#line-143)

  Источник: [Tinn.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=ru#line-36) · [LMX adapter: ml.lm2:7478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7478)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_tinn.ru.md#method-capi_eca9a9b4dece9642).

  <a id="reading-method-capi_eca9a9b4dece9642"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.xtsave`](../../docs/core_catalog/bindings/ml.lm2#L7506)

  **Форма вызова [`xtsave`](../../docs/core_catalog/bindings/ml.lm2#L7506):**

  ```lm2
  ml.tinn\xtsave(input_arg1 input_path)
  ```

  **Реализация C:** [Tinn.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=ru#line-131)

  Источник: [Tinn.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=ru#line-34) · [LMX adapter: ml.lm2:7500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7500)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_tinn.ru.md#method-capi_9fbc28e9544b86e3).

  <a id="reading-method-capi_9fbc28e9544b86e3"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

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

- [`ml.Concat`](../../docs/core_catalog/bindings/ml.lm2#L4056)

  Для method concate требуется более одного входного модуля. дополнительный вход будет выделен в model.merge()

  **Форма вызова [`Concat`](../../docs/core_catalog/bindings/ml.lm2#L4056):**

  ```lm2
  ml.nnom\Concat(input_axis)
  ```

  <a id="worked-capi_cd38bc96115c1273"></a>
  **Пример на LMX · `Concat`**

  Сохраним адрес, возвращённый `Concat`, и проверим его перед обращением к данным.

  ```lm2
  address :@ml.nnom\nnom_layer_t ml.nnom\Concat(axis)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [nnom_concat.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_concat.c&lang=ru#line-32)

  Источник: [nnom_concat.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_concat.c&lang=ru#line-30) · [nnom_concat.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_concat.h&lang=ru#line-48) · [LMX adapter: ml.lm2:4050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4050)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_cd38bc96115c1273).

  <a id="reading-method-capi_cd38bc96115c1273"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.Cropping`](../../docs/core_catalog/bindings/ml.lm2#L5795)

  Слой обрезки

  **Форма вызова [`Cropping`](../../docs/core_catalog/bindings/ml.lm2#L5795):**

  ```lm2
  ml.nnom\Cropping(input_pad)
  ```

  **Реализация C:** [nnom_cropping.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_cropping.c&lang=ru#line-31)

  Источник: [nnom_cropping.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_cropping.c&lang=ru#line-30) · [nnom_cropping.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_cropping.h&lang=ru#line-42) · [LMX adapter: ml.lm2:5789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5789)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_774afaf17e7441c2).

  <a id="reading-method-capi_774afaf17e7441c2"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.Flatten`](../../docs/core_catalog/bindings/ml.lm2#L5824)

  **Форма вызова [`Flatten`](../../docs/core_catalog/bindings/ml.lm2#L5824):**

  ```lm2
  ml.nnom\Flatten()
  ```

  **Реализация C:** [nnom_flatten.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_flatten.c&lang=ru#line-30)

  Источник: [nnom_flatten.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_flatten.h&lang=ru#line-40) · [LMX adapter: ml.lm2:5814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5814)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_51337c7719d132d8).

  <a id="reading-method-capi_51337c7719d132d8"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.ZeroPadding`](../../docs/core_catalog/bindings/ml.lm2#L5801)

  Нулевой слой заполнения

  **Форма вызова [`ZeroPadding`](../../docs/core_catalog/bindings/ml.lm2#L5801):**

  ```lm2
  ml.nnom\ZeroPadding(input_pad)
  ```

  **Реализация C:** [nnom_zero_padding.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_zero_padding.c&lang=ru#line-31)

  Источник: [nnom_zero_padding.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_zero_padding.c&lang=ru#line-30) · [nnom_zero_padding.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_zero_padding.h&lang=ru#line-44) · [LMX adapter: ml.lm2:5789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5789)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_40274caf359f8e2e).

  <a id="reading-method-capi_40274caf359f8e2e"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.concat_build`](../../docs/core_catalog/bindings/ml.lm2#L6224)

  method

  **Форма вызова [`concat_build`](../../docs/core_catalog/bindings/ml.lm2#L6224):**

  ```lm2
  ml.nnom\concat_build(input_layer)
  ```

  **Реализация C:** [nnom_concat.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_concat.c&lang=ru#line-66)

  Источник: [nnom_concat.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_concat.h&lang=ru#line-42) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190) · [nnom_concat.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_concat.h&lang=ru#line-43) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_4e8eafbeb45ef2ef).

  <a id="reading-method-capi_4e8eafbeb45ef2ef"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.concat_run`](../../docs/core_catalog/bindings/ml.lm2#L6229)

  **Форма вызова [`concat_run`](../../docs/core_catalog/bindings/ml.lm2#L6229):**

  ```lm2
  ml.nnom\concat_run(input_layer)
  ```

  **Реализация C:** [nnom_concat.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_concat.c&lang=ru#line-149)

  Источник: [nnom_concat.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_concat.h&lang=ru#line-44) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_3577cf86ce9b28dc).

  <a id="reading-method-capi_3577cf86ce9b28dc"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.concat_s`](../../docs/core_catalog/bindings/ml.lm2#L5878)

  API

  **Форма вызова [`concat_s`](../../docs/core_catalog/bindings/ml.lm2#L5878):**

  ```lm2
  ml.nnom\concat_s(input_config)
  ```

  **Реализация C:** [nnom_concat.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_concat.c&lang=ru#line-22)

  Источник: [nnom_concat.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_concat.h&lang=ru#line-46) · [LMX adapter: ml.lm2:5872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5872) · [nnom_concat.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_concat.h&lang=ru#line-47) · [LMX adapter: ml.lm2:5872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5872)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_ad8643fc0145c62b).

  <a id="reading-method-capi_ad8643fc0145c62b"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.cropping_build`](../../docs/core_catalog/bindings/ml.lm2#L6262)

  method

  **Форма вызова [`cropping_build`](../../docs/core_catalog/bindings/ml.lm2#L6262):**

  ```lm2
  ml.nnom\cropping_build(input_layer)
  ```

  **Реализация C:** [nnom_cropping.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_cropping.c&lang=ru#line-45)

  Источник: [nnom_cropping.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_cropping.h&lang=ru#line-36) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190) · [nnom_cropping.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_cropping.h&lang=ru#line-37) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_15131f2ec5ae3064).

  <a id="reading-method-capi_15131f2ec5ae3064"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.cropping_run`](../../docs/core_catalog/bindings/ml.lm2#L6267)

  **Форма вызова [`cropping_run`](../../docs/core_catalog/bindings/ml.lm2#L6267):**

  ```lm2
  ml.nnom\cropping_run(input_layer)
  ```

  **Реализация C:** [nnom_cropping.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_cropping.c&lang=ru#line-69)

  Источник: [nnom_cropping.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_cropping.h&lang=ru#line-38) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b65e910468dec551).

  <a id="reading-method-capi_b65e910468dec551"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.cropping_s`](../../docs/core_catalog/bindings/ml.lm2#L5916)

  API

  **Форма вызова [`cropping_s`](../../docs/core_catalog/bindings/ml.lm2#L5916):**

  ```lm2
  ml.nnom\cropping_s(input_config)
  ```

  **Реализация C:** [nnom_cropping.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_cropping.c&lang=ru#line-22)

  Источник: [nnom_cropping.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_cropping.h&lang=ru#line-40) · [LMX adapter: ml.lm2:5909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5909) · [nnom_cropping.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_cropping.h&lang=ru#line-41) · [LMX adapter: ml.lm2:5909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5909)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_ab820ce61400cb08).

  <a id="reading-method-capi_ab820ce61400cb08"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.flatten_build`](../../docs/core_catalog/bindings/ml.lm2#L6312)

  method

  **Форма вызова [`flatten_build`](../../docs/core_catalog/bindings/ml.lm2#L6312):**

  ```lm2
  ml.nnom\flatten_build(input_layer)
  ```

  **Реализация C:** [nnom_flatten.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_flatten.c&lang=ru#line-63)

  Источник: [nnom_flatten.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_flatten.h&lang=ru#line-34) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190) · [nnom_flatten.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_flatten.h&lang=ru#line-35) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_ec8152a0fb950fe3).

  <a id="reading-method-capi_ec8152a0fb950fe3"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.flatten_run`](../../docs/core_catalog/bindings/ml.lm2#L6317)

  **Форма вызова [`flatten_run`](../../docs/core_catalog/bindings/ml.lm2#L6317):**

  ```lm2
  ml.nnom\flatten_run(input_layer)
  ```

  **Реализация C:** [nnom_flatten.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_flatten.c&lang=ru#line-77)

  Источник: [nnom_flatten.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_flatten.h&lang=ru#line-36) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_18270a31582363bd).

  <a id="reading-method-capi_18270a31582363bd"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.flatten_s`](../../docs/core_catalog/bindings/ml.lm2#L5939)

  API

  **Форма вызова [`flatten_s`](../../docs/core_catalog/bindings/ml.lm2#L5939):**

  ```lm2
  ml.nnom\flatten_s(input_config)
  ```

  **Реализация C:** [nnom_flatten.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_flatten.c&lang=ru#line-22)

  Источник: [nnom_flatten.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_flatten.h&lang=ru#line-38) · [LMX adapter: ml.lm2:5932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5932) · [nnom_flatten.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_flatten.h&lang=ru#line-39) · [LMX adapter: ml.lm2:5932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5932)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_8fd626948dd258df).

  <a id="reading-method-capi_8fd626948dd258df"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_cropping_CHW_q15`](../../docs/core_catalog/bindings/ml.lm2#L4469)

  **Форма вызова [`local_cropping_CHW_q15`](../../docs/core_catalog/bindings/ml.lm2#L4469):**

  ```lm2
  ml.nnom\local_cropping_CHW_q15(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
  ```

  **Реализация C:** [nnom_local_q15.c:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-985)

  Источник: [nnom_local.h:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-800) · [LMX adapter: ml.lm2:4452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4452) · [nnom_local.h:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-800) · [LMX adapter: ml.lm2:4452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4452)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_5567691e640b7c7b).

  <a id="reading-method-capi_5567691e640b7c7b"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_cropping_CHW_q7`](../../docs/core_catalog/bindings/ml.lm2#L4919)

  **Форма вызова [`local_cropping_CHW_q7`](../../docs/core_catalog/bindings/ml.lm2#L4919):**

  ```lm2
  ml.nnom\local_cropping_CHW_q7(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
  ```

  **Реализация C:** [nnom_local.c:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-985)

  Источник: [nnom_local.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-341) · [LMX adapter: ml.lm2:4902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4902) · [nnom_local.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-341) · [LMX adapter: ml.lm2:4902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4902)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_662a5b23e56c19ef).

  <a id="reading-method-capi_662a5b23e56c19ef"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_cropping_HWC_q15`](../../docs/core_catalog/bindings/ml.lm2#L4484)

  **Форма вызова [`local_cropping_HWC_q15`](../../docs/core_catalog/bindings/ml.lm2#L4484):**

  ```lm2
  ml.nnom\local_cropping_HWC_q15(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
  ```

  **Реализация C:** [nnom_local_q15.c:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-952)

  Источник: [nnom_local.h:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-788) · [LMX adapter: ml.lm2:4452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4452) · [nnom_local.h:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-788) · [LMX adapter: ml.lm2:4452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4452)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_766c3d1b6c398061).

  <a id="reading-method-capi_766c3d1b6c398061"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_cropping_HWC_q7`](../../docs/core_catalog/bindings/ml.lm2#L4934)

  **Форма вызова [`local_cropping_HWC_q7`](../../docs/core_catalog/bindings/ml.lm2#L4934):**

  ```lm2
  ml.nnom\local_cropping_HWC_q7(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
  ```

  **Реализация C:** [nnom_local.c:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-952)

  Источник: [nnom_local.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-329) · [LMX adapter: ml.lm2:4902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4902) · [nnom_local.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-329) · [LMX adapter: ml.lm2:4902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4902)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_a69114c43f0fb0a3).

  <a id="reading-method-capi_a69114c43f0fb0a3"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_zero_padding_CHW_q15`](../../docs/core_catalog/bindings/ml.lm2#L4499)

  **Форма вызова [`local_zero_padding_CHW_q15`](../../docs/core_catalog/bindings/ml.lm2#L4499):**

  ```lm2
  ml.nnom\local_zero_padding_CHW_q15(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
  ```

  **Реализация C:** [nnom_local_q15.c:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-909)

  Источник: [nnom_local.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-776) · [LMX adapter: ml.lm2:4452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4452) · [nnom_local.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-776) · [LMX adapter: ml.lm2:4452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4452)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_e5f9854b4ca84c6a).

  <a id="reading-method-capi_e5f9854b4ca84c6a"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_zero_padding_CHW_q7`](../../docs/core_catalog/bindings/ml.lm2#L4949)

  **Форма вызова [`local_zero_padding_CHW_q7`](../../docs/core_catalog/bindings/ml.lm2#L4949):**

  ```lm2
  ml.nnom\local_zero_padding_CHW_q7(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
  ```

  **Реализация C:** [nnom_local.c:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-908)

  Источник: [nnom_local.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-317) · [LMX adapter: ml.lm2:4902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4902) · [nnom_local.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-317) · [LMX adapter: ml.lm2:4902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4902)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_4c50973bce36f336).

  <a id="reading-method-capi_4c50973bce36f336"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_zero_padding_HWC_q15`](../../docs/core_catalog/bindings/ml.lm2#L4514)

  **Форма вызова [`local_zero_padding_HWC_q15`](../../docs/core_catalog/bindings/ml.lm2#L4514):**

  ```lm2
  ml.nnom\local_zero_padding_HWC_q15(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
  ```

  **Реализация C:** [nnom_local_q15.c:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-869)

  Источник: [nnom_local.h:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-764) · [LMX adapter: ml.lm2:4452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4452) · [nnom_local.h:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-764) · [LMX adapter: ml.lm2:4452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4452)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_443afb356b10bdfc).

  <a id="reading-method-capi_443afb356b10bdfc"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_zero_padding_HWC_q7`](../../docs/core_catalog/bindings/ml.lm2#L4964)

  **Форма вызова [`local_zero_padding_HWC_q7`](../../docs/core_catalog/bindings/ml.lm2#L4964):**

  ```lm2
  ml.nnom\local_zero_padding_HWC_q7(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
  ```

  **Реализация C:** [nnom_local.c:868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-868)

  Источник: [nnom_local.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-305) · [LMX adapter: ml.lm2:4902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4902) · [nnom_local.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-305) · [LMX adapter: ml.lm2:4902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4902)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_630f6b16dab37e85).

  <a id="reading-method-capi_630f6b16dab37e85"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.reshape_build`](../../docs/core_catalog/bindings/ml.lm2#L6361)

  **Форма вызова [`reshape_build`](../../docs/core_catalog/bindings/ml.lm2#L6361):**

  ```lm2
  ml.nnom\reshape_build(input_layer)
  ```

  **Реализация C:** [nnom_reshape.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_reshape.c&lang=ru#line-59)

  Источник: [nnom_reshape.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_reshape.h&lang=ru#line-46) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_520f62a5e1aca955).

  <a id="reading-method-capi_520f62a5e1aca955"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.reshape_free`](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_c71e432e90c94d8a)

  **Форма вызова `reshape_free`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [nnom_reshape.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_reshape.h&lang=ru#line-47) · [Описание LMX: nnom_nnom.lmx:289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnnom_nnom.lmx&lang=ru#line-289)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_c71e432e90c94d8a).

  <a id="reading-method-capi_c71e432e90c94d8a"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.reshape_run`](../../docs/core_catalog/bindings/ml.lm2#L6367)

  method

  **Форма вызова [`reshape_run`](../../docs/core_catalog/bindings/ml.lm2#L6367):**

  ```lm2
  ml.nnom\reshape_run(input_layer)
  ```

  **Реализация C:** [nnom_reshape.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_reshape.c&lang=ru#line-73)

  Источник: [nnom_reshape.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_reshape.h&lang=ru#line-44) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190) · [nnom_reshape.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_reshape.h&lang=ru#line-45) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_ee4259afcffc6d5c).

  <a id="reading-method-capi_ee4259afcffc6d5c"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.reshape_s`](../../docs/core_catalog/bindings/ml.lm2#L6071)

  API

  **Форма вызова [`reshape_s`](../../docs/core_catalog/bindings/ml.lm2#L6071):**

  ```lm2
  ml.nnom\reshape_s(input_config)
  ```

  **Реализация C:** [nnom_reshape.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_reshape.c&lang=ru#line-23)

  Источник: [nnom_reshape.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_reshape.h&lang=ru#line-49) · [LMX adapter: ml.lm2:6064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6064) · [nnom_reshape.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_reshape.h&lang=ru#line-50) · [LMX adapter: ml.lm2:6064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6064)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_be97084b8b6e6f7e).

  <a id="reading-method-capi_be97084b8b6e6f7e"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.zero_padding_build`](../../docs/core_catalog/bindings/ml.lm2#L6428)

  method

  **Форма вызова [`zero_padding_build`](../../docs/core_catalog/bindings/ml.lm2#L6428):**

  ```lm2
  ml.nnom\zero_padding_build(input_layer)
  ```

  **Реализация C:** [nnom_zero_padding.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_zero_padding.c&lang=ru#line-64)

  Источник: [nnom_zero_padding.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_zero_padding.h&lang=ru#line-46) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190) · [nnom_zero_padding.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_zero_padding.h&lang=ru#line-47) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_d461d5fe332ab85e).

  <a id="reading-method-capi_d461d5fe332ab85e"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.zero_padding_run`](../../docs/core_catalog/bindings/ml.lm2#L6433)

  **Форма вызова [`zero_padding_run`](../../docs/core_catalog/bindings/ml.lm2#L6433):**

  ```lm2
  ml.nnom\zero_padding_run(input_layer)
  ```

  **Реализация C:** [nnom_zero_padding.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_zero_padding.c&lang=ru#line-87)

  Источник: [nnom_zero_padding.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_zero_padding.h&lang=ru#line-48) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_aef3c1c3d0d1164b).

  <a id="reading-method-capi_aef3c1c3d0d1164b"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.zeropadding_s`](../../docs/core_catalog/bindings/ml.lm2#L6119)

  API

  **Форма вызова [`zeropadding_s`](../../docs/core_catalog/bindings/ml.lm2#L6119):**

  ```lm2
  ml.nnom\zeropadding_s(input_config)
  ```

  **Реализация C:** [nnom_zero_padding.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_zero_padding.c&lang=ru#line-22)

  Источник: [nnom_zero_padding.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_zero_padding.h&lang=ru#line-42) · [LMX adapter: ml.lm2:6112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6112) · [nnom_zero_padding.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_zero_padding.h&lang=ru#line-43) · [LMX adapter: ml.lm2:6112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6112)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_7f33310a0587c26f).

  <a id="reading-method-capi_7f33310a0587c26f"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="family-nn-pointwise-2"></a>
### Поэлементные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `Im_in`, `Im_out` | Входной и выходной массивы изображения; CHW/HWC в имени задаёт порядок осей. |
| `dim_im_in_x`, `dim_im_in_y`, `ch_im_in`, `dim_im_out_x`, `dim_im_out_y` | Ширина, высота и число каналов входа, ширина/высота выхода. Буферы вмещают произведение своих размеров. |
| `dim_kernel_x`, `dim_kernel_y` | Коэффициенты повторения по ширине и высоте при upsampling. |
| `bufferA` | Рабочая память low-level операции; размер соответствует выбранной форме q7/q15 и форме изображения. |

- [`ml.local_up_sampling_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4387)

  **Форма вызова [`local_up_sampling_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4387):**

  ```lm2
  ml.nnom\local_up_sampling_q15_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  **Реализация C:** [nnom_local_q15.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-386)

  Источник: [nnom_local.h:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-632) · [LMX adapter: ml.lm2:4370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-632) · [LMX adapter: ml.lm2:4370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_5175b80c9264e0ba).

  <a id="reading-method-capi_5175b80c9264e0ba"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_up_sampling_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4402)

  **Форма вызова [`local_up_sampling_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4402):**

  ```lm2
  ml.nnom\local_up_sampling_q15_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  **Реализация C:** [nnom_local_q15.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-354)

  Источник: [nnom_local.h:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-621) · [LMX adapter: ml.lm2:4370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370) · [nnom_local.h:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-621) · [LMX adapter: ml.lm2:4370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4370)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_cf06dbd33f931166).

  <a id="reading-method-capi_cf06dbd33f931166"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_up_sampling_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4881)

  **Форма вызова [`local_up_sampling_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4881):**

  ```lm2
  ml.nnom\local_up_sampling_q7_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  **Реализация C:** [nnom_local.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-387)

  Источник: [nnom_local.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-172) · [LMX adapter: ml.lm2:4865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4865) · [nnom_local.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-172) · [LMX adapter: ml.lm2:4865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4865)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b8aac59256ded00d).

  <a id="reading-method-capi_b8aac59256ded00d"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_up_sampling_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4897)

  настроенное объединение образцов

  **Форма вызова [`local_up_sampling_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4897):**

  ```lm2
  ml.nnom\local_up_sampling_q7_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  <a id="worked-capi_681bd15372495969"></a>
  **Пример на LMX · `local_up_sampling_q7_HWC`**

  Посчитаем вызовы `local_up_sampling_q7_HWC` при обработке очередного элемента.

  ```lm2
  if: hasItem
      ml.nnom\local_up_sampling_q7_HWC(Im_in dim_im_in_x dim_im_in_y ch_im_in dim_kernel_x dim_kernel_y dim_im_out_x dim_im_out_y bufferA Im_out)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация C:** [nnom_local.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-355)

  Источник: [nnom_local.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-160) · [LMX adapter: ml.lm2:4865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4865) · [nnom_local.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-161) · [LMX adapter: ml.lm2:4865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4865)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_681bd15372495969).

  <a id="reading-method-capi_681bd15372495969"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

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

- [`ml.Add`](../../docs/core_catalog/bindings/ml.lm2#L3996)

  **Форма вызова [`Add`](../../docs/core_catalog/bindings/ml.lm2#L3996):**

  ```lm2
  ml.nnom\Add(input_oshift)
  ```

  **Реализация C:** [nnom_matrix.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=ru#line-54)

  Источник: [nnom_matrix.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=ru#line-55) · [LMX adapter: ml.lm2:3991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-3991)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_bd3ce125abd069a8).

  <a id="reading-method-capi_bd3ce125abd069a8"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.Mult`](../../docs/core_catalog/bindings/ml.lm2#L4001)

  **Форма вызова [`Mult`](../../docs/core_catalog/bindings/ml.lm2#L4001):**

  ```lm2
  ml.nnom\Mult(input_oshift)
  ```

  **Реализация C:** [nnom_matrix.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=ru#line-78)

  Источник: [nnom_matrix.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=ru#line-57) · [LMX adapter: ml.lm2:3991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-3991)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_74ff5ca3067b0c2e).

  <a id="reading-method-capi_74ff5ca3067b0c2e"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.Sub`](../../docs/core_catalog/bindings/ml.lm2#L4006)

  **Форма вызова [`Sub`](../../docs/core_catalog/bindings/ml.lm2#L4006):**

  ```lm2
  ml.nnom\Sub(input_oshift)
  ```

  **Реализация C:** [nnom_matrix.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=ru#line-66)

  Источник: [nnom_matrix.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=ru#line-56) · [LMX adapter: ml.lm2:3991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-3991)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_462830a70a9a29d8).

  <a id="reading-method-capi_462830a70a9a29d8"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.add_run`](../../docs/core_catalog/bindings/ml.lm2#L6208)

  **Форма вызова [`add_run`](../../docs/core_catalog/bindings/ml.lm2#L6208):**

  ```lm2
  ml.nnom\add_run(input_layer)
  ```

  **Реализация C:** [nnom_matrix.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=ru#line-145)

  Источник: [nnom_matrix.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=ru#line-47) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_cd9e5d4fa18598d3).

  <a id="reading-method-capi_cd9e5d4fa18598d3"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.add_s`](../../docs/core_catalog/bindings/ml.lm2#L6026)

  API

  **Форма вызова [`add_s`](../../docs/core_catalog/bindings/ml.lm2#L6026):**

  ```lm2
  ml.nnom\add_s(input_config)
  ```

  <a id="worked-capi_198fe1634901afc1"></a>
  **Пример на LMX · `add_s`**

  Сохраним адрес, возвращённый `add_s`, и проверим его перед обращением к данным.

  ```lm2
  address :@ml.nnom\nnom_layer_t ml.nnom\add_s(config)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [nnom_matrix.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=ru#line-30)

  Источник: [nnom_matrix.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=ru#line-51) · [LMX adapter: ml.lm2:6020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6020) · [nnom_matrix.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=ru#line-52) · [LMX adapter: ml.lm2:6020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6020)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_198fe1634901afc1).

  <a id="reading-method-capi_198fe1634901afc1"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.io_add_aux`](../../docs/core_catalog/bindings/ml.lm2#L6185)

  эта function предназначена для добавления нового IO к текущему инициированному входу IO, целевому IO, к выходу которого будет добавлен новый IO, новому IO.

  **Форма вызова [`io_add_aux`](../../docs/core_catalog/bindings/ml.lm2#L6185):**

  ```lm2
  ml.nnom\io_add_aux(input_targeted_io)
  ```

  **Реализация C:** [nnom_layers.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=ru#line-70)

  Источник: [nnom_layers.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=ru#line-67) · [nnom_layers.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-36) · [LMX adapter: ml.lm2:6178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6178)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_bb2833491776c71f).

  <a id="reading-method-capi_bb2833491776c71f"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_layer_layernorm`](../../docs/core_catalog/bindings/ml.lm2#L1497)

  **Форма вызова [`kann_layer_layernorm`](../../docs/core_catalog/bindings/ml.lm2#L1497):**

  ```lm2
  ml.kann\kann_layer_layernorm(input_in)
  ```

  **Реализация C:** [kann.c:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-684)

  Источник: [kann.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-210) · [LMX adapter: ml.lm2:1492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1492)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_51ca3601f1e5b66a).

  <a id="reading-method-capi_51ca3601f1e5b66a"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_layer_layernorm2`](../../docs/core_catalog/bindings/ml.lm2#L954)

  **Форма вызова [`kann_layer_layernorm2`](../../docs/core_catalog/bindings/ml.lm2#L954):**

  ```lm2
  ml.kann\kann_layer_layernorm2(input_offset input_par input_in)
  ```

  **Реализация C:** [kann.c:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-586)

  Источник: [kann.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-228) · [LMX adapter: ml.lm2:944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-944)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_a2070c4394c638ea).

  <a id="reading-method-capi_a2070c4394c638ea"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_1_minor_z_q15`](../../docs/core_catalog/bindings/ml.lm2#L5453)

  у = 1 - х

  **Форма вызова [`local_1_minor_z_q15`](../../docs/core_catalog/bindings/ml.lm2#L5453):**

  ```lm2
  ml.nnom\local_1_minor_z_q15(input_src input_des input_dec_bit input_size)
  ```

  **Реализация C:** [nnom_local_q15.c:1582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1582)

  Источник: [nnom_local_q15.c:1581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1581) · [nnom_local.h:886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-886) · [LMX adapter: ml.lm2:5443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5443)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_e6e93ebbba0b6e9a).

  <a id="reading-method-capi_e6e93ebbba0b6e9a"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_add_q15`](../../docs/core_catalog/bindings/ml.lm2#L5418)

  добавить

  **Форма вызова [`local_add_q15`](../../docs/core_catalog/bindings/ml.lm2#L5418):**

  ```lm2
  ml.nnom\local_add_q15(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
  ```

  **Реализация C:** [nnom_local_q15.c:1496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1496)

  Источник: [nnom_local.h:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-873) · [LMX adapter: ml.lm2:5407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5407) · [nnom_local.h:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-874) · [LMX adapter: ml.lm2:5407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5407)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_35ce1457cd6db1f8).

  <a id="reading-method-capi_35ce1457cd6db1f8"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_add_q7`](../../docs/core_catalog/bindings/ml.lm2#L5590)

  добавить

  **Форма вызова [`local_add_q7`](../../docs/core_catalog/bindings/ml.lm2#L5590):**

  ```lm2
  ml.nnom\local_add_q7(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
  ```

  **Реализация C:** [nnom_local.c:1552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1552)

  Источник: [nnom_local.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-424) · [LMX adapter: ml.lm2:5579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5579) · [nnom_local.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-425) · [LMX adapter: ml.lm2:5579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5579)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_25f0f68781d0f970).

  <a id="reading-method-capi_25f0f68781d0f970"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_dot_q15`](../../docs/core_catalog/bindings/ml.lm2#L4668)

  **Форма вызова [`local_dot_q15`](../../docs/core_catalog/bindings/ml.lm2#L4668):**

  ```lm2
  ml.nnom\local_dot_q15(input_pV input_pM input_dim_vec input_num_of_rows input_out_shift input_pOut)
  ```

  **Реализация C:** [nnom_local_q15.c:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1016)

  Источник: [nnom_local.h:813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-813) · [LMX adapter: ml.lm2:4657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4657) · [nnom_local.h:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-815) · [LMX adapter: ml.lm2:4657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4657)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_133c764da66c1ea2).

  <a id="reading-method-capi_133c764da66c1ea2"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_dot_q15_opt`](../../docs/core_catalog/bindings/ml.lm2#L4678)

  **Форма вызова [`local_dot_q15_opt`](../../docs/core_catalog/bindings/ml.lm2#L4678):**

  ```lm2
  ml.nnom\local_dot_q15_opt(input_pV input_pM input_dim_vec input_num_of_rows input_out_shift input_pOut)
  ```

  **Реализация C:** [nnom_local_q15.c:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1034)

  Источник: [nnom_local.h:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-820) · [LMX adapter: ml.lm2:4657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4657)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_d189fe571d39b18f).

  <a id="reading-method-capi_d189fe571d39b18f"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_dot_q7`](../../docs/core_catalog/bindings/ml.lm2#L5115)

  **Форма вызова [`local_dot_q7`](../../docs/core_catalog/bindings/ml.lm2#L5115):**

  ```lm2
  ml.nnom\local_dot_q7(input_pV input_pM input_dim_vec input_num_of_rows input_out_shift input_pOut)
  ```

  **Реализация C:** [nnom_local.c:1120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1120)

  Источник: [nnom_local.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-381) · [LMX adapter: ml.lm2:5104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5104) · [nnom_local.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-383) · [LMX adapter: ml.lm2:5104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5104)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_e465bd1f2dd310f1).

  <a id="reading-method-capi_e465bd1f2dd310f1"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_dot_q7_opt`](../../docs/core_catalog/bindings/ml.lm2#L5127)

  матрица точка, в качестве входных данных принимает переупорядоченный вес (подробнее см. Плотный слой. По сути, это плотный выбор без смещения)

  **Форма вызова [`local_dot_q7_opt`](../../docs/core_catalog/bindings/ml.lm2#L5127):**

  ```lm2
  ml.nnom\local_dot_q7_opt(input_pV input_pM input_dim_vec input_num_of_rows input_out_shift input_pOut)
  ```

  **Реализация C:** [nnom_local.c:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1016)

  Источник: [nnom_local.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-372) · [LMX adapter: ml.lm2:5104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5104) · [nnom_local.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-374) · [LMX adapter: ml.lm2:5104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5104)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_0066e4d819140266).

  <a id="reading-method-capi_0066e4d819140266"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_mult_q15`](../../docs/core_catalog/bindings/ml.lm2#L5428)

  матричные операции q15

  **Форма вызова [`local_mult_q15`](../../docs/core_catalog/bindings/ml.lm2#L5428):**

  ```lm2
  ml.nnom\local_mult_q15(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
  ```

  **Реализация C:** [nnom_local_q15.c:1481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1481)

  Источник: [nnom_local_q15.c:1480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1480) · [nnom_local.h:871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-871) · [LMX adapter: ml.lm2:5407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5407)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_ab994b9a68ea22f5).

  <a id="reading-method-capi_ab994b9a68ea22f5"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_mult_q7`](../../docs/core_catalog/bindings/ml.lm2#L5600)

  матричные операции

  **Форма вызова [`local_mult_q7`](../../docs/core_catalog/bindings/ml.lm2#L5600):**

  ```lm2
  ml.nnom\local_mult_q7(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
  ```

  **Реализация C:** [nnom_local.c:1537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1537)

  Источник: [nnom_local.c:1536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1536) · [nnom_local.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-421) · [LMX adapter: ml.lm2:5579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5579)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_12671a65615b7f43).

  <a id="reading-method-capi_12671a65615b7f43"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_multiple_add_q15`](../../docs/core_catalog/bindings/ml.lm2#L5351)

  матричная операция Q15

  **Форма вызова [`local_multiple_add_q15`](../../docs/core_catalog/bindings/ml.lm2#L5351):**

  ```lm2
  ml.nnom\local_multiple_add_q15(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
  ```

  **Реализация C:** [nnom_local_q15.c:1527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1527)

  Источник: [nnom_local.h:852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-852) · [LMX adapter: ml.lm2:5338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5338) · [nnom_local.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-853) · [LMX adapter: ml.lm2:5338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5338)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_c3de18ac2dffebc1).

  <a id="reading-method-capi_c3de18ac2dffebc1"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_multiple_add_q7`](../../docs/core_catalog/bindings/ml.lm2#L5524)

  принять несколько блоков (>2) в качестве входных данных

  **Форма вызова [`local_multiple_add_q7`](../../docs/core_catalog/bindings/ml.lm2#L5524):**

  ```lm2
  ml.nnom\local_multiple_add_q7(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
  ```

  **Реализация C:** [nnom_local.c:1584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1584)

  Источник: [nnom_local.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-430) · [LMX adapter: ml.lm2:5511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5511) · [nnom_local.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-431) · [LMX adapter: ml.lm2:5511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5511)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_e400495a2f4b932d).

  <a id="reading-method-capi_e400495a2f4b932d"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_multiple_mult_q15`](../../docs/core_catalog/bindings/ml.lm2#L5361)

  **Форма вызова [`local_multiple_mult_q15`](../../docs/core_catalog/bindings/ml.lm2#L5361):**

  ```lm2
  ml.nnom\local_multiple_mult_q15(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
  ```

  **Реализация C:** [nnom_local_q15.c:1545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1545)

  Источник: [nnom_local.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-859) · [LMX adapter: ml.lm2:5338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5338)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_7b41d6f7cb8a8d1a).

  <a id="reading-method-capi_7b41d6f7cb8a8d1a"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_multiple_mult_q7`](../../docs/core_catalog/bindings/ml.lm2#L5534)

  **Форма вызова [`local_multiple_mult_q7`](../../docs/core_catalog/bindings/ml.lm2#L5534):**

  ```lm2
  ml.nnom\local_multiple_mult_q7(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
  ```

  **Реализация C:** [nnom_local.c:1602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1602)

  Источник: [nnom_local.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-437) · [LMX adapter: ml.lm2:5511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5511)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_26ca8bca21f5b1b0).

  <a id="reading-method-capi_26ca8bca21f5b1b0"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_multiple_sub_q15`](../../docs/core_catalog/bindings/ml.lm2#L5371)

  **Форма вызова [`local_multiple_sub_q15`](../../docs/core_catalog/bindings/ml.lm2#L5371):**

  ```lm2
  ml.nnom\local_multiple_sub_q15(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
  ```

  **Реализация C:** [nnom_local_q15.c:1563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1563)

  Источник: [nnom_local.h:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-865) · [LMX adapter: ml.lm2:5338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5338)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_a95edd4ff8d33653).

  <a id="reading-method-capi_a95edd4ff8d33653"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_multiple_sub_q7`](../../docs/core_catalog/bindings/ml.lm2#L5544)

  **Форма вызова [`local_multiple_sub_q7`](../../docs/core_catalog/bindings/ml.lm2#L5544):**

  ```lm2
  ml.nnom\local_multiple_sub_q7(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
  ```

  **Реализация C:** [nnom_local.c:1620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1620)

  Источник: [nnom_local.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-443) · [LMX adapter: ml.lm2:5511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5511)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_5a6a737658dea3b3).

  <a id="reading-method-capi_5a6a737658dea3b3"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_sub_q15`](../../docs/core_catalog/bindings/ml.lm2#L5438)

  суб

  **Форма вызова [`local_sub_q15`](../../docs/core_catalog/bindings/ml.lm2#L5438):**

  ```lm2
  ml.nnom\local_sub_q15(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
  ```

  **Реализация C:** [nnom_local_q15.c:1511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1511)

  Источник: [nnom_local.h:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-876) · [LMX adapter: ml.lm2:5407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5407) · [nnom_local.h:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-877) · [LMX adapter: ml.lm2:5407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5407)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_194e08b040fb2252).

  <a id="reading-method-capi_194e08b040fb2252"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_sub_q7`](../../docs/core_catalog/bindings/ml.lm2#L5610)

  суб

  **Форма вызова [`local_sub_q7`](../../docs/core_catalog/bindings/ml.lm2#L5610):**

  ```lm2
  ml.nnom\local_sub_q7(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
  ```

  **Реализация C:** [nnom_local.c:1567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1567)

  Источник: [nnom_local.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-427) · [LMX adapter: ml.lm2:5579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5579) · [nnom_local.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-428) · [LMX adapter: ml.lm2:5579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5579)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_8674fc489d694411).

  <a id="reading-method-capi_8674fc489d694411"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.mult_run`](../../docs/core_catalog/bindings/ml.lm2#L6351)

  **Форма вызова [`mult_run`](../../docs/core_catalog/bindings/ml.lm2#L6351):**

  ```lm2
  ml.nnom\mult_run(input_layer)
  ```

  **Реализация C:** [nnom_matrix.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=ru#line-209)

  Источник: [nnom_matrix.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=ru#line-49) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_a827a95ea21df106).

  <a id="reading-method-capi_a827a95ea21df106"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.mult_s`](../../docs/core_catalog/bindings/ml.lm2#L6031)

  **Форма вызова [`mult_s`](../../docs/core_catalog/bindings/ml.lm2#L6031):**

  ```lm2
  ml.nnom\mult_s(input_config)
  ```

  **Реализация C:** [nnom_matrix.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=ru#line-46)

  Источник: [nnom_matrix.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=ru#line-54) · [LMX adapter: ml.lm2:6020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6020)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_ed91d9abe44bc978).

  <a id="reading-method-capi_ed91d9abe44bc978"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.prediction_summary`](../../docs/core_catalog/bindings/ml.lm2#L6517)

  эта function предназначена для печати сводки

  **Форма вызова [`prediction_summary`](../../docs/core_catalog/bindings/ml.lm2#L6517):**

  ```lm2
  ml.nnom\prediction_summary(input_pre)
  ```

  **Реализация C:** [nnom_utils.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-227)

  Источник: [nnom_utils.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-226) · [nnom_utils.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=ru#line-72) · [LMX adapter: ml.lm2:6490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6490)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_046bd9d5bc5d9112).

  <a id="reading-method-capi_046bd9d5bc5d9112"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.sub_run`](../../docs/core_catalog/bindings/ml.lm2#L6398)

  **Форма вызова [`sub_run`](../../docs/core_catalog/bindings/ml.lm2#L6398):**

  ```lm2
  ml.nnom\sub_run(input_layer)
  ```

  **Реализация C:** [nnom_matrix.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=ru#line-177)

  Источник: [nnom_matrix.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=ru#line-48) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_554a1cd4c69ddf83).

  <a id="reading-method-capi_554a1cd4c69ddf83"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.sub_s`](../../docs/core_catalog/bindings/ml.lm2#L6036)

  **Форма вызова [`sub_s`](../../docs/core_catalog/bindings/ml.lm2#L6036):**

  ```lm2
  ml.nnom\sub_s(input_config)
  ```

  **Реализация C:** [nnom_matrix.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=ru#line-38)

  Источник: [nnom_matrix.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=ru#line-53) · [LMX adapter: ml.lm2:6020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6020)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_a134d4333d7a7cac).

  <a id="reading-method-capi_a134d4333d7a7cac"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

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

- [`ml.Activation`](../../docs/core_catalog/bindings/ml.lm2#L6142)

  Активация

  **Форма вызова [`Activation`](../../docs/core_catalog/bindings/ml.lm2#L6142):**

  ```lm2
  ml.nnom\Activation(input_act)
  ```

  **Реализация C:** [nnom_activation.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-30)

  Источник: [nnom_layers.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-90) · [LMX adapter: ml.lm2:6135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6135) · [nnom_activation.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-73) · [LMX adapter: ml.lm2:6135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6135)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_57e713cb0d2363b0).

  <a id="reading-method-capi_57e713cb0d2363b0"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.AdvReLU`](../../docs/core_catalog/bindings/ml.lm2#L3957)

  **Форма вызова [`AdvReLU`](../../docs/core_catalog/bindings/ml.lm2#L3957):**

  ```lm2
  ml.nnom\AdvReLU(input_alpha input_max input_threshold)
  ```

  **Реализация C:** [nnom_activation.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-87)

  Источник: [nnom_activation.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-76) · [LMX adapter: ml.lm2:3950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-3950)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_96aa3375eee406f5).

  <a id="reading-method-capi_96aa3375eee406f5"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.LeakyReLU`](../../docs/core_catalog/bindings/ml.lm2#L3975)

  **Форма вызова [`LeakyReLU`](../../docs/core_catalog/bindings/ml.lm2#L3975):**

  ```lm2
  ml.nnom\LeakyReLU(input_alpha)
  ```

  **Реализация C:** [nnom_activation.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-76)

  Источник: [nnom_activation.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-75) · [LMX adapter: ml.lm2:3970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-3970)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_f0c6fb462b668c3f).

  <a id="reading-method-capi_f0c6fb462b668c3f"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.ReLU`](../../docs/core_catalog/bindings/ml.lm2#L5844)

  **Форма вызова [`ReLU`](../../docs/core_catalog/bindings/ml.lm2#L5844):**

  ```lm2
  ml.nnom\ReLU()
  ```

  **Реализация C:** [nnom_activation.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-65)

  Источник: [nnom_activation.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-74) · [LMX adapter: ml.lm2:5814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5814)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_81822521dc0bb300).

  <a id="reading-method-capi_81822521dc0bb300"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.Sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L4040)

  **Форма вызова [`Sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L4040):**

  ```lm2
  ml.nnom\Sigmoid(input_dec_bit)
  ```

  **Реализация C:** [nnom_activation.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-98)

  Источник: [nnom_activation.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-77) · [LMX adapter: ml.lm2:4035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4035)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_631bb4434c300d55).

  <a id="reading-method-capi_631bb4434c300d55"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.TanH`](../../docs/core_catalog/bindings/ml.lm2#L4045)

  **Форма вызова [`TanH`](../../docs/core_catalog/bindings/ml.lm2#L4045):**

  ```lm2
  ml.nnom\TanH(input_dec_bit)
  ```

  **Реализация C:** [nnom_activation.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-109)

  Источник: [nnom_activation.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-78) · [LMX adapter: ml.lm2:4035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4035)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_af9166d408ecf37e).

  <a id="reading-method-capi_af9166d408ecf37e"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.act_adv_relu`](../../docs/core_catalog/bindings/ml.lm2#L3986)

  **Форма вызова [`act_adv_relu`](../../docs/core_catalog/bindings/ml.lm2#L3986):**

  ```lm2
  ml.nnom\act_adv_relu(input_negative_slope input_max input_threshold)
  ```

  **Реализация C:** [nnom_activation.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-301)

  Источник: [nnom_activation.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-83) · [LMX adapter: ml.lm2:3979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-3979)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_ffc3592989af783c).

  <a id="reading-method-capi_ffc3592989af783c"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.act_get_dec_bit`](../../docs/core_catalog/bindings/ml.lm2#L4238)

  утилиты

  **Форма вызова [`act_get_dec_bit`](../../docs/core_catalog/bindings/ml.lm2#L4238):**

  ```lm2
  ml.nnom\act_get_dec_bit(input_type input_dec_bit)
  ```

  <a id="worked-capi_3a6ee1d1e020d8f3"></a>
  **Пример на LMX · `act_get_dec_bit`**

  Сверим ответ `act_get_dec_bit` с контрольным значением `expected` того же типа.

  ```lm2
  observed :int32_t ml.nnom\act_get_dec_bit(givenType dec_bit)
  matches :int (observed = expected)
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вернуть десятичный bit, если активация изменит format q слоя.

  </details>

  **Реализация C:** [nnom_activation.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-364)

  Источник: [nnom_activation.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-363) · [nnom_activation.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-89) · [LMX adapter: ml.lm2:4230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4230)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_3a6ee1d1e020d8f3).

  <a id="reading-method-capi_3a6ee1d1e020d8f3"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.act_hard_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L4016)

  **Форма вызова [`act_hard_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L4016):**

  ```lm2
  ml.nnom\act_hard_sigmoid(input_dec_bit)
  ```

  **Реализация C:** [nnom_activation.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-351)

  Источник: [nnom_activation.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-87) · [LMX adapter: ml.lm2:4011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4011)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_5779c65283fd1d8d).

  <a id="reading-method-capi_5779c65283fd1d8d"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.act_hard_tanh`](../../docs/core_catalog/bindings/ml.lm2#L4021)

  **Форма вызова [`act_hard_tanh`](../../docs/core_catalog/bindings/ml.lm2#L4021):**

  ```lm2
  ml.nnom\act_hard_tanh(input_dec_bit)
  ```

  **Реализация C:** [nnom_activation.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-339)

  Источник: [nnom_activation.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-86) · [LMX adapter: ml.lm2:4011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4011)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_e78f1ca0ec9f4899).

  <a id="reading-method-capi_e78f1ca0ec9f4899"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.act_leaky_relu`](../../docs/core_catalog/bindings/ml.lm2#L3966)

  **Форма вызова [`act_leaky_relu`](../../docs/core_catalog/bindings/ml.lm2#L3966):**

  ```lm2
  ml.nnom\act_leaky_relu(input_alpha)
  ```

  **Реализация C:** [nnom_activation.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-289)

  Источник: [nnom_activation.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-82) · [LMX adapter: ml.lm2:3961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-3961)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_070df2774fa92636).

  <a id="reading-method-capi_070df2774fa92636"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.act_relu`](../../docs/core_catalog/bindings/ml.lm2#L5811)

  API активации Softmax не считается активацией в NNoM, Softmax находится на уровне API.

  **Форма вызова [`act_relu`](../../docs/core_catalog/bindings/ml.lm2#L5811):**

  ```lm2
  ml.nnom\act_relu()
  ```

  **Реализация C:** [nnom_activation.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-278)

  Источник: [nnom_layers.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-180) · [LMX adapter: ml.lm2:5805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5805) · [nnom_activation.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-81) · [LMX adapter: ml.lm2:5805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5805)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_50ec4b260ac8d5fc).

  <a id="reading-method-capi_50ec4b260ac8d5fc"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.act_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L4026)

  **Форма вызова [`act_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L4026):**

  ```lm2
  ml.nnom\act_sigmoid(input_dec_bit)
  ```

  **Реализация C:** [nnom_activation.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-327)

  Источник: [nnom_activation.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-85) · [LMX adapter: ml.lm2:4011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4011)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_a2a55bc5bae98281).

  <a id="reading-method-capi_a2a55bc5bae98281"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.act_tanh`](../../docs/core_catalog/bindings/ml.lm2#L4031)

  **Форма вызова [`act_tanh`](../../docs/core_catalog/bindings/ml.lm2#L4031):**

  ```lm2
  ml.nnom\act_tanh(input_dec_bit)
  ```

  **Реализация C:** [nnom_activation.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-315)

  Источник: [nnom_activation.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-84) · [LMX adapter: ml.lm2:4011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4011)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_43e77e2491ef2a2c).

  <a id="reading-method-capi_43e77e2491ef2a2c"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.act_tensor_run`](../../docs/core_catalog/bindings/ml.lm2#L5198)

  прямой API на тензоре

  **Форма вызова [`act_tensor_run`](../../docs/core_catalog/bindings/ml.lm2#L5198):**

  ```lm2
  ml.nnom\act_tensor_run(input_act input_tensor)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  прямой API для запуска активации тензора

  </details>

  **Реализация C:** [nnom_activation.c:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-383)

  Источник: [nnom_activation.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-382) · [nnom_activation.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-68) · [LMX adapter: ml.lm2:5189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5189)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_13f3e328c1d7bf1b).

  <a id="reading-method-capi_13f3e328c1d7bf1b"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.activation_function`](../../docs/core_catalog/bindings/ml.lm2#L71)

  **Форма вызова [`activation_function`](../../docs/core_catalog/bindings/ml.lm2#L71):**

  ```lm2
  ml.afan_neural_network\activation_function(input_x input_func)
  ```

  **Реализация C:** [neural_network.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-65)

  Источник: [neural_network.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=ru#line-52) · [LMX adapter: ml.lm2:64](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-64)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#method-capi_4740df7b22b29d1d).

  <a id="reading-method-capi_4740df7b22b29d1d"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.activation_function_derivative`](../../docs/core_catalog/bindings/ml.lm2#L77)

  **Форма вызова [`activation_function_derivative`](../../docs/core_catalog/bindings/ml.lm2#L77):**

  ```lm2
  ml.afan_neural_network\activation_function_derivative(input_x input_func)
  ```

  **Реализация C:** [neural_network.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-82)

  Источник: [neural_network.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=ru#line-53) · [LMX adapter: ml.lm2:64](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-64)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#method-capi_2e329ad92dbc0d2c).

  <a id="reading-method-capi_2e329ad92dbc0d2c"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.activation_run`](../../docs/core_catalog/bindings/ml.lm2#L6203)

  method

  **Форма вызова [`activation_run`](../../docs/core_catalog/bindings/ml.lm2#L6203):**

  ```lm2
  ml.nnom\activation_run(input_layer)
  ```

  **Реализация C:** [nnom_activation.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-132)

  Источник: [nnom_activation.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-61) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190) · [nnom_activation.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-62) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_914f42324f2871c1).

  <a id="reading-method-capi_914f42324f2871c1"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.genann_act_linear`](../../docs/core_catalog/bindings/ml.lm2#L297)

  **Форма вызова [`genann_act_linear`](../../docs/core_catalog/bindings/ml.lm2#L297):**

  ```lm2
  ml.genann\genann_act_linear(input_ann input_a)
  ```

  **Реализация C:** [genann.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-88)

  Источник: [genann.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-101) · [LMX adapter: ml.lm2:290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-290)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_44616543c9845426).

  <a id="reading-method-capi_44616543c9845426"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.genann_act_relu`](../../docs/core_catalog/bindings/ml.lm2#L303)

  **Форма вызова [`genann_act_relu`](../../docs/core_catalog/bindings/ml.lm2#L303):**

  ```lm2
  ml.genann\genann_act_relu(input_ann input_a)
  ```

  **Реализация C:** [genann.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-100)

  Источник: [genann.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-103) · [LMX adapter: ml.lm2:290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-290)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_2d8e8e01ac4b3902).

  <a id="reading-method-capi_2d8e8e01ac4b3902"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.genann_act_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L309)

  **Форма вызова [`genann_act_sigmoid`](../../docs/core_catalog/bindings/ml.lm2#L309):**

  ```lm2
  ml.genann\genann_act_sigmoid(input_ann input_a)
  ```

  **Реализация C:** [genann.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-58)

  Источник: [genann.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-98) · [LMX adapter: ml.lm2:290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-290)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_4d937a0997541b3b).

  <a id="reading-method-capi_4d937a0997541b3b"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.genann_act_sigmoid_cached`](../../docs/core_catalog/bindings/ml.lm2#L315)

  **Форма вызова [`genann_act_sigmoid_cached`](../../docs/core_catalog/bindings/ml.lm2#L315):**

  ```lm2
  ml.genann\genann_act_sigmoid_cached(input_ann input_a)
  ```

  **Реализация C:** [genann.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-74)

  Источник: [genann.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-99) · [LMX adapter: ml.lm2:290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-290)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_bb1da0ca84abfe93).

  <a id="reading-method-capi_bb1da0ca84abfe93"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.genann_act_tanh`](../../docs/core_catalog/bindings/ml.lm2#L321)

  **Форма вызова [`genann_act_tanh`](../../docs/core_catalog/bindings/ml.lm2#L321):**

  ```lm2
  ml.genann\genann_act_tanh(input_ann input_a)
  ```

  **Реализация C:** [genann.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-96)

  Источник: [genann.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-102) · [LMX adapter: ml.lm2:290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-290)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_6160f40b0554ee01).

  <a id="reading-method-capi_6160f40b0554ee01"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.genann_act_threshold`](../../docs/core_catalog/bindings/ml.lm2#L327)

  **Форма вызова [`genann_act_threshold`](../../docs/core_catalog/bindings/ml.lm2#L327):**

  ```lm2
  ml.genann\genann_act_threshold(input_ann input_a)
  ```

  **Реализация C:** [genann.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-92)

  Источник: [genann.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-100) · [LMX adapter: ml.lm2:290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-290)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_e22b8ec1b9ecb5b1).

  <a id="reading-method-capi_e22b8ec1b9ecb5b1"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.genann_init_sigmoid_lookup`](../../docs/core_catalog/bindings/ml.lm2#L387)

  **Форма вызова [`genann_init_sigmoid_lookup`](../../docs/core_catalog/bindings/ml.lm2#L387):**

  ```lm2
  ml.genann\genann_init_sigmoid_lookup(input_ann)
  ```

  **Реализация C:** [genann.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-64)

  Источник: [genann.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-97) · [LMX adapter: ml.lm2:383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-383)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_8a2901250e3e59f5).

  <a id="reading-method-capi_8a2901250e3e59f5"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_adv_relu_q15`](../../docs/core_catalog/bindings/ml.lm2#L5388)

  альфа в format q7 с dec_bit=7 max и порогом имеет тот же format Q с активацией

  **Форма вызова [`local_adv_relu_q15`](../../docs/core_catalog/bindings/ml.lm2#L5388):**

  ```lm2
  ml.nnom\local_adv_relu_q15(input_data input_negative_slope input_max input_threshold input_size)
  ```

  **Реализация C:** [nnom_local_q15.c:1424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1424)

  Источник: [nnom_local_q15.c:1422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1422) · [nnom_local.h:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-894) · [LMX adapter: ml.lm2:5376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5376)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_5662552879bc013e).

  <a id="reading-method-capi_5662552879bc013e"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_adv_relu_q7`](../../docs/core_catalog/bindings/ml.lm2#L5560)

  альфа в format q7 с dec_bit=7 max и порогом имеет тот же format Q с активацией

  **Форма вызова [`local_adv_relu_q7`](../../docs/core_catalog/bindings/ml.lm2#L5560):**

  ```lm2
  ml.nnom\local_adv_relu_q7(input_data input_alpha input_max input_threshold input_size)
  ```

  **Реализация C:** [nnom_local.c:1520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1520)

  Источник: [nnom_local.c:1518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1518) · [nnom_local.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-405) · [LMX adapter: ml.lm2:5549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5549)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_d6b156f6fa4bf2d5).

  <a id="reading-method-capi_d6b156f6fa4bf2d5"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_hard_sigmoid_q15`](../../docs/core_catalog/bindings/ml.lm2#L5478)

  жесткая сигмовидная, y=-1, если x < -2.5 y=1, если x > 2.5 в противном случае y = 0.2 * x + 0.5 (y=0.20315 * x + 0.5)

  **Форма вызова [`local_hard_sigmoid_q15`](../../docs/core_catalog/bindings/ml.lm2#L5478):**

  ```lm2
  ml.nnom\local_hard_sigmoid_q15(input_data input_size input_dec_bit)
  ```

  **Реализация C:** [nnom_local_q15.c:1337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1337)

  Источник: [nnom_local_q15.c:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1333) · [nnom_local.h:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-890) · [LMX adapter: ml.lm2:5469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5469)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_f4e2f9cb4d15b702).

  <a id="reading-method-capi_f4e2f9cb4d15b702"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_hard_sigmoid_q7`](../../docs/core_catalog/bindings/ml.lm2#L5636)

  жесткая сигмовидная, y=-1, если x < -2.5 y=1, если x > 2.5 в противном случае y = 0.2 * x + 0.5 (y=0.20315 * x + 0.5)

  **Форма вызова [`local_hard_sigmoid_q7`](../../docs/core_catalog/bindings/ml.lm2#L5636):**

  ```lm2
  ml.nnom\local_hard_sigmoid_q7(input_data input_size input_dec_bit)
  ```

  **Реализация C:** [nnom_local.c:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1363)

  Источник: [nnom_local.c:1359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1359) · [nnom_local.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-409) · [LMX adapter: ml.lm2:5627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5627)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_dcf8fd45aefc8217).

  <a id="reading-method-capi_dcf8fd45aefc8217"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_hard_tanh_q15`](../../docs/core_catalog/bindings/ml.lm2#L5486)

  жесткий tanh y=-1, если x < -1 y=1, если x > 1, в противном случае y = x

  **Форма вызова [`local_hard_tanh_q15`](../../docs/core_catalog/bindings/ml.lm2#L5486):**

  ```lm2
  ml.nnom\local_hard_tanh_q15(input_data input_size input_dec_bit)
  ```

  **Реализация C:** [nnom_local_q15.c:1361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1361)

  Источник: [nnom_local_q15.c:1357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1357) · [nnom_local.h:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-891) · [LMX adapter: ml.lm2:5469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5469)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_78619ad717deac22).

  <a id="reading-method-capi_78619ad717deac22"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_hard_tanh_q7`](../../docs/core_catalog/bindings/ml.lm2#L5644)

  жесткий tanh y=-1, если x < -1 y=1, если x > 1, в противном случае y = x

  **Форма вызова [`local_hard_tanh_q7`](../../docs/core_catalog/bindings/ml.lm2#L5644):**

  ```lm2
  ml.nnom\local_hard_tanh_q7(input_data input_size input_dec_bit)
  ```

  **Реализация C:** [nnom_local.c:1387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1387)

  Источник: [nnom_local.c:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1383) · [nnom_local.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-415) · [LMX adapter: ml.lm2:5627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5627)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_cfb7cef443388be2).

  <a id="reading-method-capi_cfb7cef443388be2"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_leaky_relu_q15`](../../docs/core_catalog/bindings/ml.lm2#L5402)

  альфа в format q7 с dec_bit=7

  **Форма вызова [`local_leaky_relu_q15`](../../docs/core_catalog/bindings/ml.lm2#L5402):**

  ```lm2
  ml.nnom\local_leaky_relu_q15(input_data input_alpha input_size)
  ```

  **Реализация C:** [nnom_local_q15.c:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1409)

  Источник: [nnom_local_q15.c:1408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1408) · [nnom_local.h:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-893) · [LMX adapter: ml.lm2:5393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5393)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b2ed661f65366bdc).

  <a id="reading-method-capi_b2ed661f65366bdc"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_leaky_relu_q7`](../../docs/core_catalog/bindings/ml.lm2#L5574)

  дырявый релу

  **Форма вызова [`local_leaky_relu_q7`](../../docs/core_catalog/bindings/ml.lm2#L5574):**

  ```lm2
  ml.nnom\local_leaky_relu_q7(input_data input_alpha input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  альфа в format q7 с dec_bit=7

  </details>

  **Реализация C:** [nnom_local.c:1505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1505)

  Источник: [nnom_local.c:1504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1504) · [nnom_local.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-402) · [LMX adapter: ml.lm2:5565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5565)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_dc063375ee6308c8).

  <a id="reading-method-capi_dc063375ee6308c8"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_relu_q15`](../../docs/core_catalog/bindings/ml.lm2#L5464)

  **Форма вызова [`local_relu_q15`](../../docs/core_catalog/bindings/ml.lm2#L5464):**

  ```lm2
  ml.nnom\local_relu_q15(input_data input_size)
  ```

  **Реализация C:** [nnom_local_q15.c:1397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1397)

  Источник: [nnom_local.h:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-892) · [LMX adapter: ml.lm2:5458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5458)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_4ead1e2c9459960c).

  <a id="reading-method-capi_4ead1e2c9459960c"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_relu_q7`](../../docs/core_catalog/bindings/ml.lm2#L5622)

  релю

  **Форма вызова [`local_relu_q7`](../../docs/core_catalog/bindings/ml.lm2#L5622):**

  ```lm2
  ml.nnom\local_relu_q7(input_data input_size)
  ```

  **Реализация C:** [nnom_local.c:1493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1493)

  Источник: [nnom_local.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-399) · [LMX adapter: ml.lm2:5615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5615) · [nnom_local.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-400) · [LMX adapter: ml.lm2:5615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5615)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b200530f3662577b).

  <a id="reading-method-capi_b200530f3662577b"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_sigmoid_q15`](../../docs/core_catalog/bindings/ml.lm2#L5499)

  **Форма вызова [`local_sigmoid_q15`](../../docs/core_catalog/bindings/ml.lm2#L5499):**

  ```lm2
  ml.nnom\local_sigmoid_q15(input_data input_size input_int_width)
  ```

  **Реализация C:** [nnom_local_q15.c:1470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1470)

  Источник: [nnom_local.h:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-895) · [LMX adapter: ml.lm2:5491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5491)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_65b0a0ed56fddd45).

  <a id="reading-method-capi_65b0a0ed56fddd45"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_sigmoid_q7`](../../docs/core_catalog/bindings/ml.lm2#L5657)

  сигмовидная

  **Форма вызова [`local_sigmoid_q7`](../../docs/core_catalog/bindings/ml.lm2#L5657):**

  ```lm2
  ml.nnom\local_sigmoid_q7(input_data input_size input_int_width)
  ```

  **Реализация C:** [nnom_local.c:1423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1423)

  Источник: [nnom_local.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-393) · [LMX adapter: ml.lm2:5648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5648) · [nnom_local.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-394) · [LMX adapter: ml.lm2:5648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5648)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_adc607277fd0289a).

  <a id="reading-method-capi_adc607277fd0289a"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_tanh_q15`](../../docs/core_catalog/bindings/ml.lm2#L5506)

  **Форма вызова [`local_tanh_q15`](../../docs/core_catalog/bindings/ml.lm2#L5506):**

  ```lm2
  ml.nnom\local_tanh_q15(input_data input_size input_int_width)
  ```

  **Реализация C:** [nnom_local_q15.c:1475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1475)

  Источник: [nnom_local.h:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-896) · [LMX adapter: ml.lm2:5491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5491)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_847018e101398e20).

  <a id="reading-method-capi_847018e101398e20"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_tanh_q7`](../../docs/core_catalog/bindings/ml.lm2#L5665)

  Тань

  **Форма вызова [`local_tanh_q7`](../../docs/core_catalog/bindings/ml.lm2#L5665):**

  ```lm2
  ml.nnom\local_tanh_q7(input_data input_size input_int_width)
  ```

  **Реализация C:** [nnom_local.c:1456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1456)

  Источник: [nnom_local.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-396) · [LMX adapter: ml.lm2:5648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5648) · [nnom_local.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-397) · [LMX adapter: ml.lm2:5648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5648)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_06fc2f1eed57e910).

  <a id="reading-method-capi_06fc2f1eed57e910"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="example-capi_44616543c9845426"></a>
#### Пример на LMX · `genann_act_linear`

Передадим значение 3,25 линейной функции активации нейрона. В `network` передадим действующую сеть Genann.

```lm2
LinearOutput:
    const: network :@ml.genann\genann
    return: double
    run:
        signal :double 3.25
        return: ml.genann\genann_act_linear(network signal)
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

- [`ml.Softmax`](../../docs/core_catalog/bindings/ml.lm2#L5849)

  **Форма вызова [`Softmax`](../../docs/core_catalog/bindings/ml.lm2#L5849):**

  ```lm2
  ml.nnom\Softmax()
  ```

  **Реализация C:** [nnom_softmax.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_softmax.c&lang=ru#line-35)

  Источник: [nnom_softmax.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_softmax.h&lang=ru#line-41) · [LMX adapter: ml.lm2:5814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5814)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_46c5bc5403c19c25).

  <a id="reading-method-capi_46c5bc5403c19c25"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_softmax_q15`](../../docs/core_catalog/bindings/ml.lm2#L4652)

  Этот softmax является копией реализации ARM CMSIS , поскольку он эффективен и написан на чистом C. исходная реализация: https://github.com/ARM-software/CMSIS_5/blob/develop/CMSIS/NN/Source/SoftmaxFunctions/arm_softmax_q15.c

  **Форма вызова [`local_softmax_q15`](../../docs/core_catalog/bindings/ml.lm2#L4652):**

  ```lm2
  ml.nnom\local_softmax_q15(input_vec_in input_dim_vec input_p_out)
  ```

  **Реализация C:** [nnom_local_q15.c:1277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1277)

  Источник: [nnom_local_q15.c:1275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1275) · [nnom_local.h:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-889) · [LMX adapter: ml.lm2:4641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4641)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_542cee777b1c4e32).

  <a id="reading-method-capi_542cee777b1c4e32"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_softmax_q7`](../../docs/core_catalog/bindings/ml.lm2#L5099)

  **Форма вызова [`local_softmax_q7`](../../docs/core_catalog/bindings/ml.lm2#L5099):**

  ```lm2
  ml.nnom\local_softmax_q7(input_vec_in input_dim_vec input_p_out)
  ```

  **Реализация C:** [nnom_local.c:1300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1300)

  Источник: [nnom_local.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-391) · [LMX adapter: ml.lm2:5091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5091)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_c02dcdd3d953a14c).

  <a id="reading-method-capi_c02dcdd3d953a14c"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.softmax_build`](../../docs/core_catalog/bindings/ml.lm2#L6387)

  **Форма вызова [`softmax_build`](../../docs/core_catalog/bindings/ml.lm2#L6387):**

  ```lm2
  ml.nnom\softmax_build(input_layer)
  ```

  **Реализация C:** [nnom_softmax.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_softmax.c&lang=ru#line-64)

  Источник: [nnom_softmax.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_softmax.h&lang=ru#line-37) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_8769ba6aa8761aae).

  <a id="reading-method-capi_8769ba6aa8761aae"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.softmax_run`](../../docs/core_catalog/bindings/ml.lm2#L6393)

  method

  **Форма вызова [`softmax_run`](../../docs/core_catalog/bindings/ml.lm2#L6393):**

  ```lm2
  ml.nnom\softmax_run(input_layer)
  ```

  **Реализация C:** [nnom_softmax.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_softmax.c&lang=ru#line-76)

  Источник: [nnom_softmax.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_softmax.h&lang=ru#line-35) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190) · [nnom_softmax.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_softmax.h&lang=ru#line-36) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_a726d091757f257c).

  <a id="reading-method-capi_a726d091757f257c"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.softmax_s`](../../docs/core_catalog/bindings/ml.lm2#L6095)

  API

  **Форма вызова [`softmax_s`](../../docs/core_catalog/bindings/ml.lm2#L6095):**

  ```lm2
  ml.nnom\softmax_s(input_config)
  ```

  <a id="worked-capi_894971cd637f7729"></a>
  **Пример на LMX · `softmax_s`**

  Сохраним адрес, возвращённый `softmax_s`, и проверим его перед обращением к данным.

  ```lm2
  address :@ml.nnom\nnom_layer_t ml.nnom\softmax_s(config)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [nnom_softmax.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_softmax.c&lang=ru#line-27)

  Источник: [nnom_softmax.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_softmax.h&lang=ru#line-39) · [LMX adapter: ml.lm2:6088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6088) · [nnom_softmax.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_softmax.h&lang=ru#line-40) · [LMX adapter: ml.lm2:6088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6088)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_894971cd637f7729).

  <a id="reading-method-capi_894971cd637f7729"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="family-allocate-2"></a>
### Подготовка и освобождение памяти

**Аргументы:** `act`, `layer` — Объект activation или слой, выделенные ресурсы которого освобождаются.

- [`ml.act_delete`](../../docs/core_catalog/bindings/ml.lm2#L6152)

  активация удаление

  **Форма вызова [`act_delete`](../../docs/core_catalog/bindings/ml.lm2#L6152):**

  ```lm2
  ml.nnom\act_delete(input_act)
  ```

  **Реализация C:** [nnom_activation.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-119)

  Источник: [nnom_activation.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-65) · [LMX adapter: ml.lm2:6146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6146) · [nnom_activation.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-66) · [LMX adapter: ml.lm2:6146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6146)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_3df1ce437298ca0d).

  <a id="reading-method-capi_3df1ce437298ca0d"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.activation_free`](../../docs/core_catalog/bindings/ml.lm2#L6197)

  активация принимает instance действия, который создается. поэтому он должен быть бесплатным при удалении активации. это callback в Layer->free

  **Форма вызова [`activation_free`](../../docs/core_catalog/bindings/ml.lm2#L6197):**

  ```lm2
  ml.nnom\activation_free(input_layer)
  ```

  <a id="worked-capi_b56458dbcd3aa42c"></a>
  **Пример на LMX · `activation_free`**

  Вызовем `activation_free` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :ml.nnom\nnom_status_t ml.nnom\activation_free(layer)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [nnom_activation.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-125)

  Источник: [nnom_activation.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=ru#line-123) · [nnom_activation.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=ru#line-63) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b56458dbcd3aa42c).

  <a id="reading-method-capi_b56458dbcd3aa42c"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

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

- [`ml.AvgPool`](../../docs/core_catalog/bindings/ml.lm2#L4165)

  **Форма вызова [`AvgPool`](../../docs/core_catalog/bindings/ml.lm2#L4165):**

  ```lm2
  ml.nnom\AvgPool(input_k input_s input_pad_type)
  ```

  **Реализация C:** [nnom_avgpool.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_avgpool.c&lang=ru#line-52)

  Источник: [nnom_avgpool.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_avgpool.h&lang=ru#line-40) · [LMX adapter: ml.lm2:4157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4157)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_f4a4d356e5c989d2).

  <a id="reading-method-capi_f4a4d356e5c989d2"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.Conv2D`](../../docs/core_catalog/bindings/ml.lm2#L5714)

  -- NN Конструкторы -- conv2d

  **Форма вызова [`Conv2D`](../../docs/core_catalog/bindings/ml.lm2#L5714):**

  ```lm2
  ml.nnom\Conv2D(input_filters input_k input_s input_d input_pad_type input_w input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Множитель Conv2D (выходной/входной канал), форма ядра, форма stride, структура веса, структура смещения

  </details>

  **Реализация C:** [nnom_conv2d.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=ru#line-108)

  Источник: [nnom_conv2d.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=ru#line-105) · [nnom_layers.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-105) · [LMX adapter: ml.lm2:5698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5698)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_d1bac98886729aeb).

  <a id="reading-method-capi_d1bac98886729aeb"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.Conv2DTrans`](../../docs/core_catalog/bindings/ml.lm2#L5726)

  deconv2d

  **Форма вызова [`Conv2DTrans`](../../docs/core_catalog/bindings/ml.lm2#L5726):**

  ```lm2
  ml.nnom\Conv2DTrans(input_filters input_k input_s input_d input_pad_type input_w input_b)
  ```

  **Реализация C:** [nnom_conv2d_trans.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=ru#line-36)

  Источник: [nnom_layers.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-110) · [LMX adapter: ml.lm2:5698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5698) · [nnom_conv2d_trans.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d_trans.h&lang=ru#line-45) · [LMX adapter: ml.lm2:5698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5698)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_d017fa14440f2d0e).

  <a id="reading-method-capi_d017fa14440f2d0e"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.DW_Conv2D`](../../docs/core_catalog/bindings/ml.lm2#L5746)

  depthwise_convolution

  **Форма вызова [`DW_Conv2D`](../../docs/core_catalog/bindings/ml.lm2#L5746):**

  ```lm2
  ml.nnom\DW_Conv2D(input_multiplier input_k input_s input_d input_pad_type input_w input_b)
  ```

  **Реализация C:** [nnom_dw_conv2d.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dw_conv2d.c&lang=ru#line-40)

  Источник: [nnom_layers.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-114) · [LMX adapter: ml.lm2:5730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5730) · [nnom_dw_conv2d.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dw_conv2d.h&lang=ru#line-37) · [LMX adapter: ml.lm2:5730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5730)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_84f445aaa4dd0370).

  <a id="reading-method-capi_84f445aaa4dd0370"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.GlobalAvgPool`](../../docs/core_catalog/bindings/ml.lm2#L5829)

  **Форма вызова [`GlobalAvgPool`](../../docs/core_catalog/bindings/ml.lm2#L5829):**

  ```lm2
  ml.nnom\GlobalAvgPool()
  ```

  **Реализация C:** [nnom_global_pool.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=ru#line-72)

  Источник: [nnom_global_pool.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=ru#line-46) · [LMX adapter: ml.lm2:5814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5814)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_52283d103261f5b5).

  <a id="reading-method-capi_52283d103261f5b5"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.GlobalMaxPool`](../../docs/core_catalog/bindings/ml.lm2#L5834)

  **Форма вызова [`GlobalMaxPool`](../../docs/core_catalog/bindings/ml.lm2#L5834):**

  ```lm2
  ml.nnom\GlobalMaxPool()
  ```

  **Реализация C:** [nnom_global_pool.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=ru#line-56)

  Источник: [nnom_global_pool.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=ru#line-45) · [LMX adapter: ml.lm2:5814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5814)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_e7bdd389c54ea719).

  <a id="reading-method-capi_e7bdd389c54ea719"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.GlobalSumPool`](../../docs/core_catalog/bindings/ml.lm2#L5839)

  **Форма вызова [`GlobalSumPool`](../../docs/core_catalog/bindings/ml.lm2#L5839):**

  ```lm2
  ml.nnom\GlobalSumPool()
  ```

  **Реализация C:** [nnom_global_pool.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=ru#line-89)

  Источник: [nnom_global_pool.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=ru#line-47) · [LMX adapter: ml.lm2:5814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5814)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_f5a472fcb20d0c81).

  <a id="reading-method-capi_f5a472fcb20d0c81"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.MaxPool`](../../docs/core_catalog/bindings/ml.lm2#L4173)

  Объединение

  **Форма вызова [`MaxPool`](../../docs/core_catalog/bindings/ml.lm2#L4173):**

  ```lm2
  ml.nnom\MaxPool(input_k input_s input_pad_type)
  ```

  **Реализация C:** [nnom_maxpool.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_maxpool.c&lang=ru#line-50)

  Источник: [nnom_layers.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-77) · [LMX adapter: ml.lm2:4157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4157) · [nnom_maxpool.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_maxpool.h&lang=ru#line-57) · [LMX adapter: ml.lm2:4157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4157)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_e883d751f3e36176).

  <a id="reading-method-capi_e883d751f3e36176"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.SumPool`](../../docs/core_catalog/bindings/ml.lm2#L4180)

  **Форма вызова [`SumPool`](../../docs/core_catalog/bindings/ml.lm2#L4180):**

  ```lm2
  ml.nnom\SumPool(input_k input_s input_pad_type)
  ```

  **Реализация C:** [nnom_sumpool.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_sumpool.c&lang=ru#line-46)

  Источник: [nnom_sumpool.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_sumpool.h&lang=ru#line-40) · [LMX adapter: ml.lm2:4157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4157)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_65ea572fc88567fb).

  <a id="reading-method-capi_65ea572fc88567fb"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.avgpool_run`](../../docs/core_catalog/bindings/ml.lm2#L6218)

  **Форма вызова [`avgpool_run`](../../docs/core_catalog/bindings/ml.lm2#L6218):**

  ```lm2
  ml.nnom\avgpool_run(input_layer)
  ```

  **Реализация C:** [nnom_avgpool.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_avgpool.c&lang=ru#line-82)

  Источник: [nnom_avgpool.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_avgpool.h&lang=ru#line-36) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b4b6b3f2cea7c431).

  <a id="reading-method-capi_b4b6b3f2cea7c431"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.avgpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6047)

  API

  **Форма вызова [`avgpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6047):**

  ```lm2
  ml.nnom\avgpool_s(input_config)
  ```

  **Реализация C:** [nnom_avgpool.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_avgpool.c&lang=ru#line-27)

  Источник: [nnom_avgpool.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_avgpool.h&lang=ru#line-38) · [LMX adapter: ml.lm2:6041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6041) · [nnom_avgpool.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_avgpool.h&lang=ru#line-39) · [LMX adapter: ml.lm2:6041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6041)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_a7f1d37a6e29cf51).

  <a id="reading-method-capi_a7f1d37a6e29cf51"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.conv2d_run`](../../docs/core_catalog/bindings/ml.lm2#L6245)

  method

  **Форма вызова [`conv2d_run`](../../docs/core_catalog/bindings/ml.lm2#L6245):**

  ```lm2
  ml.nnom\conv2d_run(input_layer)
  ```

  **Реализация C:** [nnom_conv2d.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=ru#line-250)

  Источник: [nnom_conv2d.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d.h&lang=ru#line-66) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190) · [nnom_conv2d.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d.h&lang=ru#line-67) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_a93424a245a88ca6).

  <a id="reading-method-capi_a93424a245a88ca6"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.conv2d_s`](../../docs/core_catalog/bindings/ml.lm2#L5890)

  API

  **Форма вызова [`conv2d_s`](../../docs/core_catalog/bindings/ml.lm2#L5890):**

  ```lm2
  ml.nnom\conv2d_s(input_config)
  ```

  <a id="worked-capi_0d261bbe71c3ffac"></a>
  **Пример на LMX · `conv2d_s`**

  Сохраним адрес, возвращённый `conv2d_s`, и проверим его перед обращением к данным.

  ```lm2
  address :@ml.nnom\nnom_layer_t ml.nnom\conv2d_s(config)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  машинно-дружественный API с суффиксом _s для структурированной конфигурации.

  </details>

  **Реализация C:** [nnom_conv2d.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=ru#line-29)

  Источник: [nnom_conv2d.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=ru#line-28) · [nnom_conv2d.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d.h&lang=ru#line-74) · [LMX adapter: ml.lm2:5883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5883)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_0d261bbe71c3ffac).

  <a id="reading-method-capi_0d261bbe71c3ffac"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.conv2d_trans_run`](../../docs/core_catalog/bindings/ml.lm2#L6256)

  method

  **Форма вызова [`conv2d_trans_run`](../../docs/core_catalog/bindings/ml.lm2#L6256):**

  ```lm2
  ml.nnom\conv2d_trans_run(input_layer)
  ```

  **Реализация C:** [nnom_conv2d_trans.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=ru#line-108)

  Источник: [nnom_conv2d_trans.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d_trans.h&lang=ru#line-36) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190) · [nnom_conv2d_trans.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d_trans.h&lang=ru#line-37) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_5c9a262844cf3f2e).

  <a id="reading-method-capi_5c9a262844cf3f2e"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.conv2d_trans_s`](../../docs/core_catalog/bindings/ml.lm2#L5897)

  API

  **Форма вызова [`conv2d_trans_s`](../../docs/core_catalog/bindings/ml.lm2#L5897):**

  ```lm2
  ml.nnom\conv2d_trans_s(input_config)
  ```

  **Реализация C:** [nnom_conv2d_trans.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=ru#line-23)

  Источник: [nnom_conv2d_trans.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d_trans.h&lang=ru#line-43) · [LMX adapter: ml.lm2:5883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5883) · [nnom_conv2d_trans.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d_trans.h&lang=ru#line-44) · [LMX adapter: ml.lm2:5883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5883)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_9bd9e56452ec791a).

  <a id="reading-method-capi_9bd9e56452ec791a"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.dw_conv2d_run`](../../docs/core_catalog/bindings/ml.lm2#L6306)

  **Форма вызова [`dw_conv2d_run`](../../docs/core_catalog/bindings/ml.lm2#L6306):**

  ```lm2
  ml.nnom\dw_conv2d_run(input_layer)
  ```

  **Реализация C:** [nnom_dw_conv2d.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dw_conv2d.c&lang=ru#line-95)

  Источник: [nnom_dw_conv2d.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dw_conv2d.h&lang=ru#line-33) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_627b5df4b8d7471a).

  <a id="reading-method-capi_627b5df4b8d7471a"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.dw_conv2d_s`](../../docs/core_catalog/bindings/ml.lm2#L5904)

  API

  **Форма вызова [`dw_conv2d_s`](../../docs/core_catalog/bindings/ml.lm2#L5904):**

  ```lm2
  ml.nnom\dw_conv2d_s(input_config)
  ```

  **Реализация C:** [nnom_dw_conv2d.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dw_conv2d.c&lang=ru#line-27)

  Источник: [nnom_dw_conv2d.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dw_conv2d.h&lang=ru#line-35) · [LMX adapter: ml.lm2:5883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5883) · [nnom_dw_conv2d.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dw_conv2d.h&lang=ru#line-36) · [LMX adapter: ml.lm2:5883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5883)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_107c8e98a8918a2e).

  <a id="reading-method-capi_107c8e98a8918a2e"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.global_avgpool_s`](../../docs/core_catalog/bindings/ml.lm2#L5950)

  **Форма вызова [`global_avgpool_s`](../../docs/core_catalog/bindings/ml.lm2#L5950):**

  ```lm2
  ml.nnom\global_avgpool_s(input_config)
  ```

  **Реализация C:** [nnom_global_pool.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=ru#line-33)

  Источник: [nnom_global_pool.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=ru#line-42) · [LMX adapter: ml.lm2:5944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5944)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_5913414ae700843a).

  <a id="reading-method-capi_5913414ae700843a"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.global_maxpool_s`](../../docs/core_catalog/bindings/ml.lm2#L5957)

  API

  **Форма вызова [`global_maxpool_s`](../../docs/core_catalog/bindings/ml.lm2#L5957):**

  ```lm2
  ml.nnom\global_maxpool_s(input_config)
  ```

  **Реализация C:** [nnom_global_pool.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=ru#line-23)

  Источник: [nnom_global_pool.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=ru#line-40) · [LMX adapter: ml.lm2:5944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5944) · [nnom_global_pool.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=ru#line-41) · [LMX adapter: ml.lm2:5944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5944)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_d037d947e3ca8563).

  <a id="reading-method-capi_d037d947e3ca8563"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.global_sumpool_s`](../../docs/core_catalog/bindings/ml.lm2#L5963)

  **Форма вызова [`global_sumpool_s`](../../docs/core_catalog/bindings/ml.lm2#L5963):**

  ```lm2
  ml.nnom\global_sumpool_s(input_config)
  ```

  **Реализация C:** [nnom_global_pool.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=ru#line-44)

  Источник: [nnom_global_pool.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=ru#line-43) · [LMX adapter: ml.lm2:5944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5944)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_916786ad1381f1d6).

  <a id="reading-method-capi_916786ad1381f1d6"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_new_weight_conv1d`](../../docs/core_catalog/bindings/ml.lm2#L503)

  **Форма вызова [`kann_new_weight_conv1d`](../../docs/core_catalog/bindings/ml.lm2#L503):**

  ```lm2
  ml.kann\kann_new_weight_conv1d(input_n_out input_n_in input_kernel_len)
  ```

  **Реализация C:** [kann.c:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-673)

  Источник: [kann.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-223) · [LMX adapter: ml.lm2:496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-496)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_871b7681e5076004).

  <a id="reading-method-capi_871b7681e5076004"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_new_weight_conv2d`](../../docs/core_catalog/bindings/ml.lm2#L492)

  **Форма вызова [`kann_new_weight_conv2d`](../../docs/core_catalog/bindings/ml.lm2#L492):**

  ```lm2
  ml.kann\kann_new_weight_conv2d(input_n_out input_n_in input_k_row input_k_col)
  ```

  **Реализация C:** [kann.c:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-672)

  Источник: [kann.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-222) · [LMX adapter: ml.lm2:484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-484)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_cfa57dfb5e831ff7).

  <a id="reading-method-capi_cfa57dfb5e831ff7"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_avepool_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4305)

  **Форма вызова [`local_avepool_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4305):**

  ```lm2
  ml.nnom\local_avepool_q15_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
  ```

  **Реализация C:** [nnom_local_q15.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-65)

  Источник: [nnom_local.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-543) · [LMX adapter: ml.lm2:4283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4283) · [nnom_local.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-543) · [LMX adapter: ml.lm2:4283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4283)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_1bed58d69db1baf4).

  <a id="reading-method-capi_1bed58d69db1baf4"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_avepool_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4325)

  **Форма вызова [`local_avepool_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4325):**

  ```lm2
  ml.nnom\local_avepool_q15_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
  ```

  **Реализация C:** [nnom_local_q15.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-21)

  Источник: [nnom_local.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-527) · [LMX adapter: ml.lm2:4283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4283) · [nnom_local.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-527) · [LMX adapter: ml.lm2:4283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4283)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_5752fc759755568a).

  <a id="reading-method-capi_5752fc759755568a"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_avepool_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4756)

  **Форма вызова [`local_avepool_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4756):**

  ```lm2
  ml.nnom\local_avepool_q7_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
  ```

  **Реализация C:** [nnom_local.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-67)

  Источник: [nnom_local.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-83) · [LMX adapter: ml.lm2:4735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4735) · [nnom_local.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-83) · [LMX adapter: ml.lm2:4735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4735)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_f1fee081f3f8de6d).

  <a id="reading-method-capi_f1fee081f3f8de6d"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_avepool_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4777)

  Приведенные ниже function/таблицы частично изменены из CMSIS-NN lib https://github.com/ARM-software/CMSIS_5.

  **Форма вызова [`local_avepool_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4777):**

  ```lm2
  ml.nnom\local_avepool_q7_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
  ```

  **Реализация C:** [nnom_local.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-23)

  Источник: [nnom_local.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-64) · [LMX adapter: ml.lm2:4735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4735) · [nnom_local.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-67) · [LMX adapter: ml.lm2:4735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4735)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_fa7b98d5cce8863b).

  <a id="reading-method-capi_fa7b98d5cce8863b"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_conv_trans_HWC_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4152)

  **Форма вызова [`local_conv_trans_HWC_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4152):**

  ```lm2
  ml.nnom\local_conv_trans_HWC_q15_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  **Реализация C:** [nnom_local_q15.c:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-604)

  Источник: [nnom_local.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-692) · [LMX adapter: ml.lm2:4118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4118) · [nnom_local.h:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-707) · [LMX adapter: ml.lm2:4118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4118)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_d856c336749a3fe6).

  <a id="reading-method-capi_d856c336749a3fe6"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_conv_trans_HWC_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4113)

  **Форма вызова [`local_conv_trans_HWC_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4113):**

  ```lm2
  ml.nnom\local_conv_trans_HWC_q7_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  **Реализация C:** [nnom_local.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-605)

  Источник: [nnom_local.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-233) · [LMX adapter: ml.lm2:4079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4079) · [nnom_local.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-248) · [LMX adapter: ml.lm2:4079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4079)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_a270b6ea6a5b79aa).

  <a id="reading-method-capi_a270b6ea6a5b79aa"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_convolve_CHW_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4555)

  **Форма вызова [`local_convolve_CHW_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4555):**

  ```lm2
  ml.nnom\local_convolve_CHW_q15_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  **Реализация C:** [nnom_local_q15.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-497)

  Источник: [nnom_local.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-667) · [LMX adapter: ml.lm2:4519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4519) · [nnom_local.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-667) · [LMX adapter: ml.lm2:4519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4519)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_cfda8a7e6afdaeb4).

  <a id="reading-method-capi_cfda8a7e6afdaeb4"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_convolve_CHW_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5005)

  **Форма вызова [`local_convolve_CHW_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5005):**

  ```lm2
  ml.nnom\local_convolve_CHW_q7_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  **Реализация C:** [nnom_local.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-497)

  Источник: [nnom_local.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-208) · [LMX adapter: ml.lm2:4969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4969) · [nnom_local.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-208) · [LMX adapter: ml.lm2:4969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4969)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_efe2b540a0a51020).

  <a id="reading-method-capi_efe2b540a0a51020"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_convolve_HWC_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4582)

  **Форма вызова [`local_convolve_HWC_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4582):**

  ```lm2
  ml.nnom\local_convolve_HWC_q15_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  **Реализация C:** [nnom_local_q15.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-420)

  Источник: [nnom_local.h:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-643) · [LMX adapter: ml.lm2:4519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4519) · [nnom_local.h:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-643) · [LMX adapter: ml.lm2:4519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4519)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_aae3cce675cf2043).

  <a id="reading-method-capi_aae3cce675cf2043"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_convolve_HWC_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5032)

  **Форма вызова [`local_convolve_HWC_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5032):**

  ```lm2
  ml.nnom\local_convolve_HWC_q7_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  **Реализация C:** [nnom_local.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-421)

  Источник: [nnom_local.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-183) · [LMX adapter: ml.lm2:4969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4969) · [nnom_local.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-183) · [LMX adapter: ml.lm2:4969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4969)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_7a70ab1e9c57dd75).

  <a id="reading-method-capi_7a70ab1e9c57dd75"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_depthwise_separable_conv_CHW_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4609)

  **Форма вызова [`local_depthwise_separable_conv_CHW_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4609):**

  ```lm2
  ml.nnom\local_depthwise_separable_conv_CHW_q15_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  **Реализация C:** [nnom_local_q15.c:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-796)

  Источник: [nnom_local.h:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-739) · [LMX adapter: ml.lm2:4519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4519) · [nnom_local.h:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-739) · [LMX adapter: ml.lm2:4519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4519)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_d2897f108f255f7e).

  <a id="reading-method-capi_d2897f108f255f7e"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_depthwise_separable_conv_CHW_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5059)

  **Форма вызова [`local_depthwise_separable_conv_CHW_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5059):**

  ```lm2
  ml.nnom\local_depthwise_separable_conv_CHW_q7_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  **Реализация C:** [nnom_local.c:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-794)

  Источник: [nnom_local.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-280) · [LMX adapter: ml.lm2:4969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4969) · [nnom_local.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-280) · [LMX adapter: ml.lm2:4969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4969)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_7fc4c3d2e3704bf6).

  <a id="reading-method-capi_7fc4c3d2e3704bf6"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_depthwise_separable_conv_HWC_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4636)

  **Форма вызова [`local_depthwise_separable_conv_HWC_q15_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L4636):**

  ```lm2
  ml.nnom\local_depthwise_separable_conv_HWC_q15_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  **Реализация C:** [nnom_local_q15.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-724)

  Источник: [nnom_local.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-714) · [LMX adapter: ml.lm2:4519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4519) · [nnom_local.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-714) · [LMX adapter: ml.lm2:4519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4519)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_21748bc3c4387762).

  <a id="reading-method-capi_21748bc3c4387762"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_depthwise_separable_conv_HWC_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5086)

  **Форма вызова [`local_depthwise_separable_conv_HWC_q7_nonsquare`](../../docs/core_catalog/bindings/ml.lm2#L5086):**

  ```lm2
  ml.nnom\local_depthwise_separable_conv_HWC_q7_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
  ```

  **Реализация C:** [nnom_local.c:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-722)

  Источник: [nnom_local.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-255) · [LMX adapter: ml.lm2:4969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4969) · [nnom_local.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-255) · [LMX adapter: ml.lm2:4969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4969)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_f7c0467fd2f7dc53).

  <a id="reading-method-capi_f7c0467fd2f7dc53"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_maxpool_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4428)

  **Форма вызова [`local_maxpool_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4428):**

  ```lm2
  ml.nnom\local_maxpool_q15_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  **Реализация C:** [nnom_local_q15.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-156)

  Источник: [nnom_local.h:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-574) · [LMX adapter: ml.lm2:4407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4407) · [nnom_local.h:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-574) · [LMX adapter: ml.lm2:4407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4407)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_408d82f162886641).

  <a id="reading-method-capi_408d82f162886641"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_maxpool_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4447)

  **Форма вызова [`local_maxpool_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4447):**

  ```lm2
  ml.nnom\local_maxpool_q15_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  **Реализация C:** [nnom_local_q15.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-112)

  Источник: [nnom_local.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-559) · [LMX adapter: ml.lm2:4407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4407) · [nnom_local.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-559) · [LMX adapter: ml.lm2:4407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4407)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_f443cabe83bb9114).

  <a id="reading-method-capi_f443cabe83bb9114"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_maxpool_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4802)

  **Форма вызова [`local_maxpool_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4802):**

  ```lm2
  ml.nnom\local_maxpool_q7_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  **Реализация C:** [nnom_local.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-158)

  Источник: [nnom_local.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-115) · [LMX adapter: ml.lm2:4782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4782) · [nnom_local.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-115) · [LMX adapter: ml.lm2:4782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4782)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_4ffc1ce146e3a577).

  <a id="reading-method-capi_4ffc1ce146e3a577"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_maxpool_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4822)

  изменено из CMSIS-NN test_ref

  **Форма вызова [`local_maxpool_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4822):**

  ```lm2
  ml.nnom\local_maxpool_q7_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  **Реализация C:** [nnom_local.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-114)

  Источник: [nnom_local.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-99) · [LMX adapter: ml.lm2:4782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4782) · [nnom_local.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-100) · [LMX adapter: ml.lm2:4782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4782)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_4adb7d56989960f2).

  <a id="reading-method-capi_4adb7d56989960f2"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_sumpool_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4345)

  **Форма вызова [`local_sumpool_q15_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4345):**

  ```lm2
  ml.nnom\local_sumpool_q15_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
  ```

  **Реализация C:** [nnom_local_q15.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-277)

  Источник: [nnom_local.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-605) · [LMX adapter: ml.lm2:4283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4283) · [nnom_local.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-605) · [LMX adapter: ml.lm2:4283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4283)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_40b437190c6ce622).

  <a id="reading-method-capi_40b437190c6ce622"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_sumpool_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4365)

  **Форма вызова [`local_sumpool_q15_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4365):**

  ```lm2
  ml.nnom\local_sumpool_q15_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
  ```

  **Реализация C:** [nnom_local_q15.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-203)

  Источник: [nnom_local.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-589) · [LMX adapter: ml.lm2:4283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4283) · [nnom_local.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-589) · [LMX adapter: ml.lm2:4283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4283)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_7a90846fde5fd2d4).

  <a id="reading-method-capi_7a90846fde5fd2d4"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_sumpool_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4841)

  **Форма вызова [`local_sumpool_q7_CHW`](../../docs/core_catalog/bindings/ml.lm2#L4841):**

  ```lm2
  ml.nnom\local_sumpool_q7_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  **Реализация C:** [nnom_local.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-279)

  Источник: [nnom_local.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-145) · [LMX adapter: ml.lm2:4782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4782) · [nnom_local.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-145) · [LMX adapter: ml.lm2:4782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4782)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_fc4cd25a95722229).

  <a id="reading-method-capi_fc4cd25a95722229"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_sumpool_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4860)

  **Форма вызова [`local_sumpool_q7_HWC`](../../docs/core_catalog/bindings/ml.lm2#L4860):**

  ```lm2
  ml.nnom\local_sumpool_q7_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
  ```

  **Реализация C:** [nnom_local.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-206)

  Источник: [nnom_local.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-130) · [LMX adapter: ml.lm2:4782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4782) · [nnom_local.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-130) · [LMX adapter: ml.lm2:4782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4782)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b060a1ac8c5c4e8b).

  <a id="reading-method-capi_b060a1ac8c5c4e8b"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.maxpool_run`](../../docs/core_catalog/bindings/ml.lm2#L6346)

  **Форма вызова [`maxpool_run`](../../docs/core_catalog/bindings/ml.lm2#L6346):**

  ```lm2
  ml.nnom\maxpool_run(input_layer)
  ```

  **Реализация C:** [nnom_maxpool.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_maxpool.c&lang=ru#line-134)

  Источник: [nnom_maxpool.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_maxpool.h&lang=ru#line-53) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_a5a2f23e1621dee7).

  <a id="reading-method-capi_a5a2f23e1621dee7"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.maxpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6053)

  API

  **Форма вызова [`maxpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6053):**

  ```lm2
  ml.nnom\maxpool_s(input_config)
  ```

  **Реализация C:** [nnom_maxpool.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_maxpool.c&lang=ru#line-27)

  Источник: [nnom_maxpool.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_maxpool.h&lang=ru#line-55) · [LMX adapter: ml.lm2:6041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6041) · [nnom_maxpool.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_maxpool.h&lang=ru#line-56) · [LMX adapter: ml.lm2:6041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6041)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_0b65c94c7823725a).

  <a id="reading-method-capi_0b65c94c7823725a"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.sumpool_run`](../../docs/core_catalog/bindings/ml.lm2#L6410)

  объединение сумм, format Q с динамическим изменением, должен использоваться на последнем уровне перед softmax в текущей версии

  **Форма вызова [`sumpool_run`](../../docs/core_catalog/bindings/ml.lm2#L6410):**

  ```lm2
  ml.nnom\sumpool_run(input_layer)
  ```

  **Реализация C:** [nnom_sumpool.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_sumpool.c&lang=ru#line-73)

  Источник: [nnom_sumpool.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_sumpool.c&lang=ru#line-72) · [nnom_sumpool.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_sumpool.h&lang=ru#line-36) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_fdc32026d48dbc88).

  <a id="reading-method-capi_fdc32026d48dbc88"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.sumpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6059)

  API

  **Форма вызова [`sumpool_s`](../../docs/core_catalog/bindings/ml.lm2#L6059):**

  ```lm2
  ml.nnom\sumpool_s(input_config)
  ```

  **Реализация C:** [nnom_sumpool.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_sumpool.c&lang=ru#line-22)

  Источник: [nnom_sumpool.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_sumpool.h&lang=ru#line-38) · [LMX adapter: ml.lm2:6041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6041) · [nnom_sumpool.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_sumpool.h&lang=ru#line-39) · [LMX adapter: ml.lm2:6041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6041)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_9ef586fe6bf43d25).

  <a id="reading-method-capi_9ef586fe6bf43d25"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="family-layer"></a>
### Слои и выполнение модели

| Аргументы | Назначение и использование |
| --- | --- |
| `layer`, `in` | Существующий слой либо входной узел при построении слоя свёртки. |
| `n_flt`, `filter_size`, `k_size`, `k_rows`, `k_cols`, `input_length` | Число фильтров, размеры ядра и длина входа. |
| `stride`, `stride_r`, `stride_c`, `padding`, `pad`, `pad_r`, `pad_c`, `dilation` | Шаг, дополнение границ и dilation по соответствующим осям. |

- [`ml.avgpool_build`](../../docs/core_catalog/bindings/ml.lm2#L6213)

  **Форма вызова [`avgpool_build`](../../docs/core_catalog/bindings/ml.lm2#L6213):**

  ```lm2
  ml.nnom\avgpool_build(input_layer)
  ```

  **Реализация C:** [nnom_avgpool.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_avgpool.c&lang=ru#line-65)

  Источник: [nnom_layers.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-143) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b315f5ec8287d934).

  <a id="reading-method-capi_b315f5ec8287d934"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.avgpooling_build`](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_700b76a322c16251)

  method

  **Форма вызова `avgpooling_build`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [nnom_avgpool.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_avgpool.h&lang=ru#line-34) · [Описание LMX: nnom_nnom.lmx:118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnnom_nnom.lmx&lang=ru#line-118) · [nnom_avgpool.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_avgpool.h&lang=ru#line-35) · [Описание LMX: nnom_nnom.lmx:118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnnom_nnom.lmx&lang=ru#line-118)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_700b76a322c16251).

  <a id="reading-method-capi_700b76a322c16251"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.conv2d_build`](../../docs/core_catalog/bindings/ml.lm2#L6234)

  **Форма вызова [`conv2d_build`](../../docs/core_catalog/bindings/ml.lm2#L6234):**

  ```lm2
  ml.nnom\conv2d_build(input_layer)
  ```

  **Реализация C:** [nnom_conv2d.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=ru#line-196)

  Источник: [nnom_conv2d.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d.h&lang=ru#line-68) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_bc35a819feb51921).

  <a id="reading-method-capi_bc35a819feb51921"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.conv2d_trans_build`](../../docs/core_catalog/bindings/ml.lm2#L6250)

  **Форма вызова [`conv2d_trans_build`](../../docs/core_catalog/bindings/ml.lm2#L6250):**

  ```lm2
  ml.nnom\conv2d_trans_build(input_layer)
  ```

  **Реализация C:** [nnom_conv2d_trans.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=ru#line-60)

  Источник: [nnom_conv2d_trans.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d_trans.h&lang=ru#line-38) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_8bd5c8a849d86c56).

  <a id="reading-method-capi_8bd5c8a849d86c56"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.conv_output_length`](../../docs/core_catalog/bindings/ml.lm2#L5763)

  утилиты

  **Форма вызова [`conv_output_length`](../../docs/core_catalog/bindings/ml.lm2#L5763):**

  ```lm2
  ml.nnom\conv_output_length(input_input_length input_filter_size input_padding input_stride input_dilation)
  ```

  <a id="worked-capi_032f6e5c78f77aff"></a>
  **Пример на LMX · `conv_output_length`**

  Сравним результат `conv_output_length` с порогом 16, включая саму границу.

  ```lm2
  measured :uint32_t ml.nnom\conv_output_length(input_length filter_size padding stride dilation)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  реализация кераса.
  источник: https://github.com/keras-team/keras/blob/7a39b6c62d43c25472b2c2476bd2a8983ae4f682/keras/utils/conv_utils.py#L85

  </details>

  **Реализация C:** [nnom_conv2d.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=ru#line-183)

  Источник: [nnom_conv2d.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=ru#line-181) · [nnom_conv2d.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d.h&lang=ru#line-71) · [LMX adapter: ml.lm2:5751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5751)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_032f6e5c78f77aff).

  <a id="reading-method-capi_032f6e5c78f77aff"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.conv_trans_output_length`](../../docs/core_catalog/bindings/ml.lm2#L5773)

  утилиты

  **Форма вызова [`conv_trans_output_length`](../../docs/core_catalog/bindings/ml.lm2#L5773):**

  ```lm2
  ml.nnom\conv_trans_output_length(input_input_length input_filter_size input_padding input_stride input_dilation)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  утилиты, method кераса https://github.com/keras-team/keras/blob/7a39b6c62d43c25472b2c2476bd2a8983ae4f682/keras/utils/conv_utils.py#L114
  https://github.com/tensorflow/tensorflow/blob/2b96f3662bd776e277f86997659e61046b56c315/tensorflow/python/layers/utils.py#L156

  </details>

  **Реализация C:** [nnom_conv2d_trans.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=ru#line-52)

  Источник: [nnom_conv2d_trans.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=ru#line-49) · [nnom_conv2d_trans.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d_trans.h&lang=ru#line-40) · [LMX adapter: ml.lm2:5751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5751)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_5effbaa04c5f3e97).

  <a id="reading-method-capi_5effbaa04c5f3e97"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.dw_conv2d_build`](../../docs/core_catalog/bindings/ml.lm2#L6301)

  method

  **Форма вызова [`dw_conv2d_build`](../../docs/core_catalog/bindings/ml.lm2#L6301):**

  ```lm2
  ml.nnom\dw_conv2d_build(input_layer)
  ```

  **Реализация C:** [nnom_dw_conv2d.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dw_conv2d.c&lang=ru#line-53)

  Источник: [nnom_dw_conv2d.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dw_conv2d.h&lang=ru#line-31) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190) · [nnom_dw_conv2d.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dw_conv2d.h&lang=ru#line-32) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_6b140c4bff2eac4a).

  <a id="reading-method-capi_6b140c4bff2eac4a"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.global_pool_build`](../../docs/core_catalog/bindings/ml.lm2#L6323)

  method

  **Форма вызова [`global_pool_build`](../../docs/core_catalog/bindings/ml.lm2#L6323):**

  ```lm2
  ml.nnom\global_pool_build(input_layer)
  ```

  **Реализация C:** [nnom_global_pool.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=ru#line-106)

  Источник: [nnom_global_pool.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=ru#line-37) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190) · [nnom_global_pool.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=ru#line-38) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_905a1895b075a791).

  <a id="reading-method-capi_905a1895b075a791"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_layer_conv1d`](../../docs/core_catalog/bindings/ml.lm2#L1126)

  **Форма вызова [`kann_layer_conv1d`](../../docs/core_catalog/bindings/ml.lm2#L1126):**

  ```lm2
  ml.kann\kann_layer_conv1d(input_in input_n_flt input_k_size input_stride input_pad)
  ```

  **Реализация C:** [kann.c:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-756)

  Источник: [kann.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-215) · [LMX adapter: ml.lm2:1115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1115)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_ebe1036791aff840).

  <a id="reading-method-capi_ebe1036791aff840"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_layer_conv2d`](../../docs/core_catalog/bindings/ml.lm2#L1166)

  **Форма вызова [`kann_layer_conv2d`](../../docs/core_catalog/bindings/ml.lm2#L1166):**

  ```lm2
  ml.kann\kann_layer_conv2d(input_in input_n_flt input_k_rows input_k_cols input_stride_r input_stride_c input_pad_r input_pad_c)
  ```

  **Реализация C:** [kann.c:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-749)

  Источник: [kann.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-214) · [LMX adapter: ml.lm2:1151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1151)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_7d31f94c2ec246a4).

  <a id="reading-method-capi_7d31f94c2ec246a4"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.maxpool_build`](../../docs/core_catalog/bindings/ml.lm2#L6341)

  method

  **Форма вызова [`maxpool_build`](../../docs/core_catalog/bindings/ml.lm2#L6341):**

  ```lm2
  ml.nnom\maxpool_build(input_layer)
  ```

  **Реализация C:** [nnom_maxpool.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_maxpool.c&lang=ru#line-101)

  Источник: [nnom_maxpool.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_maxpool.h&lang=ru#line-51) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190) · [nnom_maxpool.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_maxpool.h&lang=ru#line-52) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_a220b2beb5d5ba6c).

  <a id="reading-method-capi_a220b2beb5d5ba6c"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.sumpool_build`](../../docs/core_catalog/bindings/ml.lm2#L6404)

  method

  **Форма вызова [`sumpool_build`](../../docs/core_catalog/bindings/ml.lm2#L6404):**

  ```lm2
  ml.nnom\sumpool_build(input_layer)
  ```

  **Реализация C:** [nnom_sumpool.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_sumpool.c&lang=ru#line-60)

  Источник: [nnom_sumpool.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_sumpool.h&lang=ru#line-34) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190) · [nnom_sumpool.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_sumpool.h&lang=ru#line-35) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_d48fceb1a8b718ef).

  <a id="reading-method-capi_d48fceb1a8b718ef"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="family-allocate-3"></a>
### Подготовка и освобождение памяти

**Аргументы:** `layer` — Слой свёртки, рабочая память которого освобождается.

- [`ml.conv2d_free`](../../docs/core_catalog/bindings/ml.lm2#L6239)

  **Форма вызова [`conv2d_free`](../../docs/core_catalog/bindings/ml.lm2#L6239):**

  ```lm2
  ml.nnom\conv2d_free(input_layer)
  ```

  <a id="worked-capi_ca165b49f3865489"></a>
  **Пример на LMX · `conv2d_free`**

  Вызовем `conv2d_free` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :ml.nnom\nnom_status_t ml.nnom\conv2d_free(layer)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [nnom_conv2d.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=ru#line-237)

  Источник: [nnom_conv2d.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d.h&lang=ru#line-69) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_ca165b49f3865489).

  <a id="reading-method-capi_ca165b49f3865489"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="purpose-recurrent"></a>
## Рекуррентные слои

| Аргументы | Назначение и использование |
| --- | --- |
| `cell`, `layer`, `config` | Рекуррентная ячейка/слой и её конфигурация. |
| `in`, `h0`, `n1`, `rnn_flag` | Входной узел, начальное скрытое состояние, число нейронов и режим рекуррентной обработки. |
| `offset`, `par` | Смещение и массив параметров при построении слоя из существующих весов. |

- [`ml.gru_cell_build`](../../docs/core_catalog/bindings/ml.lm2#L6535)

  buffer состояния и форма вычислительного buffer ячейки

  **Форма вызова [`gru_cell_build`](../../docs/core_catalog/bindings/ml.lm2#L6535):**

  ```lm2
  ml.nnom\gru_cell_build(input_cell)
  ```

  **Реализация C:** [nnom_gru_cell.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=ru#line-59)

  Источник: [nnom_gru_cell.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=ru#line-58) · [nnom_gru_cell.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_gru_cell.h&lang=ru#line-53) · [LMX adapter: ml.lm2:6529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6529)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_cead04f548dd7a16).

  <a id="reading-method-capi_cead04f548dd7a16"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.gru_cell_free`](../../docs/core_catalog/bindings/ml.lm2#L6540)

  **Форма вызова [`gru_cell_free`](../../docs/core_catalog/bindings/ml.lm2#L6540):**

  ```lm2
  ml.nnom\gru_cell_free(input_cell)
  ```

  **Реализация C:** [nnom_gru_cell.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=ru#line-53)

  Источник: [nnom_gru_cell.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_gru_cell.h&lang=ru#line-52) · [LMX adapter: ml.lm2:6529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6529)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_4d6be1710260f93d).

  <a id="reading-method-capi_4d6be1710260f93d"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.gru_cell_run`](../../docs/core_catalog/bindings/ml.lm2#L6545)

  **Форма вызова [`gru_cell_run`](../../docs/core_catalog/bindings/ml.lm2#L6545):**

  ```lm2
  ml.nnom\gru_cell_run(input_cell)
  ```

  **Реализация C — варианты исходников:** [nnom_gru_cell.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=ru#line-119) · [nnom_gru_cell.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=ru#line-231)

  Источник: [nnom_gru_cell.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_gru_cell.h&lang=ru#line-54) · [LMX adapter: ml.lm2:6529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6529)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_f6c4ee06d263f9bf).

  <a id="reading-method-capi_f6c4ee06d263f9bf"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.gru_cell_s`](../../docs/core_catalog/bindings/ml.lm2#L5975)

  грю

  **Форма вызова [`gru_cell_s`](../../docs/core_catalog/bindings/ml.lm2#L5975):**

  ```lm2
  ml.nnom\gru_cell_s(input_config)
  ```

  <a id="worked-capi_2b8e9b65e34516af"></a>
  **Пример на LMX · `gru_cell_s`**

  Сохраним адрес, возвращённый `gru_cell_s`, и проверим его перед обращением к данным.

  ```lm2
  address :@ml.nnom\nnom_rnn_cell_t ml.nnom\gru_cell_s(config)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [nnom_gru_cell.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=ru#line-27)

  Источник: [nnom_gru_cell.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_gru_cell.h&lang=ru#line-49) · [LMX adapter: ml.lm2:5968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5968) · [nnom_gru_cell.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_gru_cell.h&lang=ru#line-50) · [LMX adapter: ml.lm2:5968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5968)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_2b8e9b65e34516af).

  <a id="reading-method-capi_2b8e9b65e34516af"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_layer_gru`](../../docs/core_catalog/bindings/ml.lm2#L1044)

  **Форма вызова [`kann_layer_gru`](../../docs/core_catalog/bindings/ml.lm2#L1044):**

  ```lm2
  ml.kann\kann_layer_gru(input_in input_n1 input_rnn_flag)
  ```

  **Реализация C:** [kann.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-694)

  Источник: [kann.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-213) · [LMX adapter: ml.lm2:1036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1036)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_ddaf17ea1b0d3ae3).

  <a id="reading-method-capi_ddaf17ea1b0d3ae3"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_layer_gru2`](../../docs/core_catalog/bindings/ml.lm2#L972)

  **Форма вызова [`kann_layer_gru2`](../../docs/core_catalog/bindings/ml.lm2#L972):**

  ```lm2
  ml.kann\kann_layer_gru2(input_offset input_par input_in input_h0 input_rnn_flag)
  ```

  **Реализация C:** [kann.c:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-619)

  Источник: [kann.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-230) · [LMX adapter: ml.lm2:959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-959)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_cd5a75817eead49e).

  <a id="reading-method-capi_cd5a75817eead49e"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_layer_lstm`](../../docs/core_catalog/bindings/ml.lm2#L1051)

  **Форма вызова [`kann_layer_lstm`](../../docs/core_catalog/bindings/ml.lm2#L1051):**

  ```lm2
  ml.kann\kann_layer_lstm(input_in input_n1 input_rnn_flag)
  ```

  **Реализация C:** [kann.c:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-707)

  Источник: [kann.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-212) · [LMX adapter: ml.lm2:1036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1036)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_84523910109e65c8).

  <a id="reading-method-capi_84523910109e65c8"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_layer_rnn`](../../docs/core_catalog/bindings/ml.lm2#L1058)

  **Форма вызова [`kann_layer_rnn`](../../docs/core_catalog/bindings/ml.lm2#L1058):**

  ```lm2
  ml.kann\kann_layer_rnn(input_in input_n1 input_rnn_flag)
  ```

  **Реализация C:** [kann.c:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-686)

  Источник: [kann.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-211) · [LMX adapter: ml.lm2:1036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1036)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_e9efbc4031a6bc95).

  <a id="reading-method-capi_e9efbc4031a6bc95"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_layer_rnn2`](../../docs/core_catalog/bindings/ml.lm2#L982)

  **Форма вызова [`kann_layer_rnn2`](../../docs/core_catalog/bindings/ml.lm2#L982):**

  ```lm2
  ml.kann\kann_layer_rnn2(input_offset input_par input_in input_h0 input_rnn_flag)
  ```

  **Реализация C:** [kann.c:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-601)

  Источник: [kann.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-229) · [LMX adapter: ml.lm2:959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-959)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_1b39da2d0e0285b7).

  <a id="reading-method-capi_1b39da2d0e0285b7"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_rnn_end`](../../docs/core_catalog/bindings/ml.lm2#L1695)

  **Форма вызова [`kann_rnn_end`](../../docs/core_catalog/bindings/ml.lm2#L1695):**

  ```lm2
  ml.kann\kann_rnn_end(input_a)
  ```

  **Реализация C:** [kann.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-218)

  Источник: [kann.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-180) · [LMX adapter: ml.lm2:1679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1679)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_9a5589fb03d23b7d).

  <a id="reading-method-capi_9a5589fb03d23b7d"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_rnn_start`](../../docs/core_catalog/bindings/ml.lm2#L1701)

  Подготовьте RNN к непрерывной подаче.

  **Форма вызова [`kann_rnn_start`](../../docs/core_catalog/bindings/ml.lm2#L1701):**

  ```lm2
  ml.kann\kann_rnn_start(input_a)
  ```

  **Реализация C:** [kann.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-202)

  Источник: [kann.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-173) · [LMX adapter: ml.lm2:1679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1679) · [kann.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-178) · [LMX adapter: ml.lm2:1679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1679)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_93e9f7f09fae7151).

  <a id="reading-method-capi_93e9f7f09fae7151"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.lstm_cell_free`](../../docs/core_catalog/bindings/ml.lm2#L6550)

  **Форма вызова [`lstm_cell_free`](../../docs/core_catalog/bindings/ml.lm2#L6550):**

  ```lm2
  ml.nnom\lstm_cell_free(input_cell)
  ```

  **Реализация C:** [nnom_lstm_cell.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=ru#line-57)

  Источник: [nnom_lstm_cell.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_lstm_cell.h&lang=ru#line-56) · [LMX adapter: ml.lm2:6529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6529)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_f44b3b92028ee8aa).

  <a id="reading-method-capi_f44b3b92028ee8aa"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.lstm_cell_q7_q15_build`](../../docs/core_catalog/bindings/ml.lm2#L6556)

  buffer состояния и форма вычислительного buffer ячейки

  **Форма вызова [`lstm_cell_q7_q15_build`](../../docs/core_catalog/bindings/ml.lm2#L6556):**

  ```lm2
  ml.nnom\lstm_cell_q7_q15_build(input_cell)
  ```

  **Реализация C:** [nnom_lstm_cell.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=ru#line-87)

  Источник: [nnom_lstm_cell.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=ru#line-86) · [nnom_lstm_cell.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_lstm_cell.h&lang=ru#line-57) · [LMX adapter: ml.lm2:6529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6529)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_bce640b5ca2ea43a).

  <a id="reading-method-capi_bce640b5ca2ea43a"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.lstm_cell_q7_q15_run`](../../docs/core_catalog/bindings/ml.lm2#L6562)

  Q7 ввод-вывод Q7 веса Q15 состояния и промежуточный buffer

  **Форма вызова [`lstm_cell_q7_q15_run`](../../docs/core_catalog/bindings/ml.lm2#L6562):**

  ```lm2
  ml.nnom\lstm_cell_q7_q15_run(input_cell)
  ```

  **Реализация C — варианты исходников:** [nnom_lstm_cell.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=ru#line-121) · [nnom_lstm_cell.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=ru#line-230)

  Источник: [nnom_lstm_cell.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=ru#line-118) · [nnom_lstm_cell.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_lstm_cell.h&lang=ru#line-58) · [LMX adapter: ml.lm2:6529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6529)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_44b0f0afab157e7f).

  <a id="reading-method-capi_44b0f0afab157e7f"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.lstm_cell_s`](../../docs/core_catalog/bindings/ml.lm2#L6015)

  LSTM

  **Форма вызова [`lstm_cell_s`](../../docs/core_catalog/bindings/ml.lm2#L6015):**

  ```lm2
  ml.nnom\lstm_cell_s(input_config)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LSTM RNN
  unit = форма вывода, type активации

  </details>

  **Реализация C:** [nnom_lstm_cell.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=ru#line-30)

  Источник: [nnom_lstm_cell.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=ru#line-27) · [nnom_lstm_cell.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_lstm_cell.h&lang=ru#line-53) · [LMX adapter: ml.lm2:6008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6008)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_235e70255d7117bf).

  <a id="reading-method-capi_235e70255d7117bf"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.rnn_build`](../../docs/core_catalog/bindings/ml.lm2#L6372)

  **Форма вызова [`rnn_build`](../../docs/core_catalog/bindings/ml.lm2#L6372):**

  ```lm2
  ml.nnom\rnn_build(input_layer)
  ```

  **Реализация C:** [nnom_rnn.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_rnn.c&lang=ru#line-85)

  Источник: [nnom_rnn.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_rnn.h&lang=ru#line-78) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_5fe943347f07293d).

  <a id="reading-method-capi_5fe943347f07293d"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.rnn_free`](../../docs/core_catalog/bindings/ml.lm2#L6377)

  **Форма вызова [`rnn_free`](../../docs/core_catalog/bindings/ml.lm2#L6377):**

  ```lm2
  ml.nnom\rnn_free(input_layer)
  ```

  **Реализация C:** [nnom_rnn.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_rnn.c&lang=ru#line-72)

  Источник: [nnom_rnn.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_rnn.h&lang=ru#line-79) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_5db5e62420f1d8c5).

  <a id="reading-method-capi_5db5e62420f1d8c5"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.rnn_run`](../../docs/core_catalog/bindings/ml.lm2#L6382)

  **Форма вызова [`rnn_run`](../../docs/core_catalog/bindings/ml.lm2#L6382):**

  ```lm2
  ml.nnom\rnn_run(input_layer)
  ```

  **Реализация C:** [nnom_rnn.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_rnn.c&lang=ru#line-135)

  Источник: [nnom_rnn.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_rnn.h&lang=ru#line-77) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_9a63beb3031bf751).

  <a id="reading-method-capi_9a63beb3031bf751"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.rnn_s`](../../docs/core_catalog/bindings/ml.lm2#L5293)

  слой рнн

  **Форма вызова [`rnn_s`](../../docs/core_catalog/bindings/ml.lm2#L5293):**

  ```lm2
  ml.nnom\rnn_s(input_cell input_config)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  RNN

  </details>

  **Реализация C:** [nnom_rnn.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_rnn.c&lang=ru#line-27)

  Источник: [nnom_rnn.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_rnn.c&lang=ru#line-26) · [nnom_rnn.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_rnn.h&lang=ru#line-74) · [LMX adapter: ml.lm2:5285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5285)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_3f3e7ecf1eef7dd3).

  <a id="reading-method-capi_3f3e7ecf1eef7dd3"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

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

- [`ml.BaseLayer`](../../docs/core_catalog/bindings/ml.lm2#L5819)

  **Форма вызова [`BaseLayer`](../../docs/core_catalog/bindings/ml.lm2#L5819):**

  ```lm2
  ml.nnom\BaseLayer()
  ```

  **Реализация C:** [nnom_baselayer.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=ru#line-32)

  Источник: [nnom_baselayer.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_baselayer.h&lang=ru#line-37) · [LMX adapter: ml.lm2:5814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5814)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_879a6f3c3a9ac4b5).

  <a id="reading-method-capi_879a6f3c3a9ac4b5"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.Dense`](../../docs/core_catalog/bindings/ml.lm2#L5680)

  полностью связный, плотный

  **Форма вызова [`Dense`](../../docs/core_catalog/bindings/ml.lm2#L5680):**

  ```lm2
  ml.nnom\Dense(input_output_unit input_w input_b)
  ```

  **Реализация C:** [nnom_dense.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dense.c&lang=ru#line-72)

  Источник: [nnom_layers.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-118) · [LMX adapter: ml.lm2:5670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5670) · [nnom_dense.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dense.h&lang=ru#line-57) · [LMX adapter: ml.lm2:5670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5670)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b5a683238367e985).

  <a id="reading-method-capi_b5a683238367e985"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.Input`](../../docs/core_catalog/bindings/ml.lm2#L4193)

  API слоев ****** (сводка по файлам каждого отдельного слоя)

  **Форма вызова [`Input`](../../docs/core_catalog/bindings/ml.lm2#L4193):**

  ```lm2
  ml.nnom\Input(input_input_shape input_p_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ввод/вывод

  </details>

  **Реализация C:** [nnom_input.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_input.c&lang=ru#line-73)

  Источник: [nnom_layers.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-70) · [LMX adapter: ml.lm2:4185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4185) · [nnom_input.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_input.h&lang=ru#line-50) · [LMX adapter: ml.lm2:4185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4185)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b3305d4318f040dc).

  <a id="reading-method-capi_b3305d4318f040dc"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.Output`](../../docs/core_catalog/bindings/ml.lm2#L4204)

  **Форма вызова [`Output`](../../docs/core_catalog/bindings/ml.lm2#L4204):**

  ```lm2
  ml.nnom\Output(input_output_shape input_p_buf)
  ```

  **Реализация C:** [nnom_output.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_output.c&lang=ru#line-37)

  Источник: [nnom_output.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_output.h&lang=ru#line-37) · [LMX adapter: ml.lm2:4197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4197)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_7b968485d5f1165c).

  <a id="reading-method-capi_7b968485d5f1165c"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.baselayer_s`](../../docs/core_catalog/bindings/ml.lm2#L6003)

  API

  **Форма вызова [`baselayer_s`](../../docs/core_catalog/bindings/ml.lm2#L6003):**

  ```lm2
  ml.nnom\baselayer_s(input_config)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  этот слой копирует входные данные на выходные

  </details>

  **Реализация C:** [nnom_baselayer.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=ru#line-24)

  Источник: [nnom_baselayer.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=ru#line-22) · [nnom_baselayer.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_baselayer.h&lang=ru#line-35) · [LMX adapter: ml.lm2:5997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5997)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_85e99524301a214e).

  <a id="reading-method-capi_85e99524301a214e"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.check_model_version`](../../docs/core_catalog/bindings/ml.lm2#L6711)

  проверить версию

  **Форма вызова [`check_model_version`](../../docs/core_catalog/bindings/ml.lm2#L6711):**

  ```lm2
  ml.nnom\check_model_version(input_model_version)
  ```

  <a id="worked-capi_b59815fbe3f89038"></a>
  **Пример на LMX · `check_model_version`**

  Вызовем `check_model_version` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :ml.nnom\nnom_status_t ml.nnom\check_model_version(model_version)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [nnom.c:1091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-1091)

  Источник: [nnom.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-401) · [LMX adapter: ml.lm2:6705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6705) · [nnom.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-402) · [LMX adapter: ml.lm2:6705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6705)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b59815fbe3f89038).

  <a id="reading-method-capi_b59815fbe3f89038"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.default_build`](../../docs/core_catalog/bindings/ml.lm2#L6273)

  method

  **Форма вызова [`default_build`](../../docs/core_catalog/bindings/ml.lm2#L6273):**

  ```lm2
  ml.nnom\default_build(input_layer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это вызов, пока форма вывода не определена.
  это установит выходную форму так же, как и входную форму, и установит только основной IO, его, конечно, нельзя использовать в качестве первого слоя...

  </details>

  **Реализация C:** [nnom_baselayer.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=ru#line-64)

  Источник: [nnom_baselayer.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=ru#line-61) · [nnom_baselayer.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_baselayer.h&lang=ru#line-31) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_ec892534d84d7f2d).

  <a id="reading-method-capi_ec892534d84d7f2d"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.dense_build`](../../docs/core_catalog/bindings/ml.lm2#L6284)

  **Форма вызова [`dense_build`](../../docs/core_catalog/bindings/ml.lm2#L6284):**

  ```lm2
  ml.nnom\dense_build(input_layer)
  ```

  **Реализация C:** [nnom_dense.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dense.c&lang=ru#line-138)

  Источник: [nnom_dense.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dense.h&lang=ru#line-52) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_261d3653ea76cab2).

  <a id="reading-method-capi_261d3653ea76cab2"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.dense_run`](../../docs/core_catalog/bindings/ml.lm2#L6295)

  **Форма вызова [`dense_run`](../../docs/core_catalog/bindings/ml.lm2#L6295):**

  ```lm2
  ml.nnom\dense_run(input_layer)
  ```

  **Реализация C:** [nnom_dense.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dense.c&lang=ru#line-190)

  Источник: [nnom_dense.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dense.h&lang=ru#line-53) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_d88ace2fc91d6e4e).

  <a id="reading-method-capi_d88ace2fc91d6e4e"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.dense_s`](../../docs/core_catalog/bindings/ml.lm2#L5927)

  API

  **Форма вызова [`dense_s`](../../docs/core_catalog/bindings/ml.lm2#L5927):**

  ```lm2
  ml.nnom\dense_s(input_config)
  ```

  **Реализация C:** [nnom_dense.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dense.c&lang=ru#line-27)

  Источник: [nnom_dense.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dense.h&lang=ru#line-55) · [LMX adapter: ml.lm2:5921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5921) · [nnom_dense.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dense.h&lang=ru#line-56) · [LMX adapter: ml.lm2:5921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5921)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_17718a848611767f).

  <a id="reading-method-capi_17718a848611767f"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.forward_propagation`](../../docs/core_catalog/bindings/ml.lm2#L131)

  **Форма вызова [`forward_propagation`](../../docs/core_catalog/bindings/ml.lm2#L131):**

  ```lm2
  ml.afan_neural_network\forward_propagation(input_network input_input)
  ```

  **Реализация C:** [neural_network.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-145)

  Источник: [neural_network.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=ru#line-50) · [LMX adapter: ml.lm2:124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-124)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#method-capi_ed0faad8871e1ca0).

  <a id="reading-method-capi_ed0faad8871e1ca0"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

  <a id="scenario-more_science_linear_neuron"></a>
  **Нейрон с заданными весом и смещением**

  Создадим входной и выходной слои по одному нейрону. Для линейной активации зададим вес 2 и смещение 1, чтобы сеть вычисляла y=2x+1.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/micro_mlp_afan_neural_network.lm2"

  LinearNeuron:
      return: int
      run:
          sizes :[2]int [1, 1]
          input :[1]double [3]
          net :@ml.afan_neural_network\NeuralNetwork ml.create_network(2 @sizes[0] micro_mlp_afan_neural_network.linearActivation() micro_mlp_afan_neural_network.meanSquaredError())
          standard.assert(net != 0)
          net\layers[1]\neurons[0]\weights[0] := 2
          net\layers[1]\neurons[0]\bias := 1
          ml.forward_propagation(net @input[0])
          standard.assert(net\layers[1]\neurons[0]\output = 7)
          ml.free_network(net)
          standard.puts("linear neuron: 2 * 3 + 1 = 7")
          return: 0
  ```

  На входе 3 сеть возвращает 7. Явные параметры делают результат независимым от случайной инициализации; память сети освобождается.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_linear_neuron.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_linear_neuron.lm3&lang=ru&ref=main#line-1)

- [`ml.input_build`](../../docs/core_catalog/bindings/ml.lm2#L6329)

  method

  **Форма вызова [`input_build`](../../docs/core_catalog/bindings/ml.lm2#L6329):**

  ```lm2
  ml.nnom\input_build(input_layer)
  ```

  **Реализация C:** [nnom_input.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_input.c&lang=ru#line-111)

  Источник: [nnom_input.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_input.h&lang=ru#line-44) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190) · [nnom_input.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_input.h&lang=ru#line-45) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_eada87de9c55a63c).

  <a id="reading-method-capi_eada87de9c55a63c"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.input_run`](../../docs/core_catalog/bindings/ml.lm2#L6335)

  бежать

  **Форма вызова [`input_run`](../../docs/core_catalog/bindings/ml.lm2#L6335):**

  ```lm2
  ml.nnom\input_run(input_layer)
  ```

  **Реализация C:** [nnom_input.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_input.c&lang=ru#line-126)

  Источник: [nnom_layers.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-151) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190) · [nnom_input.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_input.h&lang=ru#line-46) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_365637df43c4e0d0).

  <a id="reading-method-capi_365637df43c4e0d0"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.input_s`](../../docs/core_catalog/bindings/ml.lm2#L5986)

  API

  **Форма вызова [`input_s`](../../docs/core_catalog/bindings/ml.lm2#L5986):**

  ```lm2
  ml.nnom\input_s(input_config)
  ```

  **Реализация C:** [nnom_input.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_input.c&lang=ru#line-22)

  Источник: [nnom_input.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_input.h&lang=ru#line-48) · [LMX adapter: ml.lm2:5980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5980) · [nnom_input.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_input.h&lang=ru#line-49) · [LMX adapter: ml.lm2:5980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5980)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_797ff6c24f1b6fac).

  <a id="reading-method-capi_797ff6c24f1b6fac"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_layer_dense`](../../docs/core_catalog/bindings/ml.lm2#L1006)

  **Форма вызова [`kann_layer_dense`](../../docs/core_catalog/bindings/ml.lm2#L1006):**

  ```lm2
  ml.kann\kann_layer_dense(input_in input_n1)
  ```

  **Реализация C:** [kann.c:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-682)

  Источник: [kann.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-208) · [LMX adapter: ml.lm2:999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-999)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_5937fef36b75437e).

  <a id="reading-method-capi_5937fef36b75437e"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_layer_dense2`](../../docs/core_catalog/bindings/ml.lm2#L939)

  **Форма вызова [`kann_layer_dense2`](../../docs/core_catalog/bindings/ml.lm2#L939):**

  ```lm2
  ml.kann\kann_layer_dense2(input_offset input_par input_in input_n1)
  ```

  **Реализация C:** [kann.c:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-568)

  Источник: [kann.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-226) · [LMX adapter: ml.lm2:927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-927)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_f1ef295ef8008cfc).

  <a id="reading-method-capi_f1ef295ef8008cfc"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_layer_dropout`](../../docs/core_catalog/bindings/ml.lm2#L994)

  **Форма вызова [`kann_layer_dropout`](../../docs/core_catalog/bindings/ml.lm2#L994):**

  ```lm2
  ml.kann\kann_layer_dropout(input_t input_r)
  ```

  **Реализация C:** [kann.c:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-683)

  Источник: [kann.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-209) · [LMX adapter: ml.lm2:987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-987)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_9fa3884abd5fdc76).

  <a id="reading-method-capi_9fa3884abd5fdc76"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_layer_dropout2`](../../docs/core_catalog/bindings/ml.lm2#L922)

  **Форма вызова [`kann_layer_dropout2`](../../docs/core_catalog/bindings/ml.lm2#L922):**

  ```lm2
  ml.kann\kann_layer_dropout2(input_offset input_par input_t input_r)
  ```

  **Реализация C:** [kann.c:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-578)

  Источник: [kann.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-227) · [LMX adapter: ml.lm2:910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-910)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_d785943dd9d0e262).

  <a id="reading-method-capi_d785943dd9d0e262"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_layer_input`](../../docs/core_catalog/bindings/ml.lm2#L480)

  общие слои

  **Форма вызова [`kann_layer_input`](../../docs/core_catalog/bindings/ml.lm2#L480):**

  ```lm2
  ml.kann\kann_layer_input(input_n1)
  ```

  **Реализация C:** [kann.c:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-675)

  Источник: [kann.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-206) · [LMX adapter: ml.lm2:474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-474) · [kann.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-207) · [LMX adapter: ml.lm2:474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-474)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_3b7ed1a0529eb21b).

  <a id="reading-method-capi_3b7ed1a0529eb21b"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.model_compile`](../../docs/core_catalog/bindings/ml.lm2#L5246)

  скомпилировать как функциональную модель

  **Форма вызова [`model_compile`](../../docs/core_catalog/bindings/ml.lm2#L5246):**

  ```lm2
  ml.nnom\model_compile(input_m input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  compiler можно использовать как для последовательной, так и для функциональной модели.
  выходной слой является необязательным только тогда, когда модель представляет собой одну выходную модель. В этом случае, если выход = NULL, компиляция сможет найти его самостоятельно.

  </details>

  **Реализация C:** [nnom.c:923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-923)

  Источник: [nnom.c:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-920) · [nnom.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-395) · [LMX adapter: ml.lm2:5237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5237)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_6f9957fd5ab7ac5b).

  <a id="reading-method-capi_6f9957fd5ab7ac5b"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.model_io_format`](../../docs/core_catalog/bindings/ml.lm2#L6480)

  **Форма вызова [`model_io_format`](../../docs/core_catalog/bindings/ml.lm2#L6480):**

  ```lm2
  ml.nnom\model_io_format(input_m)
  ```

  **Реализация C:** [nnom_utils.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-376)

  Источник: [nnom_utils.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=ru#line-85) · [LMX adapter: ml.lm2:6464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6464)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_4af639a35d49546d).

  <a id="reading-method-capi_4af639a35d49546d"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.model_run`](../../docs/core_catalog/bindings/ml.lm2#L6454)

  сделать прогноз

  **Форма вызова [`model_run`](../../docs/core_catalog/bindings/ml.lm2#L6454):**

  ```lm2
  ml.nnom\model_run(input_m)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  запустить все слои.

  </details>

  **Реализация C:** [nnom.c:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-1070)

  Источник: [nnom.c:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-1069) · [nnom.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-397) · [LMX adapter: ml.lm2:6448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6448)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_bfc2dba0cdc0c6c2).

  <a id="reading-method-capi_bfc2dba0cdc0c6c2"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.model_set_callback`](../../docs/core_catalog/bindings/ml.lm2#L5214)

  callback, вызываемый после завершения вычислений каждого слоя. этот callback должен возвращать NN_SUCCESS для непрерывного запуска модели. в противном случае модель будет возвращена с кодом ERROR. эта function возвращает NN_LENGTH_ERROR, если callback уже установлен на другое.

  **Форма вызова [`model_set_callback`](../../docs/core_catalog/bindings/ml.lm2#L5214):**

  ```lm2
  ml.nnom\model_set_callback(input_m input_layer_callback)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  callback, вызываемый после завершения вычислений каждого слоя.

  </details>

  **Реализация C:** [nnom.c:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-1076)

  Источник: [nnom.c:1075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-1075) · [nnom.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-404) · [LMX adapter: ml.lm2:5203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5203)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_cfe9fa3a0141f2d4).

  <a id="reading-method-capi_cfe9fa3a0141f2d4"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.model_stat`](../../docs/core_catalog/bindings/ml.lm2#L6485)

  **Форма вызова [`model_stat`](../../docs/core_catalog/bindings/ml.lm2#L6485):**

  ```lm2
  ml.nnom\model_stat(input_m)
  ```

  **Реализация C:** [nnom_utils.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-338)

  Источник: [nnom_utils.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=ru#line-83) · [LMX adapter: ml.lm2:6464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6464)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_32bbf2f276fc0b62).

  <a id="reading-method-capi_32bbf2f276fc0b62"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.new_model`](../../docs/core_catalog/bindings/ml.lm2#L6444)

  API модели создают или инициализируют модель

  **Форма вызова [`new_model`](../../docs/core_catalog/bindings/ml.lm2#L6444):**

  ```lm2
  ml.nnom\new_model(input_m)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  когда model=NULL, создается новая последовательная модель.

  </details>

  **Реализация C:** [nnom.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-271)

  Источник: [nnom.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-270) · [nnom.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-390) · [LMX adapter: ml.lm2:6438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6438)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_498bf0d217341b38).

  <a id="reading-method-capi_498bf0d217341b38"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnom_predict`](../../docs/core_catalog/bindings/ml.lm2#L5261)

  -------------------------------

  **Форма вызова [`nnom_predict`](../../docs/core_catalog/bindings/ml.lm2#L5261):**

  ```lm2
  ml.nnom\nnom_predict(input_m input_label input_prob)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  автономное прогнозирование API, этот API проверяет один набор данных, возвращает прогноз, возвращает прогнозируемую метку, возвращает NN_ARGUMENT_ERROR, если ошибка parameter

  автономный прогноз API этот API проверяет один набор данных, возвращает прогноз

  </details>

  **Реализация C:** [nnom_utils.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-258)

  Источник: [nnom_utils.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-256) · [nnom_utils.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=ru#line-75) · [LMX adapter: ml.lm2:5251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5251)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_9bb8b97fe73956c4).

  <a id="reading-method-capi_9bb8b97fe73956c4"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.output_build`](../../docs/core_catalog/bindings/help/nnom_nnom.md#method-capi_f75e4129521a3dce)

  method

  **Форма вызова `output_build`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [nnom_output.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_output.h&lang=ru#line-31) · [Описание LMX: nnom_nnom.lmx:278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnnom_nnom.lmx&lang=ru#line-278) · [nnom_output.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_output.h&lang=ru#line-32) · [Описание LMX: nnom_nnom.lmx:278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnnom_nnom.lmx&lang=ru#line-278)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_f75e4129521a3dce).

  <a id="reading-method-capi_f75e4129521a3dce"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.output_run`](../../docs/core_catalog/bindings/ml.lm2#L6356)

  **Форма вызова [`output_run`](../../docs/core_catalog/bindings/ml.lm2#L6356):**

  ```lm2
  ml.nnom\output_run(input_layer)
  ```

  **Реализация C:** [nnom_output.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_output.c&lang=ru#line-51)

  Источник: [nnom_output.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_output.h&lang=ru#line-33) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_a9a3ade886a2bd94).

  <a id="reading-method-capi_a9a3ade886a2bd94"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.output_s`](../../docs/core_catalog/bindings/ml.lm2#L5992)

  API

  **Форма вызова [`output_s`](../../docs/core_catalog/bindings/ml.lm2#L5992):**

  ```lm2
  ml.nnom\output_s(input_config)
  ```

  **Реализация C:** [nnom_output.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_output.c&lang=ru#line-23)

  Источник: [nnom_output.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_output.h&lang=ru#line-35) · [LMX adapter: ml.lm2:5980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5980) · [nnom_output.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_output.h&lang=ru#line-36) · [LMX adapter: ml.lm2:5980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5980)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_ecbc3275ff6b24d8).

  <a id="reading-method-capi_ecbc3275ff6b24d8"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.prediction_create`](../../docs/core_catalog/bindings/ml.lm2#L5232)

  создать модель входных данных прогнозирования, pointer buf на выходные данные softwmax (временно, это можно извлечь из модели), размер выходных данных softmax (количество меток), верхний k, который необходимо записать.

  **Форма вызова [`prediction_create`](../../docs/core_catalog/bindings/ml.lm2#L5232):**

  ```lm2
  ml.nnom\prediction_create(input_m input_buf_prediction input_label_num input_top_k_size)
  ```

  **Реализация C:** [nnom_utils.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-64)

  Источник: [nnom_utils.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-60) · [nnom_utils.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=ru#line-47) · [LMX adapter: ml.lm2:5219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5219)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b25a2c00478f9bf8).

  <a id="reading-method-capi_b25a2c00478f9bf8"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.prediction_end`](../../docs/core_catalog/bindings/ml.lm2#L6503)

  отметить завершение прогноза

  **Форма вызова [`prediction_end`](../../docs/core_catalog/bindings/ml.lm2#L6503):**

  ```lm2
  ml.nnom\prediction_end(input_pre)
  ```

  **Реализация C:** [nnom_utils.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-166)

  Источник: [nnom_utils.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=ru#line-60) · [LMX adapter: ml.lm2:6490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6490) · [nnom_utils.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=ru#line-61) · [LMX adapter: ml.lm2:6490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6490)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_3089477e869b9d37).

  <a id="reading-method-capi_3089477e869b9d37"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.prediction_matrix`](../../docs/core_catalog/bindings/ml.lm2#L6510)

  распечатать матрицу

  **Форма вызова [`prediction_matrix`](../../docs/core_catalog/bindings/ml.lm2#L6510):**

  ```lm2
  ml.nnom\prediction_matrix(input_pre)
  ```

  **Реализация C:** [nnom_utils.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-178)

  Источник: [nnom_utils.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=ru#line-66) · [LMX adapter: ml.lm2:6490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6490) · [nnom_utils.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=ru#line-67) · [LMX adapter: ml.lm2:6490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6490)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_184b12dbf19edc84).

  <a id="reading-method-capi_184b12dbf19edc84"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.prediction_run`](../../docs/core_catalog/bindings/ml.lm2#L5280)

  после того, как новые данные установлены во входных данных канала для прогнозирования, введите текущую метку (диапазон от 0 до общего количества меток -1) (текущие входные данные должны быть установлены пользователем вручную во input buffer модели.)

  **Форма вызова [`prediction_run`](../../docs/core_catalog/bindings/ml.lm2#L5280):**

  ```lm2
  ml.nnom\prediction_run(input_pre input_true_label input_predict_label input_prob)
  ```

  **Реализация C:** [nnom_utils.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-88)

  Источник: [nnom_utils.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-84) · [nnom_utils.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=ru#line-58) · [LMX adapter: ml.lm2:5266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5266)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_9d79686e9c412ecd).

  <a id="reading-method-capi_9d79686e9c412ecd"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.prediction_top_k`](../../docs/core_catalog/bindings/ml.lm2#L6524)

  распечатать топ-к

  **Форма вызова [`prediction_top_k`](../../docs/core_catalog/bindings/ml.lm2#L6524):**

  ```lm2
  ml.nnom\prediction_top_k(input_pre)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  топ-к

  </details>

  **Реализация C:** [nnom_utils.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-209)

  Источник: [nnom_utils.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-208) · [nnom_utils.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=ru#line-69) · [LMX adapter: ml.lm2:6490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6490)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_ab902d08ea3043b2).

  <a id="reading-method-capi_ab902d08ea3043b2"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.xtpredict`](../../docs/core_catalog/bindings/ml.lm2#L7518)

  **Форма вызова [`xtpredict`](../../docs/core_catalog/bindings/ml.lm2#L7518):**

  ```lm2
  ml.tinn\xtpredict(input_arg1 input_in)
  ```

  **Реализация C:** [Tinn.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=ru#line-97)

  Источник: [Tinn.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=ru#line-28) · [LMX adapter: ml.lm2:7511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7511)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_tinn.ru.md#method-capi_443aee4db27f1894).

  <a id="reading-method-capi_443aee4db27f1894"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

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
          net :ml.tinn\Tinn ml.xtbuild(1 1 1)
          standard.assert(net\w != 0 && net\b != 0 && net\h != 0 && net\o != 0)
          net\w[0] := 0.5
          net\x[0] := 2
          net\b[0] := 0
          net\b[1] := -1
          input :[1]float [2]
          const: out :@float ml.xtpredict(net @input[0])
          double:
              hidden := 1 / (1 + math.exp(-1.0))
              expected := 1 / (1 + math.exp(-(2 * hidden - 1)))
          standard.assert(math.fabs(net\h[0] - hidden) < 1e-6)
          standard.assert(math.fabs(out[0] - expected) < 1e-6)
          ml.xtfree(net)
          standard.puts("hidden = 0.731059; output = 0.613516")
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

- [`ml.Lambda`](../../docs/core_catalog/bindings/ml.lm2#L4074)

  Лямбда-слои

  **Форма вызова [`Lambda`](../../docs/core_catalog/bindings/ml.lm2#L4074):**

  ```lm2
  ml.nnom\Lambda(input_run input_build input_free input_parameters)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  TODO: расширено до нескольких слоев IO.

  </details>

  **Реализация C:** [nnom_lambda.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lambda.c&lang=ru#line-35)

  Источник: [nnom_lambda.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lambda.c&lang=ru#line-34) · [nnom_layers.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-122) · [LMX adapter: ml.lm2:4061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4061)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_777da4b86c1089c7).

  <a id="reading-method-capi_777da4b86c1089c7"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.border`](../../docs/core_catalog/bindings/ml.lm2#L6700)

  **Форма вызова [`border`](../../docs/core_catalog/bindings/ml.lm2#L6700):**

  ```lm2
  ml.nnom\border(input_top input_bottom input_left input_right)
  ```

  **Реализация C:** [nnom_layers.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=ru#line-49)

  Источник: [nnom_layers.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-32) · [LMX adapter: ml.lm2:6692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6692)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_0a0a3d75f0798008).

  <a id="reading-method-capi_0a0a3d75f0798008"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.compute_error`](../../docs/core_catalog/bindings/ml.lm2#L59)

  **Пример LMX:**

  ```lm2
  ml.afan_neural_network\compute_error(3.0 1.0)
  ```

  Ожидаемый результат — `2.0`.

  **Форма вызова [`compute_error`](../../docs/core_catalog/bindings/ml.lm2#L59):**

  ```lm2
  ml.afan_neural_network\compute_error(input_output input_expected_output)
  ```

  **Реализация C:** [neural_network.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-141)

  Источник: [neural_network.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=ru#line-56) · [LMX adapter: ml.lm2:53](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-53)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#method-capi_c55981e6d1e00d43).

  <a id="reading-method-capi_c55981e6d1e00d43"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.create_network`](../../docs/core_catalog/bindings/ml.lm2#L107)

  Создано afan на 2024/7/6.

  **Форма вызова [`create_network`](../../docs/core_catalog/bindings/ml.lm2#L107):**

  ```lm2
  ml.afan_neural_network\create_network(input_num_layers input_neurons_per_layer input_activation input_lossFunction)
  ```

  **Реализация C:** [neural_network.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-7)

  Источник: [neural_network.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-1) · [neural_network.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=ru#line-47) · [LMX adapter: ml.lm2:95](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-95)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#method-capi_f72c89f5c15a80d2).

  <a id="reading-method-capi_f72c89f5c15a80d2"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.default_run`](../../docs/core_catalog/bindings/ml.lm2#L6279)

  просто скопируйте ввод в вывод

  **Форма вызова [`default_run`](../../docs/core_catalog/bindings/ml.lm2#L6279):**

  ```lm2
  ml.nnom\default_run(input_layer)
  ```

  **Реализация C:** [nnom_baselayer.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=ru#line-83)

  Источник: [nnom_baselayer.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=ru#line-82) · [nnom_baselayer.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_baselayer.h&lang=ru#line-33) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_ed2c8d1a532ba749).

  <a id="reading-method-capi_ed2c8d1a532ba749"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.dilation`](../../docs/core_catalog/bindings/ml.lm2#L6649)

  **Форма вызова [`dilation`](../../docs/core_catalog/bindings/ml.lm2#L6649):**

  ```lm2
  ml.nnom\dilation(input_h input_w)
  ```

  **Реализация C:** [nnom_layers.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=ru#line-44)

  Источник: [nnom_layers.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-31) · [LMX adapter: ml.lm2:6643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6643)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_2a1530d01bb3eea1).

  <a id="reading-method-capi_2a1530d01bb3eea1"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.genann_run`](../../docs/core_catalog/bindings/ml.lm2#L340)

  Запускает алгоритм прямой связи для вычисления выходных данных ann.

  **Форма вызова [`genann_run`](../../docs/core_catalog/bindings/ml.lm2#L340):**

  ```lm2
  ml.genann\genann_run(input_ann input_inputs)
  ```

  **Реализация C:** [genann.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-213)

  Источник: [genann.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-88) · [LMX adapter: ml.lm2:332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-332) · [genann.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-89) · [LMX adapter: ml.lm2:332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-332)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_572c79736224574c).

  <a id="reading-method-capi_572c79736224574c"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.initialize_weights`](../../docs/core_catalog/bindings/ml.lm2#L145)

  **Форма вызова [`initialize_weights`](../../docs/core_catalog/bindings/ml.lm2#L145):**

  ```lm2
  ml.afan_neural_network\initialize_weights(input_network input_min input_max)
  ```

  **Реализация C:** [neural_network.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-47)

  Источник: [neural_network.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=ru#line-49) · [LMX adapter: ml.lm2:136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-136) · [neural_network.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#method-capi_6a8dea120ad65df6).

  <a id="reading-method-capi_6a8dea120ad65df6"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.io_init`](../../docs/core_catalog/bindings/ml.lm2#L4266)

  эту function необходимо использовать при назначении ввода-вывода для слоя. потому что io должен знать, кто его владелец.

  **Форма вызова [`io_init`](../../docs/core_catalog/bindings/ml.lm2#L4266):**

  ```lm2
  ml.nnom\io_init(input_owner_layer input_io)
  ```

  **Реализация C:** [nnom_layers.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=ru#line-61)

  Источник: [nnom_layers.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=ru#line-59) · [nnom_layers.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-40) · [LMX adapter: ml.lm2:4257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4257)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_5b1bb39781799f1d).

  <a id="reading-method-capi_5b1bb39781799f1d"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_eval`](../../docs/core_catalog/bindings/ml.lm2#L1395)

  **Форма вызова [`kann_eval`](../../docs/core_catalog/bindings/ml.lm2#L1395):**

  ```lm2
  ml.kann\kann_eval(input_a input_ext_flag input_ext_label)
  ```

  **Реализация C:** [kann.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-192)

  Источник: [kann.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-135) · [LMX adapter: ml.lm2:1386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1386)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_fefcdd6be914f756).

  <a id="reading-method-capi_fefcdd6be914f756"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_eval_out`](../../docs/core_catalog/bindings/ml.lm2#L1675)

  **Форма вызова [`kann_eval_out`](../../docs/core_catalog/bindings/ml.lm2#L1675):**

  ```lm2
  ml.kann\kann_eval_out(input_a)
  ```

  **Реализация C — варианты исходников:** [kann.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-427) · [kann.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-468)

  Источник: [kann.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-136) · [LMX adapter: ml.lm2:1670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1670)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_56a585a92fab5895).

  <a id="reading-method-capi_56a585a92fab5895"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kernel`](../../docs/core_catalog/bindings/ml.lm2#L6655)

  **Форма вызова [`kernel`](../../docs/core_catalog/bindings/ml.lm2#L6655):**

  ```lm2
  ml.nnom\kernel(input_h input_w)
  ```

  **Реализация C:** [nnom_layers.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=ru#line-36)

  Источник: [nnom_layers.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-29) · [LMX adapter: ml.lm2:6643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6643)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_1556cf05071b30c1).

  <a id="reading-method-capi_1556cf05071b30c1"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_fully_connected_mat_q7_vec_q15`](../../docs/core_catalog/bindings/ml.lm2#L4701)

  оригинальная реализация не поддерживает никаких предвзятостей, она будет работать как точка. настроить `bias=NULL` на работу

  **Форма вызова [`local_fully_connected_mat_q7_vec_q15`](../../docs/core_catalog/bindings/ml.lm2#L4701):**

  ```lm2
  ml.nnom\local_fully_connected_mat_q7_vec_q15(input_pV input_pM input_dim_vec input_num_of_rows input_bias_shift input_out_shift input_bias input_pOut input_vec_buffer)
  ```

  **Реализация C:** [nnom_local_q15.c:1236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1236)

  Источник: [nnom_local.h:827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-827) · [LMX adapter: ml.lm2:4683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4683) · [nnom_local.h:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-830) · [LMX adapter: ml.lm2:4683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4683)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_8afbdfa0d3fbb5bd).

  <a id="reading-method-capi_8afbdfa0d3fbb5bd"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_fully_connected_mat_q7_vec_q15_opt`](../../docs/core_catalog/bindings/ml.lm2#L4715)

  **Форма вызова [`local_fully_connected_mat_q7_vec_q15_opt`](../../docs/core_catalog/bindings/ml.lm2#L4715):**

  ```lm2
  ml.nnom\local_fully_connected_mat_q7_vec_q15_opt(input_pV input_pM input_dim_vec input_num_of_rows input_bias_shift input_out_shift input_bias input_pOut input_vec_buffer)
  ```

  **Реализация C:** [nnom_local_q15.c:1118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=ru#line-1118)

  Источник: [nnom_local.h:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-842) · [LMX adapter: ml.lm2:4683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4683) · [nnom_local.c:1264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1264)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_68d40c0480e847a0).

  <a id="reading-method-capi_68d40c0480e847a0"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_fully_connected_q7`](../../docs/core_catalog/bindings/ml.lm2#L5149)

  **Форма вызова [`local_fully_connected_q7`](../../docs/core_catalog/bindings/ml.lm2#L5149):**

  ```lm2
  ml.nnom\local_fully_connected_q7(input_pV input_pM input_dim_vec input_num_of_rows input_bias_shift input_out_shift input_bias input_pOut input_vec_buffer)
  ```

  **Реализация C:** [nnom_local.c:1264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1264)

  Источник: [nnom_local.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-363) · [LMX adapter: ml.lm2:5132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5132) · [nnom_local.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-367) · [LMX adapter: ml.lm2:5132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5132)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_2a6f974d7f1c7032).

  <a id="reading-method-capi_2a6f974d7f1c7032"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

  <a id="scenario-more_science_quantized_dense_relu"></a>
  **Квантованный слой и ReLU**

  Для входа [2,4] используем две строки целочисленных весов [3,1] и [−3,−1]. Выходной сдвиг на один бит делит накопленные суммы на 2; затем ReLU заменяет отрицательные значения нулём.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/ml.lm2"

  QuantizedDenseRelu:
      return: int
      run:
          input :[2]int8_t [2, 4]
          weights :[4]int8_t [3, 1, -3, -1]
          [2]int8_t:
              bias := [0, 0]
              output
          ml.local_fully_connected_q7(@input[0] @weights[0] 2 2 0 1 @bias[0] @output[0] 0)
          standard.assert(output[0] = 5 && output[1] = -5)
          ml.local_relu_q7(@output[0] 2)
          standard.assert(output[0] = 5 && output[1] = 0)
          standard.puts("quantized dense = [5, -5]; ReLU = [5, 0]")
          return: 0
  ```

  Полносвязный слой даёт [5,−5], после ReLU остаётся [5,0]. Пример показывает обработку целочисленных кодов без загрузки модели.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_quantized_dense_relu.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_quantized_dense_relu.lm3&lang=ru&ref=main#line-1)

- [`ml.local_fully_connected_q7_opt`](../../docs/core_catalog/bindings/ml.lm2#L5163)

  **Форма вызова [`local_fully_connected_q7_opt`](../../docs/core_catalog/bindings/ml.lm2#L5163):**

  ```lm2
  ml.nnom\local_fully_connected_q7_opt(input_pV input_pM input_dim_vec input_num_of_rows input_bias_shift input_out_shift input_bias input_pOut input_vec_buffer)
  ```

  **Реализация C:** [nnom_local.c:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1138)

  Источник: [nnom_local.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-353) · [LMX adapter: ml.lm2:5132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5132) · [nnom_local.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-357) · [LMX adapter: ml.lm2:5132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5132)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_befe592940661307).

  <a id="reading-method-capi_befe592940661307"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.sequencial_compile`](../../docs/core_catalog/bindings/ml.lm2#L6460)

  скомпилировать как последовательную модель

  **Форма вызова [`sequencial_compile`](../../docs/core_catalog/bindings/ml.lm2#L6460):**

  ```lm2
  ml.nnom\sequencial_compile(input_m)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это упрощенный API для компиляции моделей с последовательной моделью, только для этого не требуются определенные слои ввода/вывода.

  </details>

  **Реализация C:** [nnom.c:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-999)

  Источник: [nnom.c:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-997) · [nnom.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-393) · [LMX adapter: ml.lm2:6448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6448)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_faa7662c5e79e3f4).

  <a id="reading-method-capi_faa7662c5e79e3f4"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.simple_cell_run`](../../docs/core_catalog/bindings/ml.lm2#L6579)

  def call(self, inputs,states,training=None): prev_output =states[0], если гнездо.is_sequence(states) else

  **Форма вызова [`simple_cell_run`](../../docs/core_catalog/bindings/ml.lm2#L6579):**

  ```lm2
  ml.nnom\simple_cell_run(input_cell)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  h = K.dot(входные данные, self.kernel) h = K.bias_add(h, self.bias)

  h2 = K.dot(prev_output, self.recurrent_kernel) вывод = h + H2 вывод = self.activation(выход)

  new_state = [вывод], если гнездо.is_sequence(составляет) иначе вывод, возврат вывода, new_state

  </details>

  **Реализация C:** [nnom_simple_cell.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=ru#line-115)

  Источник: [nnom_simple_cell.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=ru#line-100) · [nnom_simple_cell.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_simple_cell.h&lang=ru#line-79) · [LMX adapter: ml.lm2:6529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6529)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_dc6075cbe9470eea).

  <a id="reading-method-capi_dc6075cbe9470eea"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.stride`](../../docs/core_catalog/bindings/ml.lm2#L6661)

  **Форма вызова [`stride`](../../docs/core_catalog/bindings/ml.lm2#L6661):**

  ```lm2
  ml.nnom\stride(input_h input_w)
  ```

  <a id="worked-capi_6eac59a1f4032499"></a>
  **Пример на LMX · `stride`**

  Соберём входные данные для `stride` в одном описании метода.

  ```lm2
  ReadStride:
      size_t: h w
      return: ml.nnom\nnom_3d_shape_t
      run:
          return: ml.nnom\stride(h w)
  ```

  При вызове `run` получим значение типа `nnom_3d_shape_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [nnom_layers.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=ru#line-40)

  Источник: [nnom_layers.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-30) · [LMX adapter: ml.lm2:6643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6643)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_6eac59a1f4032499).

  <a id="reading-method-capi_6eac59a1f4032499"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.upsample_run`](../../docs/core_catalog/bindings/ml.lm2#L6422)

  выборка, или так называемая развязка

  **Форма вызова [`upsample_run`](../../docs/core_catalog/bindings/ml.lm2#L6422):**

  ```lm2
  ml.nnom\upsample_run(input_layer)
  ```

  **Реализация C:** [nnom_upsample.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_upsample.c&lang=ru#line-88)

  Источник: [nnom_upsample.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_upsample.c&lang=ru#line-87) · [nnom_upsample.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_upsample.h&lang=ru#line-48) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_43c8894fda28ba9b).

  <a id="reading-method-capi_43c8894fda28ba9b"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="example-capi_c55981e6d1e00d43"></a>
#### Пример на LMX · `compute_error`

Сеть выдала 3 вместо ожидаемой единицы. Оценим ошибку как половину квадрата разности.

```lm2
PredictionLoss:
    return: double
    run:
        double:
            prediction := 3.0, target := 1.0
        return: ml.afan_neural_network\compute_error(prediction target)
```

Разность равна 2, а половина её квадрата тоже равна 2. При совпадении прогноза с целью результат был бы нулевым.

[`compute_error`](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#method-capi_c55981e6d1e00d43) · [Исходные данные](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.help.lm2#L52) · [Проверка вызова](../../docs/core_catalog/bindings/micro_mlp_afan_neural_network.help.lm2#L64)

**Практические примеры**

- [Нейрон с заданными весом и смещением](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#scenario-more_science_linear_neuron)

<a id="family-allocate-4"></a>
### Подготовка и освобождение памяти

**Аргументы:** `m`, `layer`, `network`, `pre` — Модель, слой или связанное состояние для завершения работы и освобождения памяти.

- [`ml.dense_free`](../../docs/core_catalog/bindings/ml.lm2#L6290)

  method

  **Форма вызова [`dense_free`](../../docs/core_catalog/bindings/ml.lm2#L6290):**

  ```lm2
  ml.nnom\dense_free(input_layer)
  ```

  <a id="worked-capi_20b4e6c59593f34b"></a>
  **Пример на LMX · `dense_free`**

  Вызовем `dense_free` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :ml.nnom\nnom_status_t ml.nnom\dense_free(layer)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [nnom_dense.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dense.c&lang=ru#line-177)

  Источник: [nnom_dense.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dense.h&lang=ru#line-50) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190) · [nnom_dense.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dense.h&lang=ru#line-51) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_20b4e6c59593f34b).

  <a id="reading-method-capi_20b4e6c59593f34b"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.free_network`](../../docs/core_catalog/bindings/ml.lm2#L184)

  **Форма вызова [`free_network`](../../docs/core_catalog/bindings/ml.lm2#L184):**

  ```lm2
  ml.afan_neural_network\free_network(input_network)
  ```

  **Реализация C:** [neural_network.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-188)

  Источник: [neural_network.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=ru#line-48) · [LMX adapter: ml.lm2:179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-179)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#method-capi_c8c0c1b569cb694b).

  <a id="reading-method-capi_c8c0c1b569cb694b"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.model_delete`](../../docs/core_catalog/bindings/ml.lm2#L6469)

  удалить модель.

  **Форма вызова [`model_delete`](../../docs/core_catalog/bindings/ml.lm2#L6469):**

  ```lm2
  ml.nnom\model_delete(input_m)
  ```

  **Реализация C:** [nnom.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-374)

  Источник: [nnom.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-399) · [LMX adapter: ml.lm2:6464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6464) · [nnom.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-400) · [LMX adapter: ml.lm2:6464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6464)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_4189e7286b35f95d).

  <a id="reading-method-capi_4189e7286b35f95d"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.model_delete_callback`](../../docs/core_catalog/bindings/ml.lm2#L6475)

  удалить обратный звонок.

  **Форма вызова [`model_delete_callback`](../../docs/core_catalog/bindings/ml.lm2#L6475):**

  ```lm2
  ml.nnom\model_delete_callback(input_m)
  ```

  **Реализация C:** [nnom.c:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-1086)

  Источник: [nnom.c:1085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-1085) · [nnom.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-408) · [LMX adapter: ml.lm2:6464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6464)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_1c37a8f442aa98db).

  <a id="reading-method-capi_1c37a8f442aa98db"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.prediction_delete`](../../docs/core_catalog/bindings/ml.lm2#L6496)

  освободить все ресурсы

  **Форма вызова [`prediction_delete`](../../docs/core_catalog/bindings/ml.lm2#L6496):**

  ```lm2
  ml.nnom\prediction_delete(input_pre)
  ```

  **Реализация C:** [nnom_utils.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=ru#line-173)

  Источник: [nnom_utils.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=ru#line-63) · [LMX adapter: ml.lm2:6490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6490) · [nnom_utils.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=ru#line-64) · [LMX adapter: ml.lm2:6490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6490)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_212adfbffe9e46c0).

  <a id="reading-method-capi_212adfbffe9e46c0"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="family-data-2"></a>
### Данные и сериализация

**Аргументы:** `network`, `filename` — Сеть и имя файла; сохранение читает сеть, загрузка создаёт её из файла.

- [`ml.load_network`](../../docs/core_catalog/bindings/ml.lm2#L48)

  **Форма вызова [`load_network`](../../docs/core_catalog/bindings/ml.lm2#L48):**

  ```lm2
  ml.afan_neural_network\load_network(input_filename)
  ```

  <a id="worked-capi_6dd628d2b2abb103"></a>
  **Пример на LMX · `load_network`**

  Сохраним адрес, возвращённый `load_network`, и проверим его перед обращением к данным.

  ```lm2
  address :@ml.afan_neural_network\NeuralNetwork ml.afan_neural_network\load_network(filename)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [neural_network.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-231)

  Источник: [neural_network.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=ru#line-58) · [LMX adapter: ml.lm2:43](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#method-capi_6dd628d2b2abb103).

  <a id="reading-method-capi_6dd628d2b2abb103"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.save_network`](../../docs/core_catalog/bindings/ml.lm2#L119)

  **Форма вызова [`save_network`](../../docs/core_catalog/bindings/ml.lm2#L119):**

  ```lm2
  ml.afan_neural_network\save_network(input_network input_filename)
  ```

  **Реализация C:** [neural_network.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-201)

  Источник: [neural_network.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=ru#line-57) · [LMX adapter: ml.lm2:112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-112)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#method-capi_f698e816fb4822c1).

  <a id="reading-method-capi_f698e816fb4822c1"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="family-nn-shape-2"></a>
### Преобразования формы

| Аргументы | Назначение и использование |
| --- | --- |
| `h`, `w`, `c` | Высота, ширина и число каналов; размер тензора равен `h × w × c`. |
| `s` | Структура формы, для которой вычисляется число элементов. |

- [`ml.shape`](../../docs/core_catalog/bindings/ml.lm2#L6673)

  недвижимость

  **Форма вызова [`shape`](../../docs/core_catalog/bindings/ml.lm2#L6673):**

  ```lm2
  ml.nnom\shape(input_h input_w input_c)
  ```

  <a id="worked-capi_273b1942fcbf1f15"></a>
  **Пример на LMX · `shape`**

  Соберём входные данные для `shape` в одном описании метода.

  ```lm2
  ReadShape:
      size_t: h w c
      return: ml.nnom\nnom_3d_shape_t
      run:
          return: ml.nnom\shape(h w c)
  ```

  При вызове `run` получим значение типа `nnom_3d_shape_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [nnom_layers.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=ru#line-28)

  Источник: [nnom_layers.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-27) · [LMX adapter: ml.lm2:6665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6665) · [nnom_layers.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-28) · [LMX adapter: ml.lm2:6665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6665)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_273b1942fcbf1f15).

  <a id="reading-method-capi_273b1942fcbf1f15"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.shape_size`](../../docs/core_catalog/bindings/ml.lm2#L6130)

  nnom_qformat_t qformat(int8_t m, int8_t n);

  **Форма вызова [`shape_size`](../../docs/core_catalog/bindings/ml.lm2#L6130):**

  ```lm2
  ml.nnom\shape_size(input_s)
  ```

  **Реализация C:** [nnom_layers.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=ru#line-21)

  Источник: [nnom_layers.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-33) · [LMX adapter: ml.lm2:6124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6124) · [nnom_layers.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-34) · [LMX adapter: ml.lm2:6124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6124)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_dc6db9b05e593795).

  <a id="reading-method-capi_dc6db9b05e593795"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="example-capi_dc6db9b05e593795"></a>
#### Пример на LMX · `shape_size`

Форма тензора задаёт высоту 2, ширину 3 и четыре канала. Сколько чисел нужно для всех пикселей?

```lm2
ImageElements:
    shape :@ml.nnom\nnom_3d_shape_t
    return: size_t
    run:
        return: ml.nnom\shape_size(shape)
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

- [`ml.backward_propagation`](../../docs/core_catalog/bindings/ml.lm2#L159)

  **Форма вызова [`backward_propagation`](../../docs/core_catalog/bindings/ml.lm2#L159):**

  ```lm2
  ml.afan_neural_network\backward_propagation(input_network input_expected_output input_learning_rate)
  ```

  **Реализация C:** [neural_network.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-160)

  Источник: [neural_network.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=ru#line-51) · [LMX adapter: ml.lm2:150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-150)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#method-capi_e56fc63f281e8470).

  <a id="reading-method-capi_e56fc63f281e8470"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.compute_loss`](../../docs/core_catalog/bindings/ml.lm2#L174)

  **Форма вызова [`compute_loss`](../../docs/core_catalog/bindings/ml.lm2#L174):**

  ```lm2
  ml.afan_neural_network\compute_loss(input_output input_expected_output input_length input_loss_function)
  ```

  **Реализация C:** [neural_network.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-99)

  Источник: [neural_network.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=ru#line-54) · [LMX adapter: ml.lm2:164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-164) · [neural_network.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-99)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#method-capi_4c5c719b086d7fe8).

  <a id="reading-method-capi_4c5c719b086d7fe8"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.compute_loss_derivative`](../../docs/core_catalog/bindings/ml.lm2#L90)

  **Форма вызова [`compute_loss_derivative`](../../docs/core_catalog/bindings/ml.lm2#L90):**

  ```lm2
  ml.afan_neural_network\compute_loss_derivative(input_output input_expected_output input_loss_function)
  ```

  <a id="worked-capi_abaccd0c59cda47f"></a>
  **Пример на LMX · `compute_loss_derivative`**

  Измерим отклонение результата `compute_loss_derivative` от опорного значения `reference`.

  ```lm2
  double:
      observed := ml.afan_neural_network\compute_loss_derivative(output expected_output loss_function)
      difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация C:** [neural_network.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=ru#line-127)

  Источник: [neural_network.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=ru#line-55) · [LMX adapter: ml.lm2:82](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-82)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#method-capi_abaccd0c59cda47f).

  <a id="reading-method-capi_abaccd0c59cda47f"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.genann_train`](../../docs/core_catalog/bindings/ml.lm2#L355)

  Выполняет одно резервное обновление.

  **Форма вызова [`genann_train`](../../docs/core_catalog/bindings/ml.lm2#L355):**

  ```lm2
  ml.genann\genann_train(input_ann input_inputs input_desired_outputs input_learning_rate)
  ```

  **Реализация C:** [genann.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-291)

  Источник: [genann.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-91) · [LMX adapter: ml.lm2:345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-345) · [genann.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-92) · [LMX adapter: ml.lm2:345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-345)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_eccad1895adfca02).

  <a id="reading-method-capi_eccad1895adfca02"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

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
          network :@ml.genann\genann ml.genann_init(1 0 0 1)
          standard.assert(network != 0)
          genann.useLinearOutput(network)
          network\weight[0] := 0.0
          network\weight[1] := 0.0
          [1]double:
              input := [2.0]
              desired := [4.0]
          prediction :@double ml.genann_run(network @input[0])
          before :double prediction[0]
          ml.genann_train(network @input[0] @desired[0] 0.1)
          prediction := ml.genann_run(network @input[0])
          after :double prediction[0]
          standard.assert(before = 0.0)
          standard.assert(math.fabs(after - 2.0) < 1e-12)
          standard.assert(math.fabs(desired[0] - after) < math.fabs(desired[0] - before))
          ml.genann_free(network)
          standard.puts("prediction: 0 -> 2; absolute error: 4 -> 2")
          return: 0
  ```

  До обучения ответ равен 0, после одного шага — 2: абсолютная ошибка уменьшается с 4 до 2. Веса заданы явно, поэтому результат не зависит от случайной инициализации; после проверки сеть освобождается.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fgenann-one-learning-step.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fgenann-one-learning-step.lm3&lang=ru&ref=main#line-1)

- [`ml.kann_train_fnn1`](../../docs/core_catalog/bindings/ml.lm2#L1239)

  **Форма вызова [`kann_train_fnn1`](../../docs/core_catalog/bindings/ml.lm2#L1239):**

  ```lm2
  ml.kann\kann_train_fnn1(input_ann input_lr input_mini_size input_max_epoch input_max_drop_streak input_frac_val input_n input__x input__y)
  ```

  **Реализация C:** [kann.c:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-944)

  Источник: [kann.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-234) · [LMX adapter: ml.lm2:1221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1221)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_a12f82b2fd77319c).

  <a id="reading-method-capi_a12f82b2fd77319c"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_train_fnn1b`](../../docs/core_catalog/bindings/ml.lm2#L1264)

  операции в сети с одним входным узлом и одним выходным узлом

  **Форма вызова [`kann_train_fnn1b`](../../docs/core_catalog/bindings/ml.lm2#L1264):**

  ```lm2
  ml.kann\kann_train_fnn1b(input_ann input_lr input_mini_size input_max_epoch input_min_epoch input_max_drop_streak input_frac_val input_n input__x input__y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  **********************************************************
  ** @@XY: более простой API для сети с одним входом/выходом ***
  **************************************************************

  </details>

  **Реализация C:** [kann.c:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-854)

  Источник: [kann.c:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-850) · [kann.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-232) · [LMX adapter: ml.lm2:1244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1244)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_768441b83edb91f6).

  <a id="reading-method-capi_768441b83edb91f6"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.xttrain`](../../docs/core_catalog/bindings/ml.lm2#L7533)

  **Форма вызова [`xttrain`](../../docs/core_catalog/bindings/ml.lm2#L7533):**

  ```lm2
  ml.tinn\xttrain(input_arg1 input_in input_tg input_rate)
  ```

  **Реализация C:** [Tinn.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=ru#line-104)

  Источник: [Tinn.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=ru#line-30) · [LMX adapter: ml.lm2:7523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7523)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_tinn.ru.md#method-capi_4fb2d4d5251fa733).

  <a id="reading-method-capi_4fb2d4d5251fa733"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="example-capi_4fb2d4d5251fa733"></a>
#### Пример на LMX · `xttrain`

В сети Tinn с одним входом, одним скрытым и одним выходным нейроном обнулим веса и смещения. Вход содержит 0, цель равна 0,5. Нулевая скорость обучения сохраняет веса.

```lm2
FixedPrediction:
    network :ml.tinn\Tinn
    const: inputValues :@float
    const: target :@float
    return: float
    run:
        rate :float 0.0
        return: ml.tinn\xttrain(network inputValues target rate)
```

Предсказание равно 0,5, поэтому ошибка равна нулю.

[`xttrain`](../../docs/core_catalog/bindings/help/micro_mlp_tinn.ru.md#method-capi_4fb2d4d5251fa733) · [Исходные данные](../../docs/core_catalog/bindings/micro_mlp_tinn.help.lm2#L65) · [Проверка вызова](../../docs/core_catalog/bindings/micro_mlp_tinn.help.lm2#L86)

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

- [`ml.kad_1minus`](../../docs/core_catalog/bindings/ml.lm2#L1518)

  f(x) = 1 - х

  **Форма вызова [`kad_1minus`](../../docs/core_catalog/bindings/ml.lm2#L1518):**

  ```lm2
  ml.kann\kad_1minus(input_x)
  ```

  **Реализация через макрос:** [kautodiff.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-121) · [тело макроса: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

  Источник: [kautodiff.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-180) · [LMX adapter: ml.lm2:1512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1512)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_493263fca773885a).

  <a id="reading-method-capi_493263fca773885a"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_add`](../../docs/core_catalog/bindings/ml.lm2#L1600)

  operator, принимающие два операнда

  **Форма вызова [`kad_add`](../../docs/core_catalog/bindings/ml.lm2#L1600):**

  ```lm2
  ml.kann\kad_add(input_x input_y)
  ```

  **Реализация через макрос:** [kautodiff.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-102) · [тело макроса: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

  Источник: [kautodiff.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-147) · [LMX adapter: ml.lm2:1593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1593) · [kautodiff.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-148) · [LMX adapter: ml.lm2:1593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1593)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_80dab22db0aeaf31).

  <a id="reading-method-capi_80dab22db0aeaf31"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_avg`](../../docs/core_catalog/bindings/ml.lm2#L681)

  operator, принимающие неопределенное количество операндов (например, объединение в пул)

  **Форма вызова [`kad_avg`](../../docs/core_catalog/bindings/ml.lm2#L681):**

  ```lm2
  ml.kann\kad_avg(input_n input_x)
  ```

  **Реализация C:** [kautodiff.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-240)

  Источник: [kautodiff.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-187) · [LMX adapter: ml.lm2:673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-673) · [kautodiff.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-188) · [LMX adapter: ml.lm2:673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-673)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_6fc5b2ad9b567664).

  <a id="reading-method-capi_6fc5b2ad9b567664"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_avg1d`](../../docs/core_catalog/bindings/ml.lm2#L1100)

  Среднее объединение 1D

  **Форма вызова [`kad_avg1d`](../../docs/core_catalog/bindings/ml.lm2#L1100):**

  ```lm2
  ml.kann\kad_avg1d(input_x input_kernel_size input_stride input_pad)
  ```

  **Реализация C:** [kautodiff.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-216)

  Источник: [kautodiff.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-169) · [LMX adapter: ml.lm2:1089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1089)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_0d27fe4c69897794).

  <a id="reading-method-capi_0d27fe4c69897794"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_ce_bin`](../../docs/core_catalog/bindings/ml.lm2#L1607)

  двоичная кросс-энтропия для (0,1)

  **Форма вызова [`kad_ce_bin`](../../docs/core_catalog/bindings/ml.lm2#L1607):**

  ```lm2
  ml.kann\kad_ce_bin(input_x input_y)
  ```

  **Реализация через макрос:** [kautodiff.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-108) · [тело макроса: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

  Источник: [kautodiff.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-158) · [LMX adapter: ml.lm2:1593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1593)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_1f4d7d8662a7a2f8).

  <a id="reading-method-capi_1f4d7d8662a7a2f8"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_ce_bin_neg`](../../docs/core_catalog/bindings/ml.lm2#L1614)

  двоичная кросс-энтропия для (-1,1)

  **Форма вызова [`kad_ce_bin_neg`](../../docs/core_catalog/bindings/ml.lm2#L1614):**

  ```lm2
  ml.kann\kad_ce_bin_neg(input_x input_y)
  ```

  **Реализация через макрос:** [kautodiff.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-109) · [тело макроса: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

  Источник: [kautodiff.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-159) · [LMX adapter: ml.lm2:1593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1593)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_d1db985db8c3b958).

  <a id="reading-method-capi_d1db985db8c3b958"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_ce_multi`](../../docs/core_catalog/bindings/ml.lm2#L1621)

  многоклассовая кросс-энтропия; x — предсказание, а y — истина

  **Форма вызова [`kad_ce_multi`](../../docs/core_catalog/bindings/ml.lm2#L1621):**

  ```lm2
  ml.kann\kad_ce_multi(input_x input_y)
  ```

  **Реализация через макрос:** [kautodiff.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-107) · [тело макроса: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

  Источник: [kautodiff.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-157) · [LMX adapter: ml.lm2:1593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1593)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_a3b11324a4cc9e7e).

  <a id="reading-method-capi_a3b11324a4cc9e7e"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_ce_multi_weighted`](../../docs/core_catalog/bindings/ml.lm2#L1508)

  **Форма вызова [`kad_ce_multi_weighted`](../../docs/core_catalog/bindings/ml.lm2#L1508):**

  ```lm2
  ml.kann\kad_ce_multi_weighted(input_pred input_truth input_weight)
  ```

  **Реализация C:** [kautodiff.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-125)

  Источник: [kautodiff.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-160) · [LMX adapter: ml.lm2:1501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1501)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_9d3550c78423a741).

  <a id="reading-method-capi_9d3550c78423a741"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_check_grad`](../../docs/core_catalog/bindings/ml.lm2#L723)

  **Форма вызова [`kad_check_grad`](../../docs/core_catalog/bindings/ml.lm2#L723):**

  ```lm2
  ml.kann\kad_check_grad(input_n input_a input_from)
  ```

  **Реализация C:** [kautodiff.c:2407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-2407)

  Источник: [kautodiff.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-224) · [LMX adapter: ml.lm2:715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-715)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_aae615381212e700).

  <a id="reading-method-capi_aae615381212e700"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_clone`](../../docs/core_catalog/bindings/ml.lm2#L759)

  **Форма вызова [`kad_clone`](../../docs/core_catalog/bindings/ml.lm2#L759):**

  ```lm2
  ml.kann\kad_clone(input_n input_v input_batch_size)
  ```

  **Реализация C:** [kautodiff.c:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-698)

  Источник: [kautodiff.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-140) · [LMX adapter: ml.lm2:749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-749)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_1c6ca95c37cb29f1).

  <a id="reading-method-capi_1c6ca95c37cb29f1"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_cmul`](../../docs/core_catalog/bindings/ml.lm2#L1628)

  f(x,y) = x * y^T (произведение матрицы по столбцу; т.е. y транспонируется)

  **Форма вызова [`kad_cmul`](../../docs/core_catalog/bindings/ml.lm2#L1628):**

  ```lm2
  ml.kann\kad_cmul(input_x input_y)
  ```

  **Реализация через макрос:** [kautodiff.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-105) · [тело макроса: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

  Источник: [kautodiff.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-153) · [LMX adapter: ml.lm2:1593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1593)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_95a3f31afcb314b8).

  <a id="reading-method-capi_95a3f31afcb314b8"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_compile`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_7e95130378a9b29c)

  альтернатива API выше

  **Форма вызова `kad_compile`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [kautodiff.c:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-481)

  Источник: [kautodiff.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-100) · [Описание LMX: kann_kann.lmx:60](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-60)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_7e95130378a9b29c).

  <a id="reading-method-capi_7e95130378a9b29c"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_compile_array`](../../docs/core_catalog/bindings/ml.lm2#L905)

  Скомпилировать/линеаризовать вычислительный граф

  **Результат:** список узлов размером *n_node

  **Форма вызова [`kad_compile_array`](../../docs/core_catalog/bindings/ml.lm2#L905):**

  ```lm2
  ml.kann\kad_compile_array(input_n_node input_n_roots input_roots)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  важно: kad_node_t::tmp должен быть установлен в ноль для BE перед вызовом этой function.

  </details>

  **Реализация C:** [kautodiff.c:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-432)

  Источник: [kautodiff.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-431) · [kautodiff.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-89) · [LMX adapter: ml.lm2:894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-894)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_edcf4e1e498559b6).

  <a id="reading-method-capi_edcf4e1e498559b6"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_const`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_146cd3b48f3751fd)

  константа; градиенты не рассчитываются; не развернутый

  **Форма вызова `kad_const`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [kautodiff.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-43)

  Источник: [kautodiff.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-144) · [Описание LMX: kann_kann.lmx:64](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-64)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_146cd3b48f3751fd).

  <a id="reading-method-capi_146cd3b48f3751fd"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_conv1d`](../../docs/core_catalog/bindings/ml.lm2#L1197)

  1D-свертка с перевернутым весом

  **Форма вызова [`kad_conv1d`](../../docs/core_catalog/bindings/ml.lm2#L1197):**

  ```lm2
  ml.kann\kad_conv1d(input_x input_w input_stride input_pad)
  ```

  **Реализация C:** [kautodiff.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-194)

  Источник: [kautodiff.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-167) · [LMX adapter: ml.lm2:1186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1186)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_7b3d5a05d701bded).

  <a id="reading-method-capi_7b3d5a05d701bded"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_conv2d`](../../docs/core_catalog/bindings/ml.lm2#L1216)

  2D-свертка с перевернутой весовой матрицей

  **Форма вызова [`kad_conv2d`](../../docs/core_catalog/bindings/ml.lm2#L1216):**

  ```lm2
  ml.kann\kad_conv2d(input_x input_w input_r_stride input_c_stride input_r_pad input_c_pad)
  ```

  **Реализация C:** [kautodiff.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-163)

  Источник: [kautodiff.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-165) · [LMX adapter: ml.lm2:1202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1202)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_8a9b2a5916660091).

  <a id="reading-method-capi_8a9b2a5916660091"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_delete`](../../docs/core_catalog/bindings/ml.lm2#L651)

  освободить скомпилированный/линеаризованный график

  **Форма вызова [`kad_delete`](../../docs/core_catalog/bindings/ml.lm2#L651):**

  ```lm2
  ml.kann\kad_delete(input_n input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ********************************* Разное на скомпилированных графиках *
  **********************************

  </details>

  **Реализация C:** [kautodiff.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-500)

  Источник: [kautodiff.c:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-496) · [kautodiff.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-101) · [LMX adapter: ml.lm2:644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-644)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_7acc2c90845727a8).

  <a id="reading-method-capi_7acc2c90845727a8"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_drand`](../../docs/core_catalog/bindings/ml.lm2#L1453)

  **Форма вызова [`kad_drand`](../../docs/core_catalog/bindings/ml.lm2#L1453):**

  ```lm2
  ml.kann\kad_drand(input_d)
  ```

  **Реализация C:** [kautodiff.c:1036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-1036)

  Источник: [kautodiff.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-217) · [LMX adapter: ml.lm2:1448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1448)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_183edfa08931b8ec).

  <a id="reading-method-capi_183edfa08931b8ec"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_drand_normal`](../../docs/core_catalog/bindings/ml.lm2#L1458)

  **Форма вызова [`kad_drand_normal`](../../docs/core_catalog/bindings/ml.lm2#L1458):**

  ```lm2
  ml.kann\kad_drand_normal(input_d)
  ```

  **Реализация C:** [kautodiff.c:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-1043)

  Источник: [kautodiff.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-218) · [LMX adapter: ml.lm2:1448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1448)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_8ed8aa4bf8d2484a).

  <a id="reading-method-capi_8ed8aa4bf8d2484a"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_dropout`](../../docs/core_catalog/bindings/ml.lm2#L1589)

  отсев со скоростью r

  **Форма вызова [`kad_dropout`](../../docs/core_catalog/bindings/ml.lm2#L1589):**

  ```lm2
  ml.kann\kad_dropout(input_x input_r)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ******* Отбор проб *********

  </details>

  **Реализация C:** [kautodiff.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-275)

  Источник: [kautodiff.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-273) · [kautodiff.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-171) · [LMX adapter: ml.lm2:1582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1582)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_8e7c0206ace0253f).

  <a id="reading-method-capi_8e7c0206ace0253f"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_eval_at`](../../docs/core_catalog/bindings/ml.lm2#L711)

  Вычислить значение в узле

  **Результат:** pointer на значение (указывающий на kad_node_t::x, поэтому не вызывайте для него free()!)

  **Форма вызова [`kad_eval_at`](../../docs/core_catalog/bindings/ml.lm2#L711):**

  ```lm2
  ml.kann\kad_eval_at(input_n input_a input_from)
  ```

  **Реализация C:** [kautodiff.c:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-564)

  Источник: [kautodiff.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-103) · [LMX adapter: ml.lm2:700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-700) · [kautodiff.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-113) · [LMX adapter: ml.lm2:700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-700)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_c064cb719c5aec17).

  <a id="reading-method-capi_c064cb719c5aec17"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_eval_marked`](../../docs/core_catalog/bindings/ml.lm2#L657)

  **Форма вызова [`kad_eval_marked`](../../docs/core_catalog/bindings/ml.lm2#L657):**

  ```lm2
  ml.kann\kad_eval_marked(input_n input_a)
  ```

  **Реализация C:** [kautodiff.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-554)

  Источник: [kautodiff.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-115) · [LMX adapter: ml.lm2:644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-644)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_537e70060657cbbf).

  <a id="reading-method-capi_537e70060657cbbf"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_exp`](../../docs/core_catalog/bindings/ml.lm2#L1524)

  е(х) = ехр(х)

  **Форма вызова [`kad_exp`](../../docs/core_catalog/bindings/ml.lm2#L1524):**

  ```lm2
  ml.kann\kad_exp(input_x)
  ```

  **Реализация через макрос:** [kautodiff.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-115) · [тело макроса: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

  Источник: [kautodiff.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-181) · [LMX adapter: ml.lm2:1512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1512)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_e09e074b7201c279).

  <a id="reading-method-capi_e09e074b7201c279"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_feed`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_e4fc1ecd376b769e)

  ввод/вывод; градиенты не рассчитываются; развернутый

  **Форма вызова `kad_feed`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [kautodiff.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-51)

  Источник: [kautodiff.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-145) · [Описание LMX: kann_kann.lmx:76](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-76)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_e4fc1ecd376b769e).

  <a id="reading-method-capi_e4fc1ecd376b769e"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_grad`](../../docs/core_catalog/bindings/ml.lm2#L731)

  Вычислить градиент

  **Форма вызова [`kad_grad`](../../docs/core_catalog/bindings/ml.lm2#L731):**

  ```lm2
  ml.kann\kad_grad(input_n input_a input_from)
  ```

  **Реализация C:** [kautodiff.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-573)

  Источник: [kautodiff.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-118) · [LMX adapter: ml.lm2:715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-715) · [kautodiff.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-125) · [LMX adapter: ml.lm2:715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-715)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_bf54fd4d9e028445).

  <a id="reading-method-capi_bf54fd4d9e028445"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

  <a id="scenario-more_science_square_gradient"></a>
  **Производная вычислительного графа**

  Создадим переменную x=3 и граф y=x·x. Прямой проход вычисляет значение, обратный проход накапливает производную по входной переменной.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/kann_kann.lm2"

  SquareGradient:
      return: int
      run:
          x :@ml.kann\kad_node_t ml.kann_new_scalar(kann_kann.variableFlag() 3)
          standard.assert(x != 0)
          gradient :float 0
          x\g := @gradient
          y :@ml.kann\kad_node_t ml.kad_mul(x x)
          roots :[1]@ml.kann\kad_node_t [y]
          count :int
          graph :@@ml.kann\kad_node_t ml.kad_compile_array(@count 1 @roots[0])
          standard.assert(graph != 0)
          const: value :@float ml.kad_eval_at(count graph count - 1)
          standard.assert(value[0] = 9)
          ml.kad_grad(count graph count - 1)
          standard.assert(x\g[0] = 6)
          standard.free(x\x)
          ml.kad_delete(count graph)
          standard.puts("y = 9; dy/dx = 6")
          return: 0
  ```

  Получаем y=9 и dy/dx=6. Значение внешнего узла освобождается отдельно; его градиент хранится в локальной переменной до удаления графа.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_square_gradient.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_square_gradient.lm3&lang=ru&ref=main#line-1)

- [`ml.kad_len`](../../docs/core_catalog/bindings/ml.lm2#L1487)

  **Форма вызова [`kad_len`](../../docs/core_catalog/bindings/ml.lm2#L1487):**

  ```lm2
  ml.kann\kad_len(input_p)
  ```

  **Реализация в заголовке:** [kautodiff.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-239) · [LMX adapter: ml.lm2:1482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1482)

  Источник: [kautodiff.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-239) · [LMX adapter: ml.lm2:1482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1482)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_7ad113e4ebee4519).

  <a id="reading-method-capi_7ad113e4ebee4519"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_load`](../../docs/core_catalog/bindings/ml.lm2#L829)

  **Форма вызова [`kad_load`](../../docs/core_catalog/bindings/ml.lm2#L829):**

  ```lm2
  ml.kann\kad_load(input_fp input__n_node)
  ```

  **Реализация C:** [kautodiff.c:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-654)

  Источник: [kautodiff.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-211) · [LMX adapter: ml.lm2:822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-822)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_1e57c1dc4f7e1a5d).

  <a id="reading-method-capi_1e57c1dc4f7e1a5d"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_log`](../../docs/core_catalog/bindings/ml.lm2#L1530)

  е (х) = журнал (х)

  **Форма вызова [`kad_log`](../../docs/core_catalog/bindings/ml.lm2#L1530):**

  ```lm2
  ml.kann\kad_log(input_x)
  ```

  **Реализация через макрос:** [kautodiff.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-114) · [тело макроса: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

  Источник: [kautodiff.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-182) · [LMX adapter: ml.lm2:1512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1512)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_72358cb238599186).

  <a id="reading-method-capi_72358cb238599186"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_max1d`](../../docs/core_catalog/bindings/ml.lm2#L1110)

  Максимальный пул 1D

  **Форма вызова [`kad_max1d`](../../docs/core_catalog/bindings/ml.lm2#L1110):**

  ```lm2
  ml.kann\kad_max1d(input_x input_kernel_size input_stride input_pad)
  ```

  **Реализация C:** [kautodiff.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-205)

  Источник: [kautodiff.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-168) · [LMX adapter: ml.lm2:1089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1089)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_555b84f912adce3d).

  <a id="reading-method-capi_555b84f912adce3d"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_max2d`](../../docs/core_catalog/bindings/ml.lm2#L1146)

  2D макс пулинг

  **Форма вызова [`kad_max2d`](../../docs/core_catalog/bindings/ml.lm2#L1146):**

  ```lm2
  ml.kann\kad_max2d(input_x input_kernel_h input_kernel_w input_r_stride input_c_stride input_r_pad input_c_pad)
  ```

  **Реализация C:** [kautodiff.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-174)

  Источник: [kautodiff.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-166) · [LMX adapter: ml.lm2:1131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1131)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_b7b6ab957e334eed).

  <a id="reading-method-capi_b7b6ab957e334eed"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_mse`](../../docs/core_catalog/bindings/ml.lm2#L1642)

  function потерь; выходной скаляр

  **Форма вызова [`kad_mse`](../../docs/core_catalog/bindings/ml.lm2#L1642):**

  ```lm2
  ml.kann\kad_mse(input_x input_y)
  ```

  **Реализация через макрос:** [kautodiff.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-110) · [тело макроса: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

  Источник: [kautodiff.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-155) · [LMX adapter: ml.lm2:1593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1593) · [kautodiff.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-156) · [LMX adapter: ml.lm2:1593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1593)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_397d0229a9f7e297).

  <a id="reading-method-capi_397d0229a9f7e297"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_mul`](../../docs/core_catalog/bindings/ml.lm2#L1649)

  f(x,y) = x * y (обобщенное поэлементное произведение)

  **Форма вызова [`kad_mul`](../../docs/core_catalog/bindings/ml.lm2#L1649):**

  ```lm2
  ml.kann\kad_mul(input_x input_y)
  ```

  **Реализация через макрос:** [kautodiff.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-104) · [тело макроса: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

  Источник: [kautodiff.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-150) · [LMX adapter: ml.lm2:1593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1593)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_ce1f500ab4ff820d).

  <a id="reading-method-capi_ce1f500ab4ff820d"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_n_pivots`](../../docs/core_catalog/bindings/ml.lm2#L640)

  **Форма вызова [`kad_n_pivots`](../../docs/core_catalog/bindings/ml.lm2#L640):**

  ```lm2
  ml.kann\kad_n_pivots(input_n_v input_v)
  ```

  **Реализация C:** [kautodiff.c:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-785)

  Источник: [kautodiff.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-138) · [LMX adapter: ml.lm2:633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-633)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_b3accdba75eb3d12).

  <a id="reading-method-capi_b3accdba75eb3d12"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_print_graph`](../../docs/core_catalog/bindings/ml.lm2#L817)

  **Форма вызова [`kad_print_graph`](../../docs/core_catalog/bindings/ml.lm2#L817):**

  ```lm2
  ml.kann\kad_print_graph(input_fp input_n input_v)
  ```

  **Реализация C:** [kautodiff.c:2369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-2369)

  Источник: [kautodiff.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-223) · [LMX adapter: ml.lm2:809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-809)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_dccb406a03bf0fe2).

  <a id="reading-method-capi_dccb406a03bf0fe2"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_rand`](../../docs/core_catalog/bindings/ml.lm2#L1467)

  **Форма вызова [`kad_rand`](../../docs/core_catalog/bindings/ml.lm2#L1467):**

  ```lm2
  ml.kann\kad_rand(input_d)
  ```

  **Реализация C:** [kautodiff.c:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-1034)

  Источник: [kautodiff.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-216) · [LMX adapter: ml.lm2:1462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1462)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_54617fea29b749fb).

  <a id="reading-method-capi_54617fea29b749fb"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_relu`](../../docs/core_catalog/bindings/ml.lm2#L1536)

  f(x) = max{0,x} (поэлементный выпрямитель, он же ReLU)

  **Форма вызова [`kad_relu`](../../docs/core_catalog/bindings/ml.lm2#L1536):**

  ```lm2
  ml.kann\kad_relu(input_x)
  ```

  **Реализация через макрос:** [kautodiff.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-120) · [тело макроса: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

  Источник: [kautodiff.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-178) · [LMX adapter: ml.lm2:1512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1512)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_e3ace1753ea180a3).

  <a id="reading-method-capi_e3ace1753ea180a3"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_reverse`](../../docs/core_catalog/bindings/ml.lm2#L1031)

  **Форма вызова [`kad_reverse`](../../docs/core_catalog/bindings/ml.lm2#L1031):**

  ```lm2
  ml.kann\kad_reverse(input_x input_axis)
  ```

  **Реализация C:** [kautodiff.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-346)

  Источник: [kautodiff.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-202) · [LMX adapter: ml.lm2:1010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1010)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_533806aa41edf27e).

  <a id="reading-method-capi_533806aa41edf27e"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_rng`](../../docs/core_catalog/bindings/ml.lm2#L1435)

  генератор случайных чисел

  **Форма вызова [`kad_rng`](../../docs/core_catalog/bindings/ml.lm2#L1435):**

  ```lm2
  ml.kann\kad_rng()
  ```

  **Реализация C:** [kautodiff.c:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-1025)

  Источник: [kautodiff.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-213) · [LMX adapter: ml.lm2:1429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1429) · [kautodiff.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-214) · [LMX adapter: ml.lm2:1429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1429)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_7ebca89b3babe0f7).

  <a id="reading-method-capi_7ebca89b3babe0f7"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_sample_normal`](../../docs/core_catalog/bindings/ml.lm2#L1542)

  f(x) = x * r, где r взято из стандартного нормального распределения

  **Форма вызова [`kad_sample_normal`](../../docs/core_catalog/bindings/ml.lm2#L1542):**

  ```lm2
  ml.kann\kad_sample_normal(input_x)
  ```

  **Реализация C:** [kautodiff.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-283)

  Источник: [kautodiff.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-172) · [LMX adapter: ml.lm2:1512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1512)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_b54805fbdc7aaa3a).

  <a id="reading-method-capi_b54805fbdc7aaa3a"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_save`](../../docs/core_catalog/bindings/ml.lm2#L805)

  графический ввод/вывод

  **Форма вызова [`kad_save`](../../docs/core_catalog/bindings/ml.lm2#L805):**

  ```lm2
  ml.kann\kad_save(input_fp input_n_node input_node)
  ```

  **Реализация C:** [kautodiff.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-644)

  Источник: [kautodiff.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-209) · [LMX adapter: ml.lm2:795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-795) · [kautodiff.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-210) · [LMX adapter: ml.lm2:795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-795)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_8ca04975c53f90b0).

  <a id="reading-method-capi_8ca04975c53f90b0"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_saxpy`](../../docs/core_catalog/bindings/ml.lm2#L583)

  **Форма вызова [`kad_saxpy`](../../docs/core_catalog/bindings/ml.lm2#L583):**

  ```lm2
  ml.kann\kad_saxpy(input_n input_a input_x input_y)
  ```

  **Реализация C:** [kautodiff.c:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-941)

  Источник: [kautodiff.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-219) · [LMX adapter: ml.lm2:573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-573)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_f5acc2ba3448dc12).

  <a id="reading-method-capi_f5acc2ba3448dc12"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_select`](../../docs/core_catalog/bindings/ml.lm2#L773)

  f(x_1,...,x_n;i) = x_i (выберите пул; -1 для последнего)

  **Форма вызова [`kad_select`](../../docs/core_catalog/bindings/ml.lm2#L773):**

  ```lm2
  ml.kann\kad_select(input_n input_x input_which)
  ```

  **Реализация C:** [kautodiff.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-244)

  Источник: [kautodiff.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-191) · [LMX adapter: ml.lm2:763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-763)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_9edc40f460c113ad).

  <a id="reading-method-capi_9edc40f460c113ad"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_sigm`](../../docs/core_catalog/bindings/ml.lm2#L1548)

  f(x) = 1/(1+exp(-x)) (поэлементная сигмоида)

  **Форма вызова [`kad_sigm`](../../docs/core_catalog/bindings/ml.lm2#L1548):**

  ```lm2
  ml.kann\kad_sigm(input_x)
  ```

  **Реализация через макрос:** [kautodiff.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-118) · [тело макроса: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

  Источник: [kautodiff.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-176) · [LMX adapter: ml.lm2:1512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1512)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_eef0bca8b0e898ae).

  <a id="reading-method-capi_eef0bca8b0e898ae"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_sin`](../../docs/core_catalog/bindings/ml.lm2#L1554)

  е(х) = грех(х)

  **Форма вызова [`kad_sin`](../../docs/core_catalog/bindings/ml.lm2#L1554):**

  ```lm2
  ml.kann\kad_sin(input_x)
  ```

  **Реализация через макрос:** [kautodiff.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-116) · [тело макроса: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

  Источник: [kautodiff.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-183) · [LMX adapter: ml.lm2:1512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1512)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_bd040247e2c7073a).

  <a id="reading-method-capi_bd040247e2c7073a"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_size_const`](../../docs/core_catalog/bindings/ml.lm2#L621)

  общий размер всех констант

  **Форма вызова [`kad_size_const`](../../docs/core_catalog/bindings/ml.lm2#L621):**

  ```lm2
  ml.kann\kad_size_const(input_n input_v)
  ```

  **Реализация C:** [kautodiff.c:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-522)

  Источник: [kautodiff.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-207) · [LMX adapter: ml.lm2:613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-613)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_487e691987a71e0b).

  <a id="reading-method-capi_487e691987a71e0b"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_size_var`](../../docs/core_catalog/bindings/ml.lm2#L628)

  разные операции над скомпилированным графом

  **Форма вызова [`kad_size_var`](../../docs/core_catalog/bindings/ml.lm2#L628):**

  ```lm2
  ml.kann\kad_size_var(input_n input_v)
  ```

  <a id="worked-capi_227a6b14a1d4413d"></a>
  **Пример на LMX · `kad_size_var`**

  Сравним результат `kad_size_var` с порогом 16, включая саму границу.

  ```lm2
  int:
      measured := ml.kann\kad_size_var(n v), atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [kautodiff.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-513)

  Источник: [kautodiff.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-205) · [LMX adapter: ml.lm2:613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-613) · [kautodiff.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-206) · [LMX adapter: ml.lm2:613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-613)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_227a6b14a1d4413d).

  <a id="reading-method-capi_227a6b14a1d4413d"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_square`](../../docs/core_catalog/bindings/ml.lm2#L1566)

  operator, принимающие один операнд

  **Форма вызова [`kad_square`](../../docs/core_catalog/bindings/ml.lm2#L1566):**

  ```lm2
  ml.kann\kad_square(input_x)
  ```

  **Реализация через макрос:** [kautodiff.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-117) · [тело макроса: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

  Источник: [kautodiff.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-174) · [LMX adapter: ml.lm2:1512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1512) · [kautodiff.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-175) · [LMX adapter: ml.lm2:1512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1512)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_9124310967e14942).

  <a id="reading-method-capi_9124310967e14942"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_srand`](../../docs/core_catalog/bindings/ml.lm2#L852)

  **Форма вызова [`kad_srand`](../../docs/core_catalog/bindings/ml.lm2#L852):**

  ```lm2
  ml.kann\kad_srand(input_d input_seed)
  ```

  **Реализация C:** [kautodiff.c:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-1017)

  Источник: [kautodiff.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-215) · [LMX adapter: ml.lm2:846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-846)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_851fa6042ed5b2f6).

  <a id="reading-method-capi_851fa6042ed5b2f6"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_stack`](../../docs/core_catalog/bindings/ml.lm2#L695)

  f(x_1,...,x_n) = [x_1,...,x_n] (объединение stack)

  **Форма вызова [`kad_stack`](../../docs/core_catalog/bindings/ml.lm2#L695):**

  ```lm2
  ml.kann\kad_stack(input_n input_x)
  ```

  **Реализация C:** [kautodiff.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-242)

  Источник: [kautodiff.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-190) · [LMX adapter: ml.lm2:673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-673)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_d2bdf71a24b82150).

  <a id="reading-method-capi_d2bdf71a24b82150"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_stdnorm`](../../docs/core_catalog/bindings/ml.lm2#L1572)

  нормализация слоев; применяется к последнему размеру

  **Форма вызова [`kad_stdnorm`](../../docs/core_catalog/bindings/ml.lm2#L1572):**

  ```lm2
  ml.kann\kad_stdnorm(input_x)
  ```

  **Реализация через макрос:** [kautodiff.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-123) · [тело макроса: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

  Источник: [kautodiff.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-185) · [LMX adapter: ml.lm2:1512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1512)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_6b5aa5f227feafa6).

  <a id="reading-method-capi_6b5aa5f227feafa6"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_sub`](../../docs/core_catalog/bindings/ml.lm2#L1656)

  f(x,y) = x - y (обобщенное поэлементное вычитание)

  **Форма вызова [`kad_sub`](../../docs/core_catalog/bindings/ml.lm2#L1656):**

  ```lm2
  ml.kann\kad_sub(input_x input_y)
  ```

  **Реализация через макрос:** [kautodiff.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-103) · [тело макроса: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

  Источник: [kautodiff.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-149) · [LMX adapter: ml.lm2:1593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1593)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_1bba56aa1b23597c).

  <a id="reading-method-capi_1bba56aa1b23597c"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_switch`](../../docs/core_catalog/bindings/ml.lm2#L669)

  вручную (в качестве гиперпараметра) выберите один вход, по умолчанию 0

  **Форма вызова [`kad_switch`](../../docs/core_catalog/bindings/ml.lm2#L669):**

  ```lm2
  ml.kann\kad_switch(input_n input_p)
  ```

  **Реализация C:** [kautodiff.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-357)

  Источник: [kautodiff.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-203) · [LMX adapter: ml.lm2:661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-661)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_d11d46cdc06bf60e).

  <a id="reading-method-capi_d11d46cdc06bf60e"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_sync_dim`](../../docs/core_catalog/bindings/ml.lm2#L745)

  **Форма вызова [`kad_sync_dim`](../../docs/core_catalog/bindings/ml.lm2#L745):**

  ```lm2
  ml.kann\kad_sync_dim(input_n input_v input_batch_size)
  ```

  **Реализация C:** [kautodiff.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-401)

  Источник: [kautodiff.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-116) · [LMX adapter: ml.lm2:735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-735)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_bbe56b2d98652970).

  <a id="reading-method-capi_bbe56b2d98652970"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_tanh`](../../docs/core_catalog/bindings/ml.lm2#L1578)

  f(x) = (1-exp(-2x)) / (1+exp(-2x)) (поэлементный tanh)

  **Форма вызова [`kad_tanh`](../../docs/core_catalog/bindings/ml.lm2#L1578):**

  ```lm2
  ml.kann\kad_tanh(input_x)
  ```

  **Реализация через макрос:** [kautodiff.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-119) · [тело макроса: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

  Источник: [kautodiff.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-177) · [LMX adapter: ml.lm2:1512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1512)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_93e5cb805bbdc6a6).

  <a id="reading-method-capi_93e5cb805bbdc6a6"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_trap_fe`](../../docs/core_catalog/bindings/ml.lm2#L1443)

  процедуры отладки

  **Форма вызова [`kad_trap_fe`](../../docs/core_catalog/bindings/ml.lm2#L1443):**

  ```lm2
  ml.kann\kad_trap_fe()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ***********************
  ** Процедуры отладки ***
  ************************

  </details>

  **Реализация C:** [kautodiff.c:2362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-2362)

  Источник: [kautodiff.c:2358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-2358) · [kautodiff.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-221) · [LMX adapter: ml.lm2:1438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1438)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_19befc21ee3d9778).

  <a id="reading-method-capi_19befc21ee3d9778"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_unroll`](../../docs/core_catalog/bindings/ml.lm2#L790)

  Разверните граф рекуррентных вычислений

  **Результат:** список узлов в развернутом графе

  **Форма вызова [`kad_unroll`](../../docs/core_catalog/bindings/ml.lm2#L790):**

  ```lm2
  ml.kann\kad_unroll(input_n_v input_v input_new_n input_len)
  ```

  **Реализация C:** [kautodiff.c:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-793)

  Источник: [kautodiff.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-127) · [LMX adapter: ml.lm2:778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-778) · [kautodiff.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-137) · [LMX adapter: ml.lm2:778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-778)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_d66a0ee11268cb80).

  <a id="reading-method-capi_d66a0ee11268cb80"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_var`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_4955583869d30c7f)

  определить переменную, константу или канал (заполнитель в TensorFlow)

  **Форма вызова `kad_var`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [kautodiff.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-59)

  Источник: [kautodiff.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-142) · [Описание LMX: kann_kann.lmx:125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-125) · [kautodiff.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-143) · [Описание LMX: kann_kann.lmx:125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-125)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_4955583869d30c7f).

  <a id="reading-method-capi_4955583869d30c7f"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="example-capi_7ad113e4ebee4519"></a>
#### Пример на LMX · `kad_len`

В графе вычислений узел хранит матрицу из двух строк по три значения. Узнаем длину её плоского представления.

```lm2
NodeElements:
    const: node :@ml.kann\kad_node_t
    return: int
    run:
        return: ml.kann\kad_len(node)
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

- [`ml.kad_concat`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_e381295b3ef30304)

  объединить по оси-го измерения

  **Форма вызова `kad_concat`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [kautodiff.c:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-319)

  Источник: [kautodiff.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-199) · [Описание LMX: kann_kann.lmx:62](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-62)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_e381295b3ef30304).

  <a id="reading-method-capi_e381295b3ef30304"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_concat_array`](../../docs/core_catalog/bindings/ml.lm2#L597)

  версия array concat

  **Форма вызова [`kad_concat_array`](../../docs/core_catalog/bindings/ml.lm2#L597):**

  ```lm2
  ml.kann\kad_concat_array(input_axis input_n input_p)
  ```

  <a id="worked-capi_4f0228f3ef56b3f1"></a>
  **Пример на LMX · `kad_concat_array`**

  Сохраним адрес, возвращённый `kad_concat_array`, и проверим его перед обращением к данным.

  ```lm2
  address :@ml.kann\kad_node_t ml.kann\kad_concat_array(axis n p)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [kautodiff.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-306)

  Источник: [kautodiff.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-200) · [LMX adapter: ml.lm2:588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-588)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_4f0228f3ef56b3f1).

  <a id="reading-method-capi_4f0228f3ef56b3f1"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_reshape`](../../docs/core_catalog/bindings/ml.lm2#L1181)

  изменить форму; поведение аналогично функции reshape() TensorFlow

  **Форма вызова [`kad_reshape`](../../docs/core_catalog/bindings/ml.lm2#L1181):**

  ```lm2
  ml.kann\kad_reshape(input_x input_n_d input_d)
  ```

  **Реализация C:** [kautodiff.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-333)

  Источник: [kautodiff.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-201) · [LMX adapter: ml.lm2:1171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1171)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_4073921fff24b830).

  <a id="reading-method-capi_4073921fff24b830"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_slice`](../../docs/core_catalog/bindings/ml.lm2#L1085)

  специальные operator

  **Форма вызова [`kad_slice`](../../docs/core_catalog/bindings/ml.lm2#L1085):**

  ```lm2
  ml.kann\kad_slice(input_x input_axis input_start input_end)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ******* Разное *********

  </details>

  **Реализация C:** [kautodiff.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-293)

  Источник: [kautodiff.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-291) · [kautodiff.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-197) · [LMX adapter: ml.lm2:1075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1075)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_dd6ecbf6637bcea5).

  <a id="reading-method-capi_dd6ecbf6637bcea5"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="family-nn-matrix"></a>
### Матричные произведения

**Аргументы:** `x`, `y` — Два узла матриц; внутренняя размерность произведения должна совпадать, результатом становится новый узел графа.

- [`ml.kad_matmul`](../../docs/core_catalog/bindings/ml.lm2#L1635)

  f(x,y) = x * y (общее матричное произведение)

  **Форма вызова [`kad_matmul`](../../docs/core_catalog/bindings/ml.lm2#L1635):**

  ```lm2
  ml.kann\kad_matmul(input_x input_y)
  ```

  <a id="worked-capi_16dff0fed62da5a2"></a>
  **Пример на LMX · `kad_matmul`**

  Сохраним адрес, возвращённый `kad_matmul`, и проверим его перед обращением к данным.

  ```lm2
  address :@ml.kann\kad_node_t ml.kann\kad_matmul(x y)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация через макрос:** [kautodiff.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-106) · [тело макроса: kautodiff.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-100)

  Источник: [kautodiff.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-152) · [LMX adapter: ml.lm2:1593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1593)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_16dff0fed62da5a2).

  <a id="reading-method-capi_16dff0fed62da5a2"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="family-nn-reduce"></a>
### Сведение по осям

| Аргументы | Назначение и использование |
| --- | --- |
| `x`, `axis` | Входной узел и ось, по которой вычисляется сумма или среднее. |
| `n` | Для `kad_max` — число узлов в массиве `x`, среди которых выбирается максимум. |

- [`ml.kad_max`](../../docs/core_catalog/bindings/ml.lm2#L688)

  f(x_1,...,x_n) = max{x_1,...,x_n} (максимальное объединение)

  **Форма вызова [`kad_max`](../../docs/core_catalog/bindings/ml.lm2#L688):**

  ```lm2
  ml.kann\kad_max(input_n input_x)
  ```

  <a id="worked-capi_817b4b6b9a439cb7"></a>
  **Пример на LMX · `kad_max`**

  Сохраним адрес, возвращённый `kad_max`, и проверим его перед обращением к данным.

  ```lm2
  address :@ml.kann\kad_node_t ml.kann\kad_max(n x)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [kautodiff.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-241)

  Источник: [kautodiff.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-189) · [LMX adapter: ml.lm2:673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-673)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_817b4b6b9a439cb7).

  <a id="reading-method-capi_817b4b6b9a439cb7"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_reduce_mean`](../../docs/core_catalog/bindings/ml.lm2#L1018)

  tf.reduce_mean(x, ось)

  **Форма вызова [`kad_reduce_mean`](../../docs/core_catalog/bindings/ml.lm2#L1018):**

  ```lm2
  ml.kann\kad_reduce_mean(input_x input_axis)
  ```

  **Реализация C:** [kautodiff.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-271)

  Источник: [kautodiff.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-195) · [LMX adapter: ml.lm2:1010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1010)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_b47aaf864360e49c).

  <a id="reading-method-capi_b47aaf864360e49c"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kad_reduce_sum`](../../docs/core_catalog/bindings/ml.lm2#L1025)

  уменьшение размеров

  **Форма вызова [`kad_reduce_sum`](../../docs/core_catalog/bindings/ml.lm2#L1025):**

  ```lm2
  ml.kann\kad_reduce_sum(input_x input_axis)
  ```

  **Реализация C:** [kautodiff.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-270)

  Источник: [kautodiff.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-193) · [LMX adapter: ml.lm2:1010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1010) · [kautodiff.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-194) · [LMX adapter: ml.lm2:1010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1010)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_5fdf576e49f0284d).

  <a id="reading-method-capi_5fdf576e49f0284d"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="family-nn-normalize-2"></a>
### Нормализация

**Аргументы:** `x` — Входной узел softmax; нормализация идёт по последнему измерению его формы.

- [`ml.kad_softmax`](../../docs/core_catalog/bindings/ml.lm2#L1560)

  f_i(x_1,...,x_n) = exp(x_i) / \sum_j exp(x_j) (softmax: tf.nn.softmax(x,dim=-1))

  **Форма вызова [`kad_softmax`](../../docs/core_catalog/bindings/ml.lm2#L1560):**

  ```lm2
  ml.kann\kad_softmax(input_x)
  ```

  <a id="worked-capi_fb101f6e5bfe5032"></a>
  **Пример на LMX · `kad_softmax`**

  Сохраним адрес, возвращённый `kad_softmax`, и проверим его перед обращением к данным.

  ```lm2
  address :@ml.kann\kad_node_t ml.kann\kad_softmax(x)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация через макрос:** [kautodiff.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-122) · [тело макроса: kautodiff.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.c&lang=ru#line-112)

  Источник: [kautodiff.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkautodiff.h&lang=ru#line-179) · [LMX adapter: ml.lm2:1512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1512)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_fb101f6e5bfe5032).

  <a id="reading-method-capi_fb101f6e5bfe5032"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="family-nn-pointwise-6"></a>
### Поэлементные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `cost_label`, `cal_grad` | Сеть, метка узла ошибки и признак одновременного вычисления градиентов. |
| `x`, `y`, `n` | Массивы входов/целевых выходов из n примеров для оценки ошибки сети. |
| `g`, `thres` | Массив из n градиентов и порог ограничения их нормы. |

- [`ml.kann_cost`](../../docs/core_catalog/bindings/ml.lm2#L1303)

  Рассчитайте стоимость и, при необходимости, градиенты

  **Результат:** стоимость

  **Форма вызова [`kann_cost`](../../docs/core_catalog/bindings/ml.lm2#L1303):**

  ```lm2
  ml.kann\kann_cost(input_a input_cost_label input_cal_grad)
  ```

  <a id="worked-capi_1fe190d17f88d382"></a>
  **Пример на LMX · `kann_cost`**

  Измерим отклонение результата `kann_cost` от опорного значения `reference`.

  ```lm2
  float:
      observed := ml.kann\kann_cost(a cost_label cal_grad)
      difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация C — варианты исходников:** [kann.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-375) · [kann.c:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-467)

  Источник: [kann.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-124) · [LMX adapter: ml.lm2:1293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1293) · [kann.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-133) · [LMX adapter: ml.lm2:1293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1293)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_1fe190d17f88d382).

  <a id="reading-method-capi_1fe190d17f88d382"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_cost_fnn1`](../../docs/core_catalog/bindings/ml.lm2#L1342)

  **Форма вызова [`kann_cost_fnn1`](../../docs/core_catalog/bindings/ml.lm2#L1342):**

  ```lm2
  ml.kann\kann_cost_fnn1(input_a input_n input_x input_y)
  ```

  **Реализация C:** [kann.c:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-949)

  Источник: [kann.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-235) · [LMX adapter: ml.lm2:1332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1332)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_bff9290feda377d8).

  <a id="reading-method-capi_bff9290feda377d8"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_grad_clip`](../../docs/core_catalog/bindings/ml.lm2#L547)

  **Форма вызова [`kann_grad_clip`](../../docs/core_catalog/bindings/ml.lm2#L547):**

  ```lm2
  ml.kann\kann_grad_clip(input_thres input_n input_g)
  ```

  **Реализация C:** [kann.c:837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-837)

  Источник: [kann.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-204) · [LMX adapter: ml.lm2:538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-538) · [kann.c:837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-837)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_bbe4ad8e3bc846f9).

  <a id="reading-method-capi_bbe4ad8e3bc846f9"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="family-layer-3"></a>
### Слои и выполнение модели

**Аргументы:** `t`, `n_out`, `cost_type` — Входной узел выходного слоя, число выходов и вид функции ошибки.

- [`ml.kann_layer_cost`](../../docs/core_catalog/bindings/ml.lm2#L1070)

  **Форма вызова [`kann_layer_cost`](../../docs/core_catalog/bindings/ml.lm2#L1070):**

  ```lm2
  ml.kann\kann_layer_cost(input_t input_n_out input_cost_type)
  ```

  <a id="worked-capi_b375eb2557b3da84"></a>
  **Пример на LMX · `kann_layer_cost`**

  Сохраним адрес, возвращённый `kann_layer_cost`, и проверим его перед обращением к данным.

  ```lm2
  address :@ml.kann\kad_node_t ml.kann\kann_layer_cost(t n_out cost_type)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [kann.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-763)

  Источник: [kann.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-216) · [LMX adapter: ml.lm2:1062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1062)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_b375eb2557b3da84).

  <a id="reading-method-capi_b375eb2557b3da84"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

<a id="purpose-utilities"></a>
## Параметры и служебные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `ann`, `config` | Сеть или её конфигурация для настройки и запросов свойств. |
| `ext_flag`, `ext_label` | Флаги роли и метка внешнего узла для поиска входов/выходов графа. |
| `src`, `des`, `size`, `base` | Источник/назначение и размер копируемой памяти; `base` — основа области размещения. |
| `n_threads`, `max_batch_size` | Число потоков исполнения и максимальный batch. |
| `h0`, `h`, `decay`, `g` | Предыдущее состояние/накопитель, коэффициент затухания и градиенты в обучающих вспомогательных операциях. |

- [`ml.UpSample`](../../docs/core_catalog/bindings/ml.lm2#L5784)

  отступы, обрезка, повышение разрешения

  **Форма вызова [`UpSample`](../../docs/core_catalog/bindings/ml.lm2#L5784):**

  ```lm2
  ml.nnom\UpSample(input_kernel)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  верхний слой выборки

  </details>

  **Реализация C:** [nnom_upsample.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_upsample.c&lang=ru#line-31)

  Источник: [nnom_upsample.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_upsample.c&lang=ru#line-30) · [nnom_layers.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=ru#line-85) · [LMX adapter: ml.lm2:5778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5778)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_26eaaf041b5be505).

  <a id="reading-method-capi_26eaaf041b5be505"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.genann_randomize`](../../docs/core_catalog/bindings/ml.lm2#L403)

  Устанавливает веса случайным образом. Вызывается init.

  **Форма вызова [`genann_randomize`](../../docs/core_catalog/bindings/ml.lm2#L403):**

  ```lm2
  ml.genann\genann_randomize(input_ann)
  ```

  **Реализация C:** [genann.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=ru#line-197)

  Источник: [genann.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-79) · [LMX adapter: ml.lm2:392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-392) · [genann.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=ru#line-80) · [LMX adapter: ml.lm2:392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-392)

  [Полная справка](../../docs/core_catalog/bindings/help/genann_genann.ru.md#method-capi_2b9e20c496f495a8).

  <a id="reading-method-capi_2b9e20c496f495a8"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_RMSprop`](../../docs/core_catalog/bindings/ml.lm2#L568)

  Обновление RMSprop

  **Форма вызова [`kann_RMSprop`](../../docs/core_catalog/bindings/ml.lm2#L568):**

  ```lm2
  ml.kann\kann_RMSprop(input_n input_h0 input_h input_decay input_g input_t input_r)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ************************
  ** @@MIN: минимизация ***
  *************************

  </details>

  **Реализация C — варианты исходников:** [kann.c:802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-802) · [kann.c:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-826)

  Источник: [kann.c:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-795) · [kann.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-190) · [LMX adapter: ml.lm2:552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-552)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_08c8ddbefc4d01b5).

  <a id="reading-method-capi_08c8ddbefc4d01b5"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_apply1`](../../docs/core_catalog/bindings/ml.lm2#L1354)

  **Форма вызова [`kann_apply1`](../../docs/core_catalog/bindings/ml.lm2#L1354):**

  ```lm2
  ml.kann\kann_apply1(input_a input_x)
  ```

  **Реализация C:** [kann.c:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-989)

  Источник: [kann.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-237) · [LMX adapter: ml.lm2:1347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1347)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_b195ba9b508e75b0).

  <a id="reading-method-capi_b195ba9b508e75b0"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_apply1_to`](../../docs/core_catalog/bindings/ml.lm2#L1369)

  **Форма вызова [`kann_apply1_to`](../../docs/core_catalog/bindings/ml.lm2#L1369):**

  ```lm2
  ml.kann\kann_apply1_to(input_a input_x input_ext_flag input_ext_label)
  ```

  **Реализация C:** [kann.c:978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-978)

  Источник: [kann.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-236) · [LMX adapter: ml.lm2:1359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1359)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_e213f6a3d82e06a9).

  <a id="reading-method-capi_e213f6a3d82e06a9"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_class_error`](../../docs/core_catalog/bindings/ml.lm2#L864)

  **Форма вызова [`kann_class_error`](../../docs/core_catalog/bindings/ml.lm2#L864):**

  ```lm2
  ml.kann\kann_class_error(input_ann input_base)
  ```

  **Реализация C — варианты исходников:** [kann.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-442) · [kann.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-469)

  Источник: [kann.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-137) · [LMX adapter: ml.lm2:857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-857)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_20ff420784bebd54).

  <a id="reading-method-capi_20ff420784bebd54"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_feed_dim`](../../docs/core_catalog/bindings/ml.lm2#L880)

  Получите размер узла подачи, предполагая размер мини-пакета 1.

  **Результат:** размер>=0; -1 если не найден; -2, если обнаружено несколько

  **Форма вызова [`kann_feed_dim`](../../docs/core_catalog/bindings/ml.lm2#L880):**

  ```lm2
  ml.kann\kann_feed_dim(input_a input_ext_flag input_ext_label)
  ```

  **Реализация C:** [kann.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-172)

  Источник: [kann.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-162) · [LMX adapter: ml.lm2:869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-869) · [kann.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-171) · [LMX adapter: ml.lm2:869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-869)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_52b5d97be6564da2).

  <a id="reading-method-capi_52b5d97be6564da2"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_find`](../../docs/core_catalog/bindings/ml.lm2#L889)

  Найти узел

  **Результат:** >=0, если найден; -1, если не найден; -2, если обнаружено несколько

  **Форма вызова [`kann_find`](../../docs/core_catalog/bindings/ml.lm2#L889):**

  ```lm2
  ml.kann\kann_find(input_a input_ext_flag input_ext_label)
  ```

  **Реализация C:** [kann.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-153)

  Источник: [kann.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-151) · [LMX adapter: ml.lm2:869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-869) · [kann.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-160) · [LMX adapter: ml.lm2:869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-869)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_983d53368a84e5ba).

  <a id="reading-method-capi_983d53368a84e5ba"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_mt`](../../docs/core_catalog/bindings/ml.lm2#L1327)

  Включить/отключить многопоточность (требуется pthread)

  **Форма вызова [`kann_mt`](../../docs/core_catalog/bindings/ml.lm2#L1327):**

  ```lm2
  ml.kann\kann_mt(input_ann input_n_threads input_max_batch_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  KANN разбивает мини-пакет на мини-мини-пакеты $n_threads и помещает каждый из них в один thread. Пока что только kann_cost() использует преимущества многопоточности.

  </details>

  **Реализация C — варианты исходников:** [kann.c:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-319) · [kann.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-466)

  Источник: [kann.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-99) · [LMX adapter: ml.lm2:1319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1319) · [kann.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-110) · [LMX adapter: ml.lm2:1319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1319)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_1745e1d1b7d64741).

  <a id="reading-method-capi_1745e1d1b7d64741"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_shuffle`](../../docs/core_catalog/bindings/ml.lm2#L608)

  **Форма вызова [`kann_shuffle`](../../docs/core_catalog/bindings/ml.lm2#L608):**

  ```lm2
  ml.kann\kann_shuffle(input_n input_s)
  ```

  **Реализация C:** [kann.c:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-785)

  Источник: [kann.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-203) · [LMX adapter: ml.lm2:602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-602)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_3889aab2e4cf754a).

  <a id="reading-method-capi_3889aab2e4cf754a"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_switch`](../../docs/core_catalog/bindings/ml.lm2#L1288)

  Переключение между сетями обучения и прогнозирования (эффективно только при наличии узлов переключения)

  **Форма вызова [`kann_switch`](../../docs/core_catalog/bindings/ml.lm2#L1288):**

  ```lm2
  ml.kann\kann_switch(input_a input_is_train)
  ```

  **Реализация C — варианты исходников:** [kann.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-454) · [kann.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-470)

  Источник: [kann.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-182) · [LMX adapter: ml.lm2:1281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1281) · [kann.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-188) · [LMX adapter: ml.lm2:1281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1281)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_13efd091c3c24235).

  <a id="reading-method-capi_13efd091c3c24235"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_unroll`](../../docs/core_catalog/bindings/help/kann_kann.md#method-capi_2d2a5a75d2d58227)

  Разверните RNN

  **Результат:** развернутая сеть или NULL, если сеть не RNN

  **Форма вызова `kann_unroll`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [kann.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-113)

  Источник: [kann.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-84) · [Описание LMX: kann_kann.lmx:185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-185) · [kann.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-92) · [Описание LMX: kann_kann.lmx:185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fkann_kann.lmx&lang=ru#line-185)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_2d2a5a75d2d58227).

  <a id="reading-method-capi_2d2a5a75d2d58227"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.kann_unroll_array`](../../docs/core_catalog/bindings/ml.lm2#L1381)

  **Форма вызова [`kann_unroll_array`](../../docs/core_catalog/bindings/ml.lm2#L1381):**

  ```lm2
  ml.kann\kann_unroll_array(input_a input_len)
  ```

  **Реализация C:** [kann.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.c&lang=ru#line-104)

  Источник: [kann.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkann%2Fkann.h&lang=ru#line-94) · [LMX adapter: ml.lm2:1374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-1374)

  [Полная справка](../../docs/core_catalog/bindings/help/kann_kann.ru.md#method-capi_80de6ae90386b4fc).

  <a id="reading-method-capi_80de6ae90386b4fc"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_q15_to_q7`](../../docs/core_catalog/bindings/ml.lm2#L4730)

  q15 сдвигается на q7

  **Форма вызова [`local_q15_to_q7`](../../docs/core_catalog/bindings/ml.lm2#L4730):**

  ```lm2
  ml.nnom\local_q15_to_q7(input_src input_des input_shift input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сдвиг вправо с q15 на q7

  </details>

  **Реализация C:** [nnom_local.c:1680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1680)

  Источник: [nnom_local.c:1679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1679) · [nnom_local.h:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-883) · [LMX adapter: ml.lm2:4720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4720)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_af565c87001dd118).

  <a id="reading-method-capi_af565c87001dd118"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_q7_to_q15`](../../docs/core_catalog/bindings/ml.lm2#L5176)

  **Форма вызова [`local_q7_to_q15`](../../docs/core_catalog/bindings/ml.lm2#L5176):**

  ```lm2
  ml.nnom\local_q7_to_q15(input_src input_des input_size)
  ```

  **Реализация C:** [nnom_local.c:1659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1659)

  Источник: [nnom_local.h:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-881) · [LMX adapter: ml.lm2:5168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5168)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_909686fa87dd70c8).

  <a id="reading-method-capi_909686fa87dd70c8"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.local_q7_to_q15_no_shift`](../../docs/core_catalog/bindings/ml.lm2#L5184)

  Конвертировать Q7 в Q15

  **Форма вызова [`local_q7_to_q15_no_shift`](../../docs/core_catalog/bindings/ml.lm2#L5184):**

  ```lm2
  ml.nnom\local_q7_to_q15_no_shift(input_src input_des input_size)
  ```

  **Реализация C:** [nnom_local.c:1639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=ru#line-1639)

  Источник: [nnom_local.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-879) · [LMX adapter: ml.lm2:5168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5168) · [nnom_local.h:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=ru#line-880) · [LMX adapter: ml.lm2:5168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5168)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_6a90022faed36907).

  <a id="reading-method-capi_6a90022faed36907"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnom_alignto`](../../docs/core_catalog/bindings/ml.lm2#L5693)

  утилиты

  **Форма вызова [`nnom_alignto`](../../docs/core_catalog/bindings/ml.lm2#L5693):**

  ```lm2
  ml.nnom\nnom_alignto(input_value input_alignment)
  ```

  **Реализация C:** [nnom.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-90)

  Источник: [nnom.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-379) · [LMX adapter: ml.lm2:5685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5685) · [nnom.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-380) · [LMX adapter: ml.lm2:5685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-5685)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_b0bda159d97e663a).

  <a id="reading-method-capi_b0bda159d97e663a"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnom_hook_length`](../../docs/core_catalog/bindings/ml.lm2#L6163)

  вернуть длину списков крючков

  **Форма вызова [`nnom_hook_length`](../../docs/core_catalog/bindings/ml.lm2#L6163):**

  ```lm2
  ml.nnom\nnom_hook_length(input_hook)
  ```

  **Реализация C:** [nnom.c:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-471)

  Источник: [nnom.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-470) · [nnom.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-382) · [LMX adapter: ml.lm2:6157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6157)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_eccb218bda9e84a6).

  <a id="reading-method-capi_eccb218bda9e84a6"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnom_io_length`](../../docs/core_catalog/bindings/ml.lm2#L6174)

  вернуть длину списков ввода-вывода

  **Форма вызова [`nnom_io_length`](../../docs/core_catalog/bindings/ml.lm2#L6174):**

  ```lm2
  ml.nnom\nnom_io_length(input_io)
  ```

  <a id="worked-capi_7a49946b58b65c95"></a>
  **Пример на LMX · `nnom_io_length`**

  Сравним результат `nnom_io_length` с порогом 16, включая саму границу.

  ```lm2
  measured :size_t ml.nnom\nnom_io_length(io)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [nnom.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-457)

  Источник: [nnom.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-456) · [nnom.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-381) · [LMX adapter: ml.lm2:6168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6168)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_7a49946b58b65c95).

  <a id="reading-method-capi_7a49946b58b65c95"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.nnom_set_static_buf`](../../docs/core_catalog/bindings/ml.lm2#L4278)

  локальные статические function, когда libc недоступна

  **Форма вызова [`nnom_set_static_buf`](../../docs/core_catalog/bindings/ml.lm2#L4278):**

  ```lm2
  ml.nnom\nnom_set_static_buf(input_buf input_size)
  ```

  **Реализация C:** [nnom.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=ru#line-30)

  Источник: [nnom.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-333) · [LMX adapter: ml.lm2:4271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4271) · [nnom.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=ru#line-335) · [LMX adapter: ml.lm2:4271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-4271)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_6f2c772ed5a15183).

  <a id="reading-method-capi_6f2c772ed5a15183"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.simple_cell_build`](../../docs/core_catalog/bindings/ml.lm2#L6568)

  buffer состояния и форма вычислительного buffer ячейки

  **Форма вызова [`simple_cell_build`](../../docs/core_catalog/bindings/ml.lm2#L6568):**

  ```lm2
  ml.nnom\simple_cell_build(input_cell)
  ```

  **Реализация C:** [nnom_simple_cell.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=ru#line-63)

  Источник: [nnom_simple_cell.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=ru#line-62) · [nnom_simple_cell.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_simple_cell.h&lang=ru#line-78) · [LMX adapter: ml.lm2:6529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6529)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_7fcc9a41c9868f98).

  <a id="reading-method-capi_7fcc9a41c9868f98"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.simple_cell_s`](../../docs/core_catalog/bindings/ml.lm2#L6083)

  Ячейки RNN Форма ввода RNN: (пакет, метка времени, объект), где пакет всегда имеет вид 1.

  **Форма вызова [`simple_cell_s`](../../docs/core_catalog/bindings/ml.lm2#L6083):**

  ```lm2
  ml.nnom\simple_cell_s(input_config)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SimpleCell

  Простой блок RNN = форма вывода, type активации

  </details>

  **Реализация C:** [nnom_simple_cell.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=ru#line-30)

  Источник: [nnom_simple_cell.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=ru#line-27) · [nnom_simple_cell.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_simple_cell.h&lang=ru#line-71) · [LMX adapter: ml.lm2:6076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6076)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_a159e879889e6ce9).

  <a id="reading-method-capi_a159e879889e6ce9"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.upsample_build`](../../docs/core_catalog/bindings/ml.lm2#L6416)

  method

  **Форма вызова [`upsample_build`](../../docs/core_catalog/bindings/ml.lm2#L6416):**

  ```lm2
  ml.nnom\upsample_build(input_layer)
  ```

  **Реализация C:** [nnom_upsample.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_upsample.c&lang=ru#line-64)

  Источник: [nnom_upsample.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_upsample.h&lang=ru#line-46) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190) · [nnom_upsample.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_upsample.h&lang=ru#line-47) · [LMX adapter: ml.lm2:6190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6190)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_1046bf3cd132517e).

  <a id="reading-method-capi_1046bf3cd132517e"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.upsample_s`](../../docs/core_catalog/bindings/ml.lm2#L6107)

  API

  **Форма вызова [`upsample_s`](../../docs/core_catalog/bindings/ml.lm2#L6107):**

  ```lm2
  ml.nnom\upsample_s(input_config)
  ```

  **Реализация C:** [nnom_upsample.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_upsample.c&lang=ru#line-22)

  Источник: [nnom_upsample.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_upsample.h&lang=ru#line-42) · [LMX adapter: ml.lm2:6100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6100) · [nnom_upsample.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_upsample.h&lang=ru#line-43) · [LMX adapter: ml.lm2:6100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-6100)

  [Полная справка](../../docs/core_catalog/bindings/help/nnom_nnom.ru.md#method-capi_c07555b84e2f3e15).

  <a id="reading-method-capi_c07555b84e2f3e15"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.xtbuild`](../../docs/core_catalog/bindings/ml.lm2#L7495)

  **Форма вызова [`xtbuild`](../../docs/core_catalog/bindings/ml.lm2#L7495):**

  ```lm2
  ml.tinn\xtbuild(input_nips input_nhid input_nops)
  ```

  **Реализация C:** [Tinn.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=ru#line-112)

  Источник: [Tinn.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=ru#line-32) · [LMX adapter: ml.lm2:7488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7488)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_tinn.ru.md#method-capi_dc5efa89fe030619).

  <a id="reading-method-capi_dc5efa89fe030619"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

- [`ml.xtprint`](../../docs/core_catalog/bindings/ml.lm2#L7545)

  Печатает array чисел с плавающей запятой. Полезно для печати прогнозов.

  **Форма вызова [`xtprint`](../../docs/core_catalog/bindings/ml.lm2#L7545):**

  ```lm2
  ml.tinn\xtprint(input_arr input_size)
  ```

  **Реализация C:** [Tinn.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=ru#line-170)

  Источник: [Tinn.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=ru#line-169) · [Tinn.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=ru#line-40) · [LMX adapter: ml.lm2:7538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-7538)

  [Полная справка](../../docs/core_catalog/bindings/help/micro_mlp_tinn.ru.md#method-capi_6e5e534ece637e10).

  <a id="reading-method-capi_6e5e534ece637e10"></a>

  [По теме: Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md)
