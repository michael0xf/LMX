# extras:tinyfiledialogs — справка по методам

Закреплённая версия исходников: `3.22.2`. Лицензия: Zlib.

<a id="example"></a>
## Пример на LMX · `tinyfd_getGlobalInt`

Запросим настройку диалогов по имени `lmx_unknown_option`. Имя передаётся строкой C.

```lm2
UnknownOption:
    const: @char: name
    return: int
    run:
        int: option := ui\tinyfiledialogs\tinyfd_getGlobalInt(name)
        return: option = -1
```

Для неизвестного имени библиотека возвращает −1. Этот случай стоит отличать от настройки со значением 0.

[`tinyfd_getGlobalInt`](#method-capi_5ac89950768b6cae)

## Практические примеры

- [Временно выбрать консольный режим диалогов](#scenario-more_systems_tinyfd_console_settings)

## Примеры вызовов

[`tinyfd_getGlobalChar`](#worked-capi_2f500e747cc363d4) · [`tinyfd_setGlobalInt`](#worked-capi_320c029b6afce95d)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_b0dfe54c34813926"></a>
## `tinyfd_beep`

если вы передадите "tinyfd_query" как aTitle, function не будут отображать диалоговые окна, но вернут 0 для консольного режима, 1 для графического режима. Затем tinyfd_response заполняется удерживающим раствором. возможные значения для tinyfd_response (все строчные) для графического режима: windows_wchar windows applescript kdialog zenity zenity3 yad matedialog shelementary qarma shanty boxer python2-tkinter python3-tkinter python-dbus perl-dbus gxmessage gmessage xmessage xdialog gdialog dunst для режима консоли: диалог Whiptail базовый ввод no_solution

### Аргументы

Без аргументов.

```c
void tinyfd_beep ( void )
```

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

Пример использует системные диалоги Win32. Лицензия примера — Zlib.

**Форма вызова [`tinyfd_beep`](../ui.lm2#L14064):**

```lm2
ui\tinyfiledialogs\tinyfd_beep()
```

**Реализация C — варианты исходников:** [tinyfiledialogs.c:738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-738) · [tinyfiledialogs.c:4713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-4713)

Источник: [tinyfiledialogs.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-120) · [Адаптер LMX: ui.lm2:14056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14056) · [tinyfiledialogs.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-132) · [Адаптер LMX: ui.lm2:14056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14056) · [hello_wchar_t.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinyfiledialogs%2Fhello_wchar_t.c&lang=ru#line-76)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_e09d422fd0a1f36f"></a>
## `tinyfd_colorChooser`

возвращает NULL при отмене

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aTitle` | `const: @char` | [in] Заголовок dialog; "tinyfd_query" запрашивает сведения о доступном dialog backend без показа dialog. |
| `aDefaultHexRGB` | `const: @char` | [in] Начальный цвет в hexadecimal RGB string, например "#FF0000"; при её отсутствии начальный цвет задаёт aDefaultRGB. |
| `aDefaultRGB` | `const: @[]uchar` | [in] Три bytes начального цвета в порядке red, green, blue, используемые при отсутствии aDefaultHexRGB. Этот array может одновременно служить aoResultRGB. |
| `aoResultRGB` | `@[]uchar` | [out] Выходной array из трёх bytes для выбранного и подтверждённого цвета в порядке red, green, blue. |

**Тип результата LMX:** `@char`.

```c
char * tinyfd_colorChooser ( char const * aTitle , char const * aDefaultHexRGB , unsigned char const aDefaultRGB [ 3 ] , unsigned char aoResultRGB [ 3 ] )
```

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

В Windows открывается системный диалог. В POSIX используются внешняя программа диалога или консоль. Лицензия примера — Zlib.

**Форма вызова [`tinyfd_colorChooser`](../ui.lm2#L13906):**

```lm2
ui\tinyfiledialogs\tinyfd_colorChooser(input_aTitle input_aDefaultHexRGB input_aDefaultRGB input_aoResultRGB)
```

**Реализация C — варианты исходников:** [tinyfiledialogs.c:3572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-3572) · [tinyfiledialogs.c:8063](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-8063)

Источник: [tinyfiledialogs.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-175) · [Адаптер LMX: ui.lm2:13891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13891) · [tinyfiledialogs.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-177) · [Адаптер LMX: ui.lm2:13891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13891) · [hello.c:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinyfiledialogs%2Fhello.c&lang=ru#line-253) · [tinyfiledialogs.c:3572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-3572)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_21a08e64e3f97f8b"></a>
## `tinyfd_colorChooserW`

только для Windows — версия utf-16

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aTitle` | `const: @wchar_t` | [in] Параметр заголовка dialog; этот Windows color dialog его не отображает. "tinyfd_query" по-прежнему запрашивает сведения о backend. |
| `aDefaultHexRGB` | `const: @wchar_t` | [in] Начальный цвет в hexadecimal RGB string, например "#FF0000"; при её отсутствии начальный цвет задаёт aDefaultRGB. |
| `aDefaultRGB` | `const: @[]uchar` | [in] Три bytes начального цвета в порядке red, green, blue, используемые при отсутствии aDefaultHexRGB. Этот array может одновременно служить aoResultRGB. |
| `aoResultRGB` | `@[]uchar` | [out] Выходной array из трёх bytes для выбранного и подтверждённого цвета в порядке red, green, blue. |

**Тип результата LMX:** `@wchar_t`.

```c
wchar_t * tinyfd_colorChooserW ( wchar_t const * aTitle , wchar_t const * aDefaultHexRGB , unsigned char const aDefaultRGB [ 3 ] , unsigned char aoResultRGB [ 3 ] )
```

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

Пример использует системные диалоги Win32. Лицензия примера — Zlib.

**Форма вызова [`tinyfd_colorChooserW`](../ui.lm2#L13987):**

```lm2
ui\tinyfiledialogs\tinyfd_colorChooserW(input_aTitle input_aDefaultHexRGB input_aDefaultRGB input_aoResultRGB)
```

**Реализация C:** [tinyfiledialogs.c:2234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-2234)

Источник: [tinyfiledialogs.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-239) · [Адаптер LMX: ui.lm2:13972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13972) · [tinyfiledialogs.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-240) · [Адаптер LMX: ui.lm2:13972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13972) · [hello_wchar_t.c:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinyfiledialogs%2Fhello_wchar_t.c&lang=ru#line-194) · [tinyfiledialogs.c:2234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-2234)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_2f500e747cc363d4"></a>
## `tinyfd_getGlobalChar`

********** Функции 3 для C# (вам это не нужно в C или C++):

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aCharVariableName` | `const: @char` | [in] Имя читаемой global string: "tinyfd_version", "tinyfd_needs" или "tinyfd_response". |

**Тип результата LMX:** `const: @char`.

```c
char const * tinyfd_getGlobalChar ( char const * aCharVariableName )
```

**Нативный результат:** `char const *`.

**Форма вызова [`tinyfd_getGlobalChar`](../ui.lm2#L13727):**

```lm2
ui\tinyfiledialogs\tinyfd_getGlobalChar(input_aCharVariableName)
```

<a id="worked-capi_2f500e747cc363d4"></a>
**Пример на LMX · `tinyfd_getGlobalChar`**

Сохраним адрес, возвращённый `tinyfd_getGlobalChar`, и проверим его перед обращением к данным.

```lm2
const: @char: address := ui\tinyfiledialogs\tinyfd_getGlobalChar(aCharVariableName)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [tinyfiledialogs.c:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-488)

Источник: [tinyfiledialogs.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-90) · [Адаптер LMX: ui.lm2:13720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13720) · [tinyfiledialogs.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-91) · [Адаптер LMX: ui.lm2:13720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13720) · [tinyfiledialogs.c:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-488)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_5ac89950768b6cae"></a>
## `tinyfd_getGlobalInt`

возвращает -1 при ошибке

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aIntVariableName` | `const: @char` | [in] Имя global integer setting: "tinyfd_verbose", "tinyfd_silent", "tinyfd_allowCursesDialogs", "tinyfd_forceConsole" или, на Windows, "tinyfd_winUtf8". |

**Тип результата LMX:** `int`.

```c
int tinyfd_getGlobalInt ( char const * aIntVariableName )
```

**Нативный результат:** `int`.

**Форма вызова [`tinyfd_getGlobalInt`](../ui.lm2#L13738):**

```lm2
ui\tinyfiledialogs\tinyfd_getGlobalInt(input_aIntVariableName)
```

**Реализация C:** [tinyfiledialogs.c:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-498)

Источник: [tinyfiledialogs.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-92) · [Адаптер LMX: ui.lm2:13731](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13731) · [tinyfiledialogs.c:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-498)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

<a id="scenario-more_systems_tinyfd_console_settings"></a>
**Временно выбрать консольный режим диалогов**

Сохраним настройку tinyfd_forceConsole и включим консольный режим для последующего вызова диалога. Обращение по имени позволяет настроить библиотеку через её публичные функции.

```lm3
include: "../bindings/ui.lm2"
include: "../bindings/standard.lm2"

MoreSystemsTinyfdConsoleSettings:
    return: int
    run:
        int: original := ui\tinyfiledialogs\tinyfd_getGlobalInt("tinyfd_forceConsole")
        Standard\assert(original >= 0)
        Standard\assert(ui\tinyfiledialogs\tinyfd_setGlobalInt("tinyfd_forceConsole" 1) = 1)
        Standard\assert(ui\tinyfiledialogs\tinyfd_getGlobalInt("tinyfd_forceConsole") = 1)
        Standard\assert(ui\tinyfiledialogs\tinyfd_setGlobalInt("unknown_setting" 1) = -1)
        Standard\assert(ui\tinyfiledialogs\tinyfd_setGlobalInt("tinyfd_forceConsole" original) = original)
        Standard\assert(ui\tinyfiledialogs\tinyfd_getGlobalInt("tinyfd_forceConsole") = original)
        Standard\puts("dialog console preference set and restored")
        return: 0
```

Чтение возвращает установленное значение 1. Неизвестное имя отвергается значением −1, а исходная настройка восстанавливается.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tinyfd_console_settings.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tinyfd_console_settings.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_bcc1bd1be52c7ed5"></a>
## `tinyfd_inputBox`

0 для отмены/нет, 1 для ок/да, 2 для нет в YesnoCancel

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aTitle` | `const: @char` | [in] Заголовок dialog; "tinyfd_query" запрашивает сведения о доступном dialog backend без показа dialog. |
| `aMessage` | `const: @char` | [in] Текст message или prompt, отображаемый пользователю. |
| `aDefaultInput` | `const: @char` | [in] Начальный текст input field. NULL выбирает password field; пустая string — пустой обычный input field. |

**Тип результата LMX:** `@char`.

```c
char * tinyfd_inputBox ( char const * aTitle , char const * aMessage , char const * aDefaultInput )
```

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

В Windows открывается системный диалог. В POSIX используются внешняя программа диалога или консоль. Лицензия примера — Zlib.

**Форма вызова [`tinyfd_inputBox`](../ui.lm2#L13782):**

```lm2
ui\tinyfiledialogs\tinyfd_inputBox(input_aTitle input_aMessage input_aDefaultInput)
```

**Реализация C — варианты исходников:** [tinyfiledialogs.c:3249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-3249) · [tinyfiledialogs.c:6074](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-6074)

Источник: [tinyfiledialogs.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-146) · [Адаптер LMX: ui.lm2:13772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13772) · [tinyfiledialogs.h:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-148) · [Адаптер LMX: ui.lm2:13772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13772) · [hello.c:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinyfiledialogs%2Fhello.c&lang=ru#line-114) · [tinyfiledialogs.c:3249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-3249)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_4353dd9aa618a7a4"></a>
## `tinyfd_inputBoxW`

только для Windows — версия utf-16

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aTitle` | `const: @wchar_t` | [in] Заголовок dialog; "tinyfd_query" запрашивает сведения о доступном dialog backend без показа dialog. |
| `aMessage` | `const: @wchar_t` | [in] Текст message или prompt, отображаемый пользователю. |
| `aDefaultInput` | `const: @wchar_t` | [in] Начальный текст input field. NULL выбирает password field; пустая string — пустой обычный input field. |

**Тип результата LMX:** `@wchar_t`.

```c
wchar_t * tinyfd_inputBoxW ( wchar_t const * aTitle , wchar_t const * aMessage , wchar_t const * aDefaultInput )
```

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

Пример использует системные диалоги Win32. Лицензия примера — Zlib.

**Форма вызова [`tinyfd_inputBoxW`](../ui.lm2#L13841):**

```lm2
ui\tinyfiledialogs\tinyfd_inputBoxW(input_aTitle input_aMessage input_aDefaultInput)
```

**Реализация C:** [tinyfiledialogs.c:1734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-1734)

Источник: [tinyfiledialogs.h:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-207) · [Адаптер LMX: ui.lm2:13831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13831) · [tinyfiledialogs.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-208) · [Адаптер LMX: ui.lm2:13831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13831) · [hello_wchar_t.c:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinyfiledialogs%2Fhello_wchar_t.c&lang=ru#line-79) · [tinyfiledialogs.c:1734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-1734)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_20fbeff760ac15fe"></a>
## `tinyfd_mbcsTo16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aMbcsString` | `const: @char` | [in] Исходная string с нулевым завершением в Windows MBCS для преобразования в UTF-16. |

**Тип результата LMX:** `@wchar_t`.

```c
wchar_t * tinyfd_mbcsTo16 ( char const * aMbcsString )
```

**Нативный результат:** `wchar_t *`.

**Форма вызова [`tinyfd_mbcsTo16`](../ui.lm2#L13756):**

```lm2
ui\tinyfiledialogs\tinyfd_mbcsTo16(input_aMbcsString)
```

**Реализация C:** [tinyfiledialogs.c:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-644)

Источник: [tinyfiledialogs.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-81) · [Адаптер LMX: ui.lm2:13751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13751) · [tinyfiledialogs.c:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-644)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_2c675eb71d39ace1"></a>
## `tinyfd_mbcsTo8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aMbcsString` | `const: @char` | [in] Исходная string с нулевым завершением в Windows MBCS для преобразования в UTF-8. |

**Тип результата LMX:** `@char`.

```c
char * tinyfd_mbcsTo8 ( char const * aMbcsString )
```

**Нативный результат:** `char *`.

**Форма вызова [`tinyfd_mbcsTo8`](../ui.lm2#L13747):**

```lm2
ui\tinyfiledialogs\tinyfd_mbcsTo8(input_aMbcsString)
```

**Реализация C:** [tinyfiledialogs.c:730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-730)

Источник: [tinyfiledialogs.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-82) · [Адаптер LMX: ui.lm2:13742](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13742) · [tinyfiledialogs.c:730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-730)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_02ea26d88014973f"></a>
## `tinyfd_messageBox`

return имеет значение только для tinyfd_query

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aTitle` | `const: @char` | [in] Заголовок dialog; "tinyfd_query" запрашивает сведения о доступном dialog backend без показа dialog. |
| `aMessage` | `const: @char` | [in] Текст message или prompt, отображаемый пользователю. |
| `aDialogType` | `const: @char` | [in] Набор buttons: "ok", "okcancel", "yesno" или "yesnocancel". |
| `aIconType` | `const: @char` | [in] Icon сообщения: "info", "warning", "error" или "question". |
| `aDefaultButton` | `int` | [in] Изначально выбранный button: 1 выбирает OK/Yes, 0 — Cancel/No; в dialog yesnocancel значение 0 выбирает Cancel, а 2 — No. |

**Тип результата LMX:** `int`.

```c
int tinyfd_messageBox ( char const * aTitle , char const * aMessage , char const * aDialogType , char const * aIconType , int aDefaultButton )
```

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

В Windows открывается системный диалог. В POSIX используются внешняя программа диалога или консоль. Лицензия примера — Zlib.

**Форма вызова [`tinyfd_messageBox`](../ui.lm2#L13886):**

```lm2
ui\tinyfiledialogs\tinyfd_messageBox(input_aTitle input_aMessage input_aDialogType input_aIconType input_aDefaultButton)
```

**Реализация C — варианты исходников:** [tinyfiledialogs.c:3108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-3108) · [tinyfiledialogs.c:4784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-4784)

Источник: [tinyfiledialogs.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-138) · [Адаптер LMX: ui.lm2:13873](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13873) · [tinyfiledialogs.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-140) · [Адаптер LMX: ui.lm2:13873](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13873) · [hello.c:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinyfiledialogs%2Fhello.c&lang=ru#line-127) · [tinyfiledialogs.c:3108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-3108)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_f5ec86f33f5034dc"></a>
## `tinyfd_messageBoxW`

только для Windows — версия utf-16

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aTitle` | `const: @wchar_t` | [in] Заголовок dialog; "tinyfd_query" запрашивает сведения о доступном dialog backend без показа dialog. |
| `aMessage` | `const: @wchar_t` | [in] Текст message или prompt, отображаемый пользователю. |
| `aDialogType` | `const: @wchar_t` | [in] Набор buttons: "ok", "okcancel", "yesno" или "yesnocancel". |
| `aIconType` | `const: @wchar_t` | [in] Icon сообщения: "info", "warning", "error" или "question". |
| `aDefaultButton` | `int` | [in] Изначально выбранный button: 1 выбирает OK/Yes, 0 — Cancel/No; в dialog yesnocancel значение 0 выбирает Cancel, а 2 — No. |

**Тип результата LMX:** `int`.

```c
int tinyfd_messageBoxW ( wchar_t const * aTitle , wchar_t const * aMessage , wchar_t const * aDialogType , wchar_t const * aIconType , int aDefaultButton )
```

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

Пример использует системные диалоги Win32. Лицензия примера — Zlib.

**Форма вызова [`tinyfd_messageBoxW`](../ui.lm2#L14005):**

```lm2
ui\tinyfiledialogs\tinyfd_messageBoxW(input_aTitle input_aMessage input_aDialogType input_aIconType input_aDefaultButton)
```

**Реализация C:** [tinyfiledialogs.c:1069](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-1069)

Источник: [tinyfiledialogs.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-198) · [Адаптер LMX: ui.lm2:13992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13992) · [tinyfiledialogs.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-199) · [Адаптер LMX: ui.lm2:13992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13992) · [hello_wchar_t.c:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinyfiledialogs%2Fhello_wchar_t.c&lang=ru#line-98) · [tinyfiledialogs.c:1069](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-1069)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_e012504a5eed87b3"></a>
## `tinyfd_notifyPopup`

"info" "warning" "error"

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aTitle` | `const: @char` | [in] Заголовок dialog; "tinyfd_query" запрашивает сведения о доступном dialog backend без показа dialog. |
| `aMessage` | `const: @char` | [in] Текст message или prompt, отображаемый пользователю. |
| `aIconType` | `const: @char` | [in] Icon уведомления: "info", "warning" или "error". |

**Тип результата LMX:** `int`.

```c
int tinyfd_notifyPopup ( char const * aTitle , char const * aMessage , char const * aIconType )
```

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

В Windows открывается системный диалог. В POSIX используются внешняя программа диалога или консоль. Лицензия примера — Zlib.

**Форма вызова [`tinyfd_notifyPopup`](../ui.lm2#L13795):**

```lm2
ui\tinyfiledialogs\tinyfd_notifyPopup(input_aTitle input_aMessage input_aIconType)
```

**Реализация C — варианты исходников:** [tinyfiledialogs.c:3229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-3229) · [tinyfiledialogs.c:5819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-5819)

Источник: [tinyfiledialogs.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-134) · [Адаптер LMX: ui.lm2:13786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13786) · [hello.c:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinyfiledialogs%2Fhello.c&lang=ru#line-129) · [tinyfiledialogs.c:3229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-3229)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_d760b37f9c1e3d0a"></a>
## `tinyfd_notifyPopupW`

только для Windows — версия utf-16

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aTitle` | `const: @wchar_t` | [in] Заголовок dialog; "tinyfd_query" запрашивает сведения о доступном dialog backend без показа dialog. |
| `aMessage` | `const: @wchar_t` | [in] Текст message или prompt, отображаемый пользователю. |
| `aIconType` | `const: @wchar_t` | [in] Icon уведомления: "info", "warning" или "error". |

**Тип результата LMX:** `int`.

```c
int tinyfd_notifyPopupW ( wchar_t const * aTitle , wchar_t const * aMessage , wchar_t const * aIconType )
```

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

Пример использует системные диалоги Win32. Лицензия примера — Zlib.

**Форма вызова [`tinyfd_notifyPopupW`](../ui.lm2#L13854):**

```lm2
ui\tinyfiledialogs\tinyfd_notifyPopupW(input_aTitle input_aMessage input_aIconType)
```

**Реализация C:** [tinyfiledialogs.c:1545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-1545)

Источник: [tinyfiledialogs.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-192) · [Адаптер LMX: ui.lm2:13845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13845) · [tinyfiledialogs.h:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-193) · [Адаптер LMX: ui.lm2:13845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13845) · [hello_wchar_t.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinyfiledialogs%2Fhello_wchar_t.c&lang=ru#line-100) · [tinyfiledialogs.c:1545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-1545)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_41c6386fe1198ce8"></a>
## `tinyfd_openFileDialog`

возвращает NULL при отмене

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aTitle` | `const: @char` | [in] Заголовок dialog; "tinyfd_query" запрашивает сведения о доступном dialog backend без показа dialog. |
| `aDefaultPathAndOrFile` | `const: @char` | [in] Начальные directory и/или filename в file dialog. Завершающий / задаёт только directory. |
| `aNumOfFilterPatterns` | `int` | [in] Число filename patterns в aFilterPatterns; 0 означает отсутствие заданных patterns. |
| `aFilterPatterns` | `const_char_ptr_const_ptr` | [in] Array filename patterns для фильтрации отображаемых файлов, например "*.png" и "*.jpg". |
| `aSingleFilterDescription` | `const: @char` | [in] Понятная пользователю подпись заданной группы filename patterns. |
| `aAllowMultipleSelects` | `int` | [in] Разрешает ли dialog выбор нескольких файлов: 0 — один файл, 1 — несколько. Несколько возвращаемых paths разделены \|. |

**Тип результата LMX:** `@char`.

```c
char * tinyfd_openFileDialog ( char const * aTitle , char const * aDefaultPathAndOrFile , int aNumOfFilterPatterns , char const * const * aFilterPatterns , char const * aSingleFilterDescription , int aAllowMultipleSelects )
```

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

В Windows открывается системный диалог. В POSIX используются внешняя программа диалога или консоль. Лицензия примера — Zlib.

**Форма вызова [`tinyfd_openFileDialog`](../ui.lm2#L13953):**

```lm2
ui\tinyfiledialogs\tinyfd_openFileDialog(input_aTitle input_aDefaultPathAndOrFile input_aNumOfFilterPatterns input_aFilterPatterns input_aSingleFilterDescription input_aAllowMultipleSelects)
```

**Реализация C — варианты исходников:** [tinyfiledialogs.c:3457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-3457) · [tinyfiledialogs.c:7146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-7146)

Источник: [tinyfiledialogs.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-160) · [Адаптер LMX: ui.lm2:13933](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13933) · [tinyfiledialogs.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-162) · [Адаптер LMX: ui.lm2:13933](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13933) · [hello.c:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinyfiledialogs%2Fhello.c&lang=ru#line-194) · [tinyfiledialogs.c:3457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-3457)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_333133fe17df35b0"></a>
## `tinyfd_openFileDialogW`

только для Windows — версия utf-16

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aTitle` | `const: @wchar_t` | [in] Заголовок dialog; "tinyfd_query" запрашивает сведения о доступном dialog backend без показа dialog. |
| `aDefaultPathAndOrFile` | `const: @wchar_t` | [in] Начальные directory и/или filename в file dialog. Завершающий / задаёт только directory. |
| `aNumOfFilterPatterns` | `int` | [in] Число filename patterns в aFilterPatterns; 0 означает отсутствие заданных patterns. |
| `aFilterPatterns` | `const_wchar_t_ptr_const_ptr` | [in] Array filename patterns для фильтрации отображаемых файлов, например "*.png" и "*.jpg". |
| `aSingleFilterDescription` | `const: @wchar_t` | [in] Понятная пользователю подпись заданной группы filename patterns. |
| `aAllowMultipleSelects` | `int` | [in] Разрешает ли dialog выбор нескольких файлов: 0 — один файл, 1 — несколько. Несколько возвращаемых paths разделены \|. |

**Тип результата LMX:** `@wchar_t`.

```c
wchar_t * tinyfd_openFileDialogW ( wchar_t const * aTitle , wchar_t const * aDefaultPathAndOrFile , int aNumOfFilterPatterns , wchar_t const * const * aFilterPatterns , wchar_t const * aSingleFilterDescription , int aAllowMultipleSelects )
```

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

Пример использует системные диалоги Win32. Лицензия примера — Zlib.

**Форма вызова [`tinyfd_openFileDialogW`](../ui.lm2#L14030):**

```lm2
ui\tinyfiledialogs\tinyfd_openFileDialogW(input_aTitle input_aDefaultPathAndOrFile input_aNumOfFilterPatterns input_aFilterPatterns input_aSingleFilterDescription input_aAllowMultipleSelects)
```

**Реализация C:** [tinyfiledialogs.c:1986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-1986)

Источник: [tinyfiledialogs.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-222) · [Адаптер LMX: ui.lm2:14010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14010) · [tinyfiledialogs.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-223) · [Адаптер LMX: ui.lm2:14010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14010) · [hello_wchar_t.c:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinyfiledialogs%2Fhello_wchar_t.c&lang=ru#line-139) · [tinyfiledialogs.c:1986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-1986)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_e20e409a0e200ba2"></a>
## `tinyfd_saveFileDialog`

возвращает NULL при отмене

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aTitle` | `const: @char` | [in] Заголовок dialog; "tinyfd_query" запрашивает сведения о доступном dialog backend без показа dialog. |
| `aDefaultPathAndOrFile` | `const: @char` | [in] Начальные directory и/или filename в file dialog. Завершающий / задаёт только directory. |
| `aNumOfFilterPatterns` | `int` | [in] Число filename patterns в aFilterPatterns; 0 означает отсутствие заданных patterns. |
| `aFilterPatterns` | `const_char_ptr_const_ptr` | [in] Array filename patterns для фильтрации отображаемых файлов, например "*.png" и "*.jpg". |
| `aSingleFilterDescription` | `const: @char` | [in] Понятная пользователю подпись заданной группы filename patterns. |

**Тип результата LMX:** `@char`.

```c
char * tinyfd_saveFileDialog ( char const * aTitle , char const * aDefaultPathAndOrFile , int aNumOfFilterPatterns , char const * const * aFilterPatterns , char const * aSingleFilterDescription )
```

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

В Windows открывается системный диалог. В POSIX используются внешняя программа диалога или консоль. Лицензия примера — Zlib.

**Форма вызова [`tinyfd_saveFileDialog`](../ui.lm2#L13928):**

```lm2
ui\tinyfiledialogs\tinyfd_saveFileDialog(input_aTitle input_aDefaultPathAndOrFile input_aNumOfFilterPatterns input_aFilterPatterns input_aSingleFilterDescription)
```

**Реализация C — варианты исходников:** [tinyfiledialogs.c:3387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-3387) · [tinyfiledialogs.c:6672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-6672)

Источник: [tinyfiledialogs.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-152) · [Адаптер LMX: ui.lm2:13911](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13911) · [tinyfiledialogs.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-154) · [Адаптер LMX: ui.lm2:13911](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13911) · [hello.c:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinyfiledialogs%2Fhello.c&lang=ru#line-156) · [tinyfiledialogs.c:3387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-3387)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_29af67c2bc7f1e25"></a>
## `tinyfd_saveFileDialogW`

только для Windows — версия utf-16

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aTitle` | `const: @wchar_t` | [in] Заголовок dialog; "tinyfd_query" запрашивает сведения о доступном dialog backend без показа dialog. |
| `aDefaultPathAndOrFile` | `const: @wchar_t` | [in] Начальные directory и/или filename в file dialog. Завершающий / задаёт только directory. |
| `aNumOfFilterPatterns` | `int` | [in] Число filename patterns в aFilterPatterns; 0 означает отсутствие заданных patterns. |
| `aFilterPatterns` | `const_wchar_t_ptr_const_ptr` | [in] Array filename patterns для фильтрации отображаемых файлов, например "*.png" и "*.jpg". |
| `aSingleFilterDescription` | `const: @wchar_t` | [in] Понятная пользователю подпись заданной группы filename patterns. |

**Тип результата LMX:** `@wchar_t`.

```c
wchar_t * tinyfd_saveFileDialogW ( wchar_t const * aTitle , wchar_t const * aDefaultPathAndOrFile , int aNumOfFilterPatterns , wchar_t const * const * aFilterPatterns , wchar_t const * aSingleFilterDescription )
```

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

Пример использует системные диалоги Win32. Лицензия примера — Zlib.

**Форма вызова [`tinyfd_saveFileDialogW`](../ui.lm2#L14052):**

```lm2
ui\tinyfiledialogs\tinyfd_saveFileDialogW(input_aTitle input_aDefaultPathAndOrFile input_aNumOfFilterPatterns input_aFilterPatterns input_aSingleFilterDescription)
```

**Реализация C:** [tinyfiledialogs.c:1884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-1884)

Источник: [tinyfiledialogs.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-213) · [Адаптер LMX: ui.lm2:14035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14035) · [tinyfiledialogs.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-214) · [Адаптер LMX: ui.lm2:14035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-14035) · [hello_wchar_t.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinyfiledialogs%2Fhello_wchar_t.c&lang=ru#line-107) · [tinyfiledialogs.c:1884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-1884)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_b64f9f1d81d3e561"></a>
## `tinyfd_selectFolderDialog`

возвращает NULL при отмене

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aTitle` | `const: @char` | [in] Заголовок dialog; "tinyfd_query" запрашивает сведения о доступном dialog backend без показа dialog. |
| `aDefaultPath` | `const: @char` | [in] Начальная directory в dialog выбора folder. |

**Тип результата LMX:** `@char`.

```c
char * tinyfd_selectFolderDialog ( char const * aTitle , char const * aDefaultPath )
```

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

В Windows открывается системный диалог. В POSIX используются внешняя программа диалога или консоль. Лицензия примера — Zlib.

**Форма вызова [`tinyfd_selectFolderDialog`](../ui.lm2#L13768):**

```lm2
ui\tinyfiledialogs\tinyfd_selectFolderDialog(input_aTitle input_aDefaultPath)
```

**Реализация C — варианты исходников:** [tinyfiledialogs.c:3522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-3522) · [tinyfiledialogs.c:7736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-7736)

Источник: [tinyfiledialogs.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-170) · [Адаптер LMX: ui.lm2:13760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13760) · [tinyfiledialogs.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-172) · [Адаптер LMX: ui.lm2:13760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13760) · [hello.c:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinyfiledialogs%2Fhello.c&lang=ru#line-237) · [tinyfiledialogs.c:3522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-3522)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_36a58701e7a7ff56"></a>
## `tinyfd_selectFolderDialogW`

только для Windows — версия utf-16

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aTitle` | `const: @wchar_t` | [in] Заголовок dialog; "tinyfd_query" запрашивает сведения о доступном dialog backend без показа dialog. |
| `aDefaultPath` | `const: @wchar_t` | [in] Начальная directory в dialog выбора folder. |

**Тип результата LMX:** `@wchar_t`.

```c
wchar_t * tinyfd_selectFolderDialogW ( wchar_t const * aTitle , wchar_t const * aDefaultPath )
```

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

Пример использует системные диалоги Win32. Лицензия примера — Zlib.

**Форма вызова [`tinyfd_selectFolderDialogW`](../ui.lm2#L13827):**

```lm2
ui\tinyfiledialogs\tinyfd_selectFolderDialogW(input_aTitle input_aDefaultPath)
```

**Реализация C:** [tinyfiledialogs.c:2183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-2183)

Источник: [tinyfiledialogs.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-233) · [Адаптер LMX: ui.lm2:13819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13819) · [tinyfiledialogs.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-234) · [Адаптер LMX: ui.lm2:13819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13819) · [hello_wchar_t.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinyfiledialogs%2Fhello_wchar_t.c&lang=ru#line-177) · [tinyfiledialogs.c:2183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-2183)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_320c029b6afce95d"></a>
## `tinyfd_setGlobalInt`

возвращает -1 при ошибке

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aIntVariableName` | `const: @char` | [in] Имя global integer setting: "tinyfd_verbose", "tinyfd_silent", "tinyfd_allowCursesDialogs", "tinyfd_forceConsole" или, на Windows, "tinyfd_winUtf8". |
| `aValue` | `int` | [in] Новое integer значение для setting, указанного в aIntVariableName. |

**Тип результата LMX:** `int`.

```c
int tinyfd_setGlobalInt ( char const * aIntVariableName , int aValue )
```

**Нативный результат:** `int`.

**Форма вызова [`tinyfd_setGlobalInt`](../ui.lm2#L13967):**

```lm2
ui\tinyfiledialogs\tinyfd_setGlobalInt(input_aIntVariableName input_aValue)
```

<a id="worked-capi_320c029b6afce95d"></a>
**Пример на LMX · `tinyfd_setGlobalInt`**

Сверим ответ `tinyfd_setGlobalInt` с контрольным значением `expected` того же типа.

```lm2
int:
    observed := ui\tinyfiledialogs\tinyfd_setGlobalInt(aIntVariableName aValue)
    matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [tinyfiledialogs.c:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-513)

Источник: [tinyfiledialogs.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-93) · [Адаптер LMX: ui.lm2:13958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13958) · [tinyfiledialogs.c:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-513)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_9747372ede1a9e45"></a>
## `tinyfd_utf16to8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aUtf16string` | `const: @wchar_t` | [in] Исходная string с нулевым завершением в UTF-16 для преобразования в UTF-8. |

**Тип результата LMX:** `@char`.

```c
char * tinyfd_utf16to8 ( wchar_t const * aUtf16string )
```

**Нативный результат:** `char *`.

**Форма вызова [`tinyfd_utf16to8`](../ui.lm2#L13863):**

```lm2
ui\tinyfiledialogs\tinyfd_utf16to8(input_aUtf16string)
```

**Реализация C:** [tinyfiledialogs.c:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-712)

Источник: [tinyfiledialogs.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-84) · [Адаптер LMX: ui.lm2:13858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13858) · [tinyfiledialogs.c:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-712)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_fc4e34a691923208"></a>
## `tinyfd_utf16toMbcs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aUtf16string` | `const: @wchar_t` | [in] Исходная string с нулевым завершением в UTF-16 для преобразования в Windows MBCS. |

**Тип результата LMX:** `@char`.

```c
char * tinyfd_utf16toMbcs ( wchar_t const * aUtf16string )
```

**Нативный результат:** `char *`.

**Форма вызова [`tinyfd_utf16toMbcs`](../ui.lm2#L13868):**

```lm2
ui\tinyfiledialogs\tinyfd_utf16toMbcs(input_aUtf16string)
```

**Реализация C:** [tinyfiledialogs.c:686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-686)

Источник: [tinyfiledialogs.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-80) · [Адаптер LMX: ui.lm2:13858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13858) · [tinyfiledialogs.c:686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-686)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_a20e1a759424b96a"></a>
## `tinyfd_utf8to16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aUtf8string` | `const: @char` | [in] Исходная string с нулевым завершением в UTF-8 для преобразования в UTF-16. |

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

В Windows открывается системный диалог. В POSIX используются внешняя программа диалога или консоль. Лицензия примера — Zlib.

**Форма вызова [`tinyfd_utf8to16`](../ui.lm2#L13814):**

```lm2
ui\tinyfiledialogs\tinyfd_utf8to16(input_aUtf8string)
```

**Реализация C:** [tinyfiledialogs.c:662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-662)

Источник: [tinyfiledialogs.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-83) · [Адаптер LMX: ui.lm2:13809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13809) · [hello.c:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinyfiledialogs%2Fhello.c&lang=ru#line-176) · [tinyfiledialogs.c:662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-662)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_a2874539e7fd246d"></a>
## `tinyfd_utf8toMbcs`

Вот несколько function, которые помогут вам конвертировать UTF-16 UTF-8 MBSC

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aUtf8string` | `const: @char` | [in] Исходная string с нулевым завершением в UTF-8 для преобразования в Windows MBCS. |

**Тип результата LMX:** `@char`.

```c
char * tinyfd_utf8toMbcs ( char const * aUtf8string )
```

**Нативный результат:** `char *`.

**Форма вызова [`tinyfd_utf8toMbcs`](../ui.lm2#L13805):**

```lm2
ui\tinyfiledialogs\tinyfd_utf8toMbcs(input_aUtf8string)
```

**Реализация C:** [tinyfiledialogs.c:704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-704)

Источник: [tinyfiledialogs.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-78) · [Адаптер LMX: ui.lm2:13799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13799) · [tinyfiledialogs.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=ru#line-79) · [Адаптер LMX: ui.lm2:13799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-13799) · [tinyfiledialogs.c:704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=ru#line-704)

**По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: File dialog (англ.)](https://en.wikipedia.org/wiki/File_dialog) · [Википедия: Графический интерфейс пользователя](https://ru.wikipedia.org/wiki/%D0%93%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F) · [Репозиторий: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)
