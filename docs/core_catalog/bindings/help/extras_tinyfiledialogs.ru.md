# extras:tinyfiledialogs — справка по методам

Закреплённая версия исходников: `3.22.2`. Лицензия: Zlib.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_b0dfe54c34813926"></a>
## `tinyfd_beep`

### Аргументы

Без аргументов.

```c
void tinyfd_beep ( void )
```

если вы передадите "tinyfd_query" как aTitle, function не будут отображать диалоговые окна, но вернут 0 для консольного режима, 1 для графического режима. Затем tinyfd_response заполняется удерживающим раствором. возможные значения для tinyfd_response (все строчные) для графического режима: windows_wchar windows applescript kdialog zenity zenity3 yad matedialog shelementary qarma shanty boxer python2-tkinter python3-tkinter python-dbus perl-dbus gxmessage gmessage xmessage xdialog gdialog dunst для режима консоли: диалог Whiptail базовый ввод no_solution

**Нативный результат:** `void`.

**Фрагмент исходного примера:**

```c
FILE * lIn;
wchar_t lWcharBuff[1024];
wchar_t lBuffer[1024];
wchar_t const * lFilterPatterns[2] = { L"*.txt", L"*.text" };

tinyfd_beep();

/* we query tinyfiledialogs version number */
lWillBeGraphicMode = tinyfd_inputBoxW(L"tinyfd_query", NULL, NULL);

wcscpy(lBuffer, L"v");
mbstowcs(lWcharBuff, tinyfd_version, strlen(tinyfd_version) + 1);
wcscat(lBuffer, lWcharBuff);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Zlib. Пример не запускался (NOT_RUN). Условия запуска: Системные диалоги Win32.

**Форма вызова [`tinyfd_beep`](../ui.lm2#L14210):**

```lm2
ui\tinyfiledialogs\tinyfd_beep()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C — варианты исходников:** [tinyfiledialogs.c:738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-738) · [tinyfiledialogs.c:4713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-4713)

Источник: [tinyfiledialogs.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L120) · [tinyfiledialogs.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L132) · [hello_wchar_t.c:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello_wchar_t.c#L76)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_e09d422fd0a1f36f"></a>
## `tinyfd_colorChooser`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aTitle` | `const_char_ptr` | [in] Заголовок dialog; "tinyfd_query" запрашивает сведения о доступном dialog backend без показа dialog. |
| `aDefaultHexRGB` | `const_char_ptr` | [in] Начальный цвет в hexadecimal RGB string, например "#FF0000"; при её отсутствии начальный цвет задаёт aDefaultRGB. |
| `aDefaultRGB` | `const_uchar_array_3_parameter` | [in] Три bytes начального цвета в порядке red, green, blue, используемые при отсутствии aDefaultHexRGB. Этот array может одновременно служить aoResultRGB. |
| `aoResultRGB` | `uchar_array_3_parameter` | [out] Выходной array из трёх bytes для выбранного и подтверждённого цвета в порядке red, green, blue. |

**Тип результата LMX:** `@char`.

```c
char * tinyfd_colorChooser ( char const * aTitle , char const * aDefaultHexRGB , unsigned char const aDefaultRGB [ 3 ] , unsigned char aoResultRGB [ 3 ] )
```

возвращает NULL при отмене

**Нативный результат:** `char *`.

**Фрагмент исходного примера:**

```c
	return 1;
}

tinyfd_messageBox("The selected folder is", lTheSelectFolderName, "ok", "info", 1);

lTheHexColor = tinyfd_colorChooser(
	"choose a nice color",
	"#FF0077",
	lRgbColor,
	lRgbColor);

if (!lTheHexColor)
{
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Zlib. Пример не запускался (NOT_RUN). Условия запуска: Системные диалоги Windows либо внешние программы диалогов POSIX с резервным выводом в консоль.

**Форма вызова [`tinyfd_colorChooser`](../ui.lm2#L14044):**

```lm2
ui\tinyfiledialogs\tinyfd_colorChooser(input_aTitle input_aDefaultHexRGB input_aDefaultRGB input_aoResultRGB)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [tinyfiledialogs.c:3572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-3572) · [tinyfiledialogs.c:8063](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-8063)

Источник: [tinyfiledialogs.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L175) · [tinyfiledialogs.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L177) · [hello.c:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello.c#L253) · [tinyfiledialogs.c:3572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L3572)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_21a08e64e3f97f8b"></a>
## `tinyfd_colorChooserW`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aTitle` | `const_wchar_t_ptr` | [in] Параметр заголовка dialog; этот Windows color dialog его не отображает. "tinyfd_query" по-прежнему запрашивает сведения о backend. |
| `aDefaultHexRGB` | `const_wchar_t_ptr` | [in] Начальный цвет в hexadecimal RGB string, например "#FF0000"; при её отсутствии начальный цвет задаёт aDefaultRGB. |
| `aDefaultRGB` | `const_uchar_array_3_parameter` | [in] Три bytes начального цвета в порядке red, green, blue, используемые при отсутствии aDefaultHexRGB. Этот array может одновременно служить aoResultRGB. |
| `aoResultRGB` | `uchar_array_3_parameter` | [out] Выходной array из трёх bytes для выбранного и подтверждённого цвета в порядке red, green, blue. |

**Тип результата LMX:** `@wchar_t`.

```c
wchar_t * tinyfd_colorChooserW ( wchar_t const * aTitle , wchar_t const * aDefaultHexRGB , unsigned char const aDefaultRGB [ 3 ] , unsigned char aoResultRGB [ 3 ] )
```

только для Windows — версия utf-16

**Нативный результат:** `wchar_t *`.

**Фрагмент исходного примера:**

```c
}

tinyfd_messageBoxW(L"The selected folder is",
	lTheSelectFolderName, L"ok", L"info", 1);

lTheHexColor = tinyfd_colorChooserW(
	L"choose a nice color",
	L"#FF0077",
	lRgbColor,
	lRgbColor);

if (!lTheHexColor)
{
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Zlib. Пример не запускался (NOT_RUN). Условия запуска: Системные диалоги Win32.

**Форма вызова [`tinyfd_colorChooserW`](../ui.lm2#L14128):**

```lm2
ui\tinyfiledialogs\tinyfd_colorChooserW(input_aTitle input_aDefaultHexRGB input_aDefaultRGB input_aoResultRGB)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyfiledialogs.c:2234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-2234)

Источник: [tinyfiledialogs.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L239) · [tinyfiledialogs.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L240) · [hello_wchar_t.c:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello_wchar_t.c#L194) · [tinyfiledialogs.c:2234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L2234)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_2f500e747cc363d4"></a>
## `tinyfd_getGlobalChar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aCharVariableName` | `const_char_ptr` | [in] Имя читаемой global string: "tinyfd_version", "tinyfd_needs" или "tinyfd_response". |

**Тип результата LMX:** `const_char_ptr`.

```c
char const * tinyfd_getGlobalChar ( char const * aCharVariableName )
```

********** Функции 3 для C# (вам это не нужно в C или C++):

**Нативный результат:** `char const *`.

**Форма вызова [`tinyfd_getGlobalChar`](../ui.lm2#L13851):**

```lm2
ui\tinyfiledialogs\tinyfd_getGlobalChar(input_aCharVariableName)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyfiledialogs.c:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-488)

Источник: [tinyfiledialogs.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L90) · [tinyfiledialogs.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L91) · [tinyfiledialogs.c:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L488)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_5ac89950768b6cae"></a>
## `tinyfd_getGlobalInt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aIntVariableName` | `const_char_ptr` | [in] Имя global integer setting: "tinyfd_verbose", "tinyfd_silent", "tinyfd_allowCursesDialogs", "tinyfd_forceConsole" или, на Windows, "tinyfd_winUtf8". |

**Тип результата LMX:** `int`.

```c
int tinyfd_getGlobalInt ( char const * aIntVariableName )
```

возвращает -1 при ошибке

**Нативный результат:** `int`.

**Форма вызова [`tinyfd_getGlobalInt`](../ui.lm2#L13862):**

```lm2
ui\tinyfiledialogs\tinyfd_getGlobalInt(input_aIntVariableName)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyfiledialogs.c:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-498)

Источник: [tinyfiledialogs.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L92) · [tinyfiledialogs.c:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L498)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_bcc1bd1be52c7ed5"></a>
## `tinyfd_inputBox`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aTitle` | `const_char_ptr` | [in] Заголовок dialog; "tinyfd_query" запрашивает сведения о доступном dialog backend без показа dialog. |
| `aMessage` | `const_char_ptr` | [in] Текст message или prompt, отображаемый пользователю. |
| `aDefaultInput` | `const_char_ptr` | [in] Начальный текст input field. NULL выбирает password field; пустая string — пустой обычный input field. |

**Тип результата LMX:** `@char`.

```c
char * tinyfd_inputBox ( char const * aTitle , char const * aMessage , char const * aDefaultInput )
```

0 для отмены/нет, 1 для ок/да, 2 для нет в YesnoCancel

**Нативный результат:** `char *`.

**Фрагмент исходного примера:**

```c
#endif

	tinyfd_beep();

	/* we query tinyfiledialogs version number */
	lWillBeGraphicMode = tinyfd_inputBox("tinyfd_query", NULL, NULL);

	strcpy(lBuffer, "tinyfiledialogs\nv");
	strcat(lBuffer, tinyfd_version);
	if (lWillBeGraphicMode)
	{
		strcat(lBuffer, "\ngraphic mode: ");
	}
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Zlib. Пример не запускался (NOT_RUN). Условия запуска: Системные диалоги Windows либо внешние программы диалогов POSIX с резервным выводом в консоль.

**Форма вызова [`tinyfd_inputBox`](../ui.lm2#L13909):**

```lm2
ui\tinyfiledialogs\tinyfd_inputBox(input_aTitle input_aMessage input_aDefaultInput)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [tinyfiledialogs.c:3249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-3249) · [tinyfiledialogs.c:6074](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-6074)

Источник: [tinyfiledialogs.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L146) · [tinyfiledialogs.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L148) · [hello.c:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello.c#L114) · [tinyfiledialogs.c:3249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L3249)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_4353dd9aa618a7a4"></a>
## `tinyfd_inputBoxW`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aTitle` | `const_wchar_t_ptr` | [in] Заголовок dialog; "tinyfd_query" запрашивает сведения о доступном dialog backend без показа dialog. |
| `aMessage` | `const_wchar_t_ptr` | [in] Текст message или prompt, отображаемый пользователю. |
| `aDefaultInput` | `const_wchar_t_ptr` | [in] Начальный текст input field. NULL выбирает password field; пустая string — пустой обычный input field. |

**Тип результата LMX:** `@wchar_t`.

```c
wchar_t * tinyfd_inputBoxW ( wchar_t const * aTitle , wchar_t const * aMessage , wchar_t const * aDefaultInput )
```

только для Windows — версия utf-16

**Нативный результат:** `wchar_t *`.

**Фрагмент исходного примера:**

```c
wchar_t const * lFilterPatterns[2] = { L"*.txt", L"*.text" };

tinyfd_beep();

/* we query tinyfiledialogs version number */
lWillBeGraphicMode = tinyfd_inputBoxW(L"tinyfd_query", NULL, NULL);

wcscpy(lBuffer, L"v");
mbstowcs(lWcharBuff, tinyfd_version, strlen(tinyfd_version) + 1);
wcscat(lBuffer, lWcharBuff);
if (lWillBeGraphicMode)
{
	wcscat(lBuffer, L"\ngraphic mode: ");
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Zlib. Пример не запускался (NOT_RUN). Условия запуска: Системные диалоги Win32.

**Форма вызова [`tinyfd_inputBoxW`](../ui.lm2#L13973):**

```lm2
ui\tinyfiledialogs\tinyfd_inputBoxW(input_aTitle input_aMessage input_aDefaultInput)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyfiledialogs.c:1734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-1734)

Источник: [tinyfiledialogs.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L207) · [tinyfiledialogs.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L208) · [hello_wchar_t.c:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello_wchar_t.c#L79) · [tinyfiledialogs.c:1734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L1734)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_20fbeff760ac15fe"></a>
## `tinyfd_mbcsTo16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aMbcsString` | `const_char_ptr` | [in] Исходная string с нулевым завершением в Windows MBCS для преобразования в UTF-16. |

**Тип результата LMX:** `@wchar_t`.

```c
wchar_t * tinyfd_mbcsTo16 ( char const * aMbcsString )
```

**Нативный результат:** `wchar_t *`.

**Форма вызова [`tinyfd_mbcsTo16`](../ui.lm2#L13880):**

```lm2
ui\tinyfiledialogs\tinyfd_mbcsTo16(input_aMbcsString)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyfiledialogs.c:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-644)

Источник: [tinyfiledialogs.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L81) · [tinyfiledialogs.c:644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L644)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_2c675eb71d39ace1"></a>
## `tinyfd_mbcsTo8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aMbcsString` | `const_char_ptr` | [in] Исходная string с нулевым завершением в Windows MBCS для преобразования в UTF-8. |

**Тип результата LMX:** `@char`.

```c
char * tinyfd_mbcsTo8 ( char const * aMbcsString )
```

**Нативный результат:** `char *`.

**Форма вызова [`tinyfd_mbcsTo8`](../ui.lm2#L13871):**

```lm2
ui\tinyfiledialogs\tinyfd_mbcsTo8(input_aMbcsString)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyfiledialogs.c:730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-730)

Источник: [tinyfiledialogs.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L82) · [tinyfiledialogs.c:730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L730)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_02ea26d88014973f"></a>
## `tinyfd_messageBox`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aTitle` | `const_char_ptr` | [in] Заголовок dialog; "tinyfd_query" запрашивает сведения о доступном dialog backend без показа dialog. |
| `aMessage` | `const_char_ptr` | [in] Текст message или prompt, отображаемый пользователю. |
| `aDialogType` | `const_char_ptr` | [in] Набор buttons: "ok", "okcancel", "yesno" или "yesnocancel". |
| `aIconType` | `const_char_ptr` | [in] Icon сообщения: "info", "warning", "error" или "question". |
| `aDefaultButton` | `int` | [in] Изначально выбранный button: 1 выбирает OK/Yes, 0 — Cancel/No; в dialog yesnocancel значение 0 выбирает Cancel, а 2 — No. |

**Тип результата LMX:** `int`.

```c
int tinyfd_messageBox ( char const * aTitle , char const * aMessage , char const * aDialogType , char const * aIconType , int aDefaultButton )
```

return имеет значение только для tinyfd_query

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
	else
	{
		strcat(lBuffer, "\nconsole mode: ");
	}
	strcat(lBuffer, tinyfd_response);
	tinyfd_messageBox("hello", lBuffer, "ok", "info", 0);

	tinyfd_notifyPopup("the title", "the message\n\tfrom outer-space", "info");

	if ( lWillBeGraphicMode && ! tinyfd_forceConsole )
	{
#if 0
		lIntValue = tinyfd_messageBox("Hello World", "\
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Zlib. Пример не запускался (NOT_RUN). Условия запуска: Системные диалоги Windows либо внешние программы диалогов POSIX с резервным выводом в консоль.

**Форма вызова [`tinyfd_messageBox`](../ui.lm2#L14023):**

```lm2
ui\tinyfiledialogs\tinyfd_messageBox(input_aTitle input_aMessage input_aDialogType input_aIconType input_aDefaultButton)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [tinyfiledialogs.c:3108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-3108) · [tinyfiledialogs.c:4784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-4784)

Источник: [tinyfiledialogs.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L138) · [tinyfiledialogs.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L140) · [hello.c:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello.c#L127) · [tinyfiledialogs.c:3108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L3108)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_f5ec86f33f5034dc"></a>
## `tinyfd_messageBoxW`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aTitle` | `const_wchar_t_ptr` | [in] Заголовок dialog; "tinyfd_query" запрашивает сведения о доступном dialog backend без показа dialog. |
| `aMessage` | `const_wchar_t_ptr` | [in] Текст message или prompt, отображаемый пользователю. |
| `aDialogType` | `const_wchar_t_ptr` | [in] Набор buttons: "ok", "okcancel", "yesno" или "yesnocancel". |
| `aIconType` | `const_wchar_t_ptr` | [in] Icon сообщения: "info", "warning", "error" или "question". |
| `aDefaultButton` | `int` | [in] Изначально выбранный button: 1 выбирает OK/Yes, 0 — Cancel/No; в dialog yesnocancel значение 0 выбирает Cancel, а 2 — No. |

**Тип результата LMX:** `int`.

```c
int tinyfd_messageBoxW ( wchar_t const * aTitle , wchar_t const * aMessage , wchar_t const * aDialogType , wchar_t const * aIconType , int aDefaultButton )
```

только для Windows — версия utf-16

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
wcscat(lBuffer, lWcharBuff);
wcscat(lBuffer, L"\n");
mbstowcs(lWcharBuff, tinyfd_needs + 78, strlen(tinyfd_needs + 78) + 1);
wcscat(lBuffer, lWcharBuff);

tinyfd_messageBoxW(L"hello", lBuffer, L"ok", L"info", 0);

tinyfd_notifyPopupW(L"the title", L"the message\n\tfrom outer-space", L"info");

lPassword = tinyfd_inputBoxW(
	L"a password box", L"your password will be revealed later", NULL);

if (!lPassword) return 1;
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Zlib. Пример не запускался (NOT_RUN). Условия запуска: Системные диалоги Win32.

**Форма вызова [`tinyfd_messageBoxW`](../ui.lm2#L14149):**

```lm2
ui\tinyfiledialogs\tinyfd_messageBoxW(input_aTitle input_aMessage input_aDialogType input_aIconType input_aDefaultButton)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyfiledialogs.c:1069](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-1069)

Источник: [tinyfiledialogs.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L198) · [tinyfiledialogs.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L199) · [hello_wchar_t.c:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello_wchar_t.c#L98) · [tinyfiledialogs.c:1069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L1069)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_e012504a5eed87b3"></a>
## `tinyfd_notifyPopup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aTitle` | `const_char_ptr` | [in] Заголовок dialog; "tinyfd_query" запрашивает сведения о доступном dialog backend без показа dialog. |
| `aMessage` | `const_char_ptr` | [in] Текст message или prompt, отображаемый пользователю. |
| `aIconType` | `const_char_ptr` | [in] Icon уведомления: "info", "warning" или "error". |

**Тип результата LMX:** `int`.

```c
int tinyfd_notifyPopup ( char const * aTitle , char const * aMessage , char const * aIconType )
```

"info" "warning" "error"

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
		strcat(lBuffer, "\nconsole mode: ");
	}
	strcat(lBuffer, tinyfd_response);
	tinyfd_messageBox("hello", lBuffer, "ok", "info", 0);

	tinyfd_notifyPopup("the title", "the message\n\tfrom outer-space", "info");

	if ( lWillBeGraphicMode && ! tinyfd_forceConsole )
	{
#if 0
		lIntValue = tinyfd_messageBox("Hello World", "\
graphic dialogs [Yes]\n\
console mode [No]\n\
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Zlib. Пример не запускался (NOT_RUN). Условия запуска: Системные диалоги Windows либо внешние программы диалогов POSIX с резервным выводом в консоль.

**Форма вызова [`tinyfd_notifyPopup`](../ui.lm2#L13924):**

```lm2
ui\tinyfiledialogs\tinyfd_notifyPopup(input_aTitle input_aMessage input_aIconType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [tinyfiledialogs.c:3229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-3229) · [tinyfiledialogs.c:5819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-5819)

Источник: [tinyfiledialogs.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L134) · [hello.c:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello.c#L129) · [tinyfiledialogs.c:3229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L3229)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_d760b37f9c1e3d0a"></a>
## `tinyfd_notifyPopupW`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aTitle` | `const_wchar_t_ptr` | [in] Заголовок dialog; "tinyfd_query" запрашивает сведения о доступном dialog backend без показа dialog. |
| `aMessage` | `const_wchar_t_ptr` | [in] Текст message или prompt, отображаемый пользователю. |
| `aIconType` | `const_wchar_t_ptr` | [in] Icon уведомления: "info", "warning" или "error". |

**Тип результата LMX:** `int`.

```c
int tinyfd_notifyPopupW ( wchar_t const * aTitle , wchar_t const * aMessage , wchar_t const * aIconType )
```

только для Windows — версия utf-16

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c
mbstowcs(lWcharBuff, tinyfd_needs + 78, strlen(tinyfd_needs + 78) + 1);
wcscat(lBuffer, lWcharBuff);

tinyfd_messageBoxW(L"hello", lBuffer, L"ok", L"info", 0);

tinyfd_notifyPopupW(L"the title", L"the message\n\tfrom outer-space", L"info");

lPassword = tinyfd_inputBoxW(
	L"a password box", L"your password will be revealed later", NULL);

if (!lPassword) return 1;

lTheSaveFileName = tinyfd_saveFileDialogW(
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Zlib. Пример не запускался (NOT_RUN). Условия запуска: Системные диалоги Win32.

**Форма вызова [`tinyfd_notifyPopupW`](../ui.lm2#L13988):**

```lm2
ui\tinyfiledialogs\tinyfd_notifyPopupW(input_aTitle input_aMessage input_aIconType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyfiledialogs.c:1545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-1545)

Источник: [tinyfiledialogs.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L192) · [tinyfiledialogs.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L193) · [hello_wchar_t.c:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello_wchar_t.c#L100) · [tinyfiledialogs.c:1545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L1545)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_41c6386fe1198ce8"></a>
## `tinyfd_openFileDialog`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aTitle` | `const_char_ptr` | [in] Заголовок dialog; "tinyfd_query" запрашивает сведения о доступном dialog backend без показа dialog. |
| `aDefaultPathAndOrFile` | `const_char_ptr` | [in] Начальные directory и/или filename в file dialog. Завершающий / задаёт только directory. |
| `aNumOfFilterPatterns` | `int` | [in] Число filename patterns в aFilterPatterns; 0 означает отсутствие заданных patterns. |
| `aFilterPatterns` | `const_char_ptr_const_ptr` | [in] Array filename patterns для фильтрации отображаемых файлов, например "*.png" и "*.jpg". |
| `aSingleFilterDescription` | `const_char_ptr` | [in] Понятная пользователю подпись заданной группы filename patterns. |
| `aAllowMultipleSelects` | `int` | [in] Разрешает ли dialog выбор нескольких файлов: 0 — один файл, 1 — несколько. Несколько возвращаемых paths разделены \|. |

**Тип результата LMX:** `@char`.

```c
char * tinyfd_openFileDialog ( char const * aTitle , char const * aDefaultPathAndOrFile , int aNumOfFilterPatterns , char const * const * aFilterPatterns , char const * aSingleFilterDescription , int aAllowMultipleSelects )
```

возвращает NULL при отмене

**Нативный результат:** `char *`.

**Фрагмент исходного примера:**

```c
	return 1 ;
}
fputs(lPassword, lIn);
fclose(lIn);

lTheOpenFileName = tinyfd_openFileDialog(
	"let us read the password back",
	"../",
	2,
	lFilterPatterns,
	"text files",
	1);

```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Zlib. Пример не запускался (NOT_RUN). Условия запуска: Системные диалоги Windows либо внешние программы диалогов POSIX с резервным выводом в консоль.

**Форма вызова [`tinyfd_openFileDialog`](../ui.lm2#L14093):**

```lm2
ui\tinyfiledialogs\tinyfd_openFileDialog(input_aTitle input_aDefaultPathAndOrFile input_aNumOfFilterPatterns input_aFilterPatterns input_aSingleFilterDescription input_aAllowMultipleSelects)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [tinyfiledialogs.c:3457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-3457) · [tinyfiledialogs.c:7146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-7146)

Источник: [tinyfiledialogs.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L160) · [tinyfiledialogs.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L162) · [hello.c:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello.c#L194) · [tinyfiledialogs.c:3457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L3457)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_333133fe17df35b0"></a>
## `tinyfd_openFileDialogW`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aTitle` | `const_wchar_t_ptr` | [in] Заголовок dialog; "tinyfd_query" запрашивает сведения о доступном dialog backend без показа dialog. |
| `aDefaultPathAndOrFile` | `const_wchar_t_ptr` | [in] Начальные directory и/или filename в file dialog. Завершающий / задаёт только directory. |
| `aNumOfFilterPatterns` | `int` | [in] Число filename patterns в aFilterPatterns; 0 означает отсутствие заданных patterns. |
| `aFilterPatterns` | `const_wchar_t_ptr_const_ptr` | [in] Array filename patterns для фильтрации отображаемых файлов, например "*.png" и "*.jpg". |
| `aSingleFilterDescription` | `const_wchar_t_ptr` | [in] Понятная пользователю подпись заданной группы filename patterns. |
| `aAllowMultipleSelects` | `int` | [in] Разрешает ли dialog выбор нескольких файлов: 0 — один файл, 1 — несколько. Несколько возвращаемых paths разделены \|. |

**Тип результата LMX:** `@wchar_t`.

```c
wchar_t * tinyfd_openFileDialogW ( wchar_t const * aTitle , wchar_t const * aDefaultPathAndOrFile , int aNumOfFilterPatterns , wchar_t const * const * aFilterPatterns , wchar_t const * aSingleFilterDescription , int aAllowMultipleSelects )
```

только для Windows — версия utf-16

**Нативный результат:** `wchar_t *`.

**Фрагмент исходного примера:**

```c
	return 1 ;
}
fputws(lPassword, lIn);
fclose(lIn);

lTheOpenFileName = tinyfd_openFileDialogW(
	L"let us read the password back",
	L"",
	2,
	lFilterPatterns,
	NULL,
	0);

```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Zlib. Пример не запускался (NOT_RUN). Условия запуска: Системные диалоги Win32.

**Форма вызова [`tinyfd_openFileDialogW`](../ui.lm2#L14175):**

```lm2
ui\tinyfiledialogs\tinyfd_openFileDialogW(input_aTitle input_aDefaultPathAndOrFile input_aNumOfFilterPatterns input_aFilterPatterns input_aSingleFilterDescription input_aAllowMultipleSelects)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyfiledialogs.c:1986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-1986)

Источник: [tinyfiledialogs.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L222) · [tinyfiledialogs.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L223) · [hello_wchar_t.c:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello_wchar_t.c#L139) · [tinyfiledialogs.c:1986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L1986)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_e20e409a0e200ba2"></a>
## `tinyfd_saveFileDialog`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aTitle` | `const_char_ptr` | [in] Заголовок dialog; "tinyfd_query" запрашивает сведения о доступном dialog backend без показа dialog. |
| `aDefaultPathAndOrFile` | `const_char_ptr` | [in] Начальные directory и/или filename в file dialog. Завершающий / задаёт только directory. |
| `aNumOfFilterPatterns` | `int` | [in] Число filename patterns в aFilterPatterns; 0 означает отсутствие заданных patterns. |
| `aFilterPatterns` | `const_char_ptr_const_ptr` | [in] Array filename patterns для фильтрации отображаемых файлов, например "*.png" и "*.jpg". |
| `aSingleFilterDescription` | `const_char_ptr` | [in] Понятная пользователю подпись заданной группы filename patterns. |

**Тип результата LMX:** `@char`.

```c
char * tinyfd_saveFileDialog ( char const * aTitle , char const * aDefaultPathAndOrFile , int aNumOfFilterPatterns , char const * const * aFilterPatterns , char const * aSingleFilterDescription )
```

возвращает NULL при отмене

**Нативный результат:** `char *`.

**Фрагмент исходного примера:**

```c

if (!lPassword) return 1;

tinyfd_messageBox("your password as read", lPassword, "ok", "info", 1);

lTheSaveFileName = tinyfd_saveFileDialog(
	"let us save this password",
	"./passwordFile.txt",
	2,
	lFilterPatterns,
	NULL);

if (! lTheSaveFileName)
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Zlib. Пример не запускался (NOT_RUN). Условия запуска: Системные диалоги Windows либо внешние программы диалогов POSIX с резервным выводом в консоль.

**Форма вызова [`tinyfd_saveFileDialog`](../ui.lm2#L14067):**

```lm2
ui\tinyfiledialogs\tinyfd_saveFileDialog(input_aTitle input_aDefaultPathAndOrFile input_aNumOfFilterPatterns input_aFilterPatterns input_aSingleFilterDescription)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [tinyfiledialogs.c:3387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-3387) · [tinyfiledialogs.c:6672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-6672)

Источник: [tinyfiledialogs.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L152) · [tinyfiledialogs.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L154) · [hello.c:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello.c#L156) · [tinyfiledialogs.c:3387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L3387)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_29af67c2bc7f1e25"></a>
## `tinyfd_saveFileDialogW`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aTitle` | `const_wchar_t_ptr` | [in] Заголовок dialog; "tinyfd_query" запрашивает сведения о доступном dialog backend без показа dialog. |
| `aDefaultPathAndOrFile` | `const_wchar_t_ptr` | [in] Начальные directory и/или filename в file dialog. Завершающий / задаёт только directory. |
| `aNumOfFilterPatterns` | `int` | [in] Число filename patterns в aFilterPatterns; 0 означает отсутствие заданных patterns. |
| `aFilterPatterns` | `const_wchar_t_ptr_const_ptr` | [in] Array filename patterns для фильтрации отображаемых файлов, например "*.png" и "*.jpg". |
| `aSingleFilterDescription` | `const_wchar_t_ptr` | [in] Понятная пользователю подпись заданной группы filename patterns. |

**Тип результата LMX:** `@wchar_t`.

```c
wchar_t * tinyfd_saveFileDialogW ( wchar_t const * aTitle , wchar_t const * aDefaultPathAndOrFile , int aNumOfFilterPatterns , wchar_t const * const * aFilterPatterns , wchar_t const * aSingleFilterDescription )
```

только для Windows — версия utf-16

**Нативный результат:** `wchar_t *`.

**Фрагмент исходного примера:**

```c
lPassword = tinyfd_inputBoxW(
	L"a password box", L"your password will be revealed later", NULL);

if (!lPassword) return 1;

lTheSaveFileName = tinyfd_saveFileDialogW(
	L"let us save this password",
	L"passwordFile.txt",
	2,
	lFilterPatterns,
	NULL);

if (! lTheSaveFileName)
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Zlib. Пример не запускался (NOT_RUN). Условия запуска: Системные диалоги Win32.

**Форма вызова [`tinyfd_saveFileDialogW`](../ui.lm2#L14198):**

```lm2
ui\tinyfiledialogs\tinyfd_saveFileDialogW(input_aTitle input_aDefaultPathAndOrFile input_aNumOfFilterPatterns input_aFilterPatterns input_aSingleFilterDescription)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyfiledialogs.c:1884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-1884)

Источник: [tinyfiledialogs.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L213) · [tinyfiledialogs.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L214) · [hello_wchar_t.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello_wchar_t.c#L107) · [tinyfiledialogs.c:1884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L1884)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_b64f9f1d81d3e561"></a>
## `tinyfd_selectFolderDialog`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aTitle` | `const_char_ptr` | [in] Заголовок dialog; "tinyfd_query" запрашивает сведения о доступном dialog backend без показа dialog. |
| `aDefaultPath` | `const_char_ptr` | [in] Начальная directory в dialog выбора folder. |

**Тип результата LMX:** `@char`.

```c
char * tinyfd_selectFolderDialog ( char const * aTitle , char const * aDefaultPath )
```

возвращает NULL при отмене

**Нативный результат:** `char *`.

**Фрагмент исходного примера:**

```c
fgets(lBuffer, sizeof(lBuffer), lIn);
fclose(lIn);

tinyfd_messageBox("your password as it was saved", lBuffer, "ok", "info", 1);

lTheSelectFolderName = tinyfd_selectFolderDialog(
	"let us just select a directory", "../../");

if (!lTheSelectFolderName)
{
	tinyfd_messageBox(
		"Error",
		"Select folder name is NULL",
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Zlib. Пример не запускался (NOT_RUN). Условия запуска: Системные диалоги Windows либо внешние программы диалогов POSIX с резервным выводом в консоль.

**Форма вызова [`tinyfd_selectFolderDialog`](../ui.lm2#L13893):**

```lm2
ui\tinyfiledialogs\tinyfd_selectFolderDialog(input_aTitle input_aDefaultPath)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [tinyfiledialogs.c:3522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-3522) · [tinyfiledialogs.c:7736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-7736)

Источник: [tinyfiledialogs.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L170) · [tinyfiledialogs.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L172) · [hello.c:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello.c#L237) · [tinyfiledialogs.c:3522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L3522)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_36a58701e7a7ff56"></a>
## `tinyfd_selectFolderDialogW`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aTitle` | `const_wchar_t_ptr` | [in] Заголовок dialog; "tinyfd_query" запрашивает сведения о доступном dialog backend без показа dialog. |
| `aDefaultPath` | `const_wchar_t_ptr` | [in] Начальная directory в dialog выбора folder. |

**Тип результата LMX:** `@wchar_t`.

```c
wchar_t * tinyfd_selectFolderDialogW ( wchar_t const * aTitle , wchar_t const * aDefaultPath )
```

только для Windows — версия utf-16

**Нативный результат:** `wchar_t *`.

**Фрагмент исходного примера:**

```c
fclose(lIn);

tinyfd_messageBoxW(L"your password is",
		lBuffer, L"ok", L"info", 1);

lTheSelectFolderName = tinyfd_selectFolderDialogW(
	L"let us just select a directory", L"C:\\");

if (!lTheSelectFolderName)
{
	tinyfd_messageBoxW(
		L"Error",
		L"Select folder name is NULL",
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Zlib. Пример не запускался (NOT_RUN). Условия запуска: Системные диалоги Win32.

**Форма вызова [`tinyfd_selectFolderDialogW`](../ui.lm2#L13957):**

```lm2
ui\tinyfiledialogs\tinyfd_selectFolderDialogW(input_aTitle input_aDefaultPath)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyfiledialogs.c:2183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-2183)

Источник: [tinyfiledialogs.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L233) · [tinyfiledialogs.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L234) · [hello_wchar_t.c:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello_wchar_t.c#L177) · [tinyfiledialogs.c:2183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L2183)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_320c029b6afce95d"></a>
## `tinyfd_setGlobalInt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aIntVariableName` | `const_char_ptr` | [in] Имя global integer setting: "tinyfd_verbose", "tinyfd_silent", "tinyfd_allowCursesDialogs", "tinyfd_forceConsole" или, на Windows, "tinyfd_winUtf8". |
| `aValue` | `int` | [in] Новое integer значение для setting, указанного в aIntVariableName. |

**Тип результата LMX:** `int`.

```c
int tinyfd_setGlobalInt ( char const * aIntVariableName , int aValue )
```

возвращает -1 при ошибке

**Нативный результат:** `int`.

**Форма вызова [`tinyfd_setGlobalInt`](../ui.lm2#L14107):**

```lm2
ui\tinyfiledialogs\tinyfd_setGlobalInt(input_aIntVariableName input_aValue)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyfiledialogs.c:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-513)

Источник: [tinyfiledialogs.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L93) · [tinyfiledialogs.c:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L513)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_9747372ede1a9e45"></a>
## `tinyfd_utf16to8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aUtf16string` | `const_wchar_t_ptr` | [in] Исходная string с нулевым завершением в UTF-16 для преобразования в UTF-8. |

**Тип результата LMX:** `@char`.

```c
char * tinyfd_utf16to8 ( wchar_t const * aUtf16string )
```

**Нативный результат:** `char *`.

**Форма вызова [`tinyfd_utf16to8`](../ui.lm2#L13997):**

```lm2
ui\tinyfiledialogs\tinyfd_utf16to8(input_aUtf16string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyfiledialogs.c:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-712)

Источник: [tinyfiledialogs.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L84) · [tinyfiledialogs.c:712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L712)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_fc4e34a691923208"></a>
## `tinyfd_utf16toMbcs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aUtf16string` | `const_wchar_t_ptr` | [in] Исходная string с нулевым завершением в UTF-16 для преобразования в Windows MBCS. |

**Тип результата LMX:** `@char`.

```c
char * tinyfd_utf16toMbcs ( wchar_t const * aUtf16string )
```

**Нативный результат:** `char *`.

**Форма вызова [`tinyfd_utf16toMbcs`](../ui.lm2#L14002):**

```lm2
ui\tinyfiledialogs\tinyfd_utf16toMbcs(input_aUtf16string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyfiledialogs.c:686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-686)

Источник: [tinyfiledialogs.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L80) · [tinyfiledialogs.c:686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L686)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_a20e1a759424b96a"></a>
## `tinyfd_utf8to16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aUtf8string` | `const_char_ptr` | [in] Исходная string с нулевым завершением в UTF-8 для преобразования в UTF-16. |

**Тип результата LMX:** `@wchar_t`.

```c
wchar_t * tinyfd_utf8to16 ( char const * aUtf8string )
```

**Нативный результат:** `wchar_t *`.

**Фрагмент исходного примера:**

```c
		return 1 ;
	}

#ifdef _WIN32
	if (tinyfd_winUtf8)
		lIn = _wfopen(tinyfd_utf8to16(lTheSaveFileName), L"w"); /* the UTF-8 filename is converted to UTF-16 to open the file*/
	else
#endif
	lIn = fopen(lTheSaveFileName, "w");

	if (!lIn)
	{
		tinyfd_messageBox(
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Zlib. Пример не запускался (NOT_RUN). Условия запуска: Системные диалоги Windows либо внешние программы диалогов POSIX с резервным выводом в консоль.

**Форма вызова [`tinyfd_utf8to16`](../ui.lm2#L13943):**

```lm2
ui\tinyfiledialogs\tinyfd_utf8to16(input_aUtf8string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyfiledialogs.c:662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-662)

Источник: [tinyfiledialogs.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L83) · [hello.c:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello.c#L176) · [tinyfiledialogs.c:662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L662)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_a2874539e7fd246d"></a>
## `tinyfd_utf8toMbcs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aUtf8string` | `const_char_ptr` | [in] Исходная string с нулевым завершением в UTF-8 для преобразования в Windows MBCS. |

**Тип результата LMX:** `@char`.

```c
char * tinyfd_utf8toMbcs ( char const * aUtf8string )
```

Вот несколько function, которые помогут вам конвертировать UTF-16 UTF-8 MBSC

**Нативный результат:** `char *`.

**Форма вызова [`tinyfd_utf8toMbcs`](../ui.lm2#L13934):**

```lm2
ui\tinyfiledialogs\tinyfd_utf8toMbcs(input_aUtf8string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyfiledialogs.c:704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-704)

Источник: [tinyfiledialogs.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L78) · [tinyfiledialogs.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L79) · [tinyfiledialogs.c:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L704)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)
