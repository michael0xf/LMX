# systems:tinydir — справка по методам

Закреплённая версия исходников: `1.2.6`. Лицензия: BSD-2-Clause.

<a id="example"></a>
## Пример на LMX · `tinydir_open`

Передадим в TinyDir пустую строку C вместо пути и отдельное место под описание каталога.

```lm2
EmptyDirectoryName:
    @os\path\tinydir\tinydir_dir: directory
    const: @char: path
    return: int
    run:
        return: os\path\tinydir\tinydir_open(directory path)
```

Результат −1 означает отказ. Описание каталога ещё нельзя использовать для чтения файлов.

[`tinydir_open`](#method-capi_a1cfc64ca51a6dae)

## Практические примеры

- [Выделить имя и расширение существующего файла](#scenario-more_systems_tinydir_file)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_2585a83e8ccbd515"></a>
## `tinydir_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dir` | `@tinydir_dir` | Открытый итератор каталога с путём, текущей записью и необязательным отсортированным массивом записей. † |

```c
__attribute__ ( ( unused ) ) static void tinydir_close ( tinydir_dir * dir )
```

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

```c
		}
		printf("\n");
	}

bail:
	tinydir_close(&dir);
	return 0;
}
```

Укажите доступный локальный каталог. Программа читает сведения о файлах. Лицензия примера — BSD-2-Clause.

**Форма вызова [`tinydir_close`](../os.lm2#L6766):**

```lm2
os\path\tinydir\tinydir_close(input_dir)
```

**Реализация в заголовке:** [tinydir.h:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-424) · [Адаптер LMX: os.lm2:6762](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6762)

Источник: [tinydir.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-242) · [Адаптер LMX: os.lm2:6762](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6762) · [random_access_sample.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinydir%2Fsamples%2Frandom_access_sample.c&lang=ru#line-32)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Исходник C: tinydir.h:242 (tinydir: tinydir_close)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-242) · [Адаптер LMX: os.lm2:6762](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6762)


<a id="method-capi_e12a950a0a52ddda"></a>
## `tinydir_file_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `@tinydir_file` | Целевая запись файла для имени, пути, расширения и атрибутов файла либо каталога. † |
| `path` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `int`.

```c
__attribute__ ( ( unused ) ) static int tinydir_file_open ( tinydir_file * file , const char * path )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
if (argc != 2)
{
	fprintf(stderr, "Usage: test filename\n");
	return 1;
}
if (tinydir_file_open(&file, argv[1]) == -1)
{
	perror("Error opening file");
	return 1;
}
printf("Path: %s\nName: %s\nExtension: %s\nIs dir? %s\nIs regular file? %s\n",
	   file.path, file.name, file.extension,
	   file.is_dir?"yes":"no", file.is_reg?"yes":"no");
```

Укажите доступный локальный каталог. Программа читает сведения о файлах. Лицензия примера — BSD-2-Clause.

**Форма вызова [`tinydir_file_open`](../os.lm2#L6748):**

```lm2
os\path\tinydir\tinydir_file_open(input_file input_path)
```

**Реализация в заголовке:** [tinydir.h:640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-640) · [Адаптер LMX: os.lm2:6740](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6740)

Источник: [tinydir.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-254) · [Адаптер LMX: os.lm2:6740](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6740) · [file_open_sample.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinydir%2Fsamples%2Ffile_open_sample.c&lang=ru#line-12)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Исходник C: tinydir.h:254 (tinydir: tinydir_file_open)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-254) · [Адаптер LMX: os.lm2:6740](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6740)

<a id="scenario-more_systems_tinydir_file"></a>
**Выделить имя и расширение существующего файла**

Создадим небольшой файл report.csv и запросим его описание через tinydir. Проверка касается реального файла в рабочем каталоге.

```lm3
include: "../bindings/os.lm2"
include: "../bindings/standard.lm2"

MoreSystemsTinydirFile:
    return: int
    run:
        @Standard\File: output := Standard\fopen("report.csv" "wb")
        Standard\assert(output != 0)
        Standard\assert(Standard\fputs("name,value\n" output) >= 0)
        Standard\assert(Standard\fclose(output) = 0)
        os\path\tinydir\tinydir_file: file
        Standard\assert(os\path\tinydir\tinydir_file_open(@file "report.csv") = 0)
        Standard\assert(file\is_reg != 0 && file\is_dir = 0)
        Standard\assert(Standard\strcmp(file\name "report.csv") = 0 && Standard\strcmp(file\extension "csv") = 0)
        Standard\assert(Standard\remove("report.csv") = 0)
        Standard\puts("file = report.csv; extension = csv")
        return: 0
```

Описание различает обычный файл и каталог, возвращает имя report.csv и расширение csv. После проверки временный файл удаляется.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tinydir_file.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tinydir_file.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_9bd6fd5a2929cd21"></a>
## `tinydir_next`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dir` | `@tinydir_dir` | Открытый итератор каталога с путём, текущей записью и необязательным отсортированным массивом записей. † |

**Тип результата LMX:** `int`.

```c
__attribute__ ( ( unused ) ) static int tinydir_next ( tinydir_dir * dir )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
		{
			printf("/");
		}
		printf("\n");

		if (tinydir_next(&dir) == -1)
		{
			perror("Error getting next file");
			goto bail;
		}
	}

bail:
```

Укажите доступный локальный каталог. Программа читает сведения о файлах. Лицензия примера — BSD-2-Clause.

**Форма вызова [`tinydir_next`](../os.lm2#L6758):**

```lm2
os\path\tinydir\tinydir_next(input_dir)
```

**Реализация в заголовке:** [tinydir.h:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-457) · [Адаптер LMX: os.lm2:6753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6753)

Источник: [tinydir.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-245) · [Адаптер LMX: os.lm2:6753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6753) · [iterate_sample.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinydir%2Fsamples%2Fiterate_sample.c&lang=ru#line-29)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Исходник C: tinydir.h:245 (tinydir: tinydir_next)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-245) · [Адаптер LMX: os.lm2:6753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6753)


<a id="method-capi_a1cfc64ca51a6dae"></a>
## `tinydir_open`

декларации

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dir` | `@tinydir_dir` | Целевой итератор каталога, инициализируемый открытым путём и состоянием записей. † |
| `path` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `int`.

```c
__attribute__ ( ( unused ) ) static int tinydir_open ( tinydir_dir * dir , const char * path )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
#include <tinydir.h>

int main(void)
{
	tinydir_dir dir;
	if (tinydir_open(&dir, ".") == -1)
	{
		perror("Error opening file");
		goto bail;
	}

	while (dir.has_next)
	{
```

Укажите доступный локальный каталог. Программа читает сведения о файлах. Лицензия примера — BSD-2-Clause.

**Форма вызова [`tinydir_open`](../os.lm2#L6717):**

```lm2
os\path\tinydir\tinydir_open(input_dir input_path)
```

**Реализация в заголовке:** [tinydir.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-270) · [Адаптер LMX: os.lm2:6709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6709)

Источник: [tinydir.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-235) · [Адаптер LMX: os.lm2:6709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6709) · [tinydir.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-238) · [Адаптер LMX: os.lm2:6709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6709) · [iterate_sample.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinydir%2Fsamples%2Fiterate_sample.c&lang=ru#line-7)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Исходник C: tinydir.h:238 (tinydir: tinydir_open)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-238) · [Адаптер LMX: os.lm2:6709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6709)


<a id="method-capi_01d45144eb37c616"></a>
## `tinydir_open_sorted`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dir` | `@tinydir_dir` | Целевой итератор каталога, инициализируемый открытым путём и состоянием записей. † |
| `path` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `int`.

```c
__attribute__ ( ( unused ) ) static int tinydir_open_sorted ( tinydir_dir * dir , const char * path )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c

int main(int argc, char *argv[])
{
	tinydir_dir dir;
	size_t i;
	if (tinydir_open_sorted(&dir, argc >= 2 ? argv[1] : ".") == -1)
	{
		perror("Error opening file");
		goto bail;
	}

	for (i = 0; i < dir.n_files; i++)
	{
```

Укажите доступный локальный каталог. Программа читает сведения о файлах. Лицензия примера — BSD-2-Clause.

**Форма вызова [`tinydir_open_sorted`](../os.lm2#L6723):**

```lm2
os\path\tinydir\tinydir_open_sorted(input_dir input_path)
```

**Реализация в заголовке:** [tinydir.h:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-361) · [Адаптер LMX: os.lm2:6709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6709)

Источник: [tinydir.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-240) · [Адаптер LMX: os.lm2:6709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6709) · [random_access_sample.c:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinydir%2Fsamples%2Frandom_access_sample.c&lang=ru#line-8)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Исходник C: tinydir.h:240 (tinydir: tinydir_open_sorted)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-240) · [Адаптер LMX: os.lm2:6709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6709)


<a id="method-capi_816347a61128c803"></a>
## `tinydir_open_subdir_n`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dir` | `@tinydir_dir` | Открытый итератор каталога с путём, текущей записью и необязательным отсортированным массивом записей. † |
| `i` | `size_t` | Индекс в предварительно загруженном отсортированном массиве записей каталога, начиная с нуля. † |

**Тип результата LMX:** `int`.

```c
__attribute__ ( ( unused ) ) static int tinydir_open_subdir_n ( tinydir_dir * dir , size_t i )
```

**Нативный результат:** `int`.

**Форма вызова [`tinydir_open_subdir_n`](../os.lm2#L6735):**

```lm2
os\path\tinydir\tinydir_open_subdir_n(input_dir input_i)
```

**Реализация в заголовке:** [tinydir.h:614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-614) · [Адаптер LMX: os.lm2:6728](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6728)

Источник: [tinydir.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-251) · [Адаптер LMX: os.lm2:6728](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6728)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Исходник C: tinydir.h:251 (tinydir: tinydir_open_subdir_n)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-251) · [Адаптер LMX: os.lm2:6728](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6728)


<a id="method-capi_9bd92f3e865d3c91"></a>
## `tinydir_readfile`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dir` | `const: @tinydir_dir` | Открытый итератор каталога с путём, текущей записью и необязательным отсортированным массивом записей. † |
| `file` | `@tinydir_file` | Целевая запись файла для имени, пути, расширения и атрибутов файла либо каталога. † |

**Тип результата LMX:** `int`.

```c
__attribute__ ( ( unused ) ) static int tinydir_readfile ( const tinydir_dir * dir , tinydir_file * file )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
}

while (dir.has_next)
{
	tinydir_file file;
	if (tinydir_readfile(&dir, &file) == -1)
	{
		perror("Error getting file");
		goto bail;
	}

	printf("%s", file.name);
	if (file.is_dir)
```

Укажите доступный локальный каталог. Программа читает сведения о файлах. Лицензия примера — BSD-2-Clause.

**Форма вызова [`tinydir_readfile`](../os.lm2#L6688):**

```lm2
os\path\tinydir\tinydir_readfile(input_dir input_file)
```

**Реализация в заголовке:** [tinydir.h:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-504) · [Адаптер LMX: os.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6679)

Источник: [tinydir.h:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-247) · [Адаптер LMX: os.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6679) · [iterate_sample.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinydir%2Fsamples%2Fiterate_sample.c&lang=ru#line-16)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Исходник C: tinydir.h:247 (tinydir: tinydir_readfile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-247) · [Адаптер LMX: os.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6679)


<a id="method-capi_07a7326bf829b13b"></a>
## `tinydir_readfile_n`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dir` | `const: @tinydir_dir` | Открытый итератор каталога с путём, текущей записью и необязательным отсортированным массивом записей. † |
| `file` | `@tinydir_file` | Целевая запись файла для имени, пути, расширения и атрибутов файла либо каталога. † |
| `i` | `size_t` | Индекс в предварительно загруженном отсортированном массиве записей каталога, начиная с нуля. † |

**Тип результата LMX:** `int`.

```c
__attribute__ ( ( unused ) ) static int tinydir_readfile_n ( const tinydir_dir * dir , tinydir_file * file , size_t i )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
}

for (i = 0; i < dir.n_files; i++)
{
	tinydir_file file;
	if (tinydir_readfile_n(&dir, &file, i) == -1)
	{
		perror("Error getting file");
		goto bail;
	}

	printf("%s", file.name);
	if (file.is_dir)
```

Укажите доступный локальный каталог. Программа читает сведения о файлах. Лицензия примера — BSD-2-Clause.

**Форма вызова [`tinydir_readfile_n`](../os.lm2#L6704):**

```lm2
os\path\tinydir\tinydir_readfile_n(input_dir input_file input_i)
```

**Реализация в заголовке:** [tinydir.h:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-594) · [Адаптер LMX: os.lm2:6693](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6693)

Источник: [tinydir.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-249) · [Адаптер LMX: os.lm2:6693](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6693) · [random_access_sample.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinydir%2Fsamples%2Frandom_access_sample.c&lang=ru#line-17)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Исходник C: tinydir.h:249 (tinydir: tinydir_readfile_n)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-249) · [Адаптер LMX: os.lm2:6693](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6693)
