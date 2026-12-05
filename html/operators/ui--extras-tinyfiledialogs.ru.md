# tinyfiledialogs

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)

Группа: `ui`.

<a id="library-extras-tinyfiledialogs"></a>
## tinyfiledialogs

Tiny File Dialogs предоставляет системные и консольные диалоги и небольшой API настроек. Пример выполняет запрос настройки без открытия диалога.

[Справка библиотеки](../../docs/core_catalog/bindings/extras_tinyfiledialogs.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/extras_tinyfiledialogs.lm3) · [Каталог операций](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx)

### Пример

Отклонение неизвестного ключа целочисленной настройки.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_extras_tinyfiledialogs\capi_5ac89950768b6cae(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `aIntVariableName` | NUL-terminated string "lmx\_unknown\_option"; it is not one of the recognized global names. |

В проверке примера ожидается: `-1`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/extras_tinyfiledialogs.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ui\tinyfd_beep`](../../third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L132) | `void tinyfd_beep ( void )` |
| [`ui\tinyfd_colorChooser`](../../third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L177) | `char * tinyfd_colorChooser ( char const * aTitle , char const * aDefaultHexRGB , unsigned char const aDefaultRGB [ 3 ] , unsigned char aoResultRGB [ 3 ] )` |
| [`ui\tinyfd_colorChooserW`](../../third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L240) | `wchar_t * tinyfd_colorChooserW ( wchar_t const * aTitle , wchar_t const * aDefaultHexRGB , unsigned char const aDefaultRGB [ 3 ] , unsigned char aoResultRGB [ 3 ] )` |
| [`ui\tinyfd_getGlobalChar`](../../third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L91) | 3 funtions for C# (you don't need this in C or C++) : `char const * tinyfd_getGlobalChar ( char const * aCharVariableName )` |
| [`ui\tinyfd_getGlobalInt`](../../third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L92) | `int tinyfd_getGlobalInt ( char const * aIntVariableName )` |
| [`ui\tinyfd_inputBox`](../../third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L148) | `char * tinyfd_inputBox ( char const * aTitle , char const * aMessage , char const * aDefaultInput )` |
| [`ui\tinyfd_inputBoxW`](../../third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L208) | `wchar_t * tinyfd_inputBoxW ( wchar_t const * aTitle , wchar_t const * aMessage , wchar_t const * aDefaultInput )` |
| [`ui\tinyfd_mbcsTo16`](../../third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L81) | `wchar_t * tinyfd_mbcsTo16 ( char const * aMbcsString )` |
| [`ui\tinyfd_mbcsTo8`](../../third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L82) | `char * tinyfd_mbcsTo8 ( char const * aMbcsString )` |
| [`ui\tinyfd_messageBox`](../../third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L140) | `int tinyfd_messageBox ( char const * aTitle , char const * aMessage , char const * aDialogType , char const * aIconType , int aDefaultButton )` |
| [`ui\tinyfd_messageBoxW`](../../third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L199) | `int tinyfd_messageBoxW ( wchar_t const * aTitle , wchar_t const * aMessage , wchar_t const * aDialogType , wchar_t const * aIconType , int aDefaultButton )` |
| [`ui\tinyfd_notifyPopup`](../../third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L134) | `int tinyfd_notifyPopup ( char const * aTitle , char const * aMessage , char const * aIconType )` |
| [`ui\tinyfd_notifyPopupW`](../../third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L193) | `int tinyfd_notifyPopupW ( wchar_t const * aTitle , wchar_t const * aMessage , wchar_t const * aIconType )` |
| [`ui\tinyfd_openFileDialog`](../../third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L162) | `char * tinyfd_openFileDialog ( char const * aTitle , char const * aDefaultPathAndOrFile , int aNumOfFilterPatterns , char const * const * aFilterPatterns , char const * aSingleFilterDescription , int aAllowMultipleSelects )` |
| [`ui\tinyfd_openFileDialogW`](../../third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L223) | `wchar_t * tinyfd_openFileDialogW ( wchar_t const * aTitle , wchar_t const * aDefaultPathAndOrFile , int aNumOfFilterPatterns , wchar_t const * const * aFilterPatterns , wchar_t const * aSingleFilterDescription , int aAllowMultipleSelects )` |
| [`ui\tinyfd_saveFileDialog`](../../third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L154) | `char * tinyfd_saveFileDialog ( char const * aTitle , char const * aDefaultPathAndOrFile , int aNumOfFilterPatterns , char const * const * aFilterPatterns , char const * aSingleFilterDescription )` |
| [`ui\tinyfd_saveFileDialogW`](../../third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L214) | `wchar_t * tinyfd_saveFileDialogW ( wchar_t const * aTitle , wchar_t const * aDefaultPathAndOrFile , int aNumOfFilterPatterns , wchar_t const * const * aFilterPatterns , wchar_t const * aSingleFilterDescription )` |
| [`ui\tinyfd_selectFolderDialog`](../../third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L172) | `char * tinyfd_selectFolderDialog ( char const * aTitle , char const * aDefaultPath )` |
| [`ui\tinyfd_selectFolderDialogW`](../../third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L234) | `wchar_t * tinyfd_selectFolderDialogW ( wchar_t const * aTitle , wchar_t const * aDefaultPath )` |
| [`ui\tinyfd_setGlobalInt`](../../third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L93) | `int tinyfd_setGlobalInt ( char const * aIntVariableName , int aValue )` |
| [`ui\tinyfd_utf16to8`](../../third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L84) | `char * tinyfd_utf16to8 ( wchar_t const * aUtf16string )` |
| [`ui\tinyfd_utf16toMbcs`](../../third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L80) | `char * tinyfd_utf16toMbcs ( wchar_t const * aUtf16string )` |
| [`ui\tinyfd_utf8to16`](../../third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L83) | `wchar_t * tinyfd_utf8to16 ( char const * aUtf8string )` |
| [`ui\tinyfd_utf8toMbcs`](../../third_party/lmx_c99_compact/vendor/tinyfiledialogs/tinyfiledialogs.h#L79) | `char * tinyfd_utf8toMbcs ( char const * aUtf8string )` |

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)
