# extras:tinyfiledialogs — method reference

Pinned source version: `3.22.2`. License: Zlib.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_b0dfe54c34813926"></a>
## `tinyfd_beep`

### Arguments

No arguments.

```c
void tinyfd_beep ( void )
```

if you pass "tinyfd_query" as aTitle, the functions will not display the dialogs but will return 0 for console mode, 1 for graphic mode. tinyfd_response is then filled with the retain solution. possible values for tinyfd_response are (all lowercase) for graphic mode: windows_wchar windows applescript kdialog zenity zenity3 yad matedialog shellementary qarma shanty boxer python2-tkinter python3-tkinter python-dbus perl-dbus gxmessage gmessage xmessage xdialog gdialog dunst for console mode: dialog whiptail basicinput no_solution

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Zlib. Execution: NOT_RUN. Source prerequisites: Win32 system dialogs.

**Call shape [`tinyfd_beep`](../ui.lm2#L12145):**

```lm2
ui\tinyfiledialogs\tinyfd_beep()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [tinyfiledialogs.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L120) · [tinyfiledialogs.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L132) · [hello_wchar_t.c:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello_wchar_t.c#L76)


<a id="method-capi_e09d422fd0a1f36f"></a>
## `tinyfd_colorChooser`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aTitle` | `c.lmx_extras_tinyfiledialogs_char_const_6c240ac963` | [in] Dialog title; "tinyfd_query" requests information about the available dialog backend without displaying the dialog. |
| `aDefaultHexRGB` | `c.lmx_extras_tinyfiledialogs_char_const_6c240ac963` | [in] Initial color as a hexadecimal RGB string such as "#FF0000"; when absent, aDefaultRGB supplies the initial color. |
| `aDefaultRGB` | `c.lmx_extras_tinyfiledialogs_unsigned_char_readonly_3_d24c71477d` | [in] Three initial color bytes in red, green, blue order, used when aDefaultHexRGB is absent. This array may also be used as aoResultRGB. |
| `aoResultRGB` | `c.lmx_extras_tinyfiledialogs_unsigned_char_3_fa1e07b7b1` | [out] Output array of three bytes receiving the accepted color in red, green, blue order. |

```c
char * tinyfd_colorChooser ( char const * aTitle , char const * aDefaultHexRGB , unsigned char const aDefaultRGB [ 3 ] , unsigned char aoResultRGB [ 3 ] )
```

returns NULL on cancel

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Zlib. Execution: NOT_RUN. Source prerequisites: Windows system dialogs либо внешние POSIX dialog tools/console fallback.

**Call shape [`tinyfd_colorChooser`](../ui.lm2#L12044):**

```lm2
ui\tinyfiledialogs\tinyfd_colorChooser(input_aTitle input_aDefaultHexRGB input_aDefaultRGB input_aoResultRGB)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tinyfiledialogs.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L175) · [tinyfiledialogs.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L177) · [hello.c:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello.c#L253) · [tinyfiledialogs.c:3572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L3572)


<a id="method-capi_21a08e64e3f97f8b"></a>
## `tinyfd_colorChooserW`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aTitle` | `c.lmx_extras_tinyfiledialogs_wchar_t_const_8f3d6ce1ee` | [in] Reserved dialog-title parameter; this Windows color dialog does not display it. "tinyfd_query" still requests backend information. |
| `aDefaultHexRGB` | `c.lmx_extras_tinyfiledialogs_wchar_t_const_8f3d6ce1ee` | [in] Initial color as a hexadecimal RGB string such as "#FF0000"; when absent, aDefaultRGB supplies the initial color. |
| `aDefaultRGB` | `c.lmx_extras_tinyfiledialogs_unsigned_char_readonly_3_d24c71477d` | [in] Three initial color bytes in red, green, blue order, used when aDefaultHexRGB is absent. This array may also be used as aoResultRGB. |
| `aoResultRGB` | `c.lmx_extras_tinyfiledialogs_unsigned_char_3_fa1e07b7b1` | [out] Output array of three bytes receiving the accepted color in red, green, blue order. |

```c
wchar_t * tinyfd_colorChooserW ( wchar_t const * aTitle , wchar_t const * aDefaultHexRGB , unsigned char const aDefaultRGB [ 3 ] , unsigned char aoResultRGB [ 3 ] )
```

windows only - utf-16 version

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Zlib. Execution: NOT_RUN. Source prerequisites: Win32 system dialogs.

**Call shape [`tinyfd_colorChooserW`](../ui.lm2#L12133):**

```lm2
ui\tinyfiledialogs\tinyfd_colorChooserW(input_aTitle input_aDefaultHexRGB input_aDefaultRGB input_aoResultRGB)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tinyfiledialogs.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L239) · [tinyfiledialogs.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L240) · [hello_wchar_t.c:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello_wchar_t.c#L194) · [tinyfiledialogs.c:2234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L2234)


<a id="method-capi_2f500e747cc363d4"></a>
## `tinyfd_getGlobalChar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aCharVariableName` | `c.lmx_extras_tinyfiledialogs_char_const_6c240ac963` | [in] Name of the global string to read: "tinyfd_version", "tinyfd_needs", or "tinyfd_response". |

```c
char const * tinyfd_getGlobalChar ( char const * aCharVariableName )
```

********** 3 funtions for C# (you don't need this in C or C++) :

**Native result:** `char const *`.

**Call shape [`tinyfd_getGlobalChar`](../ui.lm2#L11826):**

```lm2
ui\tinyfiledialogs\tinyfd_getGlobalChar(input_aCharVariableName)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tinyfiledialogs.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L90) · [tinyfiledialogs.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L91) · [tinyfiledialogs.c:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L488)


<a id="method-capi_5ac89950768b6cae"></a>
## `tinyfd_getGlobalInt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aIntVariableName` | `c.lmx_extras_tinyfiledialogs_char_const_6c240ac963` | [in] Name of the global integer setting: "tinyfd_verbose", "tinyfd_silent", "tinyfd_allowCursesDialogs", "tinyfd_forceConsole", or, on Windows, "tinyfd_winUtf8". |

```c
int tinyfd_getGlobalInt ( char const * aIntVariableName )
```

returns -1 on error

**Native result:** `int`.

**Call shape [`tinyfd_getGlobalInt`](../ui.lm2#L11836):**

```lm2
ui\tinyfiledialogs\tinyfd_getGlobalInt(input_aIntVariableName)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tinyfiledialogs.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L92) · [tinyfiledialogs.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L92) · [tinyfiledialogs.c:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L498)


<a id="method-capi_bcc1bd1be52c7ed5"></a>
## `tinyfd_inputBox`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aTitle` | `c.lmx_extras_tinyfiledialogs_char_const_6c240ac963` | [in] Dialog title; "tinyfd_query" requests information about the available dialog backend without displaying the dialog. |
| `aMessage` | `c.lmx_extras_tinyfiledialogs_char_const_6c240ac963` | [in] Message or prompt text displayed to the user. |
| `aDefaultInput` | `c.lmx_extras_tinyfiledialogs_char_const_6c240ac963` | [in] Initial input-field text. NULL selects a password field; an empty string selects an empty ordinary input field. |

```c
char * tinyfd_inputBox ( char const * aTitle , char const * aMessage , char const * aDefaultInput )
```

0 for cancel/no , 1 for ok/yes , 2 for no in yesnocancel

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Zlib. Execution: NOT_RUN. Source prerequisites: Windows system dialogs либо внешние POSIX dialog tools/console fallback.

**Call shape [`tinyfd_inputBox`](../ui.lm2#L11880):**

```lm2
ui\tinyfiledialogs\tinyfd_inputBox(input_aTitle input_aMessage input_aDefaultInput)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tinyfiledialogs.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L146) · [tinyfiledialogs.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L148) · [hello.c:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello.c#L114) · [tinyfiledialogs.c:3249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L3249)


<a id="method-capi_4353dd9aa618a7a4"></a>
## `tinyfd_inputBoxW`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aTitle` | `c.lmx_extras_tinyfiledialogs_wchar_t_const_8f3d6ce1ee` | [in] Dialog title; "tinyfd_query" requests information about the available dialog backend without displaying the dialog. |
| `aMessage` | `c.lmx_extras_tinyfiledialogs_wchar_t_const_8f3d6ce1ee` | [in] Message or prompt text displayed to the user. |
| `aDefaultInput` | `c.lmx_extras_tinyfiledialogs_wchar_t_const_8f3d6ce1ee` | [in] Initial input-field text. NULL selects a password field; an empty string selects an empty ordinary input field. |

```c
wchar_t * tinyfd_inputBoxW ( wchar_t const * aTitle , wchar_t const * aMessage , wchar_t const * aDefaultInput )
```

windows only - utf-16 version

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Zlib. Execution: NOT_RUN. Source prerequisites: Win32 system dialogs.

**Call shape [`tinyfd_inputBoxW`](../ui.lm2#L11940):**

```lm2
ui\tinyfiledialogs\tinyfd_inputBoxW(input_aTitle input_aMessage input_aDefaultInput)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tinyfiledialogs.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L207) · [tinyfiledialogs.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L208) · [hello_wchar_t.c:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello_wchar_t.c#L79) · [tinyfiledialogs.c:1734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L1734)


<a id="method-capi_20fbeff760ac15fe"></a>
## `tinyfd_mbcsTo16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aMbcsString` | `c.lmx_extras_tinyfiledialogs_char_const_6c240ac963` | [in] Null-terminated source string in Windows MBCS to convert to UTF-16. |

```c
wchar_t * tinyfd_mbcsTo16 ( char const * aMbcsString )
```

**Native result:** `wchar_t *`.

**Call shape [`tinyfd_mbcsTo16`](../ui.lm2#L11845):**

```lm2
ui\tinyfiledialogs\tinyfd_mbcsTo16(input_aMbcsString)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tinyfiledialogs.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L81) · [tinyfiledialogs.c:644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L644)


<a id="method-capi_2c675eb71d39ace1"></a>
## `tinyfd_mbcsTo8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aMbcsString` | `c.lmx_extras_tinyfiledialogs_char_const_6c240ac963` | [in] Null-terminated source string in Windows MBCS to convert to UTF-8. |

```c
char * tinyfd_mbcsTo8 ( char const * aMbcsString )
```

**Native result:** `char *`.

**Call shape [`tinyfd_mbcsTo8`](../ui.lm2#L11854):**

```lm2
ui\tinyfiledialogs\tinyfd_mbcsTo8(input_aMbcsString)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tinyfiledialogs.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L82) · [tinyfiledialogs.c:730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L730)


<a id="method-capi_02ea26d88014973f"></a>
## `tinyfd_messageBox`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aTitle` | `c.lmx_extras_tinyfiledialogs_char_const_6c240ac963` | [in] Dialog title; "tinyfd_query" requests information about the available dialog backend without displaying the dialog. |
| `aMessage` | `c.lmx_extras_tinyfiledialogs_char_const_6c240ac963` | [in] Message or prompt text displayed to the user. |
| `aDialogType` | `c.lmx_extras_tinyfiledialogs_char_const_6c240ac963` | [in] Button arrangement: "ok", "okcancel", "yesno", or "yesnocancel". |
| `aIconType` | `c.lmx_extras_tinyfiledialogs_char_const_6c240ac963` | [in] Message icon: "info", "warning", "error", or "question". |
| `aDefaultButton` | `int` | [in] Initially selected button: 1 selects OK/Yes, 0 selects Cancel/No; in a yesnocancel dialog, 0 selects Cancel and 2 selects No. |

```c
int tinyfd_messageBox ( char const * aTitle , char const * aMessage , char const * aDialogType , char const * aIconType , int aDefaultButton )
```

return has only meaning for tinyfd_query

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Zlib. Execution: NOT_RUN. Source prerequisites: Windows system dialogs либо внешние POSIX dialog tools/console fallback.

**Call shape [`tinyfd_messageBox`](../ui.lm2#L12006):**

```lm2
ui\tinyfiledialogs\tinyfd_messageBox(input_aTitle input_aMessage input_aDialogType input_aIconType input_aDefaultButton)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tinyfiledialogs.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L138) · [tinyfiledialogs.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L140) · [hello.c:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello.c#L127) · [tinyfiledialogs.c:3108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L3108)


<a id="method-capi_f5ec86f33f5034dc"></a>
## `tinyfd_messageBoxW`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aTitle` | `c.lmx_extras_tinyfiledialogs_wchar_t_const_8f3d6ce1ee` | [in] Dialog title; "tinyfd_query" requests information about the available dialog backend without displaying the dialog. |
| `aMessage` | `c.lmx_extras_tinyfiledialogs_wchar_t_const_8f3d6ce1ee` | [in] Message or prompt text displayed to the user. |
| `aDialogType` | `c.lmx_extras_tinyfiledialogs_wchar_t_const_8f3d6ce1ee` | [in] Button arrangement: "ok", "okcancel", "yesno", or "yesnocancel". |
| `aIconType` | `c.lmx_extras_tinyfiledialogs_wchar_t_const_8f3d6ce1ee` | [in] Message icon: "info", "warning", "error", or "question". |
| `aDefaultButton` | `int` | [in] Initially selected button: 1 selects OK/Yes, 0 selects Cancel/No; in a yesnocancel dialog, 0 selects Cancel and 2 selects No. |

```c
int tinyfd_messageBoxW ( wchar_t const * aTitle , wchar_t const * aMessage , wchar_t const * aDialogType , wchar_t const * aIconType , int aDefaultButton )
```

windows only - utf-16 version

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Zlib. Execution: NOT_RUN. Source prerequisites: Win32 system dialogs.

**Call shape [`tinyfd_messageBoxW`](../ui.lm2#L12076):**

```lm2
ui\tinyfiledialogs\tinyfd_messageBoxW(input_aTitle input_aMessage input_aDialogType input_aIconType input_aDefaultButton)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tinyfiledialogs.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L198) · [tinyfiledialogs.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L199) · [hello_wchar_t.c:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello_wchar_t.c#L98) · [tinyfiledialogs.c:1069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L1069)


<a id="method-capi_e012504a5eed87b3"></a>
## `tinyfd_notifyPopup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aTitle` | `c.lmx_extras_tinyfiledialogs_char_const_6c240ac963` | [in] Dialog title; "tinyfd_query" requests information about the available dialog backend without displaying the dialog. |
| `aMessage` | `c.lmx_extras_tinyfiledialogs_char_const_6c240ac963` | [in] Message or prompt text displayed to the user. |
| `aIconType` | `c.lmx_extras_tinyfiledialogs_char_const_6c240ac963` | [in] Notification icon: "info", "warning", or "error". |

```c
int tinyfd_notifyPopup ( char const * aTitle , char const * aMessage , char const * aIconType )
```

"info" "warning" "error"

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Zlib. Execution: NOT_RUN. Source prerequisites: Windows system dialogs либо внешние POSIX dialog tools/console fallback.

**Call shape [`tinyfd_notifyPopup`](../ui.lm2#L11894):**

```lm2
ui\tinyfiledialogs\tinyfd_notifyPopup(input_aTitle input_aMessage input_aIconType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tinyfiledialogs.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L134) · [tinyfiledialogs.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L134) · [hello.c:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello.c#L129) · [tinyfiledialogs.c:3229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L3229)


<a id="method-capi_d760b37f9c1e3d0a"></a>
## `tinyfd_notifyPopupW`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aTitle` | `c.lmx_extras_tinyfiledialogs_wchar_t_const_8f3d6ce1ee` | [in] Dialog title; "tinyfd_query" requests information about the available dialog backend without displaying the dialog. |
| `aMessage` | `c.lmx_extras_tinyfiledialogs_wchar_t_const_8f3d6ce1ee` | [in] Message or prompt text displayed to the user. |
| `aIconType` | `c.lmx_extras_tinyfiledialogs_wchar_t_const_8f3d6ce1ee` | [in] Notification icon: "info", "warning", or "error". |

```c
int tinyfd_notifyPopupW ( wchar_t const * aTitle , wchar_t const * aMessage , wchar_t const * aIconType )
```

windows only - utf-16 version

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Zlib. Execution: NOT_RUN. Source prerequisites: Win32 system dialogs.

**Call shape [`tinyfd_notifyPopupW`](../ui.lm2#L11954):**

```lm2
ui\tinyfiledialogs\tinyfd_notifyPopupW(input_aTitle input_aMessage input_aIconType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tinyfiledialogs.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L192) · [tinyfiledialogs.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L193) · [hello_wchar_t.c:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello_wchar_t.c#L100) · [tinyfiledialogs.c:1545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L1545)


<a id="method-capi_41c6386fe1198ce8"></a>
## `tinyfd_openFileDialog`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aTitle` | `c.lmx_extras_tinyfiledialogs_char_const_6c240ac963` | [in] Dialog title; "tinyfd_query" requests information about the available dialog backend without displaying the dialog. |
| `aDefaultPathAndOrFile` | `c.lmx_extras_tinyfiledialogs_char_const_6c240ac963` | [in] Initial directory and/or filename shown in the file dialog. A trailing / specifies only a directory. |
| `aNumOfFilterPatterns` | `int` | [in] Number of filename patterns in aFilterPatterns; 0 means no supplied patterns. |
| `aFilterPatterns` | `c.lmx_extras_tinyfiledialogs_char_readonly_const_65b8f0a84a` | [in] Array of filename patterns used to filter the displayed files, for example "*.png" and "*.jpg". |
| `aSingleFilterDescription` | `c.lmx_extras_tinyfiledialogs_char_const_6c240ac963` | [in] Human-readable label for the supplied group of filename patterns. |
| `aAllowMultipleSelects` | `int` | [in] Whether the user may select multiple files: 0 permits one file, 1 permits multiple files. Multiple returned paths are separated by \|. |

```c
char * tinyfd_openFileDialog ( char const * aTitle , char const * aDefaultPathAndOrFile , int aNumOfFilterPatterns , char const * const * aFilterPatterns , char const * aSingleFilterDescription , int aAllowMultipleSelects )
```

returns NULL on cancel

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Zlib. Execution: NOT_RUN. Source prerequisites: Windows system dialogs либо внешние POSIX dialog tools/console fallback.

**Call shape [`tinyfd_openFileDialog`](../ui.lm2#L12027):**

```lm2
ui\tinyfiledialogs\tinyfd_openFileDialog(input_aTitle input_aDefaultPathAndOrFile input_aNumOfFilterPatterns input_aFilterPatterns input_aSingleFilterDescription input_aAllowMultipleSelects)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tinyfiledialogs.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L160) · [tinyfiledialogs.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L162) · [hello.c:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello.c#L194) · [tinyfiledialogs.c:3457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L3457)


<a id="method-capi_333133fe17df35b0"></a>
## `tinyfd_openFileDialogW`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aTitle` | `c.lmx_extras_tinyfiledialogs_wchar_t_const_8f3d6ce1ee` | [in] Dialog title; "tinyfd_query" requests information about the available dialog backend without displaying the dialog. |
| `aDefaultPathAndOrFile` | `c.lmx_extras_tinyfiledialogs_wchar_t_const_8f3d6ce1ee` | [in] Initial directory and/or filename shown in the file dialog. A trailing / specifies only a directory. |
| `aNumOfFilterPatterns` | `int` | [in] Number of filename patterns in aFilterPatterns; 0 means no supplied patterns. |
| `aFilterPatterns` | `c.lmx_extras_tinyfiledialogs_wchar_t_readonly_const_e6ed2b7c8a` | [in] Array of filename patterns used to filter the displayed files, for example "*.png" and "*.jpg". |
| `aSingleFilterDescription` | `c.lmx_extras_tinyfiledialogs_wchar_t_const_8f3d6ce1ee` | [in] Human-readable label for the supplied group of filename patterns. |
| `aAllowMultipleSelects` | `int` | [in] Whether the user may select multiple files: 0 permits one file, 1 permits multiple files. Multiple returned paths are separated by \|. |

```c
wchar_t * tinyfd_openFileDialogW ( wchar_t const * aTitle , wchar_t const * aDefaultPathAndOrFile , int aNumOfFilterPatterns , wchar_t const * const * aFilterPatterns , wchar_t const * aSingleFilterDescription , int aAllowMultipleSelects )
```

windows only - utf-16 version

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Zlib. Execution: NOT_RUN. Source prerequisites: Win32 system dialogs.

**Call shape [`tinyfd_openFileDialogW`](../ui.lm2#L12116):**

```lm2
ui\tinyfiledialogs\tinyfd_openFileDialogW(input_aTitle input_aDefaultPathAndOrFile input_aNumOfFilterPatterns input_aFilterPatterns input_aSingleFilterDescription input_aAllowMultipleSelects)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tinyfiledialogs.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L222) · [tinyfiledialogs.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L223) · [hello_wchar_t.c:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello_wchar_t.c#L139) · [tinyfiledialogs.c:1986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L1986)


<a id="method-capi_e20e409a0e200ba2"></a>
## `tinyfd_saveFileDialog`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aTitle` | `c.lmx_extras_tinyfiledialogs_char_const_6c240ac963` | [in] Dialog title; "tinyfd_query" requests information about the available dialog backend without displaying the dialog. |
| `aDefaultPathAndOrFile` | `c.lmx_extras_tinyfiledialogs_char_const_6c240ac963` | [in] Initial directory and/or filename shown in the file dialog. A trailing / specifies only a directory. |
| `aNumOfFilterPatterns` | `int` | [in] Number of filename patterns in aFilterPatterns; 0 means no supplied patterns. |
| `aFilterPatterns` | `c.lmx_extras_tinyfiledialogs_char_readonly_const_65b8f0a84a` | [in] Array of filename patterns used to filter the displayed files, for example "*.png" and "*.jpg". |
| `aSingleFilterDescription` | `c.lmx_extras_tinyfiledialogs_char_const_6c240ac963` | [in] Human-readable label for the supplied group of filename patterns. |

```c
char * tinyfd_saveFileDialog ( char const * aTitle , char const * aDefaultPathAndOrFile , int aNumOfFilterPatterns , char const * const * aFilterPatterns , char const * aSingleFilterDescription )
```

returns NULL on cancel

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Zlib. Execution: NOT_RUN. Source prerequisites: Windows system dialogs либо внешние POSIX dialog tools/console fallback.

**Call shape [`tinyfd_saveFileDialog`](../ui.lm2#L11987):**

```lm2
ui\tinyfiledialogs\tinyfd_saveFileDialog(input_aTitle input_aDefaultPathAndOrFile input_aNumOfFilterPatterns input_aFilterPatterns input_aSingleFilterDescription)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tinyfiledialogs.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L152) · [tinyfiledialogs.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L154) · [hello.c:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello.c#L156) · [tinyfiledialogs.c:3387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L3387)


<a id="method-capi_29af67c2bc7f1e25"></a>
## `tinyfd_saveFileDialogW`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aTitle` | `c.lmx_extras_tinyfiledialogs_wchar_t_const_8f3d6ce1ee` | [in] Dialog title; "tinyfd_query" requests information about the available dialog backend without displaying the dialog. |
| `aDefaultPathAndOrFile` | `c.lmx_extras_tinyfiledialogs_wchar_t_const_8f3d6ce1ee` | [in] Initial directory and/or filename shown in the file dialog. A trailing / specifies only a directory. |
| `aNumOfFilterPatterns` | `int` | [in] Number of filename patterns in aFilterPatterns; 0 means no supplied patterns. |
| `aFilterPatterns` | `c.lmx_extras_tinyfiledialogs_wchar_t_readonly_const_e6ed2b7c8a` | [in] Array of filename patterns used to filter the displayed files, for example "*.png" and "*.jpg". |
| `aSingleFilterDescription` | `c.lmx_extras_tinyfiledialogs_wchar_t_const_8f3d6ce1ee` | [in] Human-readable label for the supplied group of filename patterns. |

```c
wchar_t * tinyfd_saveFileDialogW ( wchar_t const * aTitle , wchar_t const * aDefaultPathAndOrFile , int aNumOfFilterPatterns , wchar_t const * const * aFilterPatterns , wchar_t const * aSingleFilterDescription )
```

windows only - utf-16 version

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Zlib. Execution: NOT_RUN. Source prerequisites: Win32 system dialogs.

**Call shape [`tinyfd_saveFileDialogW`](../ui.lm2#L12095):**

```lm2
ui\tinyfiledialogs\tinyfd_saveFileDialogW(input_aTitle input_aDefaultPathAndOrFile input_aNumOfFilterPatterns input_aFilterPatterns input_aSingleFilterDescription)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tinyfiledialogs.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L213) · [tinyfiledialogs.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L214) · [hello_wchar_t.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello_wchar_t.c#L107) · [tinyfiledialogs.c:1884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L1884)


<a id="method-capi_b64f9f1d81d3e561"></a>
## `tinyfd_selectFolderDialog`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aTitle` | `c.lmx_extras_tinyfiledialogs_char_const_6c240ac963` | [in] Dialog title; "tinyfd_query" requests information about the available dialog backend without displaying the dialog. |
| `aDefaultPath` | `c.lmx_extras_tinyfiledialogs_char_const_6c240ac963` | [in] Initial directory shown in the folder-selection dialog. |

```c
char * tinyfd_selectFolderDialog ( char const * aTitle , char const * aDefaultPath )
```

returns NULL on cancel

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Zlib. Execution: NOT_RUN. Source prerequisites: Windows system dialogs либо внешние POSIX dialog tools/console fallback.

**Call shape [`tinyfd_selectFolderDialog`](../ui.lm2#L11866):**

```lm2
ui\tinyfiledialogs\tinyfd_selectFolderDialog(input_aTitle input_aDefaultPath)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tinyfiledialogs.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L170) · [tinyfiledialogs.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L172) · [hello.c:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello.c#L237) · [tinyfiledialogs.c:3522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L3522)


<a id="method-capi_36a58701e7a7ff56"></a>
## `tinyfd_selectFolderDialogW`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aTitle` | `c.lmx_extras_tinyfiledialogs_wchar_t_const_8f3d6ce1ee` | [in] Dialog title; "tinyfd_query" requests information about the available dialog backend without displaying the dialog. |
| `aDefaultPath` | `c.lmx_extras_tinyfiledialogs_wchar_t_const_8f3d6ce1ee` | [in] Initial directory shown in the folder-selection dialog. |

```c
wchar_t * tinyfd_selectFolderDialogW ( wchar_t const * aTitle , wchar_t const * aDefaultPath )
```

windows only - utf-16 version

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Zlib. Execution: NOT_RUN. Source prerequisites: Win32 system dialogs.

**Call shape [`tinyfd_selectFolderDialogW`](../ui.lm2#L11926):**

```lm2
ui\tinyfiledialogs\tinyfd_selectFolderDialogW(input_aTitle input_aDefaultPath)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tinyfiledialogs.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L233) · [tinyfiledialogs.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L234) · [hello_wchar_t.c:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello_wchar_t.c#L177) · [tinyfiledialogs.c:2183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L2183)


<a id="method-capi_320c029b6afce95d"></a>
## `tinyfd_setGlobalInt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aIntVariableName` | `c.lmx_extras_tinyfiledialogs_char_const_6c240ac963` | [in] Name of the global integer setting: "tinyfd_verbose", "tinyfd_silent", "tinyfd_allowCursesDialogs", "tinyfd_forceConsole", or, on Windows, "tinyfd_winUtf8". |
| `aValue` | `int` | [in] New integer value to store in the setting named by aIntVariableName. |

```c
int tinyfd_setGlobalInt ( char const * aIntVariableName , int aValue )
```

returns -1 on error

**Native result:** `int`.

**Call shape [`tinyfd_setGlobalInt`](../ui.lm2#L12057):**

```lm2
ui\tinyfiledialogs\tinyfd_setGlobalInt(input_aIntVariableName input_aValue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tinyfiledialogs.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L93) · [tinyfiledialogs.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L93) · [tinyfiledialogs.c:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L513)


<a id="method-capi_9747372ede1a9e45"></a>
## `tinyfd_utf16to8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aUtf16string` | `c.lmx_extras_tinyfiledialogs_wchar_t_const_8f3d6ce1ee` | [in] Null-terminated source string in UTF-16 to convert to UTF-8. |

```c
char * tinyfd_utf16to8 ( wchar_t const * aUtf16string )
```

**Native result:** `char *`.

**Call shape [`tinyfd_utf16to8`](../ui.lm2#L11963):**

```lm2
ui\tinyfiledialogs\tinyfd_utf16to8(input_aUtf16string)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tinyfiledialogs.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L84) · [tinyfiledialogs.c:712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L712)


<a id="method-capi_fc4e34a691923208"></a>
## `tinyfd_utf16toMbcs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aUtf16string` | `c.lmx_extras_tinyfiledialogs_wchar_t_const_8f3d6ce1ee` | [in] Null-terminated source string in UTF-16 to convert to Windows MBCS. |

```c
char * tinyfd_utf16toMbcs ( wchar_t const * aUtf16string )
```

**Native result:** `char *`.

**Call shape [`tinyfd_utf16toMbcs`](../ui.lm2#L11968):**

```lm2
ui\tinyfiledialogs\tinyfd_utf16toMbcs(input_aUtf16string)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tinyfiledialogs.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L80) · [tinyfiledialogs.c:686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L686)


<a id="method-capi_a20e1a759424b96a"></a>
## `tinyfd_utf8to16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aUtf8string` | `c.lmx_extras_tinyfiledialogs_char_const_6c240ac963` | [in] Null-terminated source string in UTF-8 to convert to UTF-16. |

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Zlib. Execution: NOT_RUN. Source prerequisites: Windows system dialogs либо внешние POSIX dialog tools/console fallback.

**Call shape [`tinyfd_utf8to16`](../ui.lm2#L11903):**

```lm2
ui\tinyfiledialogs\tinyfd_utf8to16(input_aUtf8string)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tinyfiledialogs.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L83) · [hello.c:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinyfiledialogs/hello.c#L176) · [tinyfiledialogs.c:662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L662)


<a id="method-capi_a2874539e7fd246d"></a>
## `tinyfd_utf8toMbcs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aUtf8string` | `c.lmx_extras_tinyfiledialogs_char_const_6c240ac963` | [in] Null-terminated source string in UTF-8 to convert to Windows MBCS. |

```c
char * tinyfd_utf8toMbcs ( char const * aUtf8string )
```

Here are some functions to help you convert between UTF-16 UTF-8 MBSC

**Native result:** `char *`.

**Call shape [`tinyfd_utf8toMbcs`](../ui.lm2#L11913):**

```lm2
ui\tinyfiledialogs\tinyfd_utf8toMbcs(input_aUtf8string)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tinyfiledialogs.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L78) · [tinyfiledialogs.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L79) · [tinyfiledialogs.c:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.c#L704)
