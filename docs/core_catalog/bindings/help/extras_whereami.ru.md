# extras:whereami — справка по методам

Закреплённая версия исходников: `pinned upstream HEAD`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `wai_getExecutablePath`

Узнаем, сколько байтов нужно для пути к запущенной программе. Укажем нулевую ёмкость и пустые указатели для пути и длины каталога.

```lm2
PathBufferSize:
    @char: destination
    @int: directoryLength
    return: int
    run:
        int:
            capacity := 0
            length := os\path\whereami\wai_getExecutablePath(destination capacity directoryLength)
        if: length < 0
            return: length
        return: length + 1
```

К положительной длине добавляем один байт, чтобы самим записать в конце нуль. При ошибке сохраняем отрицательный код.

[`wai_getExecutablePath`](#method-capi_5f8b741ff264264e)

## Практические примеры

- [Получить каталог выполняемой программы](#scenario-more_systems_executable_directory)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_5f8b741ff264264e"></a>
## `wai_getExecutablePath`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@char` | Место для результата операции. † |
| `capacity` | `int` | Вместимость предоставленного вызывающим кодом буфера пути в байтах. † |
| `dirname_length` | `@int` | Необязательный выход для длины префикса каталога в возвращённом пути. † |

**Тип результата LMX:** `int`.

```c
int wai_getExecutablePath ( char * out , int capacity , int * dirname_length )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
char* path = NULL;
int length, dirname_length;

printf("library loaded\n");

length = wai_getExecutablePath(NULL, 0, &dirname_length);
if (length > 0)
{
  path = (char*)malloc(length + 1);
  wai_getExecutablePath(path, length, &dirname_length);
  path[length] = '\0';

  printf("executable path: %s\n", path);
```

Лицензия примера — MIT.

**Форма вызова [`wai_getExecutablePath`](../os.lm2#L6821):**

```lm2
os\path\whereami\wai_getExecutablePath(input_out input_capacity input_dirname_length)
```

<details>
<summary>Реализация C — варианты исходников (6)</summary>

- [whereami.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=ru#line-152)
- [whereami.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=ru#line-203)
- [whereami.c:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=ru#line-391)
- [whereami.c:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=ru#line-499)
- [whereami.c:607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=ru#line-607)
- [whereami.c:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=ru#line-712)

</details>

Источник: [whereami.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.h&lang=ru#line-41) · [Адаптер LMX: os.lm2:6812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6812) · [library.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fwhereami%2Fexample%2Flibrary.c&lang=ru#line-16)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Исполняемый файл](https://ru.wikipedia.org/wiki/%D0%98%D1%81%D0%BF%D0%BE%D0%BB%D0%BD%D1%8F%D0%B5%D0%BC%D1%8B%D0%B9_%D1%84%D0%B0%D0%B9%D0%BB) · [Исходник C: whereami.h:41 (whereami: wai_getExecutablePath)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.h&lang=ru#line-41) · [Адаптер LMX: os.lm2:6812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6812)

<a id="scenario-more_systems_executable_directory"></a>
**Получить каталог выполняемой программы**

Сначала запросим длину пути исполняемого файла, затем выделим буфер с дополнительным байтом для завершающего нуля.

```lm3
include: "../bindings/os.lm2"
include: "../bindings/standard.lm2"

MoreSystemsExecutableDirectory:
    return: int
    run:
        int:
            length := os\path\whereami\wai_getExecutablePath(0 0 0)
            directoryEnd := 0
        Standard\assert(length > 0)
        @char: path := Standard\malloc(length + 1)
        Standard\assert(path != 0)
        Standard\assert(os\path\whereami\wai_getExecutablePath(path length @directoryEnd) = length)
        path[length] := 0
        Standard\assert(path[0] = 47 && directoryEnd > 0 && directoryEnd < length)
        Standard\assert(path[directoryEnd] = 47)
        @Standard\File: file := Standard\fopen(path "rb")
        Standard\assert(file != 0)
        Standard\assert(Standard\fclose(file) = 0)
        Standard\free(path)
        Standard\puts("executable path and directory boundary found")
        return: 0
```

Повторный запрос заполняет абсолютный путь и смещение конца каталога. Проверим разделитель и существование файла, не привязываясь к имени временного каталога.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_executable_directory.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_executable_directory.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_41dbd56714810e95"></a>
## `wai_getModulePath`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@char` | Место для результата операции. † |
| `capacity` | `int` | Вместимость предоставленного вызывающим кодом буфера пути в байтах. † |
| `dirname_length` | `@int` | Необязательный выход для длины префикса каталога в возвращённом пути. † |

**Тип результата LMX:** `int`.

```c
int wai_getModulePath ( char * out , int capacity , int * dirname_length )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
  printf("  dirname: %s\n", path);
  printf("  basename: %s\n", path + dirname_length + 1);
  free(path);
}

length = wai_getModulePath(NULL, 0, &dirname_length);
if (length > 0)
{
  path = (char*)malloc(length + 1);
  wai_getModulePath(path, length, &dirname_length);
  path[length] = '\0';

  printf("module path: %s\n", path);
```

Лицензия примера — MIT.

**Форма вызова [`wai_getModulePath`](../os.lm2#L6828):**

```lm2
os\path\whereami\wai_getModulePath(input_out input_capacity input_dirname_length)
```

<details>
<summary>Реализация C — варианты исходников (5)</summary>

- [whereami.c:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=ru#line-158)
- [whereami.c:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=ru#line-265)
- [whereami.c:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=ru#line-442)
- [whereami.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=ru#line-548)
- [whereami.c:764](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=ru#line-764)

</details>

Источник: [whereami.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.h&lang=ru#line-63) · [Адаптер LMX: os.lm2:6812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6812) · [library.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fwhereami%2Fexample%2Flibrary.c&lang=ru#line-30)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Исполняемый файл](https://ru.wikipedia.org/wiki/%D0%98%D1%81%D0%BF%D0%BE%D0%BB%D0%BD%D1%8F%D0%B5%D0%BC%D1%8B%D0%B9_%D1%84%D0%B0%D0%B9%D0%BB) · [Исходник C: whereami.h:63 (whereami: wai_getModulePath)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.h&lang=ru#line-63) · [Адаптер LMX: os.lm2:6812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6812)
