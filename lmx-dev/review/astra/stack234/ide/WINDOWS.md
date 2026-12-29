# Commander 234 для Windows x64

## Сборка в Linux

[Сценарий](build-win.sh) запускается из корня полной рабочей копии LMX с уже применёнными [основным патчем клиента](../../debug/client.patch) и [расширением для строк и структур](elements-client.patch). Нужны Bash, Git, GCC, GNU Make, binutils, библиотека libatomic, исходники [TinyCC](https://github.com/TinyCC/tinycc/commit/62c30a4a13166dcd5f6b95f4de47a187a59c3043) в репозитории Git и исполняемый в Linux Tool этого варианта 234 с соседними lmx.c, lmx.build и lmx.lmx. Для запуска собранного Commander нужна Windows x64 с Universal CRT.

Переменная TINYCC_GIT указывает на рабочую копию TinyCC с указанным коммитом. В TOOL передайте исполняемый файл Tool рядом с собственным C и сохранённым графом. Выходной каталог создаётся вне репозитория. В путях сборки не должно быть пробелов.

~~~bash
WIN=${s:-"$PWD/lmx-dev/review/astra/stack234"}/ide
winout=$(mktemp -d)/win234
bash "$WIN/build-win.sh" "$TINYCC_GIT" "$TOOL" "$winout"
~~~

Сценарий собирает два компилятора TinyCC 0.9.27. Первый собирает программу для записи каталога сборки в базу SQLite на Linux. Второй переводит в PE x64 ядро, полный терминальный Commander с интерпретатором и три программы проверки. Используется штатный native/win_check.sh с ключами --no-graphics --no-audio. Внешние клиенты БД отключены. Файлы lmx_commander.exe и lmx_commander.lmx в каталоге check должны оставаться вместе.

## Как проверена граница с Windows

Тело `Platform\mail_pair\condition` в ветви win инициализирует CONDITION_VARIABLE. До этой правки в Windows попадала реализация с pthread_condattr_t.

Обёртка SQLite для TinyCC заменяет SRWLOCK на CRITICAL_SECTION, поскольку использует только исключительную блокировку. Та же замена за пределами SQLite делала второй аргумент SleepConditionVariableSRW несовместимым с её объявлением. [Патч](sqlite.patch) ограничивает макросы обёрткой. При сборке патч применяется к отдельной копии обёртки, исходный sqlite3.c не меняется.

Сценарий добавляет недостающие этому выпуску TinyCC объявления и импорты Win32, выбирает скалярные реализации libtiff, xxHash и STB и подключает недостающие функции C99 из ucrtbase.dll. Он проверяет, что в таблице импорта Commander присутствуют функции блокировки SRW и ожидания, а для стека зарезервировано 8 МиБ. Код Си, выпущенный Tool, поступает в компилятор без ручных исправлений.

На длинном пути у приложения может быть корректный заголовок PE при пустой таблице C. Поэтому до линковки сценарий проверяет lm_program_c_rows в выпущенном lmx.c и требует в ней puts, strlen, nc_dbg_prepare и nc_view_key. Пробная сборка с C от другого ядра содержала только завершающую запись. На таком входе проверка теперь останавливает сборку.

## Результат

29 декабря 2026 года. Исходники Commander из [a9a3a673c](https://github.com/michael0xf/LMX/commit/a9a3a673cc89a7c7b8d2d344b0086bf0d4c38843) с обоими патчами клиента и форматированием JSON. Сборка прошла со вторым поколением Tool на выпущенном ядре 233 (d17032612) с пятью частями построителя, включая apply_emit_mine.py, и частями 234 до расширения отладчика включительно. В сборку вошло исправление [tool-checks.patch](../tool-checks.patch) для возврата кода отказа при неудачной проверке `test:` из командной строки. Также включена [проверка двери](../door-road.patch) в компактной программе. Проверены заголовки PE x64 у Tool, Commander и программ test_files, test_sessions, test_console. В импорте Commander найдены InitializeSRWLock, AcquireSRWLockExclusive, ReleaseSRWLockExclusive, SleepConditionVariableSRW, WakeAllConditionVariable и InterlockedExchangeAdd. Резерв стека составляет 8 МиБ.

Короткий путь использовал 7 331 973 сохранённых байт и добавил 1 372 136. Размер lm_program_c_rows в сборке для Windows равен 960, включая завершающую запись. Из них 34 позиции относятся к `nc_dbg_*` и `nc_view_*`. В каталоге SQLite значатся 100 файлов, 1763 метода и 7165 вызовов. PRAGMA quick_check вернула ok.

| Файл | SHA-256 проверенной сборки |
| --- | --- |
| C исходного Tool | 757e1335b4be630d39de60167e1d40b8f21c2e76cb921fc7f421c76d470f2995 |
| lmx.exe | 55f1c3f7bd23d6af88488a0c26a43ac1e552a89c2458b040d76a00297b2fc248 |
| C приложения | e8b46d3ef15e9e27cbd713d0e552dc0a01f3aee6588ce31a731cbe0d196c0bc4 |
| lmx_commander.exe | 3154be9c033a51eab9d391851f3e4a824e9ddedf4e83576f54bdbdff2615f386 |
| lmx_commander.lmx | b23746865973c2aeb6a5a5c6c06744f678d3b7117b0fee1e3df8ff3f02febd06 |

У сторонних библиотек остались предупреждения TinyCC о повторных определениях F_OK, W_OK и R_OK в TTF и возможном выходе без возврата значения в md4c и llhttp. Для продукта сохранены строгие ключи строки win из lmx.build.

Кросс-сборка выполнялась на Linux. Для проверки исполнения нужно перенести каталог check на Windows и запустить check.cmd в интерактивной консоли. Исполнение Windows-программ в этот результат не входит.
