# Файлы матриц

Файлы матриц — библиотека Matio.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\matrix`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Matio | [Справка](../../docs/core_catalog/bindings/knowledge_extra_matio.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L62522) | Чтение и запись массивов MATLAB MAT с явными размерностями и типом элементов. |

## Содержание

- [Переменные и их описания](#purpose-variables)
- [Файлы и параметры](#purpose-files)

<a id="purpose-variables"></a>
## Переменные и их описания

Переменная MAT хранит тип, размерности и данные. Cell и struct имеют вложенные значения; операции чтения сведений позволяют узнать форму до загрузки содержимого.

| Аргументы | Назначение и использование |
| --- | --- |
| `matvar`, `mat`, `index`, `name`, `fields`, `field_name`, `field_index`, `fieldname` | MAT-файл, его переменная или выбранный cell/struct-элемент. Поле выбирают по имени/индексу, ячейку — по индексу. |
| `start`, `stride`, `edge`, `data`, `rank`, `dims`, `opt`, `compress` | Форма массива и выборка: start/stride/edge задают начало, шаг и число элементов по осям. Class_type/data_type описывают класс и представление значения, compress — режим записи. |

- [`document\matrix\Mat_VarAddStructField`](../../docs/core_catalog/bindings/document.lm2#L63241)

  Добавляет field в structure

  **Результат:** 0 об успехе

  **Форма вызова [`Mat_VarAddStructField`](../../docs/core_catalog/bindings/document.lm2#L63241):**

  ```lm2
  document\matrix\matio\Mat_VarAddStructField(input_matvar input_fieldname)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [matvar_struct.c:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L119) · [matio.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L304)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_62bdea1956fd1b3b).

- [`document\matrix\Mat_VarCalloc`](../../docs/core_catalog/bindings/document.lm2#L63312)

  MAT переменные function

  **Форма вызова [`Mat_VarCalloc`](../../docs/core_catalog/bindings/document.lm2#L63312):**

  ```lm2
  document\matrix\matio\Mat_VarCalloc()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [mat.c:1196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1196) · [matio.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L285)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_23f1404b2baccebe).

- [`document\matrix\Mat_VarCreate`](../../docs/core_catalog/bindings/document.lm2#L62704)

  Создает переменную MAT с заданным именем и (необязательно) данными.

  **Результат:** Переменная MAT, которую можно записать в файл или использовать иным образом.

  **Пример из документации:**

  ```c
      int rank=2, dims[2] = {3,2}, nfields = 3;
      matvar_t **vars;

      vars = malloc((3*2*nfields+1)*sizeof(matvar_t *));
      vars[0]             = Mat_VarCreate(...);
         :
      vars[3*2*nfields-1] = Mat_VarCreate(...);
      vars[3*2*nfields]   = NULL;
  ```

  Пример из документации закреплённой версии исходников; здесь не запускался.

  **Форма вызова [`Mat_VarCreate`](../../docs/core_catalog/bindings/document.lm2#L62704):**

  ```lm2
  document\matrix\matio\Mat_VarCreate(input_name input_class_type input_data_type input_rank input_dims input_data input_opt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat.c:1251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1251) · [matio.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L287)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_0bc89ff60791ba18).

- [`document\matrix\Mat_VarCreateStruct`](../../docs/core_catalog/bindings/document.lm2#L62788)

  Создает переменную structure MATLAB с заданным именем и field.

  **Результат:** pointer на переменную новой structure MATLAB в случае успеха, NULL в случае ошибки.

  **Форма вызова [`Mat_VarCreateStruct`](../../docs/core_catalog/bindings/document.lm2#L62788):**

  ```lm2
  document\matrix\matio\Mat_VarCreateStruct(input_name input_rank input_dims input_fields input_nfields)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [matvar_struct.c:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L80) · [matio.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L290)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_c3526c350f5e7f2a).

- [`document\matrix\Mat_VarCreateStruct2`](../../docs/core_catalog/bindings/document.lm2#L62768)

  Создает переменную structure MATLAB с заданным именем и field.

  **Результат:** pointer на переменную новой structure MATLAB в случае успеха, NULL в случае ошибки.

  **Форма вызова [`Mat_VarCreateStruct2`](../../docs/core_catalog/bindings/document.lm2#L62768):**

  ```lm2
  document\matrix\matio\Mat_VarCreateStruct2(input_name input_rank input_dims input_fields)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [matvar_struct.c:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L97) · [matio.h:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L293)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_73592af256724ed5).

- [`document\matrix\Mat_VarDelete`](../../docs/core_catalog/bindings/document.lm2#L63073)

  Удаляет переменную из файла

  **Результат:** 0 об успехе

  **Форма вызова [`Mat_VarDelete`](../../docs/core_catalog/bindings/document.lm2#L63073):**

  ```lm2
  document\matrix\matio\Mat_VarDelete(input_mat input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat.c:1589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1589) · [matio.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L295)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_237f5b0c5033445d).

- [`document\matrix\Mat_VarDuplicate`](../../docs/core_catalog/bindings/document.lm2#L62895)

  Дублирует structure matvar_t.

  **Результат:** pointer на дублированную structure matvar_t.

  **Форма вызова [`Mat_VarDuplicate`](../../docs/core_catalog/bindings/document.lm2#L62895):**

  ```lm2
  document\matrix\matio\Mat_VarDuplicate(input_in input_opt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat.c:1736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1736) · [matio.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L296)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_7208cb418400d258).

- [`document\matrix\Mat_VarFree`](../../docs/core_catalog/bindings/document.lm2#L63360)

  Освобождает всю выделенную memory, связанную со structure.

  **Форма вызова [`Mat_VarFree`](../../docs/core_catalog/bindings/document.lm2#L63360):**

  ```lm2
  document\matrix\matio\Mat_VarFree(input_matvar)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat.c:1976](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1976) · [matio.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L297)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_d28005bff9ff7151).

- [`document\matrix\Mat_VarGetCell`](../../docs/core_catalog/bindings/document.lm2#L62908)

  Возвращает pointer на array ячеек по определенному index.

  **Результат:** pointer на field array ячеек в случае успеха, NULL в случае ошибки.

  **Форма вызова [`Mat_VarGetCell`](../../docs/core_catalog/bindings/document.lm2#L62908):**

  ```lm2
  document\matrix\matio\Mat_VarGetCell(input_matvar input_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [matvar_cell.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_cell.c#L13) · [matio.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L298)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_791506cf277c7a8a).

- [`document\matrix\Mat_VarGetCells`](../../docs/core_catalog/bindings/document.lm2#L62842)

  Индексирует array ячеек

  **Результат:** array pointer на ячейки

  **Форма вызова [`Mat_VarGetCells`](../../docs/core_catalog/bindings/document.lm2#L62842):**

  ```lm2
  document\matrix\matio\Mat_VarGetCells(input_matvar input_start input_stride input_edge)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [matvar_cell.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_cell.c#L42) · [matio.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L299)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_239ec5a73ac5ce57).

- [`document\matrix\Mat_VarGetCellsLinear`](../../docs/core_catalog/bindings/document.lm2#L62938)

  Индексирует array ячеек

  **Результат:** array pointer на ячейки

  **Форма вызова [`Mat_VarGetCellsLinear`](../../docs/core_catalog/bindings/document.lm2#L62938):**

  ```lm2
  document\matrix\matio\Mat_VarGetCellsLinear(input_matvar input_start input_stride input_edge)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [matvar_cell.c:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_cell.c#L132) · [matio.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L301)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_cd8ffccbfb291340).

- [`document\matrix\Mat_VarGetClassName`](../../docs/core_catalog/bindings/document.lm2#L62619)

  Возвращает имя class MCOS для непрозрачной/объектной переменной.

  **Результат:** string имени class или NULL, если это не переменная MCOS.

  **Форма вызова [`Mat_VarGetClassName`](../../docs/core_catalog/bindings/document.lm2#L62619):**

  ```lm2
  document\matrix\matio\Mat_VarGetClassName(input_matvar)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat.c:2642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2642) · [matio.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L317)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_04da0cb78b52aa8b).

- [`document\matrix\Mat_VarGetNumberOfFields`](../../docs/core_catalog/bindings/document.lm2#L62641)

  Возвращает количество field в структурной переменной

  **Результат:** Количество field

  **Форма вызова [`Mat_VarGetNumberOfFields`](../../docs/core_catalog/bindings/document.lm2#L62641):**

  ```lm2
  document\matrix\matio\Mat_VarGetNumberOfFields(input_matvar)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [matvar_struct.c:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L184) · [matio.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L303)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_9c415487db8ccc25).

- [`document\matrix\Mat_VarGetSize`](../../docs/core_catalog/bindings/document.lm2#L62630)

  Вычисляет размер переменной Matlab в byte

  **Результат:** размер переменной в byte или 0 в случае ошибки

  **Форма вызова [`Mat_VarGetSize`](../../docs/core_catalog/bindings/document.lm2#L62630):**

  ```lm2
  document\matrix\matio\Mat_VarGetSize(input_matvar)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat.c:2339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2339) · [matio.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L302)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_566426dd470ad09a).

- [`document\matrix\Mat_VarGetStructField`](../../docs/core_catalog/bindings/document.lm2#L62977)

  Находит field structure

  **Результат:** pointer на field structure в случае успеха, NULL в случае ошибки.

  **Форма вызова [`Mat_VarGetStructField`](../../docs/core_catalog/bindings/document.lm2#L62977):**

  ```lm2
  document\matrix\matio\Mat_VarGetStructField(input_matvar input_name_or_index input_opt input_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [matvar_struct.c:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L311) · [matio.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L310)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_7a91f8e86d57b5b4).

- [`document\matrix\Mat_VarGetStructFieldByIndex`](../../docs/core_catalog/bindings/document.lm2#L62993)

  Находит field structure по index field

  **Результат:** pointer на field structure в случае успеха, NULL в случае ошибки.

  **Форма вызова [`Mat_VarGetStructFieldByIndex`](../../docs/core_catalog/bindings/document.lm2#L62993):**

  ```lm2
  document\matrix\matio\Mat_VarGetStructFieldByIndex(input_matvar input_field_index input_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [matvar_struct.c:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L225) · [matio.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L306)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_1d71c3566bddee65).

- [`document\matrix\Mat_VarGetStructFieldByName`](../../docs/core_catalog/bindings/document.lm2#L62878)

  Находит field structure по имени field

  **Результат:** pointer на field structure в случае успеха, NULL в случае ошибки.

  **Форма вызова [`Mat_VarGetStructFieldByName`](../../docs/core_catalog/bindings/document.lm2#L62878):**

  ```lm2
  document\matrix\matio\Mat_VarGetStructFieldByName(input_matvar input_field_name input_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [matvar_struct.c:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L265) · [matio.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L308)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_f2d2e7cebbf0bc28).

- [`document\matrix\Mat_VarGetStructFieldnames`](../../docs/core_catalog/bindings/document.lm2#L62608)

  Возвращает имена полей структурной переменной

  **Результат:** array имен полей

  **Форма вызова [`Mat_VarGetStructFieldnames`](../../docs/core_catalog/bindings/document.lm2#L62608):**

  ```lm2
  document\matrix\matio\Mat_VarGetStructFieldnames(input_matvar)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [matvar_struct.c:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L205) · [matio.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L305)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_3f3a7e3d35995321).

- [`document\matrix\Mat_VarGetStructs`](../../docs/core_catalog/bindings/document.lm2#L62862)

  Индексирует structure

  **Результат:** Новый array structure с field, индексированными от `matvar.`.

  **Форма вызова [`Mat_VarGetStructs`](../../docs/core_catalog/bindings/document.lm2#L62862):**

  ```lm2
  document\matrix\matio\Mat_VarGetStructs(input_matvar input_start input_stride input_edge input_copy_fields)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [matvar_struct.c:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L352) · [matio.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L312)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_33d85b3493421b06).

- [`document\matrix\Mat_VarGetStructsLinear`](../../docs/core_catalog/bindings/document.lm2#L62958)

  Индексирует structure

  **Результат:** Новая structure с field, проиндексированными из matvar.

  **Форма вызова [`Mat_VarGetStructsLinear`](../../docs/core_catalog/bindings/document.lm2#L62958):**

  ```lm2
  document\matrix\matio\Mat_VarGetStructsLinear(input_matvar input_start input_stride input_edge input_copy_fields)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [matvar_struct.c:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L482) · [matio.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L314)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_177def12c9bebcc3).

- [`document\matrix\Mat_VarPrint`](../../docs/core_catalog/bindings/document.lm2#L62920)

  Печатает переменную информацию

  **Форма вызова [`Mat_VarPrint`](../../docs/core_catalog/bindings/document.lm2#L62920):**

  ```lm2
  document\matrix\matio\Mat_VarPrint(input_matvar input_printdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat.c:2473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2473) · [matio.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L316)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_e2d36f969794f612).

- [`document\matrix\Mat_VarRead`](../../docs/core_catalog/bindings/document.lm2#L63086)

  Считывает переменную с заданным именем из файла MAT.

  **Результат:** pointer на structure `matvar_t`, содержащую информацию о переменной MAT.

  **Форма вызова [`Mat_VarRead`](../../docs/core_catalog/bindings/document.lm2#L63086):**

  ```lm2
  document\matrix\matio\Mat_VarRead(input_mat input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat.c:2931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2931) · [matio.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L318)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_bf36a80a4343004e).

- [`document\matrix\Mat_VarReadData`](../../docs/core_catalog/bindings/document.lm2#L63191)

  Считывает переменные данные MAT из файла.

  **Результат:** 0 об успехе

  **Форма вызова [`Mat_VarReadData`](../../docs/core_catalog/bindings/document.lm2#L63191):**

  ```lm2
  document\matrix\matio\Mat_VarReadData(input_mat input_matvar input_data input_start input_stride input_edge)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat.c:2661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2661) · [matio.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L319)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_31f6e2ce10ae92fc).

- [`document\matrix\Mat_VarReadDataAll`](../../docs/core_catalog/bindings/document.lm2#L63133)

  Считывает все данные для переменной Matlab.

  **Результат:** ненулевое значение в случае ошибки

  **Форма вызова [`Mat_VarReadDataAll`](../../docs/core_catalog/bindings/document.lm2#L63133):**

  ```lm2
  document\matrix\matio\Mat_VarReadDataAll(input_mat input_matvar)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat.c:2718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2718) · [matio.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L321)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_f90828da1c2361cb).

- [`document\matrix\Mat_VarReadDataLinear`](../../docs/core_catalog/bindings/document.lm2#L63213)

  Считывает подмножество переменной MAT, используя индексацию 1-D.

  **Результат:** 0 об успехе

  **Форма вызова [`Mat_VarReadDataLinear`](../../docs/core_catalog/bindings/document.lm2#L63213):**

  ```lm2
  document\matrix\matio\Mat_VarReadDataLinear(input_mat input_matvar input_data input_start input_stride input_edge)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat.c:2739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2739) · [matio.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L322)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_9873043966bb4106).

- [`document\matrix\Mat_VarReadInfo`](../../docs/core_catalog/bindings/document.lm2#L63094)

  Считывает информацию о переменной с заданным именем из файла MAT.

  **Результат:** pointer на structure `matvar_t`, содержащую информацию о переменной MAT.

  **Форма вызова [`Mat_VarReadInfo`](../../docs/core_catalog/bindings/document.lm2#L63094):**

  ```lm2
  document\matrix\matio\Mat_VarReadInfo(input_mat input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat.c:2863](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2863) · [matio.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L324)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_b00ed6a7aa741087).

- [`document\matrix\Mat_VarReadNext`](../../docs/core_catalog/bindings/document.lm2#L63342)

  Считывает следующую переменную в файле MAT.

  **Результат:** pointer на structure `matvar_t`, содержащую информацию о переменной MAT.

  **Форма вызова [`Mat_VarReadNext`](../../docs/core_catalog/bindings/document.lm2#L63342):**

  ```lm2
  document\matrix\matio\Mat_VarReadNext(input_mat)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat.c:2980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2980) · [matio.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L325)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_220bffe162dc5319).

- [`document\matrix\Mat_VarReadNextInfo`](../../docs/core_catalog/bindings/document.lm2#L63349)

  Считывает информацию о следующей переменной в файле MAT.

  **Результат:** pointer на structure `matvar_t`, содержащую информацию о переменной MAT.

  **Форма вызова [`Mat_VarReadNextInfo`](../../docs/core_catalog/bindings/document.lm2#L63349):**

  ```lm2
  document\matrix\matio\Mat_VarReadNextInfo(input_mat)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat.c:2795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2795) · [matio.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L327)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_a07a016d3b1b45d7).

- [`document\matrix\Mat_VarReadNextInfoPredicate`](../../docs/core_catalog/bindings/document.lm2#L63110)

  Считывает информацию следующей переменной в отфильтрованном файле MAT.

  **Результат:** pointer на structure `matvar_t`, содержащую информацию о переменной MAT.

  **Форма вызова [`Mat_VarReadNextInfoPredicate`](../../docs/core_catalog/bindings/document.lm2#L63110):**

  ```lm2
  document\matrix\matio\Mat_VarReadNextInfoPredicate(input_mat input_pred input_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat.c:2811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2811) · [matio.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L328)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_ffb737e24610a0ad).

- [`document\matrix\Mat_VarReadNextPredicate`](../../docs/core_catalog/bindings/document.lm2#L63119)

  Считывает следующую переменную в отфильтрованном файле MAT.

  **Результат:** pointer на structure `matvar_t`, содержащую информацию о переменной MAT.

  **Форма вызова [`Mat_VarReadNextPredicate`](../../docs/core_catalog/bindings/document.lm2#L63119):**

  ```lm2
  document\matrix\matio\Mat_VarReadNextPredicate(input_mat input_pred input_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat.c:2994](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2994) · [matio.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L326)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_66feeedd1079788b).

- [`document\matrix\Mat_VarSetCell`](../../docs/core_catalog/bindings/document.lm2#L63275)

  Устанавливает элемент array ячеек по определенному index

  **Результат:** pointer на предыдущий элемент ячейки или NULL, если предыдущего элемента ячейки не было или произошла ошибка.

  **Форма вызова [`Mat_VarSetCell`](../../docs/core_catalog/bindings/document.lm2#L63275):**

  ```lm2
  document\matrix\matio\Mat_VarSetCell(input_matvar input_index input_cell)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [matvar_cell.c:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_cell.c#L170) · [matio.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L330)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_0af762344c187dc4).

- [`document\matrix\Mat_VarSetStructFieldByIndex`](../../docs/core_catalog/bindings/document.lm2#L63293)

  Устанавливает field structure в заданную переменную

  **Результат:** pointer на предыдущее field (NULL, если предыдущего field нет)

  **Форма вызова [`Mat_VarSetStructFieldByIndex`](../../docs/core_catalog/bindings/document.lm2#L63293):**

  ```lm2
  document\matrix\matio\Mat_VarSetStructFieldByIndex(input_matvar input_field_index input_index input_field)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [matvar_struct.c:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L556) · [matio.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L331)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_2316a516b93fd30b).

- [`document\matrix\Mat_VarSetStructFieldByName`](../../docs/core_catalog/bindings/document.lm2#L63259)

  Устанавливает field structure в заданную переменную

  **Результат:** pointer на предыдущее field (NULL, если предыдущего field нет)

  **Форма вызова [`Mat_VarSetStructFieldByName`](../../docs/core_catalog/bindings/document.lm2#L63259):**

  ```lm2
  document\matrix\matio\Mat_VarSetStructFieldByName(input_matvar input_field_name input_index input_field)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [matvar_struct.c:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L597) · [matio.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L333)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_910c71733fbca6f6).

- [`document\matrix\Mat_VarWrite`](../../docs/core_catalog/bindings/document.lm2#L63150)

  Записывает заданную переменную MAT в файл MAT.

  **Результат:** 0 об успехе

  **Форма вызова [`Mat_VarWrite`](../../docs/core_catalog/bindings/document.lm2#L63150):**

  ```lm2
  document\matrix\matio\Mat_VarWrite(input_mat input_matvar input_compress)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat.c:3088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L3088) · [matio.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L335)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_a687c0f2eaeb2bc7).

- [`document\matrix\Mat_VarWriteAppend`](../../docs/core_catalog/bindings/document.lm2#L63169)

  Записывает/добавляет данную переменную MAT в файл версии 7.3 MAT .

  **Результат:** 0 об успехе

  **Форма вызова [`Mat_VarWriteAppend`](../../docs/core_catalog/bindings/document.lm2#L63169):**

  ```lm2
  document\matrix\matio\Mat_VarWriteAppend(input_mat input_matvar input_compress input_dim)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat.c:3183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L3183) · [matio.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L336)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_f8f3ed7c2c0ac8c4).

- [`document\matrix\Mat_VarWriteData`](../../docs/core_catalog/bindings/document.lm2#L62810)

  Записывает данные в переменную MAT.

  **Результат:** 1

  **Форма вызова [`Mat_VarWriteData`](../../docs/core_catalog/bindings/document.lm2#L62810):**

  ```lm2
  document\matrix\matio\Mat_VarWriteData(input_mat input_matvar input_data input_start input_stride input_edge)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat.c:3062](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L3062) · [matio.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L339)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_dc8135c294f75046).

- [`document\matrix\Mat_VarWriteInfo`](../../docs/core_catalog/bindings/document.lm2#L62824)

  Записывает заданную переменную MAT в файл MAT.

  **Результат:** 1

  **Форма вызова [`Mat_VarWriteInfo`](../../docs/core_catalog/bindings/document.lm2#L62824):**

  ```lm2
  document\matrix\matio\Mat_VarWriteInfo(input_mat input_matvar)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat.c:3041](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L3041) · [matio.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L338)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_8fe1b55b76e3e58b).

<a id="purpose-files"></a>
## Файлы и параметры

MAT-файл открывают, читают или записывают переменные, затем закрывают. Преобразования индексов отдельно связывают многомерные координаты с линейным смещением.

| Аргументы | Назначение и использование |
| --- | --- |
| `mat`, `index` | MAT-файл, его переменная или выбранный cell/struct-элемент. Поле выбирают по имени/индексу, ячейку — по индексу. |
| `rank`, `dims`, `class_type`, `data_type` | Форма массива и выборка: start/stride/edge задают начало, шаг и число элементов по осям. Class_type/data_type описывают класс и представление значения, compress — режим записи. |
| `rank`, `dims`, `index`, `matname`, `subs`, `mode`, `hdr_str`, `mat_file_ver` | Путь и режим файла, заголовок и версия MAT. Rank/dims/index/subs преобразуют линейную и многомерную индексацию; major/minor/release получают версию библиотеки. |
| `format`, `varargs`, `level`, `prog_name`, `helpstr`, `log_func`, `verb`, `s` | Формат и значения диагностического сообщения, уровень вывода и имя программы. Log_func задаёт пользовательский обработчик сообщений MATIO. |

- [`document\matrix\Mat_CalcSingleSubscript`](../../docs/core_catalog/bindings/document.lm2#L63009)

  Другие function

  **Результат:** Одиночный (линейный) индекс

  **Форма вызова [`Mat_CalcSingleSubscript`](../../docs/core_catalog/bindings/document.lm2#L63009):**

  ```lm2
  document\matrix\matio\Mat_CalcSingleSubscript(input_rank input_dims input_subs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat.c:2163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2163) · [matio.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L342)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_4b7870784a51d670).

- [`document\matrix\Mat_CalcSingleSubscript2`](../../docs/core_catalog/bindings/document.lm2#L63043)

  Вычислить один индекс из набора значений индекса

  **Результат:** 0 об успехе

  **Форма вызова [`Mat_CalcSingleSubscript2`](../../docs/core_catalog/bindings/document.lm2#L63043):**

  ```lm2
  document\matrix\matio\Mat_CalcSingleSubscript2(input_rank input_dims input_subs input_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat.c:2211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2211) · [matio.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L344)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_1bb3065c6ee5943c).

- [`document\matrix\Mat_CalcSubscripts`](../../docs/core_catalog/bindings/document.lm2#L63025)

  Вычислить набор значений индекса из одного (линейного) индекса

  **Результат:** array индексов измерений

  **Форма вызова [`Mat_CalcSubscripts`](../../docs/core_catalog/bindings/document.lm2#L63025):**

  ```lm2
  document\matrix\matio\Mat_CalcSubscripts(input_rank input_dims input_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat.c:2253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2253) · [matio.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L346)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_8495062b4e612b53).

- [`document\matrix\Mat_CalcSubscripts2`](../../docs/core_catalog/bindings/document.lm2#L63059)

  Вычислить набор значений индекса из одного (линейного) индекса

  **Результат:** array индексов измерений

  **Форма вызова [`Mat_CalcSubscripts2`](../../docs/core_catalog/bindings/document.lm2#L63059):**

  ```lm2
  document\matrix\matio\Mat_CalcSubscripts2(input_rank input_dims input_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat.c:2295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2295) · [matio.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L347)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_08e99f1257bce819).

- [`document\matrix\Mat_Close`](../../docs/core_catalog/bindings/document.lm2#L63324)

  Закрывает открытый файл Matlab MAT.

  **Результат:** 0 об успехе

  **Форма вызова [`Mat_Close`](../../docs/core_catalog/bindings/document.lm2#L63324):**

  ```lm2
  document\matrix\matio\Mat_Close(input_mat)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat.c:919](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L919) · [matio.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L276)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_970060d7a2afaa63).

- [`document\matrix\Mat_CreateVer`](../../docs/core_catalog/bindings/document.lm2#L62721)

  Создайте новый файл Matlab MAT.

  **Результат:** pointer на файл MAT или NULL, если это не удалось.  Это не простой FILE* и его не следует использовать как таковой.

  **Форма вызова [`Mat_CreateVer`](../../docs/core_catalog/bindings/document.lm2#L62721):**

  ```lm2
  document\matrix\matio\Mat_CreateVer(input_matname input_hdr_str input_mat_file_ver)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat.c:667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L667) · [matio.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L273)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_892d5a89fbe4c2b6).

- [`document\matrix\Mat_Critical`](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_764572380f522dcf)

  **Форма вызова `Mat_Critical`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [matio.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L257) · [io.c:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L377)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_764572380f522dcf).

- [`document\matrix\Mat_DebugMessage`](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_92577a2fdaafba24)

  **Форма вызова `Mat_DebugMessage`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [matio.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L266) · [io.c:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L329)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_92577a2fdaafba24).

- [`document\matrix\Mat_Error`](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_726c9349a840d28c)

  **Форма вызова `Mat_Error`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [matio.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L258) · [io.c:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L394)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_726c9349a840d28c).

- [`document\matrix\Mat_GetDir`](../../docs/core_catalog/bindings/document.lm2#L63227)

  Получает список переменных файла MAT.

  **Результат:** array имен переменных

  **Форма вызова [`Mat_GetDir`](../../docs/core_catalog/bindings/document.lm2#L63227):**

  ```lm2
  document\matrix\matio\Mat_GetDir(input_mat input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat.c:1037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1037) · [matio.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L282)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_7aace6b0c4141e69).

- [`document\matrix\Mat_GetFileAccessMode`](../../docs/core_catalog/bindings/document.lm2#L62567)

  Получает режим доступа к файлу данного файла MAT.

  **Результат:** Режим доступа к файлу MAT

  **Форма вызова [`Mat_GetFileAccessMode`](../../docs/core_catalog/bindings/document.lm2#L62567):**

  ```lm2
  document\matrix\matio\Mat_GetFileAccessMode(input_mat)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat.c:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L973) · [matio.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L278)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_628668d4fc2e7f43).

- [`document\matrix\Mat_GetFilename`](../../docs/core_catalog/bindings/document.lm2#L62589)

  Получает имя для данного файла MAT.

  **Результат:** MAT имя файла

  **Форма вызова [`Mat_GetFilename`](../../docs/core_catalog/bindings/document.lm2#L62589):**

  ```lm2
  document\matrix\matio\Mat_GetFilename(input_mat)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat.c:989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L989) · [matio.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L279)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_c40510c58bb2f1c4).

- [`document\matrix\Mat_GetHeader`](../../docs/core_catalog/bindings/document.lm2#L62596)

  Получает заголовок для данного файла MAT.

  **Результат:** Заголовок MAT

  **Форма вызова [`Mat_GetHeader`](../../docs/core_catalog/bindings/document.lm2#L62596):**

  ```lm2
  document\matrix\matio\Mat_GetHeader(input_mat)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat.c:1005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1005) · [matio.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L280)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_5e27162d17a3dbe7).

- [`document\matrix\Mat_GetLibraryVersion`](../../docs/core_catalog/bindings/document.lm2#L63375)

  Библиотечная function

  **Форма вызова [`Mat_GetLibraryVersion`](../../docs/core_catalog/bindings/document.lm2#L63375):**

  ```lm2
  document\matrix\matio\Mat_GetLibraryVersion(input_major input_minor input_release)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat.c:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L649) · [matio.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L251)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_6e2028f0726b0831).

- [`document\matrix\Mat_GetVersion`](../../docs/core_catalog/bindings/document.lm2#L62578)

  Получает версию данного файла MAT.

  **Результат:** Версия файла MAT

  **Форма вызова [`Mat_GetVersion`](../../docs/core_catalog/bindings/document.lm2#L62578):**

  ```lm2
  document\matrix\matio\Mat_GetVersion(input_mat)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat.c:1021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1021) · [matio.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L281)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_dac68f6e93d5db8a).

- [`document\matrix\Mat_Help`](../../docs/core_catalog/bindings/document.lm2#L62555)

  Выводит вспомогательную строку на стандартный вывод и завершает работу со статусом EXIT_SUCCESS (обычно 0).

  **Пример из документации:**

  ```c
  char *helpstr[] = {"My Help string line1","My help string line 2",NULL};
  Mat_Help(helpstr);
  ```

  Пример из документации закреплённой версии исходников; здесь не запускался.

  **Форма вызова [`Mat_Help`](../../docs/core_catalog/bindings/document.lm2#L62555):**

  ```lm2
  document\matrix\matio\Mat_Help(input_helpstr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [io.c:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L408) · [matio.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L260)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_14a09d69a1866858).

- [`document\matrix\Mat_LogClose`](../../docs/core_catalog/bindings/document.lm2#L63303)

  Закрывает систему журналирования

  **Форма вызова [`Mat_LogClose`](../../docs/core_catalog/bindings/document.lm2#L63303):**

  ```lm2
  document\matrix\matio\Mat_LogClose()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [io.c:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L428) · [matio.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L262)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_145845907154d34d).

- [`document\matrix\Mat_LogInit`](../../docs/core_catalog/bindings/document.lm2#L62544)

  Инициализирует систему журналирования

  **Результат:** 0 об успехе

  **Форма вызова [`Mat_LogInit`](../../docs/core_catalog/bindings/document.lm2#L62544):**

  ```lm2
  document\matrix\matio\Mat_LogInit(input_prog_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [io.c:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L443) · [matio.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L261)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_d8c13f6aae912530).

- [`document\matrix\Mat_LogInitFunc`](../../docs/core_catalog/bindings/document.lm2#L62735)

  Инициализирует систему журналирования

  **Результат:** 0 об успехе

  **Форма вызова [`Mat_LogInitFunc`](../../docs/core_catalog/bindings/document.lm2#L62735):**

  ```lm2
  document\matrix\matio\Mat_LogInitFunc(input_prog_name input_log_func)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [io.c:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L463) · [matio.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L263)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_ccef6c225b427574).

- [`document\matrix\Mat_Message`](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_34106572540ce0cb)

  **Форма вызова `Mat_Message`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [matio.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L265) · [io.c:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L304)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_34106572540ce0cb).

- [`document\matrix\Mat_Open`](../../docs/core_catalog/bindings/document.lm2#L62750)

  Открывает существующий файл Matlab MAT.

  **Результат:** pointer на файл MAT или NULL, если это не удалось.  Это не простой FILE* и его не следует использовать как таковой.

  **Форма вызова [`Mat_Open`](../../docs/core_catalog/bindings/document.lm2#L62750):**

  ```lm2
  document\matrix\matio\Mat_Open(input_matname input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat.c:709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L709) · [matio.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L277)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_a87a9710926dc74f).

- [`document\matrix\Mat_Rewind`](../../docs/core_catalog/bindings/document.lm2#L63331)

  Перематывает файл Matlab MAT к первой переменной.

  **Результат:** 0 об успехе

  **Форма вызова [`Mat_Rewind`](../../docs/core_catalog/bindings/document.lm2#L63331):**

  ```lm2
  document\matrix\matio\Mat_Rewind(input_mat)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat.c:1120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1120) · [matio.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L283)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_e4a0fd5db1f648b0).

- [`document\matrix\Mat_SetDebug`](../../docs/core_catalog/bindings/document.lm2#L62663)

  Установить parameter отладки

  **Форма вызова [`Mat_SetDebug`](../../docs/core_catalog/bindings/document.lm2#L62663):**

  ```lm2
  document\matrix\matio\Mat_SetDebug(input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [io.c:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L285) · [matio.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L256)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_455163f1ae540e99).

- [`document\matrix\Mat_SetVerbose`](../../docs/core_catalog/bindings/document.lm2#L62675)

  io.c

  **Форма вызова [`Mat_SetVerbose`](../../docs/core_catalog/bindings/document.lm2#L62675):**

  ```lm2
  document\matrix\matio\Mat_SetVerbose(input_verb input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [io.c:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L268) · [matio.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L254)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_a48212b0db5c35bb).

- [`document\matrix\Mat_SizeOf`](../../docs/core_catalog/bindings/document.lm2#L62532)

  Вычислить размер datatype MAT

  **Результат:** размер datatype в byte

  **Форма вызова [`Mat_SizeOf`](../../docs/core_catalog/bindings/document.lm2#L62532):**

  ```lm2
  document\matrix\matio\Mat_SizeOf(input_data_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [io.c:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L500) · [matio.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L269)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_3ded817195ca9354).

- [`document\matrix\Mat_SizeOfClass`](../../docs/core_catalog/bindings/document.lm2#L62653)

  Возвращает размер class Matlab.

  **Результат:** Размер class

  **Форма вызова [`Mat_SizeOfClass`](../../docs/core_catalog/bindings/document.lm2#L62653):**

  ```lm2
  document\matrix\matio\Mat_SizeOfClass(input_class_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat.c:1148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1148) · [matio.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L270)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_27196d4aa267f7d1).

- [`document\matrix\Mat_VerbMessage`](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_48e5e6df4d812756)

  **Форма вызова `Mat_VerbMessage`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [matio.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L267) · [io.c:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L354)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_48e5e6df4d812756).

- [`document\matrix\Mat_Warning`](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_73704d8df1bc3a3e)

  **Форма вызова `Mat_Warning`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [matio.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L268) · [io.c:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L487)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_73704d8df1bc3a3e).

<a id="example-capi_4b7870784a51d670"></a>
### Шаблон вызова: `document\matrix\Mat_CalcSingleSubscript`

Преобразование индексов [2,3] с нумерацией от 1 в массиве размером 2 × 3 в линейное смещение 5 с нумерацией от 0.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        int: rank
        c.lmx_knowledge_extra_matio_readonly_int_f3e979897c: dims
        c.lmx_knowledge_extra_matio_readonly_int_f3e979897c: subs
        return: c.lmx_knowledge_extra_matio_EXTERN_int_f6cda881bc
        run:
            return: document\matrix\Mat_CalcSingleSubscript(rank dims subs)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `rank` | `2` — Number of dimensions. |
| `dims` | Readable native int array [2,3]. |
| `subs` | Readable native int array [2,3], using MATIO one-based multidimensional subscripts. |

Проверка ожидает нативный результат: `5`.

[Пример LMX](../../docs/core_catalog/bindings/knowledge_extra_matio.help.lm2#L54) · [Проверка LMX](../../docs/core_catalog/bindings/knowledge_extra_matio.help.lm2#L69)

Статус исполнения проверок: `NOT_RUN`.
