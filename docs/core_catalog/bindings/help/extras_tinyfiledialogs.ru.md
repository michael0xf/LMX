# extras:tinyfiledialogs — справка по методам

Закреплённая версия исходников: `3.22.2`. Лицензия: Zlib.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_b0dfe54c34813926"></a>
## `tinyfd_beep`

### Аргументы

Без аргументов.

```c
void tinyfd_beep ( void )
```

если вы передадите "tinyfd_query" как aTitle, function не будут отображать диалоговые окна, но вернут 0 для консольного режима, 1 для графического режима. Затем tinyfd_response заполняется удерживающим раствором. возможные значения для tinyfd_response (все строчные) для графического режима: windows_wchar windows applescript kdialog zenity zenity3 yad matedialog shelementary qarma shanty boxer python2-tkinter python3-tkinter python-dbus perl-dbus gxmessage gmessage xmessage xdialog gdialog dunst для режима консоли: диалог Whiptail базовый ввод no_solution

**Native result:** `void`.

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

**Форма вызова:**

```lm2
ui\tinyfiledialogs\tinyfd_beep()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [tinyfiledialogs.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L120) · [tinyfiledialogs.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L132) · [hello_wchar_t.c:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello_wchar_t.c#L76)


<a id="method-capi_e09d422fd0a1f36f"></a>
## `tinyfd_colorChooser`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `aTitle` | `char const *` | Параметр исходного C-объявления. |
| `aDefaultHexRGB` | `char const *` | Параметр исходного C-объявления. |
| `aDefaultRGB` | `unsigned char const [ 3 ]` | Параметр исходного C-объявления. |
| `aoResultRGB` | `unsigned char [ 3 ]` | Параметр исходного C-объявления. |

```c
char * tinyfd_colorChooser ( char const * aTitle , char const * aDefaultHexRGB , unsigned char const aDefaultRGB [ 3 ] , unsigned char aoResultRGB [ 3 ] )
```

возвращает NULL при отмене

**Native result:** `char *`.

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

**Форма вызова:**

```lm2
ui\tinyfiledialogs\tinyfd_colorChooser(aTitle := input_aTitle; aDefaultHexRGB := input_aDefaultHexRGB; aDefaultRGB := input_aDefaultRGB; aoResultRGB := input_aoResultRGB)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyfiledialogs.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L175) · [tinyfiledialogs.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L177) · [hello.c:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello.c#L253)


<a id="method-capi_21a08e64e3f97f8b"></a>
## `tinyfd_colorChooserW`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `aTitle` | `wchar_t const *` | Параметр исходного C-объявления. |
| `aDefaultHexRGB` | `wchar_t const *` | Параметр исходного C-объявления. |
| `aDefaultRGB` | `unsigned char const [ 3 ]` | Параметр исходного C-объявления. |
| `aoResultRGB` | `unsigned char [ 3 ]` | Параметр исходного C-объявления. |

```c
wchar_t * tinyfd_colorChooserW ( wchar_t const * aTitle , wchar_t const * aDefaultHexRGB , unsigned char const aDefaultRGB [ 3 ] , unsigned char aoResultRGB [ 3 ] )
```

только для Windows — версия utf-16

**Native result:** `wchar_t *`.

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

**Форма вызова:**

```lm2
ui\tinyfiledialogs\tinyfd_colorChooserW(aTitle := input_aTitle; aDefaultHexRGB := input_aDefaultHexRGB; aDefaultRGB := input_aDefaultRGB; aoResultRGB := input_aoResultRGB)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyfiledialogs.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L239) · [tinyfiledialogs.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L240) · [hello_wchar_t.c:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello_wchar_t.c#L194)


<a id="method-capi_2f500e747cc363d4"></a>
## `tinyfd_getGlobalChar`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `aCharVariableName` | `char const *` | Параметр исходного C-объявления. |

```c
char const * tinyfd_getGlobalChar ( char const * aCharVariableName )
```

********** Функции 3 для C# (вам это не нужно в C или C++):

**Native result:** `char const *`.

**Форма вызова:**

```lm2
ui\tinyfiledialogs\tinyfd_getGlobalChar(aCharVariableName := input_aCharVariableName)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyfiledialogs.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L90) · [tinyfiledialogs.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L91)


<a id="method-capi_5ac89950768b6cae"></a>
## `tinyfd_getGlobalInt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `aIntVariableName` | `char const *` | Параметр исходного C-объявления. |

```c
int tinyfd_getGlobalInt ( char const * aIntVariableName )
```

возвращает -1 при ошибке

**Native result:** `int`.

**Форма вызова:**

```lm2
ui\tinyfiledialogs\tinyfd_getGlobalInt(aIntVariableName := input_aIntVariableName)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyfiledialogs.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L92) · [tinyfiledialogs.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L92)


<a id="method-capi_bcc1bd1be52c7ed5"></a>
## `tinyfd_inputBox`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `aTitle` | `char const *` | Параметр исходного C-объявления. |
| `aMessage` | `char const *` | Параметр исходного C-объявления. |
| `aDefaultInput` | `char const *` | Параметр исходного C-объявления. |

```c
char * tinyfd_inputBox ( char const * aTitle , char const * aMessage , char const * aDefaultInput )
```

0 для отмены/нет, 1 для ок/да, 2 для нет в YesnoCancel

**Native result:** `char *`.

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

**Форма вызова:**

```lm2
ui\tinyfiledialogs\tinyfd_inputBox(aTitle := input_aTitle; aMessage := input_aMessage; aDefaultInput := input_aDefaultInput)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyfiledialogs.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L146) · [tinyfiledialogs.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L148) · [hello.c:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello.c#L114)


<a id="method-capi_4353dd9aa618a7a4"></a>
## `tinyfd_inputBoxW`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `aTitle` | `wchar_t const *` | Параметр исходного C-объявления. |
| `aMessage` | `wchar_t const *` | Параметр исходного C-объявления. |
| `aDefaultInput` | `wchar_t const *` | Параметр исходного C-объявления. |

```c
wchar_t * tinyfd_inputBoxW ( wchar_t const * aTitle , wchar_t const * aMessage , wchar_t const * aDefaultInput )
```

только для Windows — версия utf-16

**Native result:** `wchar_t *`.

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

**Форма вызова:**

```lm2
ui\tinyfiledialogs\tinyfd_inputBoxW(aTitle := input_aTitle; aMessage := input_aMessage; aDefaultInput := input_aDefaultInput)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyfiledialogs.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L207) · [tinyfiledialogs.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L208) · [hello_wchar_t.c:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello_wchar_t.c#L79)


<a id="method-capi_20fbeff760ac15fe"></a>
## `tinyfd_mbcsTo16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `aMbcsString` | `char const *` | Параметр исходного C-объявления. |

```c
wchar_t * tinyfd_mbcsTo16 ( char const * aMbcsString )
```

**Native result:** `wchar_t *`.

**Форма вызова:**

```lm2
ui\tinyfiledialogs\tinyfd_mbcsTo16(aMbcsString := input_aMbcsString)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyfiledialogs.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L81)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2c675eb71d39ace1"></a>
## `tinyfd_mbcsTo8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `aMbcsString` | `char const *` | Параметр исходного C-объявления. |

```c
char * tinyfd_mbcsTo8 ( char const * aMbcsString )
```

**Native result:** `char *`.

**Форма вызова:**

```lm2
ui\tinyfiledialogs\tinyfd_mbcsTo8(aMbcsString := input_aMbcsString)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyfiledialogs.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L82)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_02ea26d88014973f"></a>
## `tinyfd_messageBox`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `aTitle` | `char const *` | Параметр исходного C-объявления. |
| `aMessage` | `char const *` | Параметр исходного C-объявления. |
| `aDialogType` | `char const *` | Параметр исходного C-объявления. |
| `aIconType` | `char const *` | Параметр исходного C-объявления. |
| `aDefaultButton` | `int` | Параметр исходного C-объявления. |

```c
int tinyfd_messageBox ( char const * aTitle , char const * aMessage , char const * aDialogType , char const * aIconType , int aDefaultButton )
```

return имеет значение только для tinyfd_query

**Native result:** `int`.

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

**Форма вызова:**

```lm2
ui\tinyfiledialogs\tinyfd_messageBox(aTitle := input_aTitle; aMessage := input_aMessage; aDialogType := input_aDialogType; aIconType := input_aIconType; aDefaultButton := input_aDefaultButton)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyfiledialogs.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L138) · [tinyfiledialogs.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L140) · [hello.c:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello.c#L127)


<a id="method-capi_f5ec86f33f5034dc"></a>
## `tinyfd_messageBoxW`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `aTitle` | `wchar_t const *` | Параметр исходного C-объявления. |
| `aMessage` | `wchar_t const *` | Параметр исходного C-объявления. |
| `aDialogType` | `wchar_t const *` | Параметр исходного C-объявления. |
| `aIconType` | `wchar_t const *` | Параметр исходного C-объявления. |
| `aDefaultButton` | `int` | Параметр исходного C-объявления. |

```c
int tinyfd_messageBoxW ( wchar_t const * aTitle , wchar_t const * aMessage , wchar_t const * aDialogType , wchar_t const * aIconType , int aDefaultButton )
```

только для Windows — версия utf-16

**Native result:** `int`.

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

**Форма вызова:**

```lm2
ui\tinyfiledialogs\tinyfd_messageBoxW(aTitle := input_aTitle; aMessage := input_aMessage; aDialogType := input_aDialogType; aIconType := input_aIconType; aDefaultButton := input_aDefaultButton)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyfiledialogs.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L198) · [tinyfiledialogs.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L199) · [hello_wchar_t.c:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello_wchar_t.c#L98)


<a id="method-capi_e012504a5eed87b3"></a>
## `tinyfd_notifyPopup`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `aTitle` | `char const *` | Параметр исходного C-объявления. |
| `aMessage` | `char const *` | Параметр исходного C-объявления. |
| `aIconType` | `char const *` | Параметр исходного C-объявления. |

```c
int tinyfd_notifyPopup ( char const * aTitle , char const * aMessage , char const * aIconType )
```

"info" "warning" "error"

**Native result:** `int`.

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

**Форма вызова:**

```lm2
ui\tinyfiledialogs\tinyfd_notifyPopup(aTitle := input_aTitle; aMessage := input_aMessage; aIconType := input_aIconType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyfiledialogs.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L134) · [tinyfiledialogs.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L134) · [hello.c:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello.c#L129)


<a id="method-capi_d760b37f9c1e3d0a"></a>
## `tinyfd_notifyPopupW`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `aTitle` | `wchar_t const *` | Параметр исходного C-объявления. |
| `aMessage` | `wchar_t const *` | Параметр исходного C-объявления. |
| `aIconType` | `wchar_t const *` | Параметр исходного C-объявления. |

```c
int tinyfd_notifyPopupW ( wchar_t const * aTitle , wchar_t const * aMessage , wchar_t const * aIconType )
```

только для Windows — версия utf-16

**Native result:** `int`.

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

**Форма вызова:**

```lm2
ui\tinyfiledialogs\tinyfd_notifyPopupW(aTitle := input_aTitle; aMessage := input_aMessage; aIconType := input_aIconType)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyfiledialogs.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L192) · [tinyfiledialogs.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L193) · [hello_wchar_t.c:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello_wchar_t.c#L100)


<a id="method-capi_41c6386fe1198ce8"></a>
## `tinyfd_openFileDialog`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `aTitle` | `char const *` | Параметр исходного C-объявления. |
| `aDefaultPathAndOrFile` | `char const *` | Параметр исходного C-объявления. |
| `aNumOfFilterPatterns` | `int` | Параметр исходного C-объявления. |
| `aFilterPatterns` | `char const * const *` | Параметр исходного C-объявления. |
| `aSingleFilterDescription` | `char const *` | Параметр исходного C-объявления. |
| `aAllowMultipleSelects` | `int` | Параметр исходного C-объявления. |

```c
char * tinyfd_openFileDialog ( char const * aTitle , char const * aDefaultPathAndOrFile , int aNumOfFilterPatterns , char const * const * aFilterPatterns , char const * aSingleFilterDescription , int aAllowMultipleSelects )
```

возвращает NULL при отмене

**Native result:** `char *`.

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

**Форма вызова:**

```lm2
ui\tinyfiledialogs\tinyfd_openFileDialog(aTitle := input_aTitle; aDefaultPathAndOrFile := input_aDefaultPathAndOrFile; aNumOfFilterPatterns := input_aNumOfFilterPatterns; aFilterPatterns := input_aFilterPatterns; aSingleFilterDescription := input_aSingleFilterDescription; aAllowMultipleSelects := input_aAllowMultipleSelects)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyfiledialogs.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L160) · [tinyfiledialogs.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L162) · [hello.c:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello.c#L194)


<a id="method-capi_333133fe17df35b0"></a>
## `tinyfd_openFileDialogW`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `aTitle` | `wchar_t const *` | Параметр исходного C-объявления. |
| `aDefaultPathAndOrFile` | `wchar_t const *` | Параметр исходного C-объявления. |
| `aNumOfFilterPatterns` | `int` | Параметр исходного C-объявления. |
| `aFilterPatterns` | `wchar_t const * const *` | Параметр исходного C-объявления. |
| `aSingleFilterDescription` | `wchar_t const *` | Параметр исходного C-объявления. |
| `aAllowMultipleSelects` | `int` | Параметр исходного C-объявления. |

```c
wchar_t * tinyfd_openFileDialogW ( wchar_t const * aTitle , wchar_t const * aDefaultPathAndOrFile , int aNumOfFilterPatterns , wchar_t const * const * aFilterPatterns , wchar_t const * aSingleFilterDescription , int aAllowMultipleSelects )
```

только для Windows — версия utf-16

**Native result:** `wchar_t *`.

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

**Форма вызова:**

```lm2
ui\tinyfiledialogs\tinyfd_openFileDialogW(aTitle := input_aTitle; aDefaultPathAndOrFile := input_aDefaultPathAndOrFile; aNumOfFilterPatterns := input_aNumOfFilterPatterns; aFilterPatterns := input_aFilterPatterns; aSingleFilterDescription := input_aSingleFilterDescription; aAllowMultipleSelects := input_aAllowMultipleSelects)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyfiledialogs.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L222) · [tinyfiledialogs.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L223) · [hello_wchar_t.c:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello_wchar_t.c#L139)


<a id="method-capi_e20e409a0e200ba2"></a>
## `tinyfd_saveFileDialog`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `aTitle` | `char const *` | Параметр исходного C-объявления. |
| `aDefaultPathAndOrFile` | `char const *` | Параметр исходного C-объявления. |
| `aNumOfFilterPatterns` | `int` | Параметр исходного C-объявления. |
| `aFilterPatterns` | `char const * const *` | Параметр исходного C-объявления. |
| `aSingleFilterDescription` | `char const *` | Параметр исходного C-объявления. |

```c
char * tinyfd_saveFileDialog ( char const * aTitle , char const * aDefaultPathAndOrFile , int aNumOfFilterPatterns , char const * const * aFilterPatterns , char const * aSingleFilterDescription )
```

возвращает NULL при отмене

**Native result:** `char *`.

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

**Форма вызова:**

```lm2
ui\tinyfiledialogs\tinyfd_saveFileDialog(aTitle := input_aTitle; aDefaultPathAndOrFile := input_aDefaultPathAndOrFile; aNumOfFilterPatterns := input_aNumOfFilterPatterns; aFilterPatterns := input_aFilterPatterns; aSingleFilterDescription := input_aSingleFilterDescription)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyfiledialogs.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L152) · [tinyfiledialogs.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L154) · [hello.c:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello.c#L156)


<a id="method-capi_29af67c2bc7f1e25"></a>
## `tinyfd_saveFileDialogW`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `aTitle` | `wchar_t const *` | Параметр исходного C-объявления. |
| `aDefaultPathAndOrFile` | `wchar_t const *` | Параметр исходного C-объявления. |
| `aNumOfFilterPatterns` | `int` | Параметр исходного C-объявления. |
| `aFilterPatterns` | `wchar_t const * const *` | Параметр исходного C-объявления. |
| `aSingleFilterDescription` | `wchar_t const *` | Параметр исходного C-объявления. |

```c
wchar_t * tinyfd_saveFileDialogW ( wchar_t const * aTitle , wchar_t const * aDefaultPathAndOrFile , int aNumOfFilterPatterns , wchar_t const * const * aFilterPatterns , wchar_t const * aSingleFilterDescription )
```

только для Windows — версия utf-16

**Native result:** `wchar_t *`.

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

**Форма вызова:**

```lm2
ui\tinyfiledialogs\tinyfd_saveFileDialogW(aTitle := input_aTitle; aDefaultPathAndOrFile := input_aDefaultPathAndOrFile; aNumOfFilterPatterns := input_aNumOfFilterPatterns; aFilterPatterns := input_aFilterPatterns; aSingleFilterDescription := input_aSingleFilterDescription)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyfiledialogs.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L213) · [tinyfiledialogs.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L214) · [hello_wchar_t.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello_wchar_t.c#L107)


<a id="method-capi_b64f9f1d81d3e561"></a>
## `tinyfd_selectFolderDialog`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `aTitle` | `char const *` | Параметр исходного C-объявления. |
| `aDefaultPath` | `char const *` | Параметр исходного C-объявления. |

```c
char * tinyfd_selectFolderDialog ( char const * aTitle , char const * aDefaultPath )
```

возвращает NULL при отмене

**Native result:** `char *`.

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

**Форма вызова:**

```lm2
ui\tinyfiledialogs\tinyfd_selectFolderDialog(aTitle := input_aTitle; aDefaultPath := input_aDefaultPath)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyfiledialogs.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L170) · [tinyfiledialogs.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L172) · [hello.c:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello.c#L237)


<a id="method-capi_36a58701e7a7ff56"></a>
## `tinyfd_selectFolderDialogW`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `aTitle` | `wchar_t const *` | Параметр исходного C-объявления. |
| `aDefaultPath` | `wchar_t const *` | Параметр исходного C-объявления. |

```c
wchar_t * tinyfd_selectFolderDialogW ( wchar_t const * aTitle , wchar_t const * aDefaultPath )
```

только для Windows — версия utf-16

**Native result:** `wchar_t *`.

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

**Форма вызова:**

```lm2
ui\tinyfiledialogs\tinyfd_selectFolderDialogW(aTitle := input_aTitle; aDefaultPath := input_aDefaultPath)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyfiledialogs.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L233) · [tinyfiledialogs.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L234) · [hello_wchar_t.c:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello_wchar_t.c#L177)


<a id="method-capi_320c029b6afce95d"></a>
## `tinyfd_setGlobalInt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `aIntVariableName` | `char const *` | Параметр исходного C-объявления. |
| `aValue` | `int` | Параметр исходного C-объявления. |

```c
int tinyfd_setGlobalInt ( char const * aIntVariableName , int aValue )
```

возвращает -1 при ошибке

**Native result:** `int`.

**Форма вызова:**

```lm2
ui\tinyfiledialogs\tinyfd_setGlobalInt(aIntVariableName := input_aIntVariableName; aValue := input_aValue)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyfiledialogs.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L93) · [tinyfiledialogs.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L93)


<a id="method-capi_9747372ede1a9e45"></a>
## `tinyfd_utf16to8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `aUtf16string` | `wchar_t const *` | Параметр исходного C-объявления. |

```c
char * tinyfd_utf16to8 ( wchar_t const * aUtf16string )
```

**Native result:** `char *`.

**Форма вызова:**

```lm2
ui\tinyfiledialogs\tinyfd_utf16to8(aUtf16string := input_aUtf16string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyfiledialogs.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L84)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fc4e34a691923208"></a>
## `tinyfd_utf16toMbcs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `aUtf16string` | `wchar_t const *` | Параметр исходного C-объявления. |

```c
char * tinyfd_utf16toMbcs ( wchar_t const * aUtf16string )
```

**Native result:** `char *`.

**Форма вызова:**

```lm2
ui\tinyfiledialogs\tinyfd_utf16toMbcs(aUtf16string := input_aUtf16string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyfiledialogs.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L80)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a20e1a759424b96a"></a>
## `tinyfd_utf8to16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `aUtf8string` | `char const *` | Параметр исходного C-объявления. |

```c
wchar_t * tinyfd_utf8to16 ( char const * aUtf8string )
```

**Native result:** `wchar_t *`.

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

**Форма вызова:**

```lm2
ui\tinyfiledialogs\tinyfd_utf8to16(aUtf8string := input_aUtf8string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyfiledialogs.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L83) · [hello.c:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello.c#L176)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a2874539e7fd246d"></a>
## `tinyfd_utf8toMbcs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `aUtf8string` | `char const *` | Параметр исходного C-объявления. |

```c
char * tinyfd_utf8toMbcs ( char const * aUtf8string )
```

Вот несколько function, которые помогут вам конвертировать UTF-16 UTF-8 MBSC

**Native result:** `char *`.

**Форма вызова:**

```lm2
ui\tinyfiledialogs\tinyfd_utf8toMbcs(aUtf8string := input_aUtf8string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyfiledialogs.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L78) · [tinyfiledialogs.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L79)
