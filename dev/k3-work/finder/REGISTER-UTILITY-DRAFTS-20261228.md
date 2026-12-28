# REGISTER-UTILITY-DRAFTS-20261228 (finder, для fable_pc; только чтение; дословно)

Вопрос автора (28 декабря): «зеркально надо сделать утилиту регистрации в ядро из исходников — тут уже компиляция, но желательно без пересборки ядра». Ниже — что написано о добавлении отдельно скомпилированного кода к готовому ядру. Пункты 1–4 присылаются по частям; это часть пункта 3 и 4 (пункты 1–2 — в следующих письмах).

## Пункт 3. docs/DECISIONS.md — два режима старта и загрузчик

- `docs/DECISIONS.md:469` — якорь `kernel-start-has-two-modes`; заголовок: «У бинарника с ядром два режима старта: весь граф ядра или ничего; промежуточного нет».
- `docs/DECISIONS.md:472` (**Правило.**): «Ничего» — программа, которая стартует по своему тексту: местная ультракомпактная сборка разработчика.
- `docs/DECISIONS.md:478` — якорь `published-compact-build-has-the-loader`; заголовок: «Два варианта для каждой платформы — полный LMX Commander и встраиваемый LMX с загрузчиком».
- `docs/DECISIONS.md:481` (**Правило.**, первые 590 знаков): «Для каждой платформы выпускаются два варианта. В полный LMX Commander встроены все модули LMX, включая загрузчик. Компиляторы Си и Python в поставку не входят. Нужные версии устанавливаются загрузчиком отдельно. Встраиваемый LMX даёт те же возможности языка и получает модули по мере надобности. Во встраиваемой сборке загрузчик доступен вызывающей программе. В нём есть всё необходимое для получения и проверки модулей, включая встроенный libcurl. Загрузчик один для библиотек C, модулей LMX, готовых программ, компиляторов и Python. Список берётся с GitHub, с зеркала GitLab или из местной копии. Только при наличии…» (продолжение в файле строки 481; дальше не переписывал).
- `docs/DECISIONS.md:495` (**Правило.**, якорь `graph-is-data-not-code`): «Граф — данные, а не код: порождённый вывод, растущий вместе с графом, для каждой программы не делается» — «Единственное законное применение кода, строящего граф, — пункты об инструменте и о старте ядра».

## Пункт 4. Ядро (lmx-dev/kernel-3/kernel) и seed/linux/lmx.c

- Загрузка отдельного кода в ядре: `lmx-dev/kernel-3/kernel/walk.lm2:7787` (комментарий, первые 100 знаков): «a pointer to a Structure of the program, a signature among them (`f :@S c.dlsym(…)`): the thunk knows no such TYPE, it takes the call's value as a bare pointer». Это `c.dlsym(…)` внутри LMX-программы (вызов C-функции через имя), не загрузчик ядра.
- dlopen / LoadLibrary / dlsym / GetProcAddress в `*.lm2` ядра, кроме этого комментария, по grep не найдено. В `seed/linux/lmx.c` по grep тех же слов — не найдено (полный список совпадений ищите по имени функции, grep по `dlopen`/`LoadLibrary` дал пусто).
- `packages:` в программах и тестах: строки приёмки `tools/lmx_dev/acceptance_cases.tsv:264` — `catch_break … 0 packages: sljit; throws, throw and catch without values`; заголовок файла acceptance_cases.tsv: «Two folders: a case of tests/ … (built by `packages: test`…)» (строки 1–5).
- Где читается: `tools/lmx_dev/acceptance_by_tool_wsl.sh:139` — `case "${5:-}" in "packages: "*";"*) LMX_CASE_PACKAGES=${5#packages: }; …`; `tools/lmx_dev/prepare_case.sh:18–19` (комментарий): «PACKAGES: a case of the table whose note begins `packages: NAME;` names them in LMX_CASE_PACKAGES; each is a folder of LMX_PACKAGES (else <kernel-3>/../libraries). Its modules (*.lm2, not its tests/) are copied beside the components».
- В самих `.lm2` тестах `packages:` стоит в комментариях шапки, например `lmx-dev/kernel-3/tests/bigint_integers.lm2:1` («(packages: number)»), `bigint_signs.lm2:1`. Это метка для инструмента, в ядро не читается.

Что не делалось: правок, прогонов.

## Пятый пункт (первым в прежнем поиске): lmx-dev/libraries/install и compact/ — загрузчик библиотек

### 1. compact/SDK.md — оглавление и разделы с module.attach

Оглавление (заголовки):
- SDK.md:1 `# Embedded LMX`
- :12 `## Sending a message`
- :52 `## Several actors in C`
- :60 `## A C host`
- :86 `## Python`
- :105 `## Explicit native modules (ABI 1 compatibility)`
- :119 `## Module loader`

Дословно, раздел `## Explicit native modules` (строки 105–117):
> The header `lmx_module.h` describes the initial fixed integer profile.
> To load a trusted local library into the calling process, pass its
> absolute path as `lmx_text` to `module.attach` and set the boolean option
> `consent`. A method returned by `lmx_bind` retains the module until
> `lmx_release`. Call `module.detach` on the owner once all its methods
> have been released. A live method gives `LMX_BUSY`. Unavailable
> operations give `LMX_UNAVAILABLE`.

Дословно, раздел `## Module loader` (строки 119–…):
> The library includes the full LMX graph. Call `lmx_loader_check()` to
> verify the built-in list, or `lmx_loader_apply("about", NULL, NULL, NULL, 0, 0)`
> to print the license. Both functions return zero on success.
> To preview the local list call `lmx_loader_apply("list", NULL, NULL, NULL, 0, 0)`.

### 2. compact/lmx_loader.h — объявления

- :18 `LI_API int lmx_loader_check(void);` — комментарий над ним: `/* Use one call at a time. Strings are NUL-terminated UTF-8, valid until return. Diagnostics use the host's stdout/stderr. Zero means success. */` (строки 14–16).
- :24–25 `LI_API int lmx_loader_apply(const char *action, const char *name, const char *version, const char *folder, int online, int consent);` — комментарий (строки 20–23): `/* "about" writes the complete MIT license to stdout. Pass NULL for all strings after action, 0 for online and consent. "list" takes NULL for name and version. "add" and "remove" require both. folder is optional. Only online && consent permits a network request. No installed code runs in this call. */`

Типов и других функций (`lmx_bind`, `lmx_release`, `module.attach`) в этом файле нет. Макрос `LI_API` (строки 8–13) — экспорт.

### 3. compact/LOADER.md — оглавление и виды пакета

- Заголовков в LOADER.md один: `:1 # LMX Loader`. Разделов нет.
- Виды (`lmx`, `c99`, `tool`, `app`) в LOADER.md не описаны; упоминается только `app` — install/README.md:24: «В списке у готовой программы стоит вид `app`. Установка и запуск выполняются разными командами.»
- Проверка вида в install.lm2:125: `if: c.strcmp(r\kind "lmx") && c.strcmp(r\kind "c99") && c.strcmp(r\kind "tool") && c.strcmp(r\kind "app")` → 0. Значений `lmx`, `c99`, `tool` в документах не расшифровано — «в документах нет».

### 4. Где реализован module.attach / lmx_bind (grep по lmx-dev/ и docs/com.mtk.map, без .md)

- `lmx-dev/libraries/api/operations.inc:50` — `static int api_attach(lmx_ctx *c, lmx_val *source, lmx_val *options, lmx_val **out)`: проверка `consent` (строки 51–53 → `LMX_DENIED`), источник — текст пути (54–56).
- `lmx-dev/libraries/api/operations.inc:92` — `else if (!strcmp(op, "module.attach")) rc = api_attach(c, input, options, &result);`; `:93` — `module.detach` → `api_detach`.
- `lmx-dev/libraries/api/operations.inc:101` — `lmx_val *LMX_CALL lmx_bind(lmx_val *owner, const char *name)`.
- Загрузка библиотеки: `lmx-dev/libraries/api/operations.inc:28` — `LoadLibraryExW(wide, NULL, LOAD_LIBRARY_SEARCH_DLL_LOAD_DIR | LOAD_LIBRARY_SEARCH_SYSTEM32)` (Windows); `:35` — `dlopen(path, RTLD_NOW | RTLD_LOCAL)` (POSIX); оба берут символ `lmx_module_v1` (`GetProcAddress` / `dlsym`) и проверяют `abi`, `entries`, `count ≤ 65536` (строки 37–40 → `LMX_FORMAT`).
- Python-обёртка: `lmx-dev/libraries/api/python/lmx/_api.py:421` — `return self._context._own(self._lib.lmx_bind(self._ptr, _name(name)`; `_abi.py:101` — `"lmx_bind": (Val, Val, _S)`.
- Тест: `lmx-dev/libraries/api/tests/test_module.py:14` — `context.do("module.attach", self.module, {"consent": False` …
- Пути `docs/com.mtk.map` по grep без .md: совпадений нет.

Соединение строк машинного кода с узлами графа в этих местах не прочитано (api_load описывает только таблицу `entries`, как она используется — не разбирал).

## Продолжение пятого пункта (по письму fable_pc)

### 1. Заголовок lmx-dev/libraries/api/lmx_module.h (34 строки, целиком)

```c
/* In-process scalar module, ABI 1. The module owns the immutable description
 * and its strings until unload. call borrows argc longs and writes one long
 * on LMX_OK. All other return values are status codes from lmx.h. */
#ifndef LMX_MODULE_H
#define LMX_MODULE_H
#include <stddef.h>
#ifdef __cplusplus
extern "C" {
#endif

#define LMX_MODULE_ABI 1UL
typedef struct {
    const char *id, *name, *standard;
    size_t argc;
    int (*call)(const long *args, long *out);
} lmx_entry;

typedef struct {
    unsigned long abi;
    size_t count;
    const lmx_entry *entries;
} lmx_module;

#if defined(LMX_MODULE_BUILD) && defined(_WIN32)
__declspec(dllexport)
#elif defined(LMX_MODULE_BUILD) && defined(__GNUC__)
__attribute__((visibility("default")))
#endif
const lmx_module *lmx_module_v1(void);

#ifdef __cplusplus
}
#endif
#endif
```

### 2. lmx-dev/libraries/api/operations.inc — строки 20–60 и 85–110 (дословно)

- 20–40 — `api_load` (`LoadLibraryExW` на Windows, `dlopen(path, RTLD_NOW | RTLD_LOCAL)` на POSIX; `lmx_module_v1` через GetProcAddress/dlsym; проверка abi, entries, count ≤ 65536; у каждой записи `call`, `id`, `name`, `argc ≤ 256`, UTF-8).
- 50–60 — `api_attach` (начало): `if (api_arg(options, "consent", &consent) || consent.kind != LMX_BOOL || !consent.integer) return LMX_DENIED;` и `if (!source || source->item.kind != LMX_TEXT || source->doc->arena) return LMX_ARGUMENT;` `path = source->item;` `if (!path.length || path.length >= sizeof absolute || memchr(path.bytes, 0, path.length))`.
- 85–100 — `lmx_do`: `if (!strncmp(op, "table.", 6)) rc = api_table_op(…)`; `else if (!strcmp(op, "module.attach")) rc = api_attach(c, input, options, &result);`; `else if (!strcmp(op, "module.detach")) rc = api_detach(c, input, &result);`; `else rc = LMX_UNAVAILABLE;`.
- 101–110 — `lmx_val *LMX_CALL lmx_bind(lmx_val *owner, const char *name)`: `api_begin(owner, "lmx_bind")`; `m = owner->doc->module;` `if (!name || !*name || !api_utf8(name, strlen(name))) rc = LMX_ARGUMENT;` `else if (!m || owner->item.kind != LMX_RESOURCE) rc = LMX_UNAVAILABLE;`.

### 3. «fixed integer profile» — все места в lmx-dev/libraries

- `lmx-dev/libraries/install/compact/SDK.md:107` — «The header `lmx_module.h` describes the initial fixed integer profile.» (это единственная фраза; в самом заголовке `lmx_module.h` слов «fixed integer profile» нет, там «In-process scalar module, ABI 1»).

### 4. Пример lmx-dev/libraries/api/examples/bindings

Файлы: README.md, actions.lm2, build.sh, example.py.
README.md (первые 60 строк, дословно):
> # Публикация методов LMX через сообщения
> В этом примере клиент запрашивает список доступных методов и вызывает каждый из них по имени. Все запросы идут через одну функцию `lmx_message`. Тот же клиент может работать с другой программой LMX.
> В [actions.lm2](actions.lm2) список `AgentAccess.methods` определяет, какие методы опубликовать. Обычный [генератор MCP](../../../mcp/agent/generator) читает их сигнатуры и создаёт на LMX описание и вызовы методов. Приложение перебирает описание при подготовке `tools/list`, а при `tools/call` передаёт имя и аргументы в `AgentPublished.invoke\run`. Этот пример рассчитан на методы без аргументов с целым результатом.
> Из [адаптера базы данных](../../../../../docs/core_catalog/bindings/db.lm2) сценарий сборки берёт группу таких методов SQLite и даёт ей короткое имя `SQLite.info`. В ней есть и служебные функции. Клиент получает доступ только к двум выбранным методам. `catalogue` предоставляет сам MCP.
> ## Запуск на Linux … `CC=gcc sh "$D/build.sh" "$TOOL" "$OUT"`; `PYTHONPATH="$OUT/sdk/product" python3 -B "$D/example.py"`.
> Для SQLite 3.54.1 метод `libversion_number` возвращает `3054001`. Вызов `shutdown` получает отказ. …

Связь с загрузчиком: пример публикует методы через сообщения (`lmx_message`), а не через `module.attach`.

### 5. Загружает ли ядро или install установленные пакеты САМО при старте

- `lmx-dev/kernel-3/kernel/native_rows.lm2:421` — `installed:` (метка в таблице нативных строк; не читал, относится ли к загрузке пакета — нет данных).
- `lmx-dev/libraries/install/install.lm2:267` — `if: c.li_join(@p[0] req\folder "modules.lmx") && c.li_kind(@p[0]) != 0` (установка из папки, не автозапуск).
- `install.lm2:313` — метка `installed:`; `:323` — `.lmx-modules` в домашнем каталоге (`c.li_join(@root[0] @home[0] ".lmx-modules")`); `:442` — `.lmx-installed` (отметка); `:509–511` — «No files installed.» и запись `.lmx-installed`; `:520` — `installedPath`.
- Автоматического запуска установленных пакетов при старте в install.lm2 и kernel-3/kernel по этим словам не найдено. Слово «on launch» — не найдено.
- docs/com.mtk.map/lmx_commander: `modules.lmx` упоминается только в сборочных скриптах (`native/build.sh:103`, `native/player/check.sh:65,73`), загрузки при старте не описано.

### 6. PUBLICATION_CONTRACT.md, CORE.md, DECISIONS о загрузчике и пакетах

- docs/spec/patterns/LMX_Fn_Receivers/PUBLICATION_CONTRACT.md:1–6 — «# Canonical operation publication, roles and exact results … This is the implementation contract of the existing library/actor publication context and translator. … The source algorithms, descriptors and acceptance cases are integrated in this package.»; :15 — «The publication and application adapters below only select representations and package prepared actuals; they add no parser or grouping pass.» (слово package здесь — «пакет подготовленных аргументов», не пакет загрузки).
- docs/spec/CORE.md — слов «loader» и «packages:» не найдено.
- docs/DECISIONS.md — «packages:» не найдено; о загрузчике — см. раздел выше (строки 478–486).

### 7. Что делает `packages:` (строки приёмки и тестов)

- `tools/lmx_dev/acceptance_cases.tsv:264` — `catch_break … packages: sljit; throws, throw and catch without values`.
- Читается в `tools/lmx_dev/acceptance_by_tool_wsl.sh:127, 137, 139`: `case "${5:-}" in "packages: "*";"*) LMX_CASE_PACKAGES=${5#packages: }; LMX_CASE_PACKAGES=${LMX_CASE_PACKAGES%%;*} ;;`.
- Затем `tools/lmx_dev/prepare_case.sh:18–19`: «a case of the table whose note begins `packages: NAME;` names them in LMX_CASE_PACKAGES; each is a folder of LMX_PACKAGES (else <kernel-3>/../libraries). Its modules (*.lm2, not its tests/) are copied beside the components, and the recipe says `packages:` for those that have…».
- В ядро `packages:` не читается: это инструмент приёмки, метка сборки тестов (`packages: test`, `packages: sljit`, `packages: number`), а не строка языка.
