# Файлы матриц

Файлы матриц — библиотека Matio.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\matrix`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Matio | [Справка](../../docs/core_catalog/bindings/knowledge_extra_matio.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L68943) | Чтение и запись массивов MATLAB MAT с явными размерностями и типом элементов. |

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

- [`document\matrix\Mat_VarAddStructField`](../../docs/core_catalog/bindings/document.lm2#L69796)

  Добавляет field в structure

  **Результат:** 0 об успехе

  **Форма вызова [`Mat_VarAddStructField`](../../docs/core_catalog/bindings/document.lm2#L69796):**

  ```lm2
  document\matrix\matio\Mat_VarAddStructField(input_matvar input_fieldname)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Добавляет данное field в structure. field должны представлять собой array pointer matvar_t того же размера, что и structure (т. е. field 1 на каждый элемент structure).

  устарело: вместо этого используйте Mat_VarAddStructField2.

  </details>

  **Реализация C:** [matvar_struct.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-131)

  Источник: [matvar_struct.c:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L119) · [matio.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L304)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_62bdea1956fd1b3b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarCalloc`](../../docs/core_catalog/bindings/document.lm2#L69867)

  MAT переменные function

  **Форма вызова [`Mat_VarCalloc`](../../docs/core_catalog/bindings/document.lm2#L69867):**

  ```lm2
  document\matrix\matio\Mat_VarCalloc()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выделяет memory для нового matvar_t и инициализирует все field.

  </details>

  **Реализация C:** [mat.c:1202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-1202)

  Источник: [mat.c:1196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1196) · [matio.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L285)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_23f1404b2baccebe).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarCreate`](../../docs/core_catalog/bindings/document.lm2#L69290)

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

  **Форма вызова [`Mat_VarCreate`](../../docs/core_catalog/bindings/document.lm2#L69290):**

  ```lm2
  document\matrix\matio\Mat_VarCreate(input_name input_class_type input_data_type input_rank input_dims input_data input_opt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создает переменную MAT, которую можно записать в файл Matlab MAT с заданным именем, datatype, размерами и данными.  Ранг всегда должен быть 2 или выше.
  т.е. скалярные значения будут иметь Rank=2 и dims[2] = {1,1}.  datatype — один из type MAT_T.  MAT добавляет MAT_T_STRUCT и MAT_T_CELL для создания structure и array ячеек соответственно.  Для MAT_T_STRUCT данные должны быть
  NULL завершаемый array переменных matvar_t * (т.е. для structure 3x2 с field 10 должны быть переменные 61 matvar_t * , где последней является NULL).  Для array ячеек завершение NULL не требуется.  Таким образом, чтобы создать array ячеек размером 3x2, данными будет адрес array переменных 6
  matvar_t * .

  пример:
  Чтобы создать structure размером 3x2 с field 3:

  пример:
  Чтобы создать array ячеек размером 3x2:

  </details>

  **Реализация C:** [mat.c:1308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-1308)

  Источник: [mat.c:1251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1251) · [matio.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L287)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_0bc89ff60791ba18).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarCreateStruct`](../../docs/core_catalog/bindings/document.lm2#L69343)

  Создает переменную structure MATLAB с заданным именем и field.

  **Результат:** pointer на переменную новой structure MATLAB в случае успеха, NULL в случае ошибки.

  **Форма вызова [`Mat_VarCreateStruct`](../../docs/core_catalog/bindings/document.lm2#L69343):**

  ```lm2
  document\matrix\matio\Mat_VarCreateStruct(input_name input_rank input_dims input_fields input_nfields)
  ```

  **Реализация C:** [matvar_struct.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-91)

  Источник: [matvar_struct.c:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L80) · [matio.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L290)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_c3526c350f5e7f2a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarCreateStruct2`](../../docs/core_catalog/bindings/document.lm2#L69323)

  Создает переменную structure MATLAB с заданным именем и field.

  **Результат:** pointer на переменную новой structure MATLAB в случае успеха, NULL в случае ошибки.

  **Форма вызова [`Mat_VarCreateStruct2`](../../docs/core_catalog/bindings/document.lm2#L69323):**

  ```lm2
  document\matrix\matio\Mat_VarCreateStruct2(input_name input_rank input_dims input_fields)
  ```

  **Реализация C:** [matvar_struct.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-107)

  Источник: [matvar_struct.c:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L97) · [matio.h:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L293)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_73592af256724ed5).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarDelete`](../../docs/core_catalog/bindings/document.lm2#L69628)

  Удаляет переменную из файла

  **Результат:** 0 об успехе

  **Форма вызова [`Mat_VarDelete`](../../docs/core_catalog/bindings/document.lm2#L69628):**

  ```lm2
  document\matrix\matio\Mat_VarDelete(input_mat input_name)
  ```

  **Реализация C:** [mat.c:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-1597)

  Источник: [mat.c:1589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1589) · [matio.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L295)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_237f5b0c5033445d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarDuplicate`](../../docs/core_catalog/bindings/document.lm2#L69516)

  Дублирует structure matvar_t.

  **Результат:** pointer на дублированную structure matvar_t.

  **Форма вызова [`Mat_VarDuplicate`](../../docs/core_catalog/bindings/document.lm2#L69516):**

  ```lm2
  document\matrix\matio\Mat_VarDuplicate(input_in input_opt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Предоставляет чистую function для дублирования structure matvar_t.

  </details>

  **Реализация C:** [mat.c:1749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-1749)

  Источник: [mat.c:1736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1736) · [matio.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L296)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_7208cb418400d258).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarFree`](../../docs/core_catalog/bindings/document.lm2#L70016)

  Освобождает всю выделенную memory, связанную со structure.

  **Форма вызова [`Mat_VarFree`](../../docs/core_catalog/bindings/document.lm2#L70016):**

  ```lm2
  document\matrix\matio\Mat_VarFree(input_matvar)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Освобождает memory, используемую переменной MAT.  Освобождает данные, связанные с переменной MAT, если она не NULL и MAT_F_DONT_COPY_DATA не использовалась.

  </details>

  **Реализация C:** [mat.c:1984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-1984)

  Источник: [mat.c:1976](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1976) · [matio.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L297)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_d28005bff9ff7151).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarGetCell`](../../docs/core_catalog/bindings/document.lm2#L69529)

  Возвращает pointer на array ячеек по определенному index.

  **Результат:** pointer на field array ячеек в случае успеха, NULL в случае ошибки.

  **Форма вызова [`Mat_VarGetCell`](../../docs/core_catalog/bindings/document.lm2#L69529):**

  ```lm2
  document\matrix\matio\Mat_VarGetCell(input_matvar input_index)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает pointer на field array ячеек по заданному относительному index 1.
  Файл MAT должен быть файлом Matlab версии 5.

  </details>

  **Реализация C:** [matvar_cell.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_cell.c&lang=ru#line-23)

  Источник: [matvar_cell.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_cell.c#L13) · [matio.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L298)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_791506cf277c7a8a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarGetCells`](../../docs/core_catalog/bindings/document.lm2#L69479)

  Индексирует array ячеек

  **Результат:** array pointer на ячейки

  **Форма вызова [`Mat_VarGetCells`](../../docs/core_catalog/bindings/document.lm2#L69479):**

  ```lm2
  document\matrix\matio\Mat_VarGetCells(input_matvar input_start input_stride input_edge)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Находит ячейки array ячеек по началу, stride и краю для каждой.
  измерение.  Ячейки помещаются в array pointer.  Ячейки освобождаться не должны, но array pointer должен быть освобожден.  Если необходимы копии, используйте Mat_VarDuplicate для каждой ячейки.

  Обратите внимание, что эта function ограничена array structure ранга меньше 10.

  </details>

  **Реализация C:** [matvar_cell.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_cell.c&lang=ru#line-62)

  Источник: [matvar_cell.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_cell.c#L42) · [matio.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L299)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_239ec5a73ac5ce57).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarGetCellsLinear`](../../docs/core_catalog/bindings/document.lm2#L69559)

  Индексирует array ячеек

  **Результат:** array pointer на ячейки

  **Форма вызова [`Mat_VarGetCellsLinear`](../../docs/core_catalog/bindings/document.lm2#L69559):**

  ```lm2
  document\matrix\matio\Mat_VarGetCellsLinear(input_matvar input_start input_stride input_edge)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Находит ячейки array ячеек по линейному индексу начала, stride и края.
  Ячейки помещаются в array pointer.  Сами ячейки не должны освобождаться, поскольку они являются частью исходного array ячеек, но array pointer должен быть освобожден.  Если необходимы копии, используйте Mat_VarDuplicate для каждой ячейки.
  Версия файла MAT должна быть 5.

  </details>

  **Реализация C:** [matvar_cell.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_cell.c&lang=ru#line-147)

  Источник: [matvar_cell.c:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_cell.c#L132) · [matio.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L301)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_cd8ffccbfb291340).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarGetClassName`](../../docs/core_catalog/bindings/document.lm2#L69953)

  Возвращает имя class MCOS для непрозрачной/объектной переменной.

  **Результат:** string имени class или NULL, если это не переменная MCOS.

  **Форма вызова [`Mat_VarGetClassName`](../../docs/core_catalog/bindings/document.lm2#L69953):**

  ```lm2
  document\matrix\matio\Mat_VarGetClassName(input_matvar)
  ```

  **Реализация C:** [mat.c:2649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2649)

  Источник: [mat.c:2642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2642) · [matio.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L317)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_04da0cb78b52aa8b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarGetNumberOfFields`](../../docs/core_catalog/bindings/document.lm2#L69931)

  Возвращает количество field в структурной переменной

  **Результат:** Количество field

  **Форма вызова [`Mat_VarGetNumberOfFields`](../../docs/core_catalog/bindings/document.lm2#L69931):**

  ```lm2
  document\matrix\matio\Mat_VarGetNumberOfFields(input_matvar)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает количество field в заданной structure.

  </details>

  **Реализация C:** [matvar_struct.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-192)

  Источник: [matvar_struct.c:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L184) · [matio.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L303)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_9c415487db8ccc25).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarGetSize`](../../docs/core_catalog/bindings/document.lm2#L69920)

  Вычисляет размер переменной Matlab в byte

  **Результат:** размер переменной в byte или 0 в случае ошибки

  **Форма вызова [`Mat_VarGetSize`](../../docs/core_catalog/bindings/document.lm2#L69920):**

  ```lm2
  document\matrix\matio\Mat_VarGetSize(input_matvar)
  ```

  <a id="worked-capi_566426dd470ad09a"></a>
  **Пример на LMX · `Mat_VarGetSize`**

  Соберём входные данные для `Mat_VarGetSize` в одном описании метода.

  ```lm2
  ReadMatVarGetSize:
      @document\matrix\matio\const_matvar_t: matvar
      return: document\matrix\matio\EXTERN_size_t
      run:
          return: document\matrix\matio\Mat_VarGetSize(matvar)
  ```

  При вызове `run` получим значение типа `EXTERN_size_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [mat.c:2346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2346)

  Источник: [mat.c:2339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2339) · [matio.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L302)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_566426dd470ad09a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarGetStructField`](../../docs/core_catalog/bindings/document.lm2#L69598)

  Находит field structure

  **Результат:** pointer на field structure в случае успеха, NULL в случае ошибки.

  **Форма вызова [`Mat_VarGetStructField`](../../docs/core_catalog/bindings/document.lm2#L69598):**

  ```lm2
  document\matrix\matio\Mat_VarGetStructField(input_matvar input_name_or_index input_opt input_index)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает pointer на field structure по заданному относительному index 0.

  </details>

  **Реализация C:** [matvar_struct.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-325)

  Источник: [matvar_struct.c:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L311) · [matio.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L310)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_7a91f8e86d57b5b4).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarGetStructFieldByIndex`](../../docs/core_catalog/bindings/document.lm2#L69614)

  Находит field structure по index field

  **Результат:** pointer на field structure в случае успеха, NULL в случае ошибки.

  **Форма вызова [`Mat_VarGetStructFieldByIndex`](../../docs/core_catalog/bindings/document.lm2#L69614):**

  ```lm2
  document\matrix\matio\Mat_VarGetStructFieldByIndex(input_matvar input_field_index input_index)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает pointer на field structure по заданному относительному index 0.

  </details>

  **Реализация C:** [matvar_struct.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-235)

  Источник: [matvar_struct.c:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L225) · [matio.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L306)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_1d71c3566bddee65).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarGetStructFieldByName`](../../docs/core_catalog/bindings/document.lm2#L69461)

  Находит field structure по имени field

  **Результат:** pointer на field structure в случае успеха, NULL в случае ошибки.

  **Форма вызова [`Mat_VarGetStructFieldByName`](../../docs/core_catalog/bindings/document.lm2#L69461):**

  ```lm2
  document\matrix\matio\Mat_VarGetStructFieldByName(input_matvar input_field_name input_index)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает pointer на field structure по заданному относительному index 0.

  </details>

  **Реализация C:** [matvar_struct.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-275)

  Источник: [matvar_struct.c:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L265) · [matio.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L308)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_f2d2e7cebbf0bc28).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarGetStructFieldnames`](../../docs/core_catalog/bindings/document.lm2#L69942)

  Возвращает имена полей структурной переменной

  **Результат:** array имен полей

  **Форма вызова [`Mat_VarGetStructFieldnames`](../../docs/core_catalog/bindings/document.lm2#L69942):**

  ```lm2
  document\matrix\matio\Mat_VarGetStructFieldnames(input_matvar)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает имена полей для данной structure. Возвращенные pointer являются внутренними по отношению к structure и не должны быть освобождены.

  </details>

  **Реализация C:** [matvar_struct.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-214)

  Источник: [matvar_struct.c:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L205) · [matio.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L305)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_3f3a7e3d35995321).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarGetStructs`](../../docs/core_catalog/bindings/document.lm2#L69499)

  Индексирует structure

  **Результат:** Новый array structure с field, индексированными от `matvar.`.

  **Форма вызова [`Mat_VarGetStructs`](../../docs/core_catalog/bindings/document.lm2#L69499):**

  ```lm2
  document\matrix\matio\Mat_VarGetStructs(input_matvar input_start input_stride input_edge input_copy_fields)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Находит structure array structure по началу, stride и краю для каждого измерения.  structure помещаются в новый array structure.  Если copy_fields не равен нулю, индексированные structure копируются и должны быть освобождены, но если copy_fields равен нулю, индексированные structure представляют собой мелкие дубликаты оригинала с сохраненной memory и должны быть освобождены.

  Обратите внимание, что эта function ограничена array structure с рангом ниже 10.

  </details>

  **Реализация C:** [matvar_struct.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-374)

  Источник: [matvar_struct.c:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L352) · [matio.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L312)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_33d85b3493421b06).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarGetStructsLinear`](../../docs/core_catalog/bindings/document.lm2#L69579)

  Индексирует structure

  **Результат:** Новая structure с field, проиндексированными из matvar.

  **Форма вызова [`Mat_VarGetStructsLinear`](../../docs/core_catalog/bindings/document.lm2#L69579):**

  ```lm2
  document\matrix\matio\Mat_VarGetStructsLinear(input_matvar input_start input_stride input_edge input_copy_fields)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Находит structure array structure по одному (линейному) началу, stride и краю.  structure помещаются в новый array structure.  Если copy_fields не равен нулю, индексированные structure копируются и должны быть освобождены, но если copy_fields равен нулю, индексированные structure представляют собой мелкие дубликаты оригинала с сохраненной memory и должны быть освобождены.
  Версия файла MAT должна быть 5.

  </details>

  **Реализация C:** [matvar_struct.c:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-499)

  Источник: [matvar_struct.c:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L482) · [matio.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L314)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_177def12c9bebcc3).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarPrint`](../../docs/core_catalog/bindings/document.lm2#L69541)

  Печатает переменную информацию

  **Форма вызова [`Mat_VarPrint`](../../docs/core_catalog/bindings/document.lm2#L69541):**

  ```lm2
  document\matrix\matio\Mat_VarPrint(input_matvar input_printdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выводит в стандартный формат значения structure `matvar_t`.

  </details>

  **Реализация C:** [mat.c:2481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2481)

  Источник: [mat.c:2473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2473) · [matio.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L316)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_e2d36f969794f612).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarRead`](../../docs/core_catalog/bindings/document.lm2#L69641)

  Считывает переменную с заданным именем из файла MAT.

  **Результат:** pointer на structure `matvar_t`, содержащую информацию о переменной MAT.

  **Форма вызова [`Mat_VarRead`](../../docs/core_catalog/bindings/document.lm2#L69641):**

  ```lm2
  document\matrix\matio\Mat_VarRead(input_mat input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Считывает следующую переменную в файле Matlab MAT.

  </details>

  **Реализация C:** [mat.c:2941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2941)

  Источник: [mat.c:2931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2931) · [matio.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L318)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_bf36a80a4343004e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarReadData`](../../docs/core_catalog/bindings/document.lm2#L69746)

  Считывает переменные данные MAT из файла.

  **Результат:** 0 об успехе

  **Форма вызова [`Mat_VarReadData`](../../docs/core_catalog/bindings/document.lm2#L69746):**

  ```lm2
  document\matrix\matio\Mat_VarReadData(input_mat input_matvar input_data input_start input_stride input_edge)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Считывает данные из переменной MAT.  Переменная должна быть прочитана Mat_VarReadInfo.

  </details>

  **Реализация C:** [mat.c:2675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2675)

  Источник: [mat.c:2661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2661) · [matio.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L319)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_31f6e2ce10ae92fc).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarReadDataAll`](../../docs/core_catalog/bindings/document.lm2#L69688)

  Считывает все данные для переменной Matlab.

  **Результат:** ненулевое значение в случае ошибки

  **Форма вызова [`Mat_VarReadDataAll`](../../docs/core_catalog/bindings/document.lm2#L69688):**

  ```lm2
  document\matrix\matio\Mat_VarReadDataAll(input_mat input_matvar)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выделяет memory и считывает данные для данной переменной Matlab.

  </details>

  **Реализация C:** [mat.c:2727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2727)

  Источник: [mat.c:2718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2718) · [matio.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L321)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_f90828da1c2361cb).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarReadDataLinear`](../../docs/core_catalog/bindings/document.lm2#L69768)

  Считывает подмножество переменной MAT, используя индексацию 1-D.

  **Результат:** 0 об успехе

  **Форма вызова [`Mat_VarReadDataLinear`](../../docs/core_catalog/bindings/document.lm2#L69768):**

  ```lm2
  document\matrix\matio\Mat_VarReadDataLinear(input_mat input_matvar input_data input_start input_stride input_edge)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Считывает данные из переменной MAT, используя линейный (1-D) режим индексации. Переменная должна быть прочитана Mat_VarReadInfo.

  </details>

  **Реализация C:** [mat.c:2753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2753)

  Источник: [mat.c:2739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2739) · [matio.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L322)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_9873043966bb4106).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarReadInfo`](../../docs/core_catalog/bindings/document.lm2#L69649)

  Считывает информацию о переменной с заданным именем из файла MAT.

  **Результат:** pointer на structure `matvar_t`, содержащую информацию о переменной MAT.

  **Форма вызова [`Mat_VarReadInfo`](../../docs/core_catalog/bindings/document.lm2#L69649):**

  ```lm2
  document\matrix\matio\Mat_VarReadInfo(input_mat input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Считывает информацию именованной переменной (или следующей переменной, если имя NULL) (class, комплекс flag/глобальный/логический, ранг, размеры и имя) из файла Matlab MAT.

  </details>

  **Реализация C:** [mat.c:2875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2875)

  Источник: [mat.c:2863](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2863) · [matio.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L324)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_b00ed6a7aa741087).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarReadNext`](../../docs/core_catalog/bindings/document.lm2#L69998)

  Считывает следующую переменную в файле MAT.

  **Результат:** pointer на structure `matvar_t`, содержащую информацию о переменной MAT.

  **Форма вызова [`Mat_VarReadNext`](../../docs/core_catalog/bindings/document.lm2#L69998):**

  ```lm2
  document\matrix\matio\Mat_VarReadNext(input_mat)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Считывает следующую переменную в файле Matlab MAT.

  </details>

  **Реализация C:** [mat.c:2989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2989)

  Источник: [mat.c:2980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2980) · [matio.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L325)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_220bffe162dc5319).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarReadNextInfo`](../../docs/core_catalog/bindings/document.lm2#L70005)

  Считывает информацию о следующей переменной в файле MAT.

  **Результат:** pointer на structure `matvar_t`, содержащую информацию о переменной MAT.

  **Форма вызова [`Mat_VarReadNextInfo`](../../docs/core_catalog/bindings/document.lm2#L70005):**

  ```lm2
  document\matrix\matio\Mat_VarReadNextInfo(input_mat)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Считывает информацию о следующей переменной (class, комплексные/глобальные/логические flag, ранг, размеры, имя и т. д.) из файла Matlab MAT. После чтения файл MAT располагается после текущей переменной.

  </details>

  **Реализация C:** [mat.c:2806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2806)

  Источник: [mat.c:2795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2795) · [matio.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L327)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_a07a016d3b1b45d7).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarReadNextInfoPredicate`](../../docs/core_catalog/bindings/document.lm2#L69665)

  Считывает информацию следующей переменной в отфильтрованном файле MAT.

  **Результат:** pointer на structure `matvar_t`, содержащую информацию о переменной MAT.

  **Форма вызова [`Mat_VarReadNextInfoPredicate`](../../docs/core_catalog/bindings/document.lm2#L69665):**

  ```lm2
  document\matrix\matio\Mat_VarReadNextInfoPredicate(input_mat input_pred input_user_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Считывает информацию о следующей переменной (class, комплексные/глобальные/логические flag, ранг, размеры, имя и т. д.) из файла Matlab MAT. Вызывает callback пользователя, чтобы проверить, где переменная должна быть полностью прочитана или пропущена.
  Если пропущено, пытается прочитать следующее до принятия или EOF.
  После чтения файл MAT располагается после текущей переменной.

  </details>

  **Реализация C:** [mat.c:2826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2826)

  Источник: [mat.c:2811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2811) · [matio.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L328)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_ffb737e24610a0ad).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarReadNextPredicate`](../../docs/core_catalog/bindings/document.lm2#L69674)

  Считывает следующую переменную в отфильтрованном файле MAT.

  **Результат:** pointer на structure `matvar_t`, содержащую информацию о переменной MAT.

  **Форма вызова [`Mat_VarReadNextPredicate`](../../docs/core_catalog/bindings/document.lm2#L69674):**

  ```lm2
  document\matrix\matio\Mat_VarReadNextPredicate(input_mat input_pred input_user_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Считывает следующую переменную в файле Matlab MAT. Вызывает callback пользователя, чтобы проверить, где переменная должна быть полностью прочитана или пропущена.
  Если пропущено, пытается прочитать следующее до принятия или EOF.

  </details>

  **Реализация C:** [mat.c:3006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-3006)

  Источник: [mat.c:2994](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2994) · [matio.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L326)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_66feeedd1079788b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarSetCell`](../../docs/core_catalog/bindings/document.lm2#L69830)

  Устанавливает элемент array ячеек по определенному index

  **Результат:** pointer на предыдущий элемент ячейки или NULL, если предыдущего элемента ячейки не было или произошла ошибка.

  **Форма вызова [`Mat_VarSetCell`](../../docs/core_catalog/bindings/document.lm2#L69830):**

  ```lm2
  document\matrix\matio\Mat_VarSetCell(input_matvar input_index input_cell)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устанавливает элемент array ячеек по заданному относительному index 0 в `cell.`.

  </details>

  **Реализация C:** [matvar_cell.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_cell.c&lang=ru#line-181)

  Источник: [matvar_cell.c:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_cell.c#L170) · [matio.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L330)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_0af762344c187dc4).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarSetStructFieldByIndex`](../../docs/core_catalog/bindings/document.lm2#L69848)

  Устанавливает field structure в заданную переменную

  **Результат:** pointer на предыдущее field (NULL, если предыдущего field нет)

  **Форма вызова [`Mat_VarSetStructFieldByIndex`](../../docs/core_catalog/bindings/document.lm2#L69848):**

  ```lm2
  document\matrix\matio\Mat_VarSetStructFieldByIndex(input_matvar input_field_index input_index input_field)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устанавливает field structure, заданное index относительного field 0 field_index для данного index относительной structure 0 `index`, в field.

  </details>

  **Реализация C:** [matvar_struct.c:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-569)

  Источник: [matvar_struct.c:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L556) · [matio.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L331)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_2316a516b93fd30b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarSetStructFieldByName`](../../docs/core_catalog/bindings/document.lm2#L69814)

  Устанавливает field structure в заданную переменную

  **Результат:** pointer на предыдущее field (NULL, если предыдущего field нет)

  **Форма вызова [`Mat_VarSetStructFieldByName`](../../docs/core_catalog/bindings/document.lm2#L69814):**

  ```lm2
  document\matrix\matio\Mat_VarSetStructFieldByName(input_matvar input_field_name input_index input_field)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устанавливает указанное имя field structure в заданном field 0 относительно `index`.

  </details>

  **Реализация C:** [matvar_struct.c:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-609)

  Источник: [matvar_struct.c:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L597) · [matio.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L333)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_910c71733fbca6f6).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarWrite`](../../docs/core_catalog/bindings/document.lm2#L69705)

  Записывает заданную переменную MAT в файл MAT.

  **Результат:** 0 об успехе

  **Форма вызова [`Mat_VarWrite`](../../docs/core_catalog/bindings/document.lm2#L69705):**

  ```lm2
  document\matrix\matio\Mat_VarWrite(input_mat input_matvar input_compress)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Записывает информацию переменной MAT, хранящуюся в matvar, в данный файл MAT.
  Переменная будет записана в конец файла.

  </details>

  **Реализация C:** [mat.c:3101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-3101)

  Источник: [mat.c:3088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L3088) · [matio.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L335)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_a687c0f2eaeb2bc7).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

  <a id="scenario-more_data_matio_matrix"></a>
  **Сохранить матрицу в MAT-файл**

  Создадим MAT-файл с матрицей 2×2 из чисел double. Значения передаются в порядке столбцов, принятом в MAT: [1, 2] — первый столбец, [3, 4] — второй.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/knowledge_extra_matio.lm2"

  MatioMatrix:
      return: int
      run:
          [2]size_t: dimensions [2, 2]
          [4]double: values [1, 2, 3, 4]
          @document\matrix\matio\mat_t: file document\matrix\Mat_CreateVer("matrix.mat", "Example matrix", MatioNative\MAT_FT_MAT5())
          Standard\assert(file != 0)
          @document\matrix\matio\matvar_t: variable document\matrix\Mat_VarCreate("samples", MatioNative\MAT_C_DOUBLE(), MatioNative\MAT_T_DOUBLE(), 2, @dimensions[0], @values[0], 0)
          Standard\assert(variable != 0 && document\matrix\Mat_VarWrite(file, variable, MatioNative\MAT_COMPRESSION_NONE()) = 0)
          document\matrix\Mat_VarFree(variable)
          Standard\assert(document\matrix\Mat_Close(file) = 0)
          file := document\matrix\Mat_Open("matrix.mat", MatioNative\MAT_ACC_RDONLY())
          Standard\assert(file != 0)
          variable := document\matrix\Mat_VarRead(file, "samples")
          Standard\assert(variable != 0 && variable\rank = 2 && variable\dims[0] = 2 && variable\dims[1] = 2)
          Standard\assert(variable\class_type = MatioNative\MAT_C_DOUBLE() && Standard\memcmp(variable\data, @values[0], 4 * sizeof(values[0])) = 0)
          document\matrix\Mat_VarFree(variable)
          Standard\assert(document\matrix\Mat_Close(file) = 0)
          Standard\assert(Standard\remove("matrix.mat") = 0)
          Standard\puts("MAT samples: 2 x 2 matrix restored")
          return: 0
  ```

  После повторного открытия проверим имя переменной, тип, размеры и все четыре значения. Переменная владеет копией данных и освобождается отдельно от файла.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_matio_matrix.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_matio_matrix.lm3&lang=ru&ref=main#line-1)

- [`document\matrix\Mat_VarWriteAppend`](../../docs/core_catalog/bindings/document.lm2#L69724)

  Записывает/добавляет данную переменную MAT в файл версии 7.3 MAT .

  **Результат:** 0 об успехе

  **Форма вызова [`Mat_VarWriteAppend`](../../docs/core_catalog/bindings/document.lm2#L69724):**

  ```lm2
  document\matrix\matio\Mat_VarWriteAppend(input_mat input_matvar input_compress input_dim)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Записывает числовые данные переменной MAT, хранящиеся в matvar, в заданный файл MAT. Переменная будет записана в конец файла, если она еще не существует или добавлена ​​к существующей переменной.

  </details>

  **Реализация C:** [mat.c:3198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-3198)

  Источник: [mat.c:3183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L3183) · [matio.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L336)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_f8f3ed7c2c0ac8c4).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarWriteData`](../../docs/core_catalog/bindings/document.lm2#L69445)

  Записывает данные в переменную MAT.

  **Результат:** 1

  **Форма вызова [`Mat_VarWriteData`](../../docs/core_catalog/bindings/document.lm2#L69445):**

  ```lm2
  document\matrix\matio\Mat_VarWriteData(input_mat input_matvar input_data input_start input_stride input_edge)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Записывает данные в переменную MAT.  Переменная должна быть предварительно записана с помощью Mat_VarWriteInfo.

  устарел:
  см.: Mat_VarWrite/Mat_VarWriteAppend

  </details>

  **Реализация C:** [mat.c:3078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-3078)

  Источник: [mat.c:3062](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L3062) · [matio.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L339)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_dc8135c294f75046).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VarWriteInfo`](../../docs/core_catalog/bindings/document.lm2#L69423)

  Записывает заданную переменную MAT в файл MAT.

  **Результат:** 1

  **Форма вызова [`Mat_VarWriteInfo`](../../docs/core_catalog/bindings/document.lm2#L69423):**

  ```lm2
  document\matrix\matio\Mat_VarWriteInfo(input_mat input_matvar)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Записывает информацию переменной MAT, хранящуюся в matvar, в данный файл MAT.
  Переменная будет записана в конец файла.

  устарел:
  см.: Mat_VarWrite/Mat_VarWriteAppend

  </details>

  **Реализация C:** [mat.c:3053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-3053)

  Источник: [mat.c:3041](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L3041) · [matio.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L338)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_8fe1b55b76e3e58b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

<a id="purpose-files"></a>
## Файлы и параметры

MAT-файл открывают, читают или записывают переменные, затем закрывают. Преобразования индексов отдельно связывают многомерные координаты с линейным смещением.

| Аргументы | Назначение и использование |
| --- | --- |
| `mat`, `index` | MAT-файл, его переменная или выбранный cell/struct-элемент. Поле выбирают по имени/индексу, ячейку — по индексу. |
| `rank`, `dims`, `class_type`, `data_type` | Форма массива и выборка: start/stride/edge задают начало, шаг и число элементов по осям. Class_type/data_type описывают класс и представление значения, compress — режим записи. |
| `rank`, `dims`, `index`, `matname`, `subs`, `mode`, `hdr_str`, `mat_file_ver` | Путь и режим файла, заголовок и версия MAT. Rank/dims/index/subs преобразуют линейную и многомерную индексацию; major/minor/release получают версию библиотеки. |
| `format`, `varargs`, `level`, `prog_name`, `helpstr`, `log_func`, `verb`, `s` | Формат и значения диагностического сообщения, уровень вывода и имя программы. Log_func задаёт пользовательский обработчик сообщений MATIO. |

- [`document\matrix\Mat_CalcSingleSubscript`](../../docs/core_catalog/bindings/document.lm2#L69359)

  Другие function

  **Результат:** Одиночный (линейный) индекс

  **Форма вызова [`Mat_CalcSingleSubscript`](../../docs/core_catalog/bindings/document.lm2#L69359):**

  ```lm2
  document\matrix\matio\Mat_CalcSingleSubscript(input_rank input_dims input_subs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вычислить один index из набора значений index

  Вычисляет один линейный index (относительно 0) с учетом относительного index 1 для каждого измерения.  В расчетах используется формула, приведенная ниже, где index — это линейный index, s — array длиной RANK, где каждый элемент — это index соответствующего измерения, D — array, элементы которого являются размерами переменной.
  [ index = \sum\limits_{k=0}^{RANK-1} [(s_k - 1) \prod\limits_{l=0}^{k} D_l ] ]

  </details>

  **Реализация C:** [mat.c:2180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2180)

  Источник: [mat.c:2163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2163) · [matio.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L342)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_4b7870784a51d670).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_CalcSingleSubscript2`](../../docs/core_catalog/bindings/document.lm2#L69393)

  Вычислить один индекс из набора значений индекса

  **Результат:** 0 об успехе

  **Форма вызова [`Mat_CalcSingleSubscript2`](../../docs/core_catalog/bindings/document.lm2#L69393):**

  ```lm2
  document\matrix\matio\Mat_CalcSingleSubscript2(input_rank input_dims input_subs input_index)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вычисляет один линейный index (относительно 0) с учетом относительного index 1 для каждого измерения.  В расчетах используется формула, приведенная ниже, где index — это линейный index, s — array длиной RANK, где каждый элемент — это index соответствующего измерения, D — array, элементы которого являются размерами переменной.
  [ index = \sum\limits_{k=0}^{RANK-1} [(s_k - 1) \prod\limits_{l=0}^{k} D_l ] ]

  </details>

  **Реализация C:** [mat.c:2229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2229)

  Источник: [mat.c:2211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2211) · [matio.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L344)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_1bb3065c6ee5943c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_CalcSubscripts`](../../docs/core_catalog/bindings/document.lm2#L69375)

  Вычислить набор значений индекса из одного (линейного) индекса

  **Результат:** array индексов измерений

  **Форма вызова [`Mat_CalcSubscripts`](../../docs/core_catalog/bindings/document.lm2#L69375):**

  ```lm2
  document\matrix\matio\Mat_CalcSubscripts(input_rank input_dims input_index)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вычисляет index относительно 1 для каждого измерения с учетом линейного index относительно 0.  index вычисляются следующим образом: s — array index измерений, D — array измерений, а index — линейный index.
  [ s_k = \lfloor\frac{1}{L} \prod\limits_{l = 0}^{k} D_l\rfloor + 1 ] [ L = index - \sum\limits_{l = k}^{RANK - 1} s_k \prod\limits_{m = 0}^{k} D_m ]

  </details>

  **Реализация C:** [mat.c:2272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2272)

  Источник: [mat.c:2253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2253) · [matio.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L346)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_8495062b4e612b53).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_CalcSubscripts2`](../../docs/core_catalog/bindings/document.lm2#L69409)

  Вычислить набор значений индекса из одного (линейного) индекса

  **Результат:** array индексов измерений

  **Форма вызова [`Mat_CalcSubscripts2`](../../docs/core_catalog/bindings/document.lm2#L69409):**

  ```lm2
  document\matrix\matio\Mat_CalcSubscripts2(input_rank input_dims input_index)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вычисляет index относительно 1 для каждого измерения с учетом линейного index относительно 0.  index вычисляются следующим образом: s — array index измерений, D — array измерений, а index — линейный index.
  [ s_k = \lfloor\frac{1}{L} \prod\limits_{l = 0}^{k} D_l\rfloor + 1 ] [ L = index - \sum\limits_{l = k}^{RANK - 1} s_k \prod\limits_{m = 0}^{k} D_m ]

  </details>

  **Реализация C:** [mat.c:2314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2314)

  Источник: [mat.c:2295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2295) · [matio.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L347)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_08e99f1257bce819).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_Close`](../../docs/core_catalog/bindings/document.lm2#L69980)

  Закрывает открытый файл Matlab MAT.

  **Результат:** 0 об успехе

  **Форма вызова [`Mat_Close`](../../docs/core_catalog/bindings/document.lm2#L69980):**

  ```lm2
  document\matrix\matio\Mat_Close(input_mat)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Закрывает данный файл Matlab MAT и освобождает всю memory вместе с ним.

  </details>

  **Реализация C:** [mat.c:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-927)

  Источник: [mat.c:919](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L919) · [matio.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L276)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_970060d7a2afaa63).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_CreateVer`](../../docs/core_catalog/bindings/document.lm2#L69261)

  Создайте новый файл Matlab MAT.

  **Результат:** pointer на файл MAT или NULL, если это не удалось.  Это не простой FILE* и его не следует использовать как таковой.

  **Форма вызова [`Mat_CreateVer`](../../docs/core_catalog/bindings/document.lm2#L69261):**

  ```lm2
  document\matrix\matio\Mat_CreateVer(input_matname input_hdr_str input_mat_file_ver)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создает новый файл Matlab MAT.

  Пытается создать новый файл Matlab MAT с заданным именем и необязательной string заголовка.  Если string заголовка не указана, используется string по умолчанию, содержащая программное обеспечение, версию и дату.  Если задана string заголовка, в файл записываются не более первых символов 116.
  Данная string заголовка не обязательно должна состоять из полных символов 116, но должна заканчиваться NULL.

  </details>

  **Реализация C:** [mat.c:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-683)

  Источник: [mat.c:667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L667) · [matio.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L273)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_892d5a89fbe4c2b6).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_Critical`](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_764572380f522dcf)

  **Форма вызова `Mat_Critical`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [io.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-381)

  Источник: [matio.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L257) · [io.c:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L377)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_764572380f522dcf).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_DebugMessage`](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_92577a2fdaafba24)

  **Форма вызова `Mat_DebugMessage`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [io.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-332)

  Источник: [matio.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L266) · [io.c:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L329)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_92577a2fdaafba24).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_Error`](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_726c9349a840d28c)

  **Форма вызова `Mat_Error`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [io.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-398)

  Источник: [matio.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L258) · [io.c:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L394)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_726c9349a840d28c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_GetDir`](../../docs/core_catalog/bindings/document.lm2#L69782)

  Получает список переменных файла MAT.

  **Результат:** array имен переменных

  **Форма вызова [`Mat_GetDir`](../../docs/core_catalog/bindings/document.lm2#L69782):**

  ```lm2
  document\matrix\matio\Mat_GetDir(input_mat input_n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получает список переменных файла MAT.

  </details>

  **Реализация C:** [mat.c:1046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-1046)

  Источник: [mat.c:1037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1037) · [matio.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L282)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_7aace6b0c4141e69).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_GetFileAccessMode`](../../docs/core_catalog/bindings/document.lm2#L69879)

  Получает режим доступа к файлу данного файла MAT.

  **Результат:** Режим доступа к файлу MAT

  **Форма вызова [`Mat_GetFileAccessMode`](../../docs/core_catalog/bindings/document.lm2#L69879):**

  ```lm2
  document\matrix\matio\Mat_GetFileAccessMode(input_mat)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получает режим доступа к файлу данного файла MAT.

  </details>

  **Реализация C:** [mat.c:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-981)

  Источник: [mat.c:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L973) · [matio.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L278)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_628668d4fc2e7f43).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_GetFilename`](../../docs/core_catalog/bindings/document.lm2#L69901)

  Получает имя для данного файла MAT.

  **Результат:** MAT имя файла

  **Форма вызова [`Mat_GetFilename`](../../docs/core_catalog/bindings/document.lm2#L69901):**

  ```lm2
  document\matrix\matio\Mat_GetFilename(input_mat)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получает имя для данного файла MAT.

  </details>

  **Реализация C:** [mat.c:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-997)

  Источник: [mat.c:989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L989) · [matio.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L279)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_c40510c58bb2f1c4).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_GetHeader`](../../docs/core_catalog/bindings/document.lm2#L69908)

  Получает заголовок для данного файла MAT.

  **Результат:** Заголовок MAT

  **Форма вызова [`Mat_GetHeader`](../../docs/core_catalog/bindings/document.lm2#L69908):**

  ```lm2
  document\matrix\matio\Mat_GetHeader(input_mat)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получает заголовок для данного файла MAT.

  </details>

  **Реализация C:** [mat.c:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-1013)

  Источник: [mat.c:1005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1005) · [matio.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L280)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_5e27162d17a3dbe7).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_GetLibraryVersion`](../../docs/core_catalog/bindings/document.lm2#L69968)

  Библиотечная function

  **Форма вызова [`Mat_GetLibraryVersion`](../../docs/core_catalog/bindings/document.lm2#L69968):**

  ```lm2
  document\matrix\matio\Mat_GetLibraryVersion(input_major input_minor input_release)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получить версию библиотеки

  Получает номер версии библиотеки

  </details>

  **Реализация C:** [mat.c:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-657)

  Источник: [mat.c:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L649) · [matio.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L251)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_6e2028f0726b0831).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_GetVersion`](../../docs/core_catalog/bindings/document.lm2#L69890)

  Получает версию данного файла MAT.

  **Результат:** Версия файла MAT

  **Форма вызова [`Mat_GetVersion`](../../docs/core_catalog/bindings/document.lm2#L69890):**

  ```lm2
  document\matrix\matio\Mat_GetVersion(input_mat)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получает версию данного файла MAT.

  </details>

  **Реализация C:** [mat.c:1029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-1029)

  Источник: [mat.c:1021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1021) · [matio.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L281)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_dac68f6e93d5db8a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_Help`](../../docs/core_catalog/bindings/document.lm2#L69094)

  Выводит вспомогательную строку на стандартный вывод и завершает работу со статусом EXIT_SUCCESS (обычно 0).

  **Пример из документации:**

  ```c
  char *helpstr[] = {"My Help string line1","My help string line 2",NULL};
  Mat_Help(helpstr);
  ```

  **Форма вызова [`Mat_Help`](../../docs/core_catalog/bindings/document.lm2#L69094):**

  ```lm2
  document\matrix\matio\Mat_Help(input_helpstr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выводит array string на стандартный вывод и завершает работу со статусом EXIT_SUCCESS.  array string должен иметь NULL в качестве последнего элемента.

  </details>

  **Реализация C:** [io.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-420)

  Источник: [io.c:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L408) · [matio.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L260)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_14a09d69a1866858).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_LogClose`](../../docs/core_catalog/bindings/document.lm2#L69858)

  Закрывает систему журналирования

  **Форма вызова [`Mat_LogClose`](../../docs/core_catalog/bindings/document.lm2#L69858):**

  ```lm2
  document\matrix\matio\Mat_LogClose()
  ```

  **Реализация C:** [io.c:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-434)

  Источник: [io.c:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L428) · [matio.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L262)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_145845907154d34d).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_LogInit`](../../docs/core_catalog/bindings/document.lm2#L69083)

  Инициализирует систему журналирования

  **Результат:** 0 об успехе

  **Форма вызова [`Mat_LogInit`](../../docs/core_catalog/bindings/document.lm2#L69083):**

  ```lm2
  document\matrix\matio\Mat_LogInit(input_prog_name)
  ```

  **Реализация C:** [io.c:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-450)

  Источник: [io.c:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L443) · [matio.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L261)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_d8c13f6aae912530).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_LogInitFunc`](../../docs/core_catalog/bindings/document.lm2#L69244)

  Инициализирует систему журналирования

  **Результат:** 0 об успехе

  **Форма вызова [`Mat_LogInitFunc`](../../docs/core_catalog/bindings/document.lm2#L69244):**

  ```lm2
  document\matrix\matio\Mat_LogInitFunc(input_prog_name input_log_func)
  ```

  **Реализация C:** [io.c:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-471)

  Источник: [io.c:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L463) · [matio.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L263)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_ccef6c225b427574).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_Message`](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_34106572540ce0cb)

  **Форма вызова `Mat_Message`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [io.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-307)

  Источник: [matio.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L265) · [io.c:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L304)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_34106572540ce0cb).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_Open`](../../docs/core_catalog/bindings/document.lm2#L69305)

  Открывает существующий файл Matlab MAT.

  **Результат:** pointer на файл MAT или NULL, если это не удалось.  Это не простой FILE* и его не следует использовать как таковой.

  **Форма вызова [`Mat_Open`](../../docs/core_catalog/bindings/document.lm2#L69305):**

  ```lm2
  document\matrix\matio\Mat_Open(input_matname input_mode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Пытается открыть файл Matlab MAT с заданным именем.

  </details>

  **Реализация C:** [mat.c:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-719)

  Источник: [mat.c:709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L709) · [matio.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L277)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_a87a9710926dc74f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_Rewind`](../../docs/core_catalog/bindings/document.lm2#L69987)

  Перематывает файл Matlab MAT к первой переменной.

  **Результат:** 0 об успехе

  **Форма вызова [`Mat_Rewind`](../../docs/core_catalog/bindings/document.lm2#L69987):**

  ```lm2
  document\matrix\matio\Mat_Rewind(input_mat)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Перематывает файл Matlab MAT к первой переменной.

  </details>

  **Реализация C:** [mat.c:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-1128)

  Источник: [mat.c:1120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1120) · [matio.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L283)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_e4a0fd5db1f648b0).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_SetDebug`](../../docs/core_catalog/bindings/document.lm2#L69188)

  Установить parameter отладки

  **Форма вызова [`Mat_SetDebug`](../../docs/core_catalog/bindings/document.lm2#L69188):**

  ```lm2
  document\matrix\matio\Mat_SetDebug(input_d)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устанавливает уровень отладки.  Это значение используется программой для определения того, какую информацию следует вывести на экран.

  </details>

  **Реализация C:** [io.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-293)

  Источник: [io.c:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L285) · [matio.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L256)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_455163f1ae540e99).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_SetVerbose`](../../docs/core_catalog/bindings/document.lm2#L69200)

  io.c

  **Форма вызова [`Mat_SetVerbose`](../../docs/core_catalog/bindings/document.lm2#L69200):**

  ```lm2
  document\matrix\matio\Mat_SetVerbose(input_verb input_s)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устанавливает подробные parameter

  Устанавливает уровень подробностей и уровень молчания.  Эти значения используются программами для определения того, какую информацию следует вывести на экран.

  </details>

  **Реализация C:** [io.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-277)

  Источник: [io.c:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L268) · [matio.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L254)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_a48212b0db5c35bb).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_SizeOf`](../../docs/core_catalog/bindings/document.lm2#L69166)

  Вычислить размер datatype MAT

  **Результат:** размер datatype в byte

  **Форма вызова [`Mat_SizeOf`](../../docs/core_catalog/bindings/document.lm2#L69166):**

  ```lm2
  document\matrix\matio\Mat_SizeOf(input_data_type)
  ```

  <a id="worked-capi_3ded817195ca9354"></a>
  **Пример на LMX · `Mat_SizeOf`**

  Соберём входные данные для `Mat_SizeOf` в одном описании метода.

  ```lm2
  ReadMatSizeOf:
      document\matrix\matio\enum_matio_types: data_type
      return: document\matrix\matio\EXTERN_size_t
      run:
          return: document\matrix\matio\Mat_SizeOf(data_type)
  ```

  При вызове `run` получим значение типа `EXTERN_size_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [io.c:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-507)

  Источник: [io.c:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L500) · [matio.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L269)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_3ded817195ca9354).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_SizeOfClass`](../../docs/core_catalog/bindings/document.lm2#L69178)

  Возвращает размер class Matlab.

  **Результат:** Размер class

  **Форма вызова [`Mat_SizeOfClass`](../../docs/core_catalog/bindings/document.lm2#L69178):**

  ```lm2
  document\matrix\matio\Mat_SizeOfClass(input_class_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает размер (в byte) class Matlab class_type.

  </details>

  **Реализация C:** [mat.c:1156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-1156)

  Источник: [mat.c:1148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1148) · [matio.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L270)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_27196d4aa267f7d1).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_VerbMessage`](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_48e5e6df4d812756)

  **Форма вызова `Mat_VerbMessage`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [io.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-357)

  Источник: [matio.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L267) · [io.c:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L354)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_48e5e6df4d812756).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

- [`document\matrix\Mat_Warning`](../../docs/core_catalog/bindings/help/knowledge_extra_matio.md#method-capi_73704d8df1bc3a3e)

  **Форма вызова `Mat_Warning`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [io.c:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-491)

  Источник: [matio.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L268) · [io.c:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L487)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_73704d8df1bc3a3e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

<a id="example-capi_4b7870784a51d670"></a>
### Пример на LMX · `Mat_CalcSingleSubscript`

У матрицы два ряда и три столбца. Передадим размеры `[2, 3]` и номер последней ячейки `[2, 3]`, считая ряды и столбцы с единицы.

```lm2
LastMatrixOffset:
    const_int_ptr: dimensions
    const_int_ptr: indices
    return: document\matrix\matio\EXTERN_int
    run:
        int: rank 2
        return: document\matrix\matio\Mat_CalcSingleSubscript(rank dimensions indices)
```

Линейный отсчёт начинается с нуля. Для шестой ячейки смещение равно 5.

[`Mat_CalcSingleSubscript`](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#method-capi_4b7870784a51d670) · [Исходные данные](../../docs/core_catalog/bindings/knowledge_extra_matio.help.lm2#L55) · [Проверка вызова](../../docs/core_catalog/bindings/knowledge_extra_matio.help.lm2#L70)

**Практические примеры**

- [Сохранить матрицу в MAT-файл](../../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#scenario-more_data_matio_matrix)
