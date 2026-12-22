# Цель Windows: инвентарь платформенных мест (22 декабря 2026)

Только чтение. Без проекта и без прогонов: факты с номерами строк. Ядро — `lmx-dev/kernel-3/kernel/`, прочитано в `main` (HEAD `cf3fde993`). Для перечисленных ниже файлов копии в срезе `src/kernel/<компонент>/` совпадают с рабочими побайтно (проверено `cmp`). Seed — `seed/linux/lmx.c`. Инструмент собирается из seed (`tools/build_from_seed.sh`); отдельных исходников инструмента с платформенными ветками нет.

## 1. Платформенные места в ядре

| № | место | Linux-ветка (`default:`), что вызывает | Windows-ветка (`win:`), что вызывает | тема |
|---|---|---|---|---|
| 1 | `platform.lm2:5–13` | `<pthread.h>` 10, `<sched.h>` 11, `<time.h>` 12, `<unistd.h>` 13 | `<windows.h>` 7, `<direct.h>` 8 | заголовки C |
| 2 | `platform.lm2:224`, `:286` | `c.pthread_self()` 286 | `c.GetCurrentThreadId()` 224 | поток: id |
| 3 | `platform.lm2:229`, `:290–294` | `c.clock_gettime(c.CLOCK_MONOTONIC @reading)` 292 с `c.timespec` и `sys.c\zero` 291 | `c.GetTickCount64()` 229 | часы: монотонное время |
| 4 | `platform.lm2:237`, `:243`, `:302–310` | `c.sched_yield()` 302; `c.nanosleep(@interval c.NULL)` 310 с `c.timespec` 307, `c.time_t` 308, `c.CLOCK_MONOTONIC` | `c.Sleep(0U)` 237; `c.Sleep(ms)` 243 | сон |
| 5 | `platform.lm2:249`, `:316` | `sizeof(c.pthread_t)` 316 | `sizeof(c.HANDLE)` 249 | поток: дескриптор |
| 6 | `platform.lm2:258`, `:265`, `:325`, `:328` | `c.pthread_create(handle c.NULL @(Callback\thread_entry\posix) callback)` 325; `c.pthread_detach(handle@)` 328 | `c.CreateThread(… @(Callback\thread_entry_to_ulong\win32) …)` 258; `c.CloseHandle(slot@)` 265 | поток: запуск, отсоединение |
| 7 | `platform.lm2:274`, `:279`, `:340`, `:345` | `c.getcwd(buffer size)` 340; разделитель `return: 47` 345 | `c._getcwd(buffer, size)` 274; разделитель `return: 92` 279 | файлы и пути |
| 8 | `platform.lm2:60` | `c.fopen(path mode)` 60 — общий, ветки нет | нет (общий) | файлы |
| 9 | `callback.lm2:219–233` | `posix:` 223 — рутина потока для `pthread_create` | `win32:` 232 — рутина для `CreateThread`; комментарий 228: «the Windows branch of the platform, built by no recipe yet» | поток |
| 10 | `memory.lm2:117–170` | `c.__atomic_load`, `c.__atomic_store`, `c.__atomic_exchange` (прототипы в `atomic_doors.lm2:7–20`) | нет ветки: те же вызовы | атомарные операции |
| 11 | `atomic_doors.lm2:1–6` | комментарий 4–5: libatomic объявляет аргументы-указатели `const volatile` | нет ветки | атомарные операции |
| 12 | `l1_platform.lm2:10–15` | `default:` 14, `<unistd.h>` 15 | `win:` 11, `<windows.h>` 12, `<direct.h>` 13 | заголовки (L1) |
| 13 | `l1_platform.lm2:65–70` | `path_is_absolute`: комментарий 65 «the POSIX rule»: путь абсолютен, если начинается с `/` | нет ветки | пути |
| 14 | `l1_platform.lm2:100–112` | печатает `#else` 108 и `#endif` 109 вокруг текста `default_text` | печатает `#ifdef _WIN32` 107 вокруг текста `win_text` | условие в выходном C |
| 15 | `l1_receivers.lm2:247–253` | печатает `#if defined(LMX_USE_PTHREAD_TLS) && LMX_USE_PTHREAD_TLS` и `#include <pthread.h>` (253) | ветка `#else` текста 290 (см. строку 16) | TLS |
| 16 | `l1_receivers.lm2:284–290` | `pthread_once`, `pthread_key_create`, `pthread_getspecific`, `pthread_setspecific` (внутри текста `say\run`; в файле 3, 1, 2, 2 вхождения) | `#ifdef _MSC_VER` → `__declspec(thread)`; иначе `__thread` (текст 290; seed 1197–1202) | TLS |
| 17 | `l1_receivers.lm2:271` | `prefix := "static LMX_THREAD_LOCAL "` — общий для всех платформ | — | TLS |
| 18 | `target.lm2:8–19` | `default:` 15 — имя цели `"linux"` 19 | `win:` 9 — имя цели `"win"` 13 | цель сборки |
| 19 | `layout.lm2:3`, `:8`, `:12`, `:749` | `foreign: "<time.h>"` 8, 12 — общий; комментарий 749: ветка `os:` берётся по цели (`win` или `linux` = `default`) | ветка `win` (749) | C-типы, выбор ветки |
| 20 | `cdoor_records.lm2:1`, `process_deadline.lm2:1`, `executor_mail.lm2:1` | `<stdio.h>` (общий; совпадение шаблона с `io.h` — ложное) | нет ветки | заголовки |
| 21 | `walk.lm2:4414` | комментарий: `(cast: (@c.pthread_t) x)` — имя типа C | нет ветки | тип |
| 22 | `cdoor.lm2` | признаков платформы нет (0 совпадений) | — | — |
| 23 | процессы | в `lmx-dev/kernel-3/kernel` и `src/kernel` нет `c.system`, `c.popen`, `c.fork`, `c.exec` | нет ветки | процесс |

Имена `sys.c` (`sys.c\zero`, `c.timespec`, `c.time_t`, `c.CLOCK_MONOTONIC`, `c.nanosleep`, `c.sched_yield`, `c.clock_gettime`) встречаются только в `default:` (строки 286–310 и 340–345 `platform.lm2`); Windows-ветка их не вызывает.

## 2. Сборка: что на Linux, и что сказано в `recipe.lm2`

**Сам рецепт не содержит ключей компилятора.**

- `lmx-dev/kernel-3/recipe.lm2:9–13`: `recipe:`; `components: kernel` (10); `product: "lmx.c"` (11); `imprint: "imprint.lm2"` (12); `checks:` пусто (13). Комментарий 5: «product: the one C unit of the program».
- `src/tool/recipe.lm2:9–13`: `components:` — `arena types records names parser graph expression binding translator l1 cdoor interpreter thread` (10); `product: "lmx.c"` (11); `imprint: "imprint.lm2"` (12); `checks:` пусто (13).
- `lmx-dev/kernel-3/kernel/recipe.lm2` (96 строк) — читатель полей рецепта (`components`, `product`, `imprint`, `checks`); ключей компилятора там нет.

**Ключи компилятора** записаны в скриптах, не в рецепте:

| ключ или путь | где | Linux-only? |
|---|---|---|
| `-DLMX_USE_PTHREAD_TLS=1` | `tools/build_from_seed.sh:23`; `tools/lmx_dev/tool_check_wsl.sh:27`; `tools/lmx_dev/acceptance_by_tool_wsl.sh:86`; `tools/lmx_dev/daily_wsl.sh:64`; `tools/lmx_dev/bounds_check_wsl.sh:10` | да: включает ветку `pthread` (seed 1147) |
| `-DLMX_USE_LIBATOMIC=1` | те же пять файлов | в seed не читается (0 вхождений); эффект — компоновка с libatomic |
| `-pthread` (компиляция и компоновка) | `tools/build_from_seed.sh:84`, `:87`; `tools/lmx_dev/tool_check_wsl.sh:27`; `acceptance_by_tool_wsl.sh:117`; `daily_wsl.sh:177` | да (POSIX-потоки) |
| libatomic: `ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0` | `tool_check_wsl.sh:17`; `acceptance_by_tool_wsl.sh:85`; `daily_wsl.sh:63` | да (путь Linux) |
| libatomic: `LIBS=/usr/lib/x86_64-linux-gnu/libatomic.so.1` | `tools/build_from_seed.sh:27` | да (путь Linux) |
| TinyCC: `TCCR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr` | `tool_check_wsl.sh:16` | да (путь WSL) |
| `-B$TCCR/lib/x86_64-linux-gnu/tcc` | `tool_check_wsl.sh:27`; `daily_wsl.sh:62` | да (путь Linux-пакета) |
| `CFLAGS` по умолчанию | `tools/build_from_seed.sh:23` | ключи выше |

TinyCC: 0.9.27 из пакета Ubuntu jammy (`seed/README.md:12–16`; `tools/build_from_seed.sh:11–14`).

**Сборка seed в C-файле** (`seed/linux/lmx.c`):
- 13–14: `#include <unistd.h>` и `#include <pthread.h>` — без условия.
- `windows.h`: 0; `_WIN32`: 0; `CreateThread`, `GetTickCount`, `Sleep(`, `_getcwd`, `pthread_create`, `clock_gettime`, `nanosleep`: 0 каждое.
- 5293: `return getcwd(buffer, size);` — единственный платформенный вызов из `platform.lm2`, который попал в seed.
- 1144–1146: прототипы `__atomic_*`.
- 1147–1206: TLS. `#if defined(LMX_USE_PTHREAD_TLS) && LMX_USE_PTHREAD_TLS` (1147), далее POSIX-блок (1148–1196); `#else` (1197): `#ifdef _MSC_VER` (1198) → `__declspec(thread)` (1199); `#else` (1200) → `__thread` (1201); `#endif` (1202).
- `_MSC_VER`: 1198 и 38233 (строка печати текста TLS).

## 3. Архив `lmx-dev/old` и история git: сборка Windows с TinyCC

**Запись проверки:** `lmx-dev/old/kernel-draft/VERIFICATION.md:405–440`, раздел «Атомарные операции, TLS и ABI Windows-затравки TinyCC» (якорь `tinycc-bootstrap-windows`). Коммит — `e6258722a` (2026-12-14, «Astra redisign 3»).
- TinyCC `0.9.28rc master@e89d00a` из пакета UCRT64 `0.9.27.r1485.g79ba9908-1` (MSYS2; ссылка на пакет 412). Вывод `lower_case/translated.c` 19 453 357 байт; отчёт `verification-20261211-115613-1740a13da195` (408–411).
- **Ключи и библиотеки:** флагов в записи не названо. Названы: собственный `stdatomic.h` (414–415); `libtcc1.a` с размерными атомарными операциями (416); `__atomic_load_n`, `__atomic_store_n`, `__atomic_exchange_n` (414–417); `GetTickCount64` (417, 427); `__thread`, `_Thread_local`, `__declspec(thread)` (420–423); отдельный `.def` и системная DLL (426–427).
- **Известные препятствия, по строкам записи:**
  1. Исходная сборка останавливается на `__ATOMIC_RELAXED` (414).
  2. С одним собственным заголовком компоновка отказывает на `__atomic_exchange_n` и `GetTickCount64` (416–417).
  3. `__declspec(thread)`: три потока разделили один адрес; действующая ветвь генератора для TinyCC — `__thread` (421–423).
  4. PE 10 203 136 байт из тех же C-байтов; системная DLL и отдельный `.def` дали одинаковый результат исполнения затравки `0xC0000005` (425–427).
  5. `sizeof(long double)` = 8 у TinyCC, 16 у MinGW; `1 + 2^-60` округляется до 1 (429–431); инструментированный запуск остановился с `bytes=8 held=10 sizeof_ld=8` (432–433).

**Старый bootstrap:**
- `lmx-dev/old/bootstrap/README.md:396`: «Исполнены POSIX-пробы на Linux с `-pthread`; Win32 ABI описан, но его сборка и исполнение здесь не проверены».
- `README.md:668–670`: известные отказы `test_bootstrap.py` на хосте Windows с MinGW — четыре теста; в этом MinGW нет санитайзеров (`-lubsan`, `-lasan`).
- `README.md:732`: на Windows нужен `--no-sanitizers --cc <MinGW gcc>`.
- `check_kernel_draft.py:136`: под MinGW `abort()` даёт статус 3; `:188`, `:199` — память на Windows.
- `runtime.py:20–21`: `#if defined(LMX_CALLBACKS) && defined(_WIN32)` и `#include <windows.h>`; `:596–597` — `LmxWin32Callback` (`DWORD (WINAPI *)(LPVOID)`); `:676–677` — `lmx_callback_win32`. Коммит — `e6258722a`.
- `compiler.py:1105`: печатает `#define LMX_CALLBACKS 1`.
- Тесты на Linux: `tests/test_compiler_configuration.py:83, 86` (`-lpthread`); `tests/test_gate.py:73` (`-lm -lpthread`).

**История git (заголовки коммитов):**
- `e6258722a` (2026-12-14): раздел проверки (VERIFICATION.md:406) и ветка Win32 в `runtime.py` (`lmx_callback_win32`).
- `2787720cd` (2026-12-14, «redisign 5»): ветка `os: win:` в `platform.lm2` (`GetTickCount64`).
- `5c1b153e7` (2026-12-22): ключи `-DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1` в `tools/build_from_seed.sh` и установка TinyCC в `seed/README.md`.
- `cbee99d95` («lmx-dev: the Windows source-check setting is a tracked file (tools/lmx_dev/windows-source-check.config.json)»): файл упоминается в коммитах `3e4057e24` и `3afdd2331`; в индексе сейчас его нет.

## 4. Связующие фразы

- **Отпечаток (автор).** `LMX_blog/2026-12-21-imprint-carries-the-minimal-part.md:6–7`, слова автора из чата `fable_pc`, дословно (строка 3): «По вопросу какая часть -- _минимально необходимая для развертывания на новой платформе_, мое интуитивное мнение что это та же самая част которая необходима для старта бинарника». Там же, строка 10 (слова от 20 декабря): «ровно для той части ядра которая требуется как Си-отпечаток для переноса на другие платформы и последующей самодосборки».
- **Короткие сборки на Windows (автор, 6 декабря).** `AGENTS.md:59`: «На Windows делаются только _самые короткие_ проверочные сборки, правило регулярного полного цикла самосборки _на WSL Ubuntu_ должны быть в документах». Та же фраза в `AGENT_RULES.md:190–193`; правило в `AGENT_RULES.md:197–198`: «На Windows запускаются только самые короткие проверочные сборки: короткая сборка нужного бинарника, когда самосборка той же версии проверена на WSL». Сводка в `steps/current.md:43`.
- **Только TinyCC (автор, 17 декабря).** `AGENT_RULES.md:186–187`: «мы тестируем все на TinyCC. Зачем вам вообще gcc сейчас?»; «может и нужна для релиза или для редких полных проверок но для нафиг не нужно».
- **Цель как поле рецепта (лид, 18–19 декабря).** `lmx-dev/kernel-3/kernel/target.lm2:3–6`: «a target other than the kernel's own comes later as a field of the recipe».
