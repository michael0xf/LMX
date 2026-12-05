# SDL3

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)

Группа: `ui`.

<a id="library-platform-extra-sdl3"></a>
## SDL3

Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки.

[Справка библиотеки](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) · [Каталог операций](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `SDL3/SDL_assert.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ui\SDL_GetAssertionHandler`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_assert.h#L650) | Get the current assertion handler. `extern SDL_DECLSPEC SDL_AssertionHandler SDLCALL SDL_GetAssertionHandler ( void * * puserdata )` |
| [`ui\SDL_GetAssertionReport`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_assert.h#L684) | Get a list of all assertion failures. `extern SDL_DECLSPEC const SDL_AssertData * SDLCALL SDL_GetAssertionReport ( void )` |
| [`ui\SDL_GetDefaultAssertionHandler`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_assert.h#L625) | `extern SDL_DECLSPEC SDL_AssertionHandler SDLCALL SDL_GetDefaultAssertionHandler ( void )` |
| [`ui\SDL_ReportAssertion`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_assert.h#L363) | Never call this directly. `extern SDL_DECLSPEC SDL_AssertState SDLCALL SDL_ReportAssertion ( SDL_AssertData * data , const char * func , const char * file , int line ) SDL_ANALYZER_NORETURN` |
| [`ui\SDL_ResetAssertionReport`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_assert.h#L702) | Clear the list of all assertion failures. `extern SDL_DECLSPEC void SDLCALL SDL_ResetAssertionReport ( void )` |
| [`ui\SDL_SetAssertionHandler`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_assert.h#L604) | Set an application-defined assertion handler. `extern SDL_DECLSPEC void SDLCALL SDL_SetAssertionHandler ( SDL_AssertionHandler handler , void * userdata )` |

#### `SDL3/SDL_clipboard.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ui\SDL_ClearClipboardData`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L269) | Clear the clipboard data. `extern SDL_DECLSPEC bool SDLCALL SDL_ClearClipboardData ( void )` |
| [`ui\SDL_GetClipboardData`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L290) | Get the data from the clipboard for a given mime type. `extern SDL_DECLSPEC void * SDLCALL SDL_GetClipboardData ( const char * mime_type , size_t * size )` |
| [`ui\SDL_GetClipboardMimeTypes`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L323) | Retrieve the list of mime types available in the clipboard. `extern SDL_DECLSPEC char * * SDLCALL SDL_GetClipboardMimeTypes ( size_t * num_mime_types )` |
| [`ui\SDL_GetClipboardText`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L123) | Get UTF-8 text from the clipboard. `extern SDL_DECLSPEC char * SDLCALL SDL_GetClipboardText ( void )` |
| [`ui\SDL_GetPrimarySelectionText`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L172) | Get UTF-8 text from the primary selection. `extern SDL_DECLSPEC char * SDLCALL SDL_GetPrimarySelectionText ( void )` |
| [`ui\SDL_HasClipboardData`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L306) | Query whether there is data in the clipboard for the provided mime type. `extern SDL_DECLSPEC bool SDLCALL SDL_HasClipboardData ( const char * mime_type )` |
| [`ui\SDL_HasClipboardText`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L137) | Query whether the clipboard exists and contains a non-empty text string. `extern SDL_DECLSPEC bool SDLCALL SDL_HasClipboardText ( void )` |
| [`ui\SDL_HasPrimarySelectionText`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L187) | Query whether the primary selection exists and contains a non-empty text string. `extern SDL_DECLSPEC bool SDLCALL SDL_HasPrimarySelectionText ( void )` |
| [`ui\SDL_SetClipboardData`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L255) | Offer clipboard data to the OS. `extern SDL_DECLSPEC bool SDLCALL SDL_SetClipboardData ( SDL_ClipboardDataCallback callback , SDL_ClipboardCleanupCallback cleanup , void * userdata , const char * const * mime_types , size_t num_mime_types )` |
| [`ui\SDL_SetClipboardText`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L104) | Put UTF-8 text into the clipboard. `extern SDL_DECLSPEC bool SDLCALL SDL_SetClipboardText ( const char * text )` |
| [`ui\SDL_SetPrimarySelectionText`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_clipboard.h#L153) | Put UTF-8 text into the primary selection. `extern SDL_DECLSPEC bool SDLCALL SDL_SetPrimarySelectionText ( const char * text )` |

#### `SDL3/SDL_dialog.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ui\SDL_ShowFileDialogWithProperties`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_dialog.h#L326) | Create and launch a file dialog with the specified properties. `extern SDL_DECLSPEC void SDLCALL SDL_ShowFileDialogWithProperties ( SDL_FileDialogType type , SDL_DialogFileCallback callback , void * userdata , SDL_PropertiesID props )` |
| [`ui\SDL_ShowOpenFileDialog`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_dialog.h#L166) | `extern SDL_DECLSPEC void SDLCALL SDL_ShowOpenFileDialog ( SDL_DialogFileCallback callback , void * userdata , SDL_Window * window , const SDL_DialogFileFilter * filters , int nfilters , const char * default_location , bool allow_many )` |
| [`ui\SDL_ShowOpenFolderDialog`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_dialog.h#L260) | `extern SDL_DECLSPEC void SDLCALL SDL_ShowOpenFolderDialog ( SDL_DialogFileCallback callback , void * userdata , SDL_Window * window , const char * default_location , bool allow_many )` |
| [`ui\SDL_ShowSaveFileDialog`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_dialog.h#L215) | `extern SDL_DECLSPEC void SDLCALL SDL_ShowSaveFileDialog ( SDL_DialogFileCallback callback , void * userdata , SDL_Window * window , const SDL_DialogFileFilter * filters , int nfilters , const char * default_location )` |

#### `SDL3/SDL_messagebox.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ui\SDL_ShowMessageBox`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_messagebox.h#L177) | Create a modal message box. `extern SDL_DECLSPEC bool SDLCALL SDL_ShowMessageBox ( const SDL_MessageBoxData * messageboxdata , int * buttonid )` |
| [`ui\SDL_ShowSimpleMessageBox`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_messagebox.h#L221) | Display a simple modal message box. `extern SDL_DECLSPEC bool SDLCALL SDL_ShowSimpleMessageBox ( SDL_MessageBoxFlags flags , const char * title , const char * message , SDL_Window * window )` |

#### `SDL3/SDL_misc.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ui\SDL_OpenURL`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_misc.h#L72) | Open a URL/URI in the browser or other appropriate external application. `extern SDL_DECLSPEC bool SDLCALL SDL_OpenURL ( const char * url )` |

#### `SDL3/SDL_platform.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ui\SDL_GetPlatform`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_platform.h#L58) | Get the name of the platform. `extern SDL_DECLSPEC const char * SDLCALL SDL_GetPlatform ( void )` |

#### `SDL3/SDL_tray.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ui\SDL_ClickTrayEntry`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L453) | Simulate a click on a tray entry. `extern SDL_DECLSPEC void SDLCALL SDL_ClickTrayEntry ( SDL_TrayEntry * entry )` |
| [`ui\SDL_CreateTray`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L121) | Create an icon to be placed in the operating system's tray, or equivalent. `extern SDL_DECLSPEC SDL_Tray * SDLCALL SDL_CreateTray ( SDL_Surface * icon , const char * tooltip )` |
| [`ui\SDL_CreateTrayMenu`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L175) | Create a menu for a system tray. `extern SDL_DECLSPEC SDL_TrayMenu * SDLCALL SDL_CreateTrayMenu ( SDL_Tray * tray )` |
| [`ui\SDL_CreateTraySubmenu`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L199) | Create a submenu for a system tray entry. `extern SDL_DECLSPEC SDL_TrayMenu * SDLCALL SDL_CreateTraySubmenu ( SDL_TrayEntry * entry )` |
| [`ui\SDL_DestroyTray`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L469) | Destroys a tray object. `extern SDL_DECLSPEC void SDLCALL SDL_DestroyTray ( SDL_Tray * tray )` |
| [`ui\SDL_GetTrayEntries`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L267) | `extern SDL_DECLSPEC const SDL_TrayEntry * * SDLCALL SDL_GetTrayEntries ( SDL_TrayMenu * menu , int * count )` |
| [`ui\SDL_GetTrayEntryChecked`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L389) | Gets whether or not an entry is checked. `extern SDL_DECLSPEC bool SDLCALL SDL_GetTrayEntryChecked ( SDL_TrayEntry * entry )` |
| [`ui\SDL_GetTrayEntryEnabled`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L423) | Gets whether or not an entry is enabled. `extern SDL_DECLSPEC bool SDLCALL SDL_GetTrayEntryEnabled ( SDL_TrayEntry * entry )` |
| [`ui\SDL_GetTrayEntryLabel`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L351) | Gets the label of an entry. `extern SDL_DECLSPEC const char * SDLCALL SDL_GetTrayEntryLabel ( SDL_TrayEntry * entry )` |
| [`ui\SDL_GetTrayEntryParent`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L484) | Gets the menu containing a certain tray entry. `extern SDL_DECLSPEC SDL_TrayMenu * SDLCALL SDL_GetTrayEntryParent ( SDL_TrayEntry * entry )` |
| [`ui\SDL_GetTrayMenu`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L223) | Gets a previously created tray menu. `extern SDL_DECLSPEC SDL_TrayMenu * SDLCALL SDL_GetTrayMenu ( SDL_Tray * tray )` |
| [`ui\SDL_GetTrayMenuParentEntry`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L504) | Gets the entry for which the menu is a submenu, if the current menu is a submenu. `extern SDL_DECLSPEC SDL_TrayEntry * SDLCALL SDL_GetTrayMenuParentEntry ( SDL_TrayMenu * menu )` |
| [`ui\SDL_GetTrayMenuParentTray`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L524) | Gets the tray for which this menu is the first-level menu, if the current menu isn't a submenu. `extern SDL_DECLSPEC SDL_Tray * SDLCALL SDL_GetTrayMenuParentTray ( SDL_TrayMenu * menu )` |
| [`ui\SDL_GetTraySubmenu`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L247) | Gets a previously created tray entry submenu. `extern SDL_DECLSPEC SDL_TrayMenu * SDLCALL SDL_GetTraySubmenu ( SDL_TrayEntry * entry )` |
| [`ui\SDL_InsertTrayEntryAt`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L310) | Insert a tray entry at a given position. `extern SDL_DECLSPEC SDL_TrayEntry * SDLCALL SDL_InsertTrayEntryAt ( SDL_TrayMenu * menu , int pos , const char * label , SDL_TrayEntryFlags flags )` |
| [`ui\SDL_RemoveTrayEntry`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L282) | Removes a tray entry. `extern SDL_DECLSPEC void SDLCALL SDL_RemoveTrayEntry ( SDL_TrayEntry * entry )` |
| [`ui\SDL_SetTrayEntryCallback`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L441) | Sets a callback to be invoked when the entry is selected. `extern SDL_DECLSPEC void SDLCALL SDL_SetTrayEntryCallback ( SDL_TrayEntry * entry , SDL_TrayCallback callback , void * userdata )` |
| [`ui\SDL_SetTrayEntryChecked`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L370) | Sets whether or not an entry is checked. `extern SDL_DECLSPEC void SDLCALL SDL_SetTrayEntryChecked ( SDL_TrayEntry * entry , bool checked )` |
| [`ui\SDL_SetTrayEntryEnabled`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L406) | Sets whether or not an entry is enabled. `extern SDL_DECLSPEC void SDLCALL SDL_SetTrayEntryEnabled ( SDL_TrayEntry * entry , bool enabled )` |
| [`ui\SDL_SetTrayEntryLabel`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L332) | Sets the label of an entry. `extern SDL_DECLSPEC void SDLCALL SDL_SetTrayEntryLabel ( SDL_TrayEntry * entry , const char * label )` |
| [`ui\SDL_SetTrayIcon`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L136) | Updates the system tray icon's icon. `extern SDL_DECLSPEC void SDLCALL SDL_SetTrayIcon ( SDL_Tray * tray , SDL_Surface * icon )` |
| [`ui\SDL_SetTrayTooltip`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L151) | Updates the system tray icon's tooltip. `extern SDL_DECLSPEC void SDLCALL SDL_SetTrayTooltip ( SDL_Tray * tray , const char * tooltip )` |
| [`ui\SDL_UpdateTrays`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_tray.h#L536) | `extern SDL_DECLSPEC void SDLCALL SDL_UpdateTrays ( void )` |

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)
