# systems:tinydir — справка по методам

Закреплённая версия исходников: `1.2.6`. Лицензия: BSD-2-Clause.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-2-Clause. Пример не запускался (NOT_RUN). Условия запуска: Доступный локальный путь или каталог; программа только читает сведения о файлах.

**Форма вызова [`tinydir_close`](../os.lm2#L6594):**

```lm2
os\path\tinydir\tinydir_close(input_dir)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tinydir.h:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-424)

Источник: [tinydir.h:242](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L242) · [random_access_sample.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinydir/samples/random_access_sample.c#L32)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Репозиторий: tinydir: tinydir_close](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L242)


<a id="method-capi_e12a950a0a52ddda"></a>
## `tinydir_file_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `@tinydir_file` | Целевая запись файла для имени, пути, расширения и атрибутов файла либо каталога. † |
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-2-Clause. Пример не запускался (NOT_RUN). Условия запуска: Доступный локальный путь или каталог; программа только читает сведения о файлах.

**Форма вызова [`tinydir_file_open`](../os.lm2#L6576):**

```lm2
os\path\tinydir\tinydir_file_open(input_file input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tinydir.h:640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-640)

Источник: [tinydir.h:254](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L254) · [file_open_sample.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinydir/samples/file_open_sample.c#L12)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Репозиторий: tinydir: tinydir_file_open](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L254)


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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-2-Clause. Пример не запускался (NOT_RUN). Условия запуска: Доступный локальный путь или каталог; программа только читает сведения о файлах.

**Форма вызова [`tinydir_next`](../os.lm2#L6586):**

```lm2
os\path\tinydir\tinydir_next(input_dir)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tinydir.h:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-457)

Источник: [tinydir.h:245](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L245) · [iterate_sample.c:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinydir/samples/iterate_sample.c#L29)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Репозиторий: tinydir: tinydir_next](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L245)


<a id="method-capi_a1cfc64ca51a6dae"></a>
## `tinydir_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dir` | `@tinydir_dir` | Целевой итератор каталога, инициализируемый открытым путём и состоянием записей. † |
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `int`.

```c
__attribute__ ( ( unused ) ) static int tinydir_open ( tinydir_dir * dir , const char * path )
```

декларации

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-2-Clause. Пример не запускался (NOT_RUN). Условия запуска: Доступный локальный путь или каталог; программа только читает сведения о файлах.

**Форма вызова [`tinydir_open`](../os.lm2#L6546):**

```lm2
os\path\tinydir\tinydir_open(input_dir input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tinydir.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-270)

Источник: [tinydir.h:235](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L235) · [tinydir.h:238](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L238) · [iterate_sample.c:7](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinydir/samples/iterate_sample.c#L7)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Репозиторий: tinydir: tinydir_open](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L238)


<a id="method-capi_01d45144eb37c616"></a>
## `tinydir_open_sorted`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dir` | `@tinydir_dir` | Целевой итератор каталога, инициализируемый открытым путём и состоянием записей. † |
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-2-Clause. Пример не запускался (NOT_RUN). Условия запуска: Доступный локальный путь или каталог; программа только читает сведения о файлах.

**Форма вызова [`tinydir_open_sorted`](../os.lm2#L6552):**

```lm2
os\path\tinydir\tinydir_open_sorted(input_dir input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tinydir.h:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-361)

Источник: [tinydir.h:240](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L240) · [random_access_sample.c:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinydir/samples/random_access_sample.c#L8)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Репозиторий: tinydir: tinydir_open_sorted](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L240)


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

**Форма вызова [`tinydir_open_subdir_n`](../os.lm2#L6564):**

```lm2
os\path\tinydir\tinydir_open_subdir_n(input_dir input_i)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tinydir.h:614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-614)

Источник: [tinydir.h:251](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L251)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Репозиторий: tinydir: tinydir_open_subdir_n](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L251)


<a id="method-capi_9bd92f3e865d3c91"></a>
## `tinydir_readfile`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dir` | `@const_tinydir_dir` | Открытый итератор каталога с путём, текущей записью и необязательным отсортированным массивом записей. † |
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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-2-Clause. Пример не запускался (NOT_RUN). Условия запуска: Доступный локальный путь или каталог; программа только читает сведения о файлах.

**Форма вызова [`tinydir_readfile`](../os.lm2#L6519):**

```lm2
os\path\tinydir\tinydir_readfile(input_dir input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tinydir.h:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-504)

Источник: [tinydir.h:247](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L247) · [iterate_sample.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinydir/samples/iterate_sample.c#L16)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Репозиторий: tinydir: tinydir_readfile](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L247)


<a id="method-capi_07a7326bf829b13b"></a>
## `tinydir_readfile_n`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dir` | `@const_tinydir_dir` | Открытый итератор каталога с путём, текущей записью и необязательным отсортированным массивом записей. † |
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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-2-Clause. Пример не запускался (NOT_RUN). Условия запуска: Доступный локальный путь или каталог; программа только читает сведения о файлах.

**Форма вызова [`tinydir_readfile_n`](../os.lm2#L6533):**

```lm2
os\path\tinydir\tinydir_readfile_n(input_dir input_file input_i)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [tinydir.h:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=ru#line-594)

Источник: [tinydir.h:249](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L249) · [random_access_sample.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinydir/samples/random_access_sample.c#L17)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Репозиторий: tinydir: tinydir_readfile_n](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L249)
