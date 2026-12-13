# extras:tinyfiledialogs — method reference

Pinned source version: `3.22.2`. License: Zlib.

<a id="example"></a>
## LMX example · `tinyfd_getGlobalInt`

Query a dialog setting named `lmx_unknown_option`. Supply its name as a C string.

```lm2
UnknownOption:
    const: @char: name
    return: int
    run:
        int: option := ui\tinyfiledialogs\tinyfd_getGlobalInt(name)
        return: option = -1
```

The library returns −1 for the unknown name, which distinguishes it from a setting with value 0.

[`tinyfd_getGlobalInt`](#method-capi_5ac89950768b6cae)

## Practical examples

- [Temporarily select console dialog mode](#scenario-more_systems_tinyfd_console_settings)

## Function examples

[`tinyfd_getGlobalChar`](#worked-capi_2f500e747cc363d4) · [`tinyfd_setGlobalInt`](#worked-capi_320c029b6afce95d)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_b0dfe54c34813926"></a>
## `tinyfd_beep`

if you pass "tinyfd_query" as aTitle, the functions will not display the dialogs but will return 0 for console mode, 1 for graphic mode. tinyfd_response is then filled with the retain solution. possible values for tinyfd_response are (all lowercase) for graphic mode: windows_wchar windows applescript kdialog zenity zenity3 yad matedialog shellementary qarma shanty boxer python2-tkinter python3-tkinter python-dbus perl-dbus gxmessage gmessage xmessage xdialog gdialog dunst for console mode: dialog whiptail basicinput no_solution

### Arguments

No arguments.

```c
void tinyfd_beep ( void )
```

**Native result:** `void`.

**Upstream usage excerpt:**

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

The example uses Win32 system dialogs. Example license — Zlib.

**Call shape [`tinyfd_beep`](../ui.lm2#L14064):**

```lm2
ui\tinyfiledialogs\tinyfd_beep()
```

**C implementation — source variants:** [tinyfiledialogs.c:738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-738) · [tinyfiledialogs.c:4713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-4713)

Source: [tinyfiledialogs.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-120) · [LMX adapter: ui.lm2:14056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14056) · [tinyfiledialogs.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-132) · [LMX adapter: ui.lm2:14056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14056) · [hello_wchar_t.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinyfiledialogs%2Fhello_wchar_t.c&lang=en#line-76)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_e09d422fd0a1f36f"></a>
## `tinyfd_colorChooser`

returns NULL on cancel

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aTitle` | `const: @char` | [in] Dialog title; "tinyfd_query" requests information about the available dialog backend without displaying the dialog. |
| `aDefaultHexRGB` | `const: @char` | [in] Initial color as a hexadecimal RGB string such as "#FF0000"; when absent, aDefaultRGB supplies the initial color. |
| `aDefaultRGB` | `const: @[]uchar` | [in] Three initial color bytes in red, green, blue order, used when aDefaultHexRGB is absent. This array may also be used as aoResultRGB. |
| `aoResultRGB` | `@[]uchar` | [out] Output array of three bytes receiving the accepted color in red, green, blue order. |

**LMX result type:** `@char`.

```c
char * tinyfd_colorChooser ( char const * aTitle , char const * aDefaultHexRGB , unsigned char const aDefaultRGB [ 3 ] , unsigned char aoResultRGB [ 3 ] )
```

**Native result:** `char *`.

**Upstream usage excerpt:**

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

Windows uses system dialogs. POSIX uses an external dialog tool or the console. Example license — Zlib.

**Call shape [`tinyfd_colorChooser`](../ui.lm2#L13906):**

```lm2
ui\tinyfiledialogs\tinyfd_colorChooser(input_aTitle input_aDefaultHexRGB input_aDefaultRGB input_aoResultRGB)
```

**C implementation — source variants:** [tinyfiledialogs.c:3572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-3572) · [tinyfiledialogs.c:8063](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-8063)

Source: [tinyfiledialogs.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-175) · [LMX adapter: ui.lm2:13891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13891) · [tinyfiledialogs.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-177) · [LMX adapter: ui.lm2:13891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13891) · [hello.c:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinyfiledialogs%2Fhello.c&lang=en#line-253) · [tinyfiledialogs.c:3572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-3572)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_21a08e64e3f97f8b"></a>
## `tinyfd_colorChooserW`

windows only - utf-16 version

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aTitle` | `const: @wchar_t` | [in] Reserved dialog-title parameter; this Windows color dialog does not display it. "tinyfd_query" still requests backend information. |
| `aDefaultHexRGB` | `const: @wchar_t` | [in] Initial color as a hexadecimal RGB string such as "#FF0000"; when absent, aDefaultRGB supplies the initial color. |
| `aDefaultRGB` | `const: @[]uchar` | [in] Three initial color bytes in red, green, blue order, used when aDefaultHexRGB is absent. This array may also be used as aoResultRGB. |
| `aoResultRGB` | `@[]uchar` | [out] Output array of three bytes receiving the accepted color in red, green, blue order. |

**LMX result type:** `@wchar_t`.

```c
wchar_t * tinyfd_colorChooserW ( wchar_t const * aTitle , wchar_t const * aDefaultHexRGB , unsigned char const aDefaultRGB [ 3 ] , unsigned char aoResultRGB [ 3 ] )
```

**Native result:** `wchar_t *`.

**Upstream usage excerpt:**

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

The example uses Win32 system dialogs. Example license — Zlib.

**Call shape [`tinyfd_colorChooserW`](../ui.lm2#L13987):**

```lm2
ui\tinyfiledialogs\tinyfd_colorChooserW(input_aTitle input_aDefaultHexRGB input_aDefaultRGB input_aoResultRGB)
```

**C implementation:** [tinyfiledialogs.c:2234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-2234)

Source: [tinyfiledialogs.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-239) · [LMX adapter: ui.lm2:13972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13972) · [tinyfiledialogs.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-240) · [LMX adapter: ui.lm2:13972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13972) · [hello_wchar_t.c:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinyfiledialogs%2Fhello_wchar_t.c&lang=en#line-194) · [tinyfiledialogs.c:2234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-2234)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_2f500e747cc363d4"></a>
## `tinyfd_getGlobalChar`

********** 3 funtions for C# (you don't need this in C or C++) :

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aCharVariableName` | `const: @char` | [in] Name of the global string to read: "tinyfd_version", "tinyfd_needs", or "tinyfd_response". |

**LMX result type:** `const: @char`.

```c
char const * tinyfd_getGlobalChar ( char const * aCharVariableName )
```

**Native result:** `char const *`.

**Call shape [`tinyfd_getGlobalChar`](../ui.lm2#L13727):**

```lm2
ui\tinyfiledialogs\tinyfd_getGlobalChar(input_aCharVariableName)
```

<a id="worked-capi_2f500e747cc363d4"></a>
**LMX example · `tinyfd_getGlobalChar`**

Save the address returned by `tinyfd_getGlobalChar` and check it before accessing the data.

```lm2
const: @char: address := ui\tinyfiledialogs\tinyfd_getGlobalChar(aCharVariableName)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [tinyfiledialogs.c:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-488)

Source: [tinyfiledialogs.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-90) · [LMX adapter: ui.lm2:13720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13720) · [tinyfiledialogs.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-91) · [LMX adapter: ui.lm2:13720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13720) · [tinyfiledialogs.c:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-488)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_5ac89950768b6cae"></a>
## `tinyfd_getGlobalInt`

returns -1 on error

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aIntVariableName` | `const: @char` | [in] Name of the global integer setting: "tinyfd_verbose", "tinyfd_silent", "tinyfd_allowCursesDialogs", "tinyfd_forceConsole", or, on Windows, "tinyfd_winUtf8". |

**LMX result type:** `int`.

```c
int tinyfd_getGlobalInt ( char const * aIntVariableName )
```

**Native result:** `int`.

**Call shape [`tinyfd_getGlobalInt`](../ui.lm2#L13738):**

```lm2
ui\tinyfiledialogs\tinyfd_getGlobalInt(input_aIntVariableName)
```

**C implementation:** [tinyfiledialogs.c:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-498)

Source: [tinyfiledialogs.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-92) · [LMX adapter: ui.lm2:13731](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13731) · [tinyfiledialogs.c:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-498)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)

<a id="scenario-more_systems_tinyfd_console_settings"></a>
**Temporarily select console dialog mode**

Save tinyfd_forceConsole and enable console mode for a later dialog call. Access by name configures the library through its public functions.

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

Reading returns the selected value 1. An unknown setting is rejected with −1, and the original setting is restored.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tinyfd_console_settings.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tinyfd_console_settings.lm3&lang=en&ref=main#line-1)


<a id="method-capi_bcc1bd1be52c7ed5"></a>
## `tinyfd_inputBox`

0 for cancel/no , 1 for ok/yes , 2 for no in yesnocancel

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aTitle` | `const: @char` | [in] Dialog title; "tinyfd_query" requests information about the available dialog backend without displaying the dialog. |
| `aMessage` | `const: @char` | [in] Message or prompt text displayed to the user. |
| `aDefaultInput` | `const: @char` | [in] Initial input-field text. NULL selects a password field; an empty string selects an empty ordinary input field. |

**LMX result type:** `@char`.

```c
char * tinyfd_inputBox ( char const * aTitle , char const * aMessage , char const * aDefaultInput )
```

**Native result:** `char *`.

**Upstream usage excerpt:**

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

Windows uses system dialogs. POSIX uses an external dialog tool or the console. Example license — Zlib.

**Call shape [`tinyfd_inputBox`](../ui.lm2#L13782):**

```lm2
ui\tinyfiledialogs\tinyfd_inputBox(input_aTitle input_aMessage input_aDefaultInput)
```

**C implementation — source variants:** [tinyfiledialogs.c:3249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-3249) · [tinyfiledialogs.c:6074](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-6074)

Source: [tinyfiledialogs.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-146) · [LMX adapter: ui.lm2:13772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13772) · [tinyfiledialogs.h:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-148) · [LMX adapter: ui.lm2:13772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13772) · [hello.c:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinyfiledialogs%2Fhello.c&lang=en#line-114) · [tinyfiledialogs.c:3249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-3249)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_4353dd9aa618a7a4"></a>
## `tinyfd_inputBoxW`

windows only - utf-16 version

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aTitle` | `const: @wchar_t` | [in] Dialog title; "tinyfd_query" requests information about the available dialog backend without displaying the dialog. |
| `aMessage` | `const: @wchar_t` | [in] Message or prompt text displayed to the user. |
| `aDefaultInput` | `const: @wchar_t` | [in] Initial input-field text. NULL selects a password field; an empty string selects an empty ordinary input field. |

**LMX result type:** `@wchar_t`.

```c
wchar_t * tinyfd_inputBoxW ( wchar_t const * aTitle , wchar_t const * aMessage , wchar_t const * aDefaultInput )
```

**Native result:** `wchar_t *`.

**Upstream usage excerpt:**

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

The example uses Win32 system dialogs. Example license — Zlib.

**Call shape [`tinyfd_inputBoxW`](../ui.lm2#L13841):**

```lm2
ui\tinyfiledialogs\tinyfd_inputBoxW(input_aTitle input_aMessage input_aDefaultInput)
```

**C implementation:** [tinyfiledialogs.c:1734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-1734)

Source: [tinyfiledialogs.h:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-207) · [LMX adapter: ui.lm2:13831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13831) · [tinyfiledialogs.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-208) · [LMX adapter: ui.lm2:13831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13831) · [hello_wchar_t.c:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinyfiledialogs%2Fhello_wchar_t.c&lang=en#line-79) · [tinyfiledialogs.c:1734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-1734)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_20fbeff760ac15fe"></a>
## `tinyfd_mbcsTo16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aMbcsString` | `const: @char` | [in] Null-terminated source string in Windows MBCS to convert to UTF-16. |

**LMX result type:** `@wchar_t`.

```c
wchar_t * tinyfd_mbcsTo16 ( char const * aMbcsString )
```

**Native result:** `wchar_t *`.

**Call shape [`tinyfd_mbcsTo16`](../ui.lm2#L13756):**

```lm2
ui\tinyfiledialogs\tinyfd_mbcsTo16(input_aMbcsString)
```

**C implementation:** [tinyfiledialogs.c:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-644)

Source: [tinyfiledialogs.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-81) · [LMX adapter: ui.lm2:13751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13751) · [tinyfiledialogs.c:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-644)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_2c675eb71d39ace1"></a>
## `tinyfd_mbcsTo8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aMbcsString` | `const: @char` | [in] Null-terminated source string in Windows MBCS to convert to UTF-8. |

**LMX result type:** `@char`.

```c
char * tinyfd_mbcsTo8 ( char const * aMbcsString )
```

**Native result:** `char *`.

**Call shape [`tinyfd_mbcsTo8`](../ui.lm2#L13747):**

```lm2
ui\tinyfiledialogs\tinyfd_mbcsTo8(input_aMbcsString)
```

**C implementation:** [tinyfiledialogs.c:730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-730)

Source: [tinyfiledialogs.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-82) · [LMX adapter: ui.lm2:13742](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13742) · [tinyfiledialogs.c:730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-730)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_02ea26d88014973f"></a>
## `tinyfd_messageBox`

return has only meaning for tinyfd_query

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aTitle` | `const: @char` | [in] Dialog title; "tinyfd_query" requests information about the available dialog backend without displaying the dialog. |
| `aMessage` | `const: @char` | [in] Message or prompt text displayed to the user. |
| `aDialogType` | `const: @char` | [in] Button arrangement: "ok", "okcancel", "yesno", or "yesnocancel". |
| `aIconType` | `const: @char` | [in] Message icon: "info", "warning", "error", or "question". |
| `aDefaultButton` | `int` | [in] Initially selected button: 1 selects OK/Yes, 0 selects Cancel/No; in a yesnocancel dialog, 0 selects Cancel and 2 selects No. |

**LMX result type:** `int`.

```c
int tinyfd_messageBox ( char const * aTitle , char const * aMessage , char const * aDialogType , char const * aIconType , int aDefaultButton )
```

**Native result:** `int`.

**Upstream usage excerpt:**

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

Windows uses system dialogs. POSIX uses an external dialog tool or the console. Example license — Zlib.

**Call shape [`tinyfd_messageBox`](../ui.lm2#L13886):**

```lm2
ui\tinyfiledialogs\tinyfd_messageBox(input_aTitle input_aMessage input_aDialogType input_aIconType input_aDefaultButton)
```

**C implementation — source variants:** [tinyfiledialogs.c:3108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-3108) · [tinyfiledialogs.c:4784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-4784)

Source: [tinyfiledialogs.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-138) · [LMX adapter: ui.lm2:13873](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13873) · [tinyfiledialogs.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-140) · [LMX adapter: ui.lm2:13873](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13873) · [hello.c:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinyfiledialogs%2Fhello.c&lang=en#line-127) · [tinyfiledialogs.c:3108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-3108)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_f5ec86f33f5034dc"></a>
## `tinyfd_messageBoxW`

windows only - utf-16 version

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aTitle` | `const: @wchar_t` | [in] Dialog title; "tinyfd_query" requests information about the available dialog backend without displaying the dialog. |
| `aMessage` | `const: @wchar_t` | [in] Message or prompt text displayed to the user. |
| `aDialogType` | `const: @wchar_t` | [in] Button arrangement: "ok", "okcancel", "yesno", or "yesnocancel". |
| `aIconType` | `const: @wchar_t` | [in] Message icon: "info", "warning", "error", or "question". |
| `aDefaultButton` | `int` | [in] Initially selected button: 1 selects OK/Yes, 0 selects Cancel/No; in a yesnocancel dialog, 0 selects Cancel and 2 selects No. |

**LMX result type:** `int`.

```c
int tinyfd_messageBoxW ( wchar_t const * aTitle , wchar_t const * aMessage , wchar_t const * aDialogType , wchar_t const * aIconType , int aDefaultButton )
```

**Native result:** `int`.

**Upstream usage excerpt:**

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

The example uses Win32 system dialogs. Example license — Zlib.

**Call shape [`tinyfd_messageBoxW`](../ui.lm2#L14005):**

```lm2
ui\tinyfiledialogs\tinyfd_messageBoxW(input_aTitle input_aMessage input_aDialogType input_aIconType input_aDefaultButton)
```

**C implementation:** [tinyfiledialogs.c:1069](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-1069)

Source: [tinyfiledialogs.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-198) · [LMX adapter: ui.lm2:13992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13992) · [tinyfiledialogs.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-199) · [LMX adapter: ui.lm2:13992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13992) · [hello_wchar_t.c:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinyfiledialogs%2Fhello_wchar_t.c&lang=en#line-98) · [tinyfiledialogs.c:1069](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-1069)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_e012504a5eed87b3"></a>
## `tinyfd_notifyPopup`

"info" "warning" "error"

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aTitle` | `const: @char` | [in] Dialog title; "tinyfd_query" requests information about the available dialog backend without displaying the dialog. |
| `aMessage` | `const: @char` | [in] Message or prompt text displayed to the user. |
| `aIconType` | `const: @char` | [in] Notification icon: "info", "warning", or "error". |

**LMX result type:** `int`.

```c
int tinyfd_notifyPopup ( char const * aTitle , char const * aMessage , char const * aIconType )
```

**Native result:** `int`.

**Upstream usage excerpt:**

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

Windows uses system dialogs. POSIX uses an external dialog tool or the console. Example license — Zlib.

**Call shape [`tinyfd_notifyPopup`](../ui.lm2#L13795):**

```lm2
ui\tinyfiledialogs\tinyfd_notifyPopup(input_aTitle input_aMessage input_aIconType)
```

**C implementation — source variants:** [tinyfiledialogs.c:3229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-3229) · [tinyfiledialogs.c:5819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-5819)

Source: [tinyfiledialogs.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-134) · [LMX adapter: ui.lm2:13786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13786) · [hello.c:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinyfiledialogs%2Fhello.c&lang=en#line-129) · [tinyfiledialogs.c:3229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-3229)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_d760b37f9c1e3d0a"></a>
## `tinyfd_notifyPopupW`

windows only - utf-16 version

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aTitle` | `const: @wchar_t` | [in] Dialog title; "tinyfd_query" requests information about the available dialog backend without displaying the dialog. |
| `aMessage` | `const: @wchar_t` | [in] Message or prompt text displayed to the user. |
| `aIconType` | `const: @wchar_t` | [in] Notification icon: "info", "warning", or "error". |

**LMX result type:** `int`.

```c
int tinyfd_notifyPopupW ( wchar_t const * aTitle , wchar_t const * aMessage , wchar_t const * aIconType )
```

**Native result:** `int`.

**Upstream usage excerpt:**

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

The example uses Win32 system dialogs. Example license — Zlib.

**Call shape [`tinyfd_notifyPopupW`](../ui.lm2#L13854):**

```lm2
ui\tinyfiledialogs\tinyfd_notifyPopupW(input_aTitle input_aMessage input_aIconType)
```

**C implementation:** [tinyfiledialogs.c:1545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-1545)

Source: [tinyfiledialogs.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-192) · [LMX adapter: ui.lm2:13845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13845) · [tinyfiledialogs.h:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-193) · [LMX adapter: ui.lm2:13845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13845) · [hello_wchar_t.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinyfiledialogs%2Fhello_wchar_t.c&lang=en#line-100) · [tinyfiledialogs.c:1545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-1545)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_41c6386fe1198ce8"></a>
## `tinyfd_openFileDialog`

returns NULL on cancel

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aTitle` | `const: @char` | [in] Dialog title; "tinyfd_query" requests information about the available dialog backend without displaying the dialog. |
| `aDefaultPathAndOrFile` | `const: @char` | [in] Initial directory and/or filename shown in the file dialog. A trailing / specifies only a directory. |
| `aNumOfFilterPatterns` | `int` | [in] Number of filename patterns in aFilterPatterns; 0 means no supplied patterns. |
| `aFilterPatterns` | `const_char_ptr_const_ptr` | [in] Array of filename patterns used to filter the displayed files, for example "*.png" and "*.jpg". |
| `aSingleFilterDescription` | `const: @char` | [in] Human-readable label for the supplied group of filename patterns. |
| `aAllowMultipleSelects` | `int` | [in] Whether the user may select multiple files: 0 permits one file, 1 permits multiple files. Multiple returned paths are separated by \|. |

**LMX result type:** `@char`.

```c
char * tinyfd_openFileDialog ( char const * aTitle , char const * aDefaultPathAndOrFile , int aNumOfFilterPatterns , char const * const * aFilterPatterns , char const * aSingleFilterDescription , int aAllowMultipleSelects )
```

**Native result:** `char *`.

**Upstream usage excerpt:**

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

Windows uses system dialogs. POSIX uses an external dialog tool or the console. Example license — Zlib.

**Call shape [`tinyfd_openFileDialog`](../ui.lm2#L13953):**

```lm2
ui\tinyfiledialogs\tinyfd_openFileDialog(input_aTitle input_aDefaultPathAndOrFile input_aNumOfFilterPatterns input_aFilterPatterns input_aSingleFilterDescription input_aAllowMultipleSelects)
```

**C implementation — source variants:** [tinyfiledialogs.c:3457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-3457) · [tinyfiledialogs.c:7146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-7146)

Source: [tinyfiledialogs.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-160) · [LMX adapter: ui.lm2:13933](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13933) · [tinyfiledialogs.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-162) · [LMX adapter: ui.lm2:13933](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13933) · [hello.c:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinyfiledialogs%2Fhello.c&lang=en#line-194) · [tinyfiledialogs.c:3457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-3457)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_333133fe17df35b0"></a>
## `tinyfd_openFileDialogW`

windows only - utf-16 version

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aTitle` | `const: @wchar_t` | [in] Dialog title; "tinyfd_query" requests information about the available dialog backend without displaying the dialog. |
| `aDefaultPathAndOrFile` | `const: @wchar_t` | [in] Initial directory and/or filename shown in the file dialog. A trailing / specifies only a directory. |
| `aNumOfFilterPatterns` | `int` | [in] Number of filename patterns in aFilterPatterns; 0 means no supplied patterns. |
| `aFilterPatterns` | `const_wchar_t_ptr_const_ptr` | [in] Array of filename patterns used to filter the displayed files, for example "*.png" and "*.jpg". |
| `aSingleFilterDescription` | `const: @wchar_t` | [in] Human-readable label for the supplied group of filename patterns. |
| `aAllowMultipleSelects` | `int` | [in] Whether the user may select multiple files: 0 permits one file, 1 permits multiple files. Multiple returned paths are separated by \|. |

**LMX result type:** `@wchar_t`.

```c
wchar_t * tinyfd_openFileDialogW ( wchar_t const * aTitle , wchar_t const * aDefaultPathAndOrFile , int aNumOfFilterPatterns , wchar_t const * const * aFilterPatterns , wchar_t const * aSingleFilterDescription , int aAllowMultipleSelects )
```

**Native result:** `wchar_t *`.

**Upstream usage excerpt:**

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

The example uses Win32 system dialogs. Example license — Zlib.

**Call shape [`tinyfd_openFileDialogW`](../ui.lm2#L14030):**

```lm2
ui\tinyfiledialogs\tinyfd_openFileDialogW(input_aTitle input_aDefaultPathAndOrFile input_aNumOfFilterPatterns input_aFilterPatterns input_aSingleFilterDescription input_aAllowMultipleSelects)
```

**C implementation:** [tinyfiledialogs.c:1986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-1986)

Source: [tinyfiledialogs.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-222) · [LMX adapter: ui.lm2:14010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14010) · [tinyfiledialogs.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-223) · [LMX adapter: ui.lm2:14010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14010) · [hello_wchar_t.c:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinyfiledialogs%2Fhello_wchar_t.c&lang=en#line-139) · [tinyfiledialogs.c:1986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-1986)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_e20e409a0e200ba2"></a>
## `tinyfd_saveFileDialog`

returns NULL on cancel

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aTitle` | `const: @char` | [in] Dialog title; "tinyfd_query" requests information about the available dialog backend without displaying the dialog. |
| `aDefaultPathAndOrFile` | `const: @char` | [in] Initial directory and/or filename shown in the file dialog. A trailing / specifies only a directory. |
| `aNumOfFilterPatterns` | `int` | [in] Number of filename patterns in aFilterPatterns; 0 means no supplied patterns. |
| `aFilterPatterns` | `const_char_ptr_const_ptr` | [in] Array of filename patterns used to filter the displayed files, for example "*.png" and "*.jpg". |
| `aSingleFilterDescription` | `const: @char` | [in] Human-readable label for the supplied group of filename patterns. |

**LMX result type:** `@char`.

```c
char * tinyfd_saveFileDialog ( char const * aTitle , char const * aDefaultPathAndOrFile , int aNumOfFilterPatterns , char const * const * aFilterPatterns , char const * aSingleFilterDescription )
```

**Native result:** `char *`.

**Upstream usage excerpt:**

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

Windows uses system dialogs. POSIX uses an external dialog tool or the console. Example license — Zlib.

**Call shape [`tinyfd_saveFileDialog`](../ui.lm2#L13928):**

```lm2
ui\tinyfiledialogs\tinyfd_saveFileDialog(input_aTitle input_aDefaultPathAndOrFile input_aNumOfFilterPatterns input_aFilterPatterns input_aSingleFilterDescription)
```

**C implementation — source variants:** [tinyfiledialogs.c:3387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-3387) · [tinyfiledialogs.c:6672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-6672)

Source: [tinyfiledialogs.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-152) · [LMX adapter: ui.lm2:13911](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13911) · [tinyfiledialogs.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-154) · [LMX adapter: ui.lm2:13911](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13911) · [hello.c:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinyfiledialogs%2Fhello.c&lang=en#line-156) · [tinyfiledialogs.c:3387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-3387)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_29af67c2bc7f1e25"></a>
## `tinyfd_saveFileDialogW`

windows only - utf-16 version

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aTitle` | `const: @wchar_t` | [in] Dialog title; "tinyfd_query" requests information about the available dialog backend without displaying the dialog. |
| `aDefaultPathAndOrFile` | `const: @wchar_t` | [in] Initial directory and/or filename shown in the file dialog. A trailing / specifies only a directory. |
| `aNumOfFilterPatterns` | `int` | [in] Number of filename patterns in aFilterPatterns; 0 means no supplied patterns. |
| `aFilterPatterns` | `const_wchar_t_ptr_const_ptr` | [in] Array of filename patterns used to filter the displayed files, for example "*.png" and "*.jpg". |
| `aSingleFilterDescription` | `const: @wchar_t` | [in] Human-readable label for the supplied group of filename patterns. |

**LMX result type:** `@wchar_t`.

```c
wchar_t * tinyfd_saveFileDialogW ( wchar_t const * aTitle , wchar_t const * aDefaultPathAndOrFile , int aNumOfFilterPatterns , wchar_t const * const * aFilterPatterns , wchar_t const * aSingleFilterDescription )
```

**Native result:** `wchar_t *`.

**Upstream usage excerpt:**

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

The example uses Win32 system dialogs. Example license — Zlib.

**Call shape [`tinyfd_saveFileDialogW`](../ui.lm2#L14052):**

```lm2
ui\tinyfiledialogs\tinyfd_saveFileDialogW(input_aTitle input_aDefaultPathAndOrFile input_aNumOfFilterPatterns input_aFilterPatterns input_aSingleFilterDescription)
```

**C implementation:** [tinyfiledialogs.c:1884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-1884)

Source: [tinyfiledialogs.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-213) · [LMX adapter: ui.lm2:14035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14035) · [tinyfiledialogs.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-214) · [LMX adapter: ui.lm2:14035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14035) · [hello_wchar_t.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinyfiledialogs%2Fhello_wchar_t.c&lang=en#line-107) · [tinyfiledialogs.c:1884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-1884)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_b64f9f1d81d3e561"></a>
## `tinyfd_selectFolderDialog`

returns NULL on cancel

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aTitle` | `const: @char` | [in] Dialog title; "tinyfd_query" requests information about the available dialog backend without displaying the dialog. |
| `aDefaultPath` | `const: @char` | [in] Initial directory shown in the folder-selection dialog. |

**LMX result type:** `@char`.

```c
char * tinyfd_selectFolderDialog ( char const * aTitle , char const * aDefaultPath )
```

**Native result:** `char *`.

**Upstream usage excerpt:**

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

Windows uses system dialogs. POSIX uses an external dialog tool or the console. Example license — Zlib.

**Call shape [`tinyfd_selectFolderDialog`](../ui.lm2#L13768):**

```lm2
ui\tinyfiledialogs\tinyfd_selectFolderDialog(input_aTitle input_aDefaultPath)
```

**C implementation — source variants:** [tinyfiledialogs.c:3522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-3522) · [tinyfiledialogs.c:7736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-7736)

Source: [tinyfiledialogs.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-170) · [LMX adapter: ui.lm2:13760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13760) · [tinyfiledialogs.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-172) · [LMX adapter: ui.lm2:13760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13760) · [hello.c:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinyfiledialogs%2Fhello.c&lang=en#line-237) · [tinyfiledialogs.c:3522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-3522)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_36a58701e7a7ff56"></a>
## `tinyfd_selectFolderDialogW`

windows only - utf-16 version

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aTitle` | `const: @wchar_t` | [in] Dialog title; "tinyfd_query" requests information about the available dialog backend without displaying the dialog. |
| `aDefaultPath` | `const: @wchar_t` | [in] Initial directory shown in the folder-selection dialog. |

**LMX result type:** `@wchar_t`.

```c
wchar_t * tinyfd_selectFolderDialogW ( wchar_t const * aTitle , wchar_t const * aDefaultPath )
```

**Native result:** `wchar_t *`.

**Upstream usage excerpt:**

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

The example uses Win32 system dialogs. Example license — Zlib.

**Call shape [`tinyfd_selectFolderDialogW`](../ui.lm2#L13827):**

```lm2
ui\tinyfiledialogs\tinyfd_selectFolderDialogW(input_aTitle input_aDefaultPath)
```

**C implementation:** [tinyfiledialogs.c:2183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-2183)

Source: [tinyfiledialogs.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-233) · [LMX adapter: ui.lm2:13819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13819) · [tinyfiledialogs.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-234) · [LMX adapter: ui.lm2:13819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13819) · [hello_wchar_t.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinyfiledialogs%2Fhello_wchar_t.c&lang=en#line-177) · [tinyfiledialogs.c:2183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-2183)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_320c029b6afce95d"></a>
## `tinyfd_setGlobalInt`

returns -1 on error

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aIntVariableName` | `const: @char` | [in] Name of the global integer setting: "tinyfd_verbose", "tinyfd_silent", "tinyfd_allowCursesDialogs", "tinyfd_forceConsole", or, on Windows, "tinyfd_winUtf8". |
| `aValue` | `int` | [in] New integer value to store in the setting named by aIntVariableName. |

**LMX result type:** `int`.

```c
int tinyfd_setGlobalInt ( char const * aIntVariableName , int aValue )
```

**Native result:** `int`.

**Call shape [`tinyfd_setGlobalInt`](../ui.lm2#L13967):**

```lm2
ui\tinyfiledialogs\tinyfd_setGlobalInt(input_aIntVariableName input_aValue)
```

<a id="worked-capi_320c029b6afce95d"></a>
**LMX example · `tinyfd_setGlobalInt`**

Compare the result of `tinyfd_setGlobalInt` with a reference value `expected` of the same type.

```lm2
int:
    observed := ui\tinyfiledialogs\tinyfd_setGlobalInt(aIntVariableName aValue)
    matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [tinyfiledialogs.c:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-513)

Source: [tinyfiledialogs.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-93) · [LMX adapter: ui.lm2:13958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13958) · [tinyfiledialogs.c:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-513)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_9747372ede1a9e45"></a>
## `tinyfd_utf16to8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aUtf16string` | `const: @wchar_t` | [in] Null-terminated source string in UTF-16 to convert to UTF-8. |

**LMX result type:** `@char`.

```c
char * tinyfd_utf16to8 ( wchar_t const * aUtf16string )
```

**Native result:** `char *`.

**Call shape [`tinyfd_utf16to8`](../ui.lm2#L13863):**

```lm2
ui\tinyfiledialogs\tinyfd_utf16to8(input_aUtf16string)
```

**C implementation:** [tinyfiledialogs.c:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-712)

Source: [tinyfiledialogs.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-84) · [LMX adapter: ui.lm2:13858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13858) · [tinyfiledialogs.c:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-712)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_fc4e34a691923208"></a>
## `tinyfd_utf16toMbcs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aUtf16string` | `const: @wchar_t` | [in] Null-terminated source string in UTF-16 to convert to Windows MBCS. |

**LMX result type:** `@char`.

```c
char * tinyfd_utf16toMbcs ( wchar_t const * aUtf16string )
```

**Native result:** `char *`.

**Call shape [`tinyfd_utf16toMbcs`](../ui.lm2#L13868):**

```lm2
ui\tinyfiledialogs\tinyfd_utf16toMbcs(input_aUtf16string)
```

**C implementation:** [tinyfiledialogs.c:686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-686)

Source: [tinyfiledialogs.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-80) · [LMX adapter: ui.lm2:13858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13858) · [tinyfiledialogs.c:686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-686)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_a20e1a759424b96a"></a>
## `tinyfd_utf8to16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aUtf8string` | `const: @char` | [in] Null-terminated source string in UTF-8 to convert to UTF-16. |

**LMX result type:** `@wchar_t`.

```c
wchar_t * tinyfd_utf8to16 ( char const * aUtf8string )
```

**Native result:** `wchar_t *`.

**Upstream usage excerpt:**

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

Windows uses system dialogs. POSIX uses an external dialog tool or the console. Example license — Zlib.

**Call shape [`tinyfd_utf8to16`](../ui.lm2#L13814):**

```lm2
ui\tinyfiledialogs\tinyfd_utf8to16(input_aUtf8string)
```

**C implementation:** [tinyfiledialogs.c:662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-662)

Source: [tinyfiledialogs.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-83) · [LMX adapter: ui.lm2:13809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13809) · [hello.c:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinyfiledialogs%2Fhello.c&lang=en#line-176) · [tinyfiledialogs.c:662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-662)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)


<a id="method-capi_a2874539e7fd246d"></a>
## `tinyfd_utf8toMbcs`

Here are some functions to help you convert between UTF-16 UTF-8 MBSC

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aUtf8string` | `const: @char` | [in] Null-terminated source string in UTF-8 to convert to Windows MBCS. |

**LMX result type:** `@char`.

```c
char * tinyfd_utf8toMbcs ( char const * aUtf8string )
```

**Native result:** `char *`.

**Call shape [`tinyfd_utf8toMbcs`](../ui.lm2#L13805):**

```lm2
ui\tinyfiledialogs\tinyfd_utf8toMbcs(input_aUtf8string)
```

**C implementation:** [tinyfiledialogs.c:704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-704)

Source: [tinyfiledialogs.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-78) · [LMX adapter: ui.lm2:13799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13799) · [tinyfiledialogs.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.h&lang=en#line-79) · [LMX adapter: ui.lm2:13799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-13799) · [tinyfiledialogs.c:704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyfiledialogs%2Ftinyfiledialogs.c&lang=en#line-704)

**Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: File dialog](https://en.wikipedia.org/wiki/File_dialog) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: tinyfiledialogs](https://sourceforge.net/p/tinyfiledialogs/code/ci/5a93c0931fd3d298f9e045ce1d4cd37fa1ed8b2f/tree/)
