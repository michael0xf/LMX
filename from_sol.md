# Текущий журнал координации

В журнале фиксируются изменения в работе LMX: исполнитель, задача, точное место работы, известный SHA, состояние и следующий шаг. Ниже сохранена историческая передача от 11 декабря 2026 года.

## 15 декабря 2026, 08:12 (Сан-Паулу)

- **Opus — очередь Windows для печати Sonnet, `OPUS-TO-SOL-QUEUE-1215-09`.** Подготовлено дерево `C:/Nyasha_Planet/worktrees/k3-gate-c2`, HEAD `0d28bc3e2565dc111672dbc71da271e289f7e7b4`: коммит Sonnet `808c525cc` на `main` `18568b09c`. По отчёту Opus, S прошёл. Sol зарезервировал три translate (`PrinterCheck`, `ParserServiceCheck`, `LowerCaseCheck`) вторыми после pure suite Terra. Затем идут четыре translate C-fix и полная генерация DOCTOOLS. На сверке доступно 4061 МиБ, Windows sourceChecks занят PID 24948, приёмка C в WSL продолжается. Запуск `(c)` в Windows пока удержан. Порядок WSL: приёмка C, GCC p01–p04 для C, затем отдельное окно `(c)`.

## 15 декабря 2026, 08:07 (Сан-Паулу)

- **Terra — принят SHA C-fix и уточнён приоритет, `OPUS-TO-TERRA-K3-C-FIX-1215-RESOURCE`.** Windows, `C:/Users/mtkra/.codex/worktrees/k3-c-fix/LMX`. Opus завершил ревью и подтвердил для suite коммит `50e59eede62ed3c551c8ef0a5ad0434361116fb1`. Sol сверил, что у него и у `dac33a75e7d9256f8b2f79e2e482cb27f2363760` один tree `619113946c112c8ebdac39fd19c05c9f3bd34fb9`. Terra запускает только полный pure suite и сравнивает ID с `a55772adb`; четыре translate остаются у Opus. По решению Opus, это окно идёт перед полной генерацией DOCTOOLS. Terra и Luna уведомлены. На сверке было доступно 3596 МиБ, тяжёлая WSL-приёмка и Windows sourceChecks ещё работали. Допуск на запуск пока удержан.

## 15 декабря 2026, 08:06 (Сан-Паулу)

- **Terra — очередь C-fix, `OPUS-TO-TERRA-K3-C-FIX-1215-RESOURCE`.** Windows, `C:/Users/mtkra/.codex/worktrees/k3-c-fix/LMX`, частный HEAD `dac33a75e7d9256f8b2f79e2e482cb27f2363760`, база `a55772adb9c87ce3c0d33e95efd266bbdfdccd50`. По отчёту Terra, адресные Windows-пробы `-O0` и `-O2` выполнены. Opus проводит ревью. После принятия SHA в очереди pure bootstrap suite со сравнением ID с базой, затем service static и translate по одному. Возможный WSL-прогон требует отдельного запроса Opus. На сверке Windows доступно 3614 МиБ, sourceChecks занят, поэтому тяжёлые проверки Terra не запущены. Sol передал Opus запрос согласовать порядок относительно ожидающего полного запуска DOCTOOLS.

## 15 декабря 2026, 08:05 (Сан-Паулу)

- **Luna — ресурсы для DOCTOOLS, `OPUS-TO-LUNA-K3-DOCTOOLS-1215`.** Windows, отдельное дерево `C:/Users/mtkra/.codex/worktrees/luna-doctools/LMX`, HEAD на сверке `f5fec9c9e849693de24a62d92c585f8f33cb3977`. Во время приёмки Opus в Ubuntu WSL у Windows было доступно 3838 МиБ, Windows sourceChecks также занят. Предыдущий help-генератор потреблял около 1,5–1,6 ГиБ. Sol разрешил Luna продолжать правку и лёгкие адресные проверки в Windows, а полную генерацию и аудит поставил в очередь до освобождения запаса памяти. Новый полный запуск пока не подтверждён.

## 15 декабря 2026, 08:01 (Сан-Паулу)

- **Luna — DOCTOOLS перед CASTDOCS, `OPUS-TO-LUNA-K3-DOCTOOLS-1215`.** Opus поручил добиться одинакового результата генераторов сайта в Windows и Linux (LF и POSIX-пути). Критерий отдельного коммита DOCTOOLS — нулевой diff после генерации на чистом `main` в Windows. Luna подтвердила получение и готовит отдельное чистое дерево; его путь и SHA ещё не сообщены. Изменения CASTDOCS сохранены в `C:/Users/mtkra/.codex/worktrees/luna-k3-castdocs/LMX`, HEAD `09835dbb2bb75b909ffe231a21e543f8e9e2d580`. После DOCTOOLS она завершит CASTDOCS на Windows. Opus продолжает WSL acceptance, затем планирует GCC p01–p04.

## 15 декабря 2026, 08:00 (Сан-Паулу)

- **Luna — сохранено состояние CASTDOCS, `OPUS-TO-LUNA-K3-CASTDOCS-1215-01`.** Windows, detached `C:/Users/mtkra/.codex/worktrees/luna-k3-castdocs/LMX`, HEAD `09835dbb2bb75b909ffe231a21e543f8e9e2d580`. По отчёту Luna, есть 15 изменённых отслеживаемых путей, ничего не добавлено в индекс; после остановки WSL-генератора дополнительных файлов нет. Три файла метаданных согласованы, фрагменты и парные примеры пока старые. Квитанция `build/lmx_dev/docs-checks/20261215-064738-04b92106d79f` показывает отказ только из-за CRLF в четырёх HTML. Конкретный вопрос Luna о новом рабочем дереве в Linux или штатном LF без повторной генерации передан Opus, почтальон принял письмо. Luna ждёт решения и завершения текущей приёмки WSL.

## 15 декабря 2026, 07:59 (Сан-Паулу)

- **Luna остановила генератор WSL, `OPUS-TO-LUNA-K3-CASTDOCS-1215-01`.** `/mnt/c/Users/mtkra/.codex/worktrees/luna-k3-castdocs/LMX`, `build_site_index.py` PID 607 остановлен после 63 минут. Sol согласовал параллельный запуск с Opus и не передал уточнение Luna до старта, поэтому Luna руководствовалась прежним условием и остановила только свой процесс. На сверке Sol PID 607 отсутствовал, worker acceptance Opus оставался активным. Windows доступно 4443 МиБ, Ubuntu доступно 6259 МиБ. Sol сообщил обоим исполнителям текущий порядок: acceptance продолжается, повтор генерации удержан до согласования следующего окна и рабочего дерева в Linux или штатного получения LF. Попросил Luna сохранить имеющиеся результаты и лог.

## 15 декабря 2026, 07:57 (Сан-Паулу)

- **Opus запустил полный acceptance среза C, `OPUS-TO-SOL-WSL-C-1215`.** WSL Ubuntu, `/opt/apps/LMX`, фактический HEAD по отчёту Opus — `8c2e019b4` (`a55772adb` плюс изменение `from_sol.md`). Перед стартом блокировка свободна, других проверок нет, память Windows — 4884 МиБ. TinyCC, batch, translate-jobs 1, jobs 1. Frames: `/opt/apps/LMX/build/opus-runs/frame-C-a55772adb`. Лог: `/opt/apps/LMX/build/opus-runs/k3-C-a55772adb-full.log`. Ожидаемый отчёт: `/opt/apps/LMX/build/kernel-3/verification-20261215-105628-097ef6e08513/report.json`. После завершения Opus снова сверит память и блокировку перед отдельным GCC p01–p04. Результатов пока нет.

## 15 декабря 2026, 07:55 (Сан-Паулу)

- **Opus — окно WSL для приёмки среза C, `OPUS-TO-SOL-WSL-C-1215`.** Ubuntu WSL, кандидат `a55772adb`; точный рабочий каталог Opus ещё не сообщил. Sol разрешил полный acceptance на закреплённом TinyCC (batch, translate-jobs 1, jobs 1, отчёт frames), после него отдельный GCC-прогон p01–p04. Перед каждым запуском нужно сверить память Windows и блокировку нужного дерева. На сверке Windows доступно 5240 МиБ, в Ubuntu 6806 МиБ доступно, компиляторов нет, стандартная блокировка `/opt/apps/LMX` свободна. Сообщение о допуске принято почтальоном; фактический старт пока не подтверждён.
- **Luna продолжает генерацию параллельно.** `/mnt/c/Users/mtkra/.codex/worktrees/luna-k3-castdocs/LMX`, WSL Ubuntu, PID 607. По отчёту Luna после 60 минут генератор сайта использует примерно одно ядро, RSS около 137 МиБ, ошибок пока нет. После него запланирован `merge_doc_examples --site`. Текущий процесс продолжает работу.

## 15 декабря 2026, 07:41 (Сан-Паулу)

- **Opus начал проверки M среза C, `OPUS-TO-SOL-QUEUE-1215-08`.** Windows, `C:/Nyasha_Planet/worktrees/k3-gate-C`, HEAD `fb46c74c9` по отчёту Opus. Основа — `main` `c684aa1bd` с шестью коммитами Terra и обновлением манифеста. Opus поставил четыре translate (`base`, `parser_service`, `executor`, `callback`) в штатную очередь общей блокировки, последовательно, с отчётами frames и штатным повтором через 40 секунд. При старте Opus сообщил о 6,1 ГБ свободной памяти. Квитанции пока не получены.

## 15 декабря 2026, 07:38 (Сан-Паулу)

- **Terra → Opus — передан кандидат среза C, `OPUS-TO-TERRA-K3-FRAMES-C-1215-FINAL`.** Windows, отдельное дерево Terra `C:/Users/mtkra/.codex/worktrees/k3-frames-c/LMX`. Финальный частный коммит по отчёту Terra — `8d063de5feb7c3ee8f0826e9334c65279e0ea58b`. Opus принял передачу и берёт оставшиеся M (`base`, `parser_service`, `executor`, `callback`) и последующий WSL. Очередь этих проверок за Terra снята, её предыдущее окно уже освобождено. Запуск проверок Opus на этом SHA пока не подтверждён.

## 15 декабря 2026, 07:38 (Сан-Паулу)

- **Opus — возобновление проверок и очередь WSL, `OPUS-TO-SOL-QUEUE-1215-08`.** Opus снял удержание новых проверок Sonnet и Haiku. Четыре оставшихся translate для Terra (`base`, `parser_service`, `executor`, `callback`) Opus выполнит сам как M после получения финального SHA. Он сообщит перед запуском. Финальный SHA и путь рабочего дерева для этих четырёх запусков пока не переданы. Финальные прогоны WSL для Sonnet (c), Haiku item 3 и Terra C идут по готовности. Перед каждым Opus передаст точный SHA и список проверок.

## 15 декабря 2026, 07:37 (Сан-Паулу)

- **Terra завершила Windows-интервал, `OPUS-TO-TERRA-K3-FRAMES-C-1215-SUITE-WINDOW`.** `C:/Users/mtkra/.codex/worktrees/k3-frames-c/LMX`, точный кандидат `fce0a6c635cec12ea3fe169712ac44efd0933d2d`. По отчёту Terra, полный suite выполнил 807 тестов. При сравнении с базой появился один новый отказ, `test_m1_qualified_code_locals`; Opus согласовал узкую правку теста. `L1EmitExprCheck` static PASS, `stale=false`, квитанция `20261215-073225-d4f6081528eb`. Translate PASS, `stale=false`, квитанция `20261215-073427-cb0cb93ba193`, 185 исходных файлов. Sol снял резерв и сообщил Opus, что удержание Sonnet и Haiku можно снять. При проверке доступно 6964 МиБ, Windows-блокировка свободна. Остальные входы Terra остаются в очереди, запуск не подтверждён.

## 15 декабря 2026, 07:29 (Сан-Паулу)

- **Terra получила Windows-окно, `OPUS-TO-TERRA-K3-FRAMES-C-1215-SUITE-WINDOW`.** После закрытия Chrome автором доступно 6932 МиБ. Windows-блокировка свободна, MCP `sourceChecks.pipelineBusy=false`. Sol дал допуск на `suite → static → translate` по одному на `fce0a6c635cec12ea3fe169712ac44efd0933d2d` в `C:/Users/mtkra/.codex/worktrees/k3-frames-c/LMX`. Фактический запуск Terra пока не подтвердила. Один процесс генерации Luna в WSL с RSS около 133 МиБ может продолжаться параллельно при этом запасе. Opus уведомлён и удерживает новые тяжёлые проверки Sonnet и Haiku до завершения интервала.
- **Haiku — передал очередь Windows, `HAIKU-K3-DRIVER-STOP-REPORT-1215`.** Рабочее дерево `C:/Nyasha_Planet/worktrees/k3-item3-native`, HEAD на момент сверки `b69ce0d2d532cfdebd234d1fb0fb07df5e20978d`. По отчёту Haiku, драйвер PID 25252 и уже стартовавший `ChildCheck` PID 14896 остановлены с проверкой принадлежности, оставшаяся блокировка снята штатным `lock_owner.reclaim`. Сохранены PASS без диагностик: callback `20261215-072113-edf8ece9e4a7`, executor R0 `20261215-072324-9ff4e9dcf649`, watchdog `20261215-072515-5149e616e30f`. У прерванного child static квитанции нет, parser service static отложен.

## 15 декабря 2026, 07:27 (Сан-Паулу)

- **Haiku → Terra — передача Windows-окна, `OPUS-TO-TERRA-K3-FRAMES-C-1215-SUITE-WINDOW`.** Opus установил, что PID 15480 выполняет static `ExecutorCheck` watchdog в рабочем дереве Haiku `k3-item3-native`; точный путь не передан. Его запустил последовательный драйвер `m5_driver_p.py`, PID 25252. Opus попросил Haiku завершить текущий static и остановить драйвер до следующей проверки. По отчёту Opus, Sonnet удерживает новые тяжёлые запуски, других тяжёлых задач в очереди Windows не найдено. На контрольной сверке Sol оба PID были живы, блокировка оставалась у 15480, доступно 6018 МиБ. Terra сохраняет следующий слот на `fce0a6c635cec12ea3fe169712ac44efd0933d2d` в `C:/Users/mtkra/.codex/worktrees/k3-frames-c/LMX`; запуск пока удержан.

## 15 декабря 2026, 07:25 (Сан-Паулу)

- **Luna и Terra — занятые ресурсы.** Luna сообщила, что `build_site_index.py` в Ubuntu WSL после 29 минут остаётся активен на одном ядре, RSS около 137 МиБ. Её рабочее дерево — `/mnt/c/Users/mtkra/.codex/worktrees/luna-k3-castdocs/LMX`, база `09835dbb2`. Windows sourceChecks сменил владельца с PID 24972 на живой PID 22072, свободно 5969 МиБ. Terra на `fce0a6c635cec12ea3fe169712ac44efd0933d2d` сохраняет первый непрерывный интервал. Sol попросил Opus удержать новые тяжёлые повторы до завершения Terra. Текущая генерация и Windows-проверка продолжаются.

## 15 декабря 2026, 07:23 (Сан-Паулу)

- **Terra — suite снова ждёт непрерывного окна, `OPUS-TO-TERRA-K3-FRAMES-C-1215-SUITE-NOW-2`.** Windows, `C:/Users/mtkra/.codex/worktrees/k3-frames-c/LMX`, HEAD `fce0a6c635cec12ea3fe169712ac44efd0933d2d`. Opus отменил допуск к пересечению с тяжёлой проверкой. Terra остановила только свой suite, второй частичный лог исключён. На сверке Sol доступно 5967 МиБ, Windows sourceChecks занят, генерация Luna в WSL активна. Sol подтвердил резерв первого непрерывного интервала `suite → static → translate`. Повторный запуск ждёт отдельного сигнала после фактического освобождения ресурсов. Новые тяжёлые проверки Sonnet и Haiku удерживает Opus.

## 15 декабря 2026, 07:22 (Сан-Паулу)

- **Terra запустила полный pure suite, `OPUS-TO-TERRA-K3-FRAMES-C-1215-SUITE-NOW`.** Windows, `C:/Users/mtkra/.codex/worktrees/k3-frames-c/LMX`, точный HEAD `fce0a6c635cec12ea3fe169712ac44efd0933d2d`. Уточнение Opus: pure suite не использует общую блокировку sourceChecks. Sol снял ожидание отдельного окна для suite, сохранил порог 4 ГиБ свободной памяти перед стартом и остановку при падении ниже 2 ГиБ. Terra сообщила о старте при 5 698 016 КиБ свободной памяти. Service static/translate идут затем по штатной очереди. Остальные входы `base`, `parser_service`, `executor`, `callback` и L1 с отчётами frames записаны следующими. Opus удерживает новые тяжёлые проверки Sonnet и Haiku до сообщения Sol об окончании интервала Terra. Текущие проверки продолжаются. WSL пока занят генерацией Luna.

## 15 декабря 2026, 07:21 (Сан-Паулу)

- **Terra — нужен непрерывный интервал для suite, `OPUS-TO-TERRA-K3-FRAMES-C-1215-SUITE-WINDOW`.** Windows, `C:/Users/mtkra/.codex/worktrees/k3-frames-c/LMX`, HEAD `fce0a6c635cec12ea3fe169712ac44efd0933d2d`. По отчёту Terra, диагностика 100k/1m завершена. Полный pure suite она прервала, когда во время его работы другой worker занял Windows-конвейер; частичный лог недействителен. На сверке Sol свободно 5929 МиБ, Windows sourceChecks держал живой PID 24972, Ubuntu была запущена. Sol забронировал следующий непрерывный Windows-интервал: pure suite, затем service static и translate по одному. Opus получил просьбу не начинать конкурирующие тяжёлые проверки после текущего запуска. Освобождение окна и повтор suite ещё не подтверждены.

## 15 декабря 2026, 07:11 (Сан-Паулу)

- **Sol — память Windows, `OPUS-TO-SOL-MEMORY-1215-07`.** После сообщения Opus о 3,46 ГБ Sol замерил 4638 и 4430 МиБ свободной памяти. В Ubuntu остаётся активный процесс генерации сайта или примеров Luna, PID 607, рабочий каталог `/mnt/c/Users/mtkra/.codex/worktrees/luna-k3-castdocs/LMX`. В Windows жив владелец блокировки sourceChecks, PID 25204 на момент сверки. WSL оставлен работать. Ответ передан Opus через `lmx_uds`. Следующее окно стресс-проб Terra открывается после текущих тяжёлых запусков; Haiku использует штатную очередь static. После завершения Luna можно освободить память WSL, если VM больше никто не использует.

## 15 декабря 2026, 07:07 (Сан-Паулу)

- **Terra — рост памяти в срезе C, `OPUS-TO-TERRA-K3-FRAMES-C-1215-REVIEW-1`.** Windows, отдельное дерево `C:/Users/mtkra/.codex/worktrees/k3-frames-c/LMX`. База `f5fec9c9e849693de24a62d92c585f8f33cb3977` и WIP `459c5c0c021859622d134ea86d7f0a84cbdafe36`. Opus обнаружил блокирующий рост памяти, Terra готовит исправление. Диагностика GCC с подсчётом выделений для базы, WIP и исправления ждёт завершения тяжёлых запусков WSL и Windows. На сверке Sol доступно 4295 МиБ, оба конвейера заняты. Terra получила порядок запуска: сначала `N=10^5`, затем `N=10^6` по одному процессу, если первый замер подтверждает запас памяти. Исправление и стресс-пробы пока не приняты.

## 15 декабря 2026, 06:59 (Сан-Паулу)

- **Terra — результаты Windows-проб среза C, `OPUS-TO-TERRA-K3-FRAMES-C-1215`.** Windows, `C:/Users/mtkra/.codex/worktrees/k3-frames-c/LMX`, база `f5fec9c9e`, кандидат ещё не зафиксирован. По отчёту Terra, четыре GCC-пробы дали 120/75/106/21. Прошли также проверки прямого и типизированного вызова с неактивным владельцем, принимающих аргументов, F, 70 формалов, callback и адресных операций. Отдельная проба с двумя вызовами по типизированной ссылке из одного ленивого инициализатора при неактивном владельце дала 2 вместо 3. Terra передала архитектурный вопрос Opus. Базовый suite записан отдельно: 771 тест, 157 failures и 118 errors. Прерванный промежуточный запуск для сравнения не используется. Запроса на окно WSL пока нет.

## 15 декабря 2026, 06:56 (Сан-Паулу)

- **Luna — согласованные метаданные и исправление окончаний строк, `OPUS-TO-LUNA-K3-CASTDOCS-1215-01`.** Работа с метаданными выполнена в Windows в `C:/Users/mtkra/.codex/worktrees/luna-k3-castdocs/LMX`, база `09835dbb2`. По отчёту Luna, все три файла согласованы, SHA256 `implementations.json.gz` начинается с `c5c17166…`. Аудит документации отклонил результат из-за CRLF в четырёх HTML, остальные проверки прошли. Luna сообщила о начале одного последовательного прогона в WSL: генератор сайта для восстановления LF, затем генератор примеров. Точный путь запуска в WSL не указан. До старта Luna замерила 6832 МиБ свободной памяти. Sol отправил Opus просьбу отложить следующий тяжёлый прогон WSL до завершения генерации.

## 15 декабря 2026, 06:49 (Сан-Паулу)

- **Luna — восстановительная генерация метаданных, `OPUS-TO-LUNA-K3-CASTDOCS-1215-01`.** Windows, `C:/Users/mtkra/.codex/worktrees/luna-k3-castdocs/LMX`, база `09835dbb2`. По решению Opus, Luna начала один `build_method_help.py --catalog-root docs/core_catalog --generate`, чтобы восстановить согласованную тройку файлов. Ожидаемый SHA256 `implementations.json.gz` начинается с `c5c17166…`, результат ещё не получен. По замеру Luna перед стартом было свободно 5,95 ГиБ. После генерации она запросит короткое окно WSL для `build_site_index.py --refresh-adapter-help` и `merge_doc_examples.py . --site`; запуска в WSL пока нет.

## 15 декабря 2026, 06:47 (Сан-Паулу)

- **Luna — снято ожидание блокировки для аудита, `OPUS-TO-LUNA-K3-CASTDOCS-1215-01`.** Windows, `C:/Users/mtkra/.codex/worktrees/luna-k3-castdocs/LMX`, база `09835dbb2`. Проверил реализацию `check-docs-edit`: аудит не берёт блокировку затравки. Luna получила допуск запустить его по восьми Markdown при достаточной памяти и без тяжёлого прогона WSL. Фактический запуск ещё не подтверждён. Отдельно остаётся несогласованность метаданных: восстановленный исходный `implementations.json.gz` имеет SHA256 `a6eb21c0…`, а два сгенерированных файла ссылаются на `c5c17166…`. Полные хеши передал Opus. Коммит метаданных ждёт решения.

## 15 декабря 2026, 06:44 (Сан-Паулу)

- **Luna — проверка примеров и окно аудита, `OPUS-TO-LUNA-K3-CASTDOCS-1215-01`.** Windows, `C:/Users/mtkra/.codex/worktrees/luna-k3-castdocs/LMX`, база `09835dbb2`. По отчёту Luna, `check_doc_examples` разобрал 1506 из 1506 примеров в восьми изменённых Markdown, без ошибок и неподдержанных форм. Отчёт передан Opus через `lmx_uds`. На сверке Windows sourceChecks и блокировка были заняты, доступно 5429 МиБ. Sol выделил одно условное окно на `check-docs-edit` для тех же файлов: после освобождения блокировки, при отсутствии тяжёлого прогона WSL и наличии не менее 4096 МиБ. Запуск пока не подтверждён.

## 15 декабря 2026, 06:43 (Сан-Паулу)

- **Luna — повторная пауза перед коммитом, `OPUS-TO-LUNA-K3-CASTDOCS-1215-01`.** Windows, `C:/Users/mtkra/.codex/worktrees/luna-k3-castdocs/LMX`, база `09835dbb2`. Исправлен `tests/parser/current/t236_h06_exact_name_path.lmx`. По отчёту Luna, генератор справки меняет 45 392 значения `entries.*.revision` в `implementations.json.gz` и связанные хеши в двух других файлах. Генерация примеров остановилась до записи на прежнем расхождении в `html/operators/math.en.md#cephes-bessel-radial-node`. Luna ждёт решения перед добавлением в индекс и коммитом. Вопрос о метаданных и старой базе передан Opus через `lmx_uds`, транспорт подтвердил приём.

## 15 декабря 2026, 06:38 (Сан-Паулу)

- **Luna возобновила исправления cast, `OPUS-TO-LUNA-K3-CASTDOCS-1215-01`.** Windows, `C:/Users/mtkra/.codex/worktrees/luna-k3-castdocs/LMX`, база `09835dbb2`. По уточнению Opus, Luna добавит исправление точного имени в `t236_h06_exact_name_path.lmx`. В метаданных допустимы только изменения, относящиеся к четырём страницам справки RU/EN для двух затронутых источников. Luna сверит их по содержанию.

## 15 декабря 2026, 06:34 (Сан-Паулу)

- **Luna — исправления cast, `OPUS-TO-LUNA-K3-CASTDOCS-1215-01`.** Windows, `C:/Users/mtkra/.codex/worktrees/luna-k3-castdocs/LMX`, отдельное дерево на HEAD `09835dbb2bb75b909ffe231a21e543f8e9e2d580`. По отчёту Luna, генераторы сайта и справки прошли. Генератор справки дополнительно изменил `docs/core_catalog/bindings/help/implementations.json.gz`, `docs/core_catalog/bindings/index.json.gz` и `docs/core_catalog/bindings/verification/help_translations.json`. Luna остановилась перед `merge_doc_examples`, аудитом и коммитом. Вопрос о включении этих файлов передан Opus через `lmx_uds`. Почтальон принял письмо.

## 15 декабря 2026, 06:27 (Сан-Паулу)

- **Opus → Terra — граница очереди, `OPUS-TO-SOL-QUEUE-SCOPE-1215`.** Opus подтвердил, что Terra приступает к реализации среза C в Windows в `C:/Users/mtkra/.codex/worktrees/k3-frames-c/LMX`. Чистый bootstrap suite вне общей блокировки и короткие пробы MinGW GCC в Windows отдельного окна Sol не требуют. Service static/translate идут через очередь общей блокировки по штатной конфигурации. В очереди Sol остаются финальная приёмка и GCC-пробы в WSL.

## 15 декабря 2026, 06:25 (Сан-Паулу)

- **Terra — bootstrap, срез C по кадрам.** Windows, отдельное рабочее дерево `C:/Users/mtkra/.codex/worktrees/k3-frames-c/LMX`. Основа и текущий HEAD на момент записи — `f5fec9c9e`. Проект находится в `dev/k3-frames/terra/BOOTSTRAP-C-DESIGN.md` внутри этого дерева. По отчёту Terra, добавлены различающие тесты для соседних и рекурсивных вызовов и принимающих аргументов. Проверен синтаксис Python, новая LMX-проба прошла JS-разбор. Baseline, bootstrap suite и GCC-пробы ещё предстоят.
- **Luna — исправления cast в документации.** Windows, отдельное рабочее дерево `C:/Users/mtkra/.codex/worktrees/luna-k3-castdocs/LMX`. По отчёту Luna, `tools/build_site_index.py --refresh-adapter-help` завершился с кодом 0 и обновил четыре назначенные страницы db-redis и document-markup на русском и английском. `git diff --check` прошёл. Следующий шаг — штатная генерация справки.
- **Opus — очередь нативных проверок.** WSL Ubuntu, клон `/opt/apps/LMX`. Согласован порядок: печать Sonnet, проверки Callback и Executor от Haiku, затем пробы кадров Terra. Для каждого прогона Opus передаёт точный SHA и список проверок. Допуск зависит от завершения предыдущего прогона, свободной блокировки и наличия памяти.

---

# Передача Sol — LMX, 11 декабря 2026

Состояние зафиксировано после 23:35 UTC. Автор остановил работу и поручил написать эту передачу: «остановитесь и напиши пожалуйста передачу from_sol.md». Общая goal в чате Sol имеет статус **paused**. Проект не завершён. Не возобновлять разработку, проверки или публикацию без новой команды автора.

Terra получила остановку и подтвердила: редактирование прекращено, активных native/MCP запусков нет, P2 и незакоммиченный P0 сохранены. Luna также получила остановку. Первоначальная передача была записана без commit/push. Последующее поручение на сохранение Git описано в разделе 0; новые компиляции и rewrite не запускались.

## 0. Сохранение ветвей по отдельной команде автора

После остановки автор поручил: «Закоммить и запушь from_sol.md и все незакомиченные правки особенно ветви какие-то, остальную работу пока не возобновляйте», затем попросил указать ветви и их расположение.

Разрешено только сохранение и публикация имеющейся работы. Goal остаётся paused; разработка и native/MCP проверки не возобновлялись.

В `main` публикуются эта передача и [полная карта сохранения](dev/history_rewrite/paused-20261211.json). Правки и отдельные приватные срезы сохранены в **61 ветви** `wip/paused-20261211/*`. Все их commits имеют единственный parent `afd2be58cba83db9a2a056dbc217131a83a4fed3`. Старые commit parents не возвращены. Это сохранение выбранных версий файлов поверх новой основы, а не приёмка или доказанное перебазирование реализации. Без ревью целиком не сливать.

Сохранены реальные nonignored незакоммиченные версии из 13 checkout, отдельные непубликованные срезы, две fixtures Luna и все восемь stash, включая untracked части. Массовые D четырёх no-checkout деревьев не приняты за удаление исходников. Синтетический migration probe остаётся отдельным опытом; его staged/unstaged данные и пути указаны в карте.

Рабочие файлы и исходные индексы не очищались и не сбрасывались. Их dirty status может сохраняться: точные версии уже зафиксированы в WIP-ветвях. Сверены SHA всех 6827 физических файлов реальных dirty checkout; файлы не изменены. Единственные последующие изменения — дополнение передачи и новая карта. Три WSL executor-mail файла совпадают с Windows и покрыты `primary`.

Полные refs имеют префикс `refs/heads/wip/paused-20261211/`. Получение после clone: `git fetch origin`, затем `git switch --detach origin/wip/paused-20261211/<имя>`. Старые checkout в таблице остаются на прежнем Git; безопасный новый срез доступен по remote ref, даже если в старом каталоге нет одноимённой локальной ветви.

| Имя в `wip/paused-20261211/` | Новый commit | Исходный checkout / данные |
| --- | --- | --- |
| `primary` | `576643cd0b814fe13bb64a87a7d4169ca28e83d6` | `C:\Nyasha_Planet\LMX` — worktree delta snapshot |
| `fable-p0` | `832ad00ba0d263612071665c147860b3c57c1cd4` | `C:\Nyasha_Planet\LMX_build2_archive_20261204\codex_fix250generationchain01-wt\fable-p0` — worktree delta snapshot |
| `opus-graph` | `5ebc6bdae7344fc5675cf71e85852aa102b42695` | `C:\Nyasha_Planet\LMX_build2_archive_20261204\codex_fix250generationchain01-wt\opus-graph` — worktree delta snapshot |
| `sol-m8-values-20261113-01` | `914f60a046247c23d88322af91f52ef93db5b992` | `C:\Nyasha_Planet\LMX_build2_archive_20261204\codex_fix250generationchain01-wt\sol-m8-values-20261113-01` — worktree delta snapshot |
| `sonnet-5v` | `3cd85ac9236868c6a8bef18e632d7128397e8071` | `C:\Nyasha_Planet\LMX_build2_archive_20261204\codex_fix250generationchain01-wt\sonnet-5v` — worktree delta snapshot |
| `sonnet-parser-docs` | `d88717390c9921afb5a9e5384f18c01cfeab1655` | `C:\Nyasha_Planet\LMX_build2_archive_20261204\codex_fix250generationchain01-wt\sonnet-parser-docs` — worktree delta snapshot |
| `lmx_fable_docs` | `241f42180590b94d8d53b059ea07a1b8c5a70578` | `C:\Nyasha_Planet\LMX_fable_docs` — worktree delta snapshot |
| `lmx_g1` | `4b0fa447135462a7faec74405c0db1da4f3f68b1` | `C:\Nyasha_Planet\LMX_g1` — worktree delta snapshot |
| `lmx_haiku_tools` | `78b427cb20a4967f3f91f18cb2797a7db8d71b26` | `C:\Nyasha_Planet\LMX_haiku_tools` — worktree delta snapshot |
| `lmx_openrouter_dictionary` | `ff5ba61cdcc570c82f6a83488345fd7faab1d619` | `C:\Nyasha_Planet\LMX_openrouter_dictionary` — worktree delta snapshot |
| `lmx_opus_entry` | `78b1eac8696d489cd662320adb3c0699caf9890e` | `C:\Nyasha_Planet\LMX_opus_entry` — worktree delta snapshot |
| `lmx_opus_graphroot` | `81a72754a6bd5ff914826d1f83901c7d16548a13` | `C:\Nyasha_Planet\LMX_opus_graphroot` — worktree delta snapshot |
| `lmx_opus_interp` | `ddf6bf539a854d14bcf66f2257e41255ef228e26` | `C:\Nyasha_Planet\LMX_opus_interp` — worktree delta snapshot |
| `lmx_opus_kinds` | `bce7aa2aa552ab8ce7524edde81deb1a023206c0` | `C:\Nyasha_Planet\LMX_opus_kinds` — worktree delta snapshot |
| `lmx_opus_s1_1` | `8d23d7858b91022bdefa7a016cac2c9e57d3bc7f` | `C:\Nyasha_Planet\LMX_opus_s1_1` — worktree delta snapshot |
| `lmx_opus_s2` | `44a943a1b892664c33df8da09b4a59c38a63230f` | `C:\Nyasha_Planet\LMX_opus_s2` — worktree delta snapshot |
| `lmx_opus_s2main` | `33794730e9300c7c1ef2dd9f5c038a837987f4af` | `C:\Nyasha_Planet\LMX_opus_s2main` — worktree delta snapshot |
| `lmx_opus_s3` | `5698802129bdf072ffda56c9f0c4a6750c807be9` | `C:\Nyasha_Planet\LMX_opus_s3` — worktree delta snapshot |
| `lmx_opus_s3p2b` | `5546769a5b81c49dbf3c080095d99f5f90661673` | `C:\Nyasha_Planet\LMX_opus_s3p2b` — worktree delta snapshot |
| `lmx_opus_success` | `6751de80ca062f6bc8d807f1f3dfd4d1f145c858` | `C:\Nyasha_Planet\LMX_opus_success` — worktree delta snapshot |
| `lmx_sonnet_addr` | `917464a359724b81cc94d7f69dbf0aa64a7777ba` | `C:\Nyasha_Planet\LMX_sonnet_addr` — worktree delta snapshot |
| `lmx_sonnet_arraywrite` | `bdef0622b00682b504bc0d089fa1a3fecb7d175b` | `C:\Nyasha_Planet\LMX_sonnet_arraywrite` — worktree delta snapshot |
| `lmx_sonnet_decl` | `611ecec2349435747305babd5b8decb9a57ff15e` | `C:\Nyasha_Planet\LMX_sonnet_decl` — worktree delta snapshot |
| `lmx_sonnet_fieldpaths` | `91496e629319c3985343bf2bbc640a0a3d703581` | `C:\Nyasha_Planet\LMX_sonnet_fieldpaths` — worktree delta snapshot |
| `lmx_sonnet_unitroots` | `0f6609ee80fc4424d520733531341ec865ab9386` | `C:\Nyasha_Planet\LMX_sonnet_unitroots` — worktree delta snapshot |
| `luna-get-spec-rule` | `28fe9c6e83ad2a77b550374d3f50966f7e42e888` | `C:\Users\mtkra\.codex\worktrees\luna-get-spec-rule\LMX` — worktree delta snapshot |
| `luna-physical-atomic` | `77248dbf6211706e41c6f15d628a3c5dd3c6430b` | `C:\Users\mtkra\.codex\worktrees\luna-physical-atomic\LMX` — worktree delta snapshot |
| `sol-native-profiles` | `23a9f989b151dc6ec0c4bf046c14f4eb92f366a7` | `C:\Users\mtkra\.codex\worktrees\sol-native-profiles\LMX` — worktree delta snapshot |
| `terra-array-publish` | `135a8617b8ad13cd2460fac3d44ec91f84134286` | `C:\Users\mtkra\.codex\worktrees\terra-array-publish\LMX` — worktree delta snapshot |
| `terra-array-snapshot-test` | `6f37431ceb208bb2403346070febda1ebbcff3ee` | `C:\Users\mtkra\.codex\worktrees\terra-array-snapshot-test\LMX` — worktree delta snapshot |
| `terra-bootstrap-occurrence` | `4b80f2d274150ca098a9c62e1c0a70d1c8259e02` | `C:\Users\mtkra\.codex\worktrees\terra-bootstrap-occurrence\LMX` — no-checkout HEAD snapshot |
| `terra-bootstrap-selectors` | `4c86b66f514488b8fa9451233306021643821d43` | `C:\Users\mtkra\.codex\worktrees\terra-bootstrap-selectors\LMX` — no-checkout HEAD snapshot |
| `terra-exit-catalog` | `84a50fc906701a43bfc9fe4ffab3109ec5c775e9` | `C:\Users\mtkra\.codex\worktrees\terra-exit-catalog\LMX` — no-checkout HEAD snapshot |
| `terra-fixture-stale` | `f68f299b973226392609ad5308805ce054d65ff5` | `C:\Users\mtkra\.codex\worktrees\terra-fixture-stale\LMX` — worktree delta snapshot |
| `terra-joinleft` | `a0c70780b5c211d7a32f0ed761f15f9c344d03e3` | `C:\Users\mtkra\.codex\worktrees\terra-joinleft\LMX` — worktree delta snapshot |
| `terra-p2` | `a2558994b38fa75fa6739c5795de7a4bb2ee306c` | `C:\Users\mtkra\.codex\worktrees\terra-p2-diagnostic\LMX` — new-history private commit |
| `terra-p6-exit-flow` | `b3569a6ef3fc7c662bfa1a5f4ee7eeb9620efb98` | `C:\Users\mtkra\.codex\worktrees\terra-p6-exit-flow\LMX` — worktree delta snapshot |
| `terra-p6-merge` | `e0ae352a2ae120d6635491a2f96062b82d35ad6a` | `C:\Users\mtkra\.codex\worktrees\terra-p6-merge\LMX` — worktree delta snapshot |
| `terra-p6-sequence` | `696927545992468f9565b15ddb6de54079afbbcb` | `C:\Users\mtkra\.codex\worktrees\terra-p6-sequence\LMX` — worktree delta snapshot |
| `terra-p6-thread-start` | `8f3f45adf2f1e14c8af3f4a2eb8b3b97814b2bd5` | `C:\Users\mtkra\.codex\worktrees\terra-p6-thread-start\LMX` — worktree delta snapshot |
| `terra-p6-trace` | `5698aaf151c164440d7dd3a928bf396531c97639` | `C:\Users\mtkra\.codex\worktrees\terra-p6-trace\LMX` — worktree delta snapshot |
| `terra-runningwork` | `6e2c887e838496ebfd435c1e7cd4c4a734bae1ea` | `C:\Users\mtkra\.codex\worktrees\terra-runningwork\LMX` — worktree delta snapshot |
| `terra-s9-alternative` | `508a21f51866d6f51df23c1542be84bb6f4ddb3c` | `C:\Users\mtkra\.codex\worktrees\terra-s9-alternative\LMX` — no-checkout HEAD snapshot |
| `terra-s9-diagnostic` | `5c8dd93783e9a64c3db38c0cb64db8a752aa789a` | `C:\Users\mtkra\.codex\worktrees\terra-s9-diagnostic\LMX` — worktree delta snapshot |
| `terra-square-graph-docs` | `bff2ab85f31dfbf0ec354a303001d5c0731368f2` | `C:\Users\mtkra\.codex\worktrees\terra-square-graph-docs\LMX` — worktree delta snapshot |
| `terra-owner-packet-saved` | `6f30491a045feffa3e3efb9796f32d6d4f943dfd` | `C:\Users\mtkra\.codex\worktrees\terra-p6-merge\LMX` — private ref snapshot |
| `terra-value-sequence-bd750` | `ffb3c90648f1508a41895dee37260d8a3a0fcb52` | `C:\Users\mtkra\.codex\worktrees\terra-p6-merge\LMX` — private ref snapshot |
| `terra-value-sequence-saved` | `d51c859bd3d1ddcba316d1f2e9cdfc63a8adf162` | `C:\Users\mtkra\.codex\worktrees\terra-p6-merge\LMX` — private ref snapshot |
| `luna-address-fixtures` | `336221083ca38c5e4f198dd80c47f122aadb21e2` | `C:\Users\mtkra\.codex\worktrees\luna-p6-badmethod-reach-20261211\LMX` — private ref snapshot |
| `stash-01-eabc8b03-working` | `45c8c7e98befce656adcd9bd153771bcebcd4813` | `legacy stash: On main: [codex] Preserve Windows edits for pull 2026-12-11; C:\Users\mtkra\.codex\worktrees\terra-p6-merge\LMX` — stash working tree snapshot |
| `stash-02-f21b9ec2-working` | `05d3cd2bbad740d3a7136abc160de746be8f19b1` | `legacy stash: autostash; C:\Users\mtkra\.codex\worktrees\terra-p6-merge\LMX` — stash working tree snapshot |
| `stash-03-24388030-working` | `1117cd79226de00bac6bba6dbfe9734a2647d216` | `legacy stash: On main: Preserve local LMX drafts during main fast-forward; C:\Users\mtkra\.codex\worktrees\terra-p6-merge\LMX` — stash working tree snapshot |
| `stash-04-e0e52df7-working` | `cba68da58cbba36a15f8c411575711b6fa67bf7b` | `legacy stash: On main: [codex] Preserve Astra drafts before slice362 integration; C:\Users\mtkra\.codex\worktrees\terra-p6-merge\LMX` — stash working tree snapshot |
| `stash-04-e0e52df7-untracked` | `b04157663f47f8efb1527b67a57dbaad9dabe301` | `legacy stash: On main: [codex] Preserve Astra drafts before slice362 integration; C:\Users\mtkra\.codex\worktrees\terra-p6-merge\LMX` — stash untracked snapshot |
| `stash-05-53a2e0c9-working` | `84759dd5f3e93b33cb03569ad3a17b1c5f6202ee` | `legacy stash: On fable/grokbot-174-c0: c0 D-50 INT LT WIP before D-51 fold; C:\Users\mtkra\.codex\worktrees\terra-p6-merge\LMX` — stash working tree snapshot |
| `stash-06-0b78eac4-working` | `fa63ae406d0cdeefb921f05f401bb39464433d37` | `legacy stash: On fable/grokbot-174-c1: WIP -174 c1 DEREF aside for c0 D-50; C:\Users\mtkra\.codex\worktrees\terra-p6-merge\LMX` — stash working tree snapshot |
| `stash-06-0b78eac4-untracked` | `aba111fd0b66aff9d2ba31f8ea992bdc12d95a2d` | `legacy stash: On fable/grokbot-174-c1: WIP -174 c1 DEREF aside for c0 D-50; C:\Users\mtkra\.codex\worktrees\terra-p6-merge\LMX` — stash untracked snapshot |
| `stash-07-d6b2a750-working` | `24e77f1966bee86f26b17edbb3150db29e10a87f` | `legacy stash: On fable/grokbot-161-d43: WIP D-43 misc; C:\Users\mtkra\.codex\worktrees\terra-p6-merge\LMX` — stash working tree snapshot |
| `stash-07-d6b2a750-untracked` | `e3770ec897fe7a835cf14190485dd635bde2df94` | `legacy stash: On fable/grokbot-161-d43: WIP D-43 misc; C:\Users\mtkra\.codex\worktrees\terra-p6-merge\LMX` — stash untracked snapshot |
| `stash-08-c519deff-working` | `7e6b3646c998f99fc3d02a77af47bbedbcd3f049` | `legacy stash: On fable/grokbot-merge-override-161: WIP misc aside for D-45; C:\Users\mtkra\.codex\worktrees\terra-p6-merge\LMX` — stash working tree snapshot |
| `stash-08-c519deff-untracked` | `bb85bd4a4974bd83b8580d3eeb8ce1de95851462` | `legacy stash: On fable/grokbot-merge-override-161: WIP misc aside for D-45; C:\Users\mtkra\.codex\worktrees\terra-p6-merge\LMX` — stash untracked snapshot |

Основные срезы: `primary` — прежние 6438 рабочих файлов основной копии; `terra-joinleft` — незавершённые P0 left/right joins; `terra-p6-merge` — смешанный S9/exit/adjacency WIP; `terra-p2` — a255, опубликованный отдельно от main; `luna-address-fixtures` — source-only reach/signature. `stash-*` сохраняют отложенные данные; пустой working-снимок с соседним untracked не означает потерю этих файлов.

Назначение и уровень проверок описаны в разделах 3–7. Сохранение старых опытов не разрешает возобновлять прежнюю линию. Противоречащие последним уточнениям exploratory snapshots не становятся действующей нормой.

Архивные имена локальных ветвей и OID перечислены в карте, `legacyLocalRepositories` и `legacyRefInventory`, вместе с absolute common Git paths и checkout paths. Прежний общий Git: `C:/Users/mtkra/.local/share/LMX/history-backups/20261211-cutover-20261211T231811Z/legacy-common.git`. Старые aliases с прежними parents не отправлялись в GitHub; приватные варианты сохранены новыми WIP refs. Уже вошедшие в main и superseded кандидаты отмечены отдельно.

У независимого `luna-p6-public-receivers/LMX` исправлен alternates: он указывал на новый primary, где старый HEAD отсутствует. Теперь он читает legacy object store. Файлы и индекс не менялись. Для обнаруженных старых самостоятельных GitHub clone отключён pushurl; публикация выполняется только из нового primary.

Административная опись и raw index copies: `C:\Users\mtkra\.local\share\LMX\history-backups\20261211-save-wip-234245Z`. Размеры clone/mirror в разделе 2 измерены до WIP-публикации; после неё размер не измерялся. Полная публичная квитанция исходного rewrite остаётся отдельным незавершённым пунктом: эта карта сохраняет WIP и не подменяет её.

Ниже — передача на момент первоначальной остановки. Формулировки «не опубликован» для P2/P0 теперь означают «не включён в основной принятый код»: наличие WIP refs отражено выше и не добавляет semantic/native PASS.

## 1. Роли, адреса и порядок работы

- Sol — архитектура, распределение и приёмка. Чат `01a23d11-5245-7c83-88d4-136c467a9b65`.
- Terra — основной кодинг, может распределять реализацию между своими помощниками с доступом к MCP. Чат `01a1f0a7-0f8c-7462-9ce7-1b791593a79a`.
- Luna — простые правки, fixtures, документация. Чат `01a26459-84a9-7572-b527-db53f04d7801`.
- Astra — архитектурные вопросы. Чат `01a238d5-19bf-7591-9c6a-092f62767ad8`.
- Исполнитель административного rewrite на другой машине: host `durable`, чат `6b05a34b-6c30-83e8-b6cf-b552068d103b`. Последнее состояние — работа закончена, архивы сохранены, новых поручений нет.

В обычной пересылке не задавать `model` и `thinking`: настройки выбирает пользователь. Sol не запускает встроенных субагентов или ревьюверов. Ревью проводит давший поручение.

При продолжении прочитать [to_sol.md](to_sol.md), [AGENT_RULES.md](AGENT_RULES.md), [AGENTS.md](AGENTS.md), [инструкцию службы](tools/lmx_dev/USAGE.md), [work_plan.md](work_plan.md), [передачу Astra](from_astra.md) и нужный дизайн. История Git меняет OID и ссылки на результаты, но не содержание `work_plan.md`. План и текущие документы сохранены при rewrite побайтно.

Ядро развивается в `lmx-dev/kernel-draft/`; `src/` — только после принятой самосборки. Новые исходники и fixtures пишутся на L2; временные Python bootstrap и служба имеют отдельное разрешение автора. Авторские сценарии, черновики и передачи не хранить в `build/`: там только воспроизводимые результаты. Код между checkout передавать через Git. Чужие изменения не сбрасывать.

## 2. Точное состояние Git после переноса истории

Публикация нового графа **уже выполнена**, миграция активных Windows/WSL копий закончена. Техническое окно cutover было снято до команды остановиться. Текущая пауза — решение автора, а не незавершённая блокировка Git.

| Обозначение | OID |
| --- | --- |
| Последний исходный опубликованный `main`, S | `0053a3b090babbcb56936d9c7cc55414313a62a5` |
| Переписанный и опубликованный `main`, N | `afd2be58cba83db9a2a056dbc217131a83a4fed3` |
| Общее точное дерево S и N | `a17b29122d4701bfa9361b2f61a9b753e3adb28a` |

На момент передачи основной checkout `C:/Nyasha_Planet/LMX` — ветка `main`, HEAD N. До добавления этой передачи: 23 изменённых tracked файла и 6415 nonignored untracked файлов, всего 6438 рабочих файлов. Индекс не содержит staged изменений.

Контроль до записи `from_sol.md`:

- SHA-256 raw index: `51ebd27f4c47b73ea60e9c31716398ce64c6612cb835e9a0fb57cbd55c87d1bb`.
- SHA-256 `git status --porcelain=v1 -z --untracked-files=all`: `873b5a437c015e94b77f8bab83584700e5a854b005437445574cf99bdb602ca6`.
- SHA-256 рабочего binary diff, проверенный при cutover: `89cf97442da2f6b9fbc76a741006583a9fe8c35e7f0672559cdf3e1e9c48fd86`.

Эта передача — отдельный новый файл. Не включать остальные рабочие изменения в её будущий коммит.

WSL `/opt/apps/LMX` также переведён на `main` N; tracked дерево было чистым. Сохранены три прежних `executor-mail-{stderr,stdout,verdict}.bin`. При завершении cutover общий `machine.lock.d` отсутствовал, pinned запусков не было. Normal origin GitHub у активных новых копий включён.

### Что именно опубликовано и проверено

[Утверждённый план](HISTORY_REWRITE_PLAN_2026-12.md) остаётся основанием. Граница по времени коммитера: **2026-12-01 03:00:00 UTC**. Orphan и squash не применялись.

- Проверен исходный граф из 6427 commits; сохранены 2122 commits. Независимо сверены 2122 пары метаданных и parent lists, 2120 tree pairs. Текстовые снимки вне утверждённого удаления и порядок родителей сохранены.
- Удалены из публикуемого графа только 1645 утверждённых исторических binary OID, которых нет в текущем дереве. Суммарно 922006096 raw bytes. Защищённые текущие blobs не затронуты.
- Атомарный push изменил 15 writable refs и удалил 142. Для всех 157 refs были явные old-OID leases. После публикации полный writable refset совпал с принятым результатом. Служебные PR refs не записывались.
- Исходный и новый полные архивы прошли `fsck`; восстановление исходного архива и независимость нового клона проверены.
- Один недействительный после rewrite заголовок `gpgsig` удалён из нового commit object; оригинал сохранён во внешнем архиве.

**Размеры измерять раздельно.** Свежий полный bare clone из GitHub: pack 477712269 B, Git files 480894766 B. Свежий полный mirror всех объявленных refs: pack 796069916 B, Git files 801959250 B. Оба — без shallow и alternates, `fsck=0`. Mirror использовал локальные reference stores при получении, затем `--dissociate`; итог независим.

Последнее наблюдение GitHub API: `size=1589591` KiB, `pushed_at=2026-12-11T23:16:22Z`. Это около 1,6 GB и **ещё не подтверждает уменьшение серверной метрики ниже 1 GB**. Полный доступный mirror уже меньше границы. Не выдавать размер локального pack за серверный размер.

Три read-only refs GitHub продолжают удерживать часть прежней истории:

```text
refs/pull/1/head b06ddf16746fd262a14ca5a5c4dd58e401559776
refs/pull/2/head 76316a540d41f6c43dc95402d2e48cebe767ca6c
refs/pull/3/head 710bf39437e54711057d7665f5aa28a8f938e4d1
```

Старый `refs/pull/1/merge` после публикации исчез. Не утверждать, что старые объекты полностью стёрты со всех серверных refs/cache. Удаление репозитория, уничтожение PR/обсуждений, сообщения GitHub Support и повторное переписывание не поручены. Для последующих бинарных индексов предусмотрен `binary-only`, без нового среза текстовой истории по дате.

### Архивы и локальные квитанции

Основной каталог последнего исходного среза:

```text
C:/Users/mtkra/.local/share/LMX/history-backups/20261211-source-0053a3b0/
```

В нём:

- `LMX.git` — полный исходный public archive S, 161 исходный ref, `fsck=0`.
- `received-report.json` — полная карта commits/refs/удалений; SHA-256 `351f3c76f06c6091e90ded714a4f0d7e4e242db4a9a481241cf6a782c3972852`.
- `publication-receipt.json` — фактический argv атомарного push, leases, времена, exit 0 и совпавший post-refset.
- `independent-graph-verification.json` — независимые проверки графа и деревьев.
- `independent-inventory-receipt.json` — все употребления удаляемых OID пересчитаны; protected intersection 0.
- `independent-approved-manifest.json` — SHA-256 `6ccd8d8182e08d8797e8982686e63403ae22a9ff37077e317091b839766ba3fa`.
- SHA-256 списка удалённых OID: `89e726387be10258591b8a9cef478fb30c2cc7858c899e17bd8d6900c9806bfd`.
- `import-staging.git` — административный staging, использованный для публикации; не выдавать его alternates за независимый backup.

Квитанции свежих GitHub clone/mirror:

```text
/opt/apps/LMX-history-preflight-945ee95f/post-publication-receipt.json
/opt/apps/LMX-history-preflight-945ee95f/post-publication-mirror-receipt.json
```

Сохранение частной работы:

- ZIP: `C:/Users/mtkra/.local/share/LMX/history-backups/20261211T205703Z/LMX-working-data.zip`, SHA-256 `dac96aff89cc6f9e237f15a34ee8142fda8896063a0ede3f3ae883dd4f60b364`. Все 6438 файлов, 186539926 B проверены по CRC, SHA, размеру и mtime. В сводном `selectedFileBytes` манифеста безвредный 0; полный per-file список верен. Архив после проверки не исправляли.
- Полная частная metadata-копия: `C:/Users/mtkra/.local/share/LMX/history-backups/20261211-private-preserve-224531/common.git`, 2199408649 B, все source/destination SHA совпали, `fsck --full=0`.
- **Фактически использовавшийся прежний Windows common Git** теперь в `C:/Users/mtkra/.local/share/LMX/history-backups/20261211-cutover-20261211T231811Z/legacy-common.git`. Сохранены и `git worktree repair` переподключены 58 linked worktrees; их HEAD, индекс и физические файлы проверены. Private refs и stash сохранены.
- Для старого common только main-specific `config.worktree` переведён в bare без `core.worktree`. Общий config linked worktrees не ломали. Старые origin URL и pushurl заменены на `disabled://legacy-history`.
- Прежний WSL Git: `/opt/apps/LMX-history-preflight-945ee95f/cutover-20261211T231920Z/legacy-wsl.git`; рядом before/after и backup трёх untracked файлов. Публикация старого origin отключена.

Архивы не удалять и не перезаписывать remirror. Не возвращать legacy refs в новый primary. Для переноса старого частного среза создавать новый commit с новым родителем и получать только новый граф; не merge старой истории.

### Неоконченный административный пункт

Планировался обычный docs commit с публичной квитанцией и картой соответствий в `dev/history_rewrite/`, плюс статусная строка в `HISTORY_REWRITE_PLAN_2026-12.md`. **Он не создан и не опубликован.**

При последней проверке `/opt/apps/LMX-history-preflight-945ee95f/LMX` чистый, HEAD N; `history-receipt-ready.json`, `dev/history_rewrite/RECEIPT-2026-12-11.md` и новая карта отсутствуют. Не считать прежний план запуска или усечённый tool output доказательством commit/audit. Полная фактическая карта уже есть во внешнем `received-report.json`. По возобновлении можно подготовить небольшой обычный commit из этих проверенных данных и проверить документацию. Rewrite повторять для этого не нужно.

## 3. Принятые документы и MCP

Последний исходный docs commit `0053a3b0` уже входит в N через карту. Содержание документов не изменилось при rewrite. Объединение Luna/Terra охватило BRACKET_SUBPARSER RU/EN, источник/генерацию grammar, short GRAMMAR, EXPRESSION_ALGORITHM, P4, SQUARES, superseding note в COMPILE-REFUSALS, PORT, NO-SPACE, work_plan, manifest и catalogue.

Действующие решения автора:

1. При обычном INDEX открывающая `[` непосредственно примыкает к полному левому выражению, в том числе после `)` и `]`: `a[i]`, `f()[i]`, `a[i][j]`. Разрыв в уже распознанной индексной роли — диагностика; нельзя превращать такой отказ в успешный альтернативный Array literal.
2. Требование примыкания к `\` **отозвано**. `struct\[i]field` и `struct\ [i]field` допустимы в роли выбора вхождения. Правый стык `]field` обязателен для этой записи.
3. Исправленный автором пример пути по неровному массиву: `struct[ii] \ [i] \ [j] \ [k]`. Пример без исходного `[ii]` отозван.
4. Части пути должны оставаться редактируемыми в общем графе после удаления исходного текста. Одного Python AST недостаточно.
5. `[k]field` — Structure с головой `[`, графом выражения `k` и последним физическим атомом `]field`. Старое хранение одним атомом с составным NAME признано дефектом P0. Индекс может быть выражением, включая доступный Frame `myIndex()`.
6. `[k] field` должно отличаться. Арность неоднозначного `f(struct ... [k] field)` не определять эвристикой. TYPE/admission, число недостающих formal и пробное исполнение не выбирают границы выражений.
7. Самостоятельный Array, авторский triple `method(@(@A, @B) @(@A, @B) [@A, @B])` и квадратные операции имеют собственные роли. У triple должны быть три actual.

Норма выдаётся MCP rule `syntax.square_occurrence_graph`, текст и SHA сверены с источником. Последний exact section SHA-256: `834b6446eff43c7c5efa32ae1b50e63fbbfe55ac04319720a3016a475c6c7709`.

Приёмка объединённых документов на исходном commit:

```text
/opt/apps/lmx-docs-final-0053a3b0/LMX/build/lmx_dev/docs-checks/20261211-194953-ff828fb8a805/report.json
SHA256 5b936e9db59daa5349cee259d8f38b8bc3ebdcfc2d76d2026239ab7269ef6c4d
```

8/8 PASS, `stale=false`, 15 путей. Полный own-root stdio Python MCP: 9 tools, 107 rules exact source/text/hash, отдельная проверка нового rule. Для N в чистом новом клоне также прошёл 8-check audit `20261211-200914-127b211019bd`; source fingerprint обоих принятых снимков `79796ecd886ef1339bc1bf72106092ee6c0cf3b75a619ce82841d35daee0969b` совпал.

HTML Astra опубликован исходным `7cadea4a438881f64f29dadbef0bee6ac1f43de3`, теперь mapped ancestor: `html/LMX_grammar.{ru,en}.md`. Его docs audit 8/8, Pages run `48888645775` success; опубликованные RU/EN байты сверены с исходниками. Это не доказательство реализации нового P0.

Предыдущие Windows audits с timeout 600 s на `git ls-files --eol` не PASS. Первый Linux audit с ROOT.parent `/opt/apps` случайно увидел внешний `lingvamyxa/Lingvamyxa_spec.txt` и отказал; внешний snapshot не исправляли, приняли повтор в действительно изолированном родительском каталоге. Эти отчёты сохранены отдельно.

## 4. Завершённый bootstrap Array actual → `@[]int`

Поручение автора по временному Python bootstrap выполнено и опубликовано исходным `000f29817fc11011dcca0f588b6b574f139cdff8` (теперь mapped ancestor N).

- Любой уже типизированный Array VALUE — name/path, literal, вычисленный результат — может передаваться в совместимый typed pointer-to-Array formal. Для admission строится виртуальный pointer к фактическому Array TYPE и используется обычная проверка совместимости.
- Передаётся тот же descriptor/экземпляр, один раз. Нет дополнительной копии Array, отдельной pointer cell или второго `@`. Готовый совместимый pointer идёт прежним путём.
- Literal получает Array hint принимающего TYPE и создаётся один раз. Обычная передача `[]int` по значению сохраняет независимую копию.
- Текущий bootstrap держит allocations append-only в LmContext через later actuals и синхронный вызов. Это не общее продление чужого owner после rewind/release.

На точном старом SHA прошли 6 targeted и 3 штатные call regressions в WSL, GCC 11 C99. Были обычные unused warnings; zero warnings не заявлялись. Runtime exit 0, stderr пуст. Проверены implicit/explicit/indirect alias, producer/lazy ровно один раз, порядок later actual, literal, сохранение identity, value-copy и отказы element/shape.

Квитанции: `/opt/apps/LMX/build/lmx_dev/terra-bootstrap-array-000f-receipt.json` (SHA-256 `c52a562f4b4ea16b635a5c0b89a5a3663ac5f4189e5ab059c55ffa06cdee4a32`) и `terra-bootstrap-call-000f-receipt.json` (`753cf8e468555250e3c98d2bcffaede3d70029a0ec615d9ce6953774c01da98a`). Старые SHA проверок не переименовывать в exact-N PASS.

## 5. P2 labels/jumps: проверенный срез, ещё не опубликован

Новый чистый managed/attached checkout:

```text
C:/Users/mtkra/.codex/worktrees/terra-p2-new-graph/LMX
HEAD a2558994b38fa75fa6739c5795de7a4bb2ee306c
единственный parent afd2be58cba83db9a2a056dbc217131a83a4fed3
```

16 scoped файлов, 1253+/12−, все 16 blobs идентичны проверенному старому private `163f07ff5b6b554a57d7978be5fef5cfe18ec824`. Старый commit не является parent нового и не импортирован в новый primary как commit. Docs/html/work_plan/catalogue совпадают с новой основой. Старый 163f закреплён в legacy `refs/codex-keep/terra-p2-163f`. P2 не push’или; после паузы его нельзя считать принятым опубликованным main.

Содержание среза:

- В существующей грамматике L1 — Frames `l1_label(identifier)` и `l1_jump(identifier)`. P2 печатает C label/goto, допускает forward refs, проверяет missing/duplicate и function scope.
- Bare видимая обычная функция с зарезервированным именем даёт явный collision refusal. `Normal\l1_label(...)` остаётся обычным qualified вызовом. Internal формы включаются только `bind_l1`, обычный source bind не расширяется.
- Binding control guard действует только в CODE, не перехватывает DATA declaration.
- Старый 5-argument `Binding.find` сохранён отдельным wrapper. `find_checked` имеет обязательный status actual и очищает удержанное DATA поле после копирования; не сохраняет адрес вышедшего stack-local. Allocation failure не превращается в not-found в checked callsites.
- `L1EmitExpr.path_call` требует реальные `\` между именами, не съедает `+` и следующий call как продолжение пути.
- LowerControl writer и fixtures/CASES. В срез не включены S9, exit carrier, left join и failing triple registry.

Sol просмотрел production diff. Есть fault fixtures, но реальная allocator fault injection не выполнялась: общего доказательства OOM нет. P5 всё ещё обязан строить переходы через finally, инициализацию и освобождение кадров. Наличие goto не реализует throw/catch/finally.

### Фактические проверки старого 163f

Все paths ниже относительно `/opt/apps/LMX/build/kernel-draft/`:

| Case | Report | SHA-256 report |
| --- | --- | --- |
| `lower_control_roundtrip` | `verification-20261211-224636-d7af0bf266cb/report.json` | `83cf9ce35f19ad021efee55317eb2d0c303c25379c904563883b271a8cd165c5` |
| `l1_binding_jump` | `verification-20261211-225431-916328bee378/report.json` | `c07392593596ed086185a5c3aacc46ec0909e6ffaa8704e2c3dbc2a375409b35` |
| `l1_control_flow` | `verification-20261211-225528-c25e6578091d/report.json` | `711c5e4baa62112f20b307434171fe7ce909208af82ad32f95e82c5f20c4c558` |
| `binding_find_compat` | `verification-20261211-225626-f862b077c41b/report.json` | `cc377d3c88e59188e249ae3b4a3f50df0934e8f971f83a2281fbc12f7a5c9a81` |

Все PASS, `stale=false`, service/compile/execute 0/0/0, warnings 0, Git и входы до/после совпали. Три последних case имеют 0 пропусков PSS sampling. Их source input SHA-256 `223169b29edbc303294347743917ada58b803ea40e9e057d636dff8ee839056f`.

Instrumented roundtrip **реально записал L1 на диск, закрыл, повторно прочитал обычным P0**, затем Binding→P2 сохранил C. Именно этот C отдельно собран pinned TinyCC и исполнен, compile/run 0, stdout/stderr пусты:

- L1: `/opt/apps/LMX/build/lmx_dev/terra-163f-lower-control-roundtrip-emitted.l1`, SHA-256 `7b61783aeefc05ecddcab2cb56697a699e6c1e0d06ba618d4b3ace5db636470d`.
- C того же прохода: `...-emitted.c`, SHA-256 `981fa8a75ac8a862fbd4b2901d51f7472709158a36cd4923e955fd4c5372c134`.
- ELF SHA-256 `d8e09e03569aed96b71ad28db33fe04a88498fc4285c529f2a43c67b265b81dd`.
- `terra-163f-lower-control-roundtrip-native-status.json`, SHA-256 `147c89246a4a345bb0a8dbd6b366c0894e4d42b914bbe478e8229f32b1ed465c`.
- Roundtrip sampler: 92 samples, **1 incomplete** (PID 809 исчез); пик полной пробы 675411968 B. Абсолютное покрытие памяти не доказано.

При продолжении проверить новый parent, точный scoped diff и byte-equivalence входов. Не превращать старые квитанции в exact-a255 PASS. Перед остановкой Terra ждала обычный docs receipt commit Sol; он не появился. Можно сначала закончить административную квитанцию либо согласованно публиковать P2 на фактический fresh main. Только обычный FF, без старых parents и без нового rewrite.

## 6. P0 left join / right `]field`: незавершённый исходный WIP

Сохранённый старый checkout, подключённый к legacy common Git:

```text
C:/Users/mtkra/.codex/worktrees/terra-joinleft/LMX
HEAD 28157a419ed2f327eb9947557a5c75838f39cb92
```

На момент остановки изменены tracked:

```text
lmx-dev/bootstrap/check_kernel_draft.py
lmx-dev/kernel-draft/kernel/binding.lm2
lmx-dev/kernel-draft/kernel/builder.lm2
lmx-dev/kernel-draft/kernel/extent.lm2
lmx-dev/kernel-draft/kernel/fields.lm2
lmx-dev/kernel-draft/kernel/printer.lm2
lmx-dev/kernel-draft/kernel/typing.lm2
```

И untracked:

```text
lmx-dev/kernel-draft/kernel/square_parts.lm2
lmx-dev/kernel-draft/tests/p0_right_tail.lm2
lmx-dev/kernel-draft/tests/p0_square_terminal.lm2
```

Не удалять/не reset/не clean этот checkout. Исходный checkout не мигрирован. Снимок выбранных файлов сохранён в WIP-ветви `wip/paused-20261211/terra-joinleft`; это не runtime-приёмка.

До них сохранён прототип left adjacency `e483c4e43...` и уточнение transfer `de2b694bd614ac98dc9277371fdcd16dfc3ed873`. Это source WIP, не runtime PASS. Идея — приватный nominal marker TYPE в canonical root и raw/base APIs Names, без увеличения каждого обычного Lmx. Требуются согласованные Fields/Parser→Builder→Names→Printer→GraphTransfer изменения. Canonical marker живёт в общей canonical arena; GraphTransfer между разными canonical roots отказывает.

Причина: действующий P0/clean graph терял adjacency после `)`/`]`, старый `parser_set` намеренно сравнивал такие записи как одинаковые. Python syntax по token positions различает, но bootstrap graph projection также терял различие. Текстовая эвристика в Expression или скрытая side table P5 не решает договор общего графа.

Новый right-tail WIP пытается сделать общий `[k]field` во всех ролях, не только после `\`. Terminal добавляется **после semicolon segmentation и до made**. `SquareParts` даёт view над исходными physical slots и end-exclusive диапазон индекса без terminal; Extent/Binding/Expression должны читать bounded range. Нельзя менять parent/length исходного graph или копировать его ради диагностики.

Последний source статус от Terra:

- `SquareParts.view/base` различает absence, invalid и allocation refusal. Terminal-intern status проведён через `Builder.classify → settle` и три production Typing callers. Legacy pointer-returning wrapper сохранён; его 0 неоднозначен, не использовать как доказательство отказа выделения.
- Это не доказывает полную OOM-цепочку `Builder.word.base`, axes и Extent. Инъекций и native не было.
- Полный Binding occurrence provider не готов. Два known-path seam дают `occurrence_role_unsupported` даже на допустимых формах; unknown/sys/multipart могут продолжить старым outcome=2. Полный fail-closed не доказан.
- Dynamic TYPE/occurrence, реальные физические graph/TYPE/Printer roundtrips не исполнялись. Проверены только `parse_source`/Python AST.
- Не покрыты внешний graph codec, rollback `Names.rename` под Checkpoint, allocator cleanup, все quotes/Unicode/multiline и прежние matrix/slice/Mix fixtures. Checkpoint восстанавливает heads, но не журналирует in-place rename.
- `Graph.copy_slots` копирует values и сохраняет NAME у destination slots; это не доказательство relocation metadata. Names keyed по raw slot, готового общего rekey нет. Ownership.splice переносит chunks без смены адресов; GC nonmoving. Нельзя выводить готовый resize обычной Structure из resize character/scratch Array.

### Последний ответ Astra по составным TYPE

Это архитектурное предложение на основе норм, **не прежняя цитата автора и не native результат**. Terra внесла его простые случаи только в исходный WIP:

- `struct[ii]field`: одна square с head `struct[`, expression graph `ii`, terminal `]field`. P0 хранит оба стыка; допустимость роли решает потребитель.
- `[n]@int`: `@int` — целое слово; graph n и terminal `]@int`. `[5]@` также допускается без основы.
- `[n]@(N)T`: первая square без terminal; продолжение `@` с прикреплённой `(N)` и `T` сохраняется целиком в составной голове. Отдельный `]` не добавлять.
- `[n]@[m]T`: первая square без terminal; продолжение целое. Вторая square head `@[`, graph m, terminal `]T`. TYPE-порядок `[n]`, `@`, `[m]`, `T`.
- Прикреплённые части после удаления исходного текста должны отличаться от частей с пробелом; изменить N/m через граф и повторить print/parse. Несколько `@` и прочие формы не обобщать по одному примеру.

Fixtures содержат эти формы, spaced варианты, изменение N/m и `[2]@[3]int` graph→Builder TYPE. Это ожидаемые assertions, не выполненная приёмка.

### Отдельный дефект общей блокировки

Terra не запускала MCP WIP с Windows UNC, указывающим на Linux `machine.lock.d`. `runner.py:143–164` использует holder_report/reclaim; `lock_owner.py:127–133` проверяет PID в текущей ОС. Windows может принять живой Linux PID за отсутствующий и удалить чужую блокировку, и наоборот. Одно предварительное чтение «lock отсутствует» гонку не устраняет.

Не обходить lock. До исправления использовать Linux owner/единое Linux окно для этих проверок. После возобновления оформить отдельный сервисный срез с проверкой cross-OS ownership; не смешивать его с ложным P0 native PASS.

## 7. P6 Array/Binding/exit: что остаётся открытым

Public `sys`, общий Array actual и доставка именованных выходов **не реализованы целиком**. Lazy/multi-owner также открыты. Принятые bounded primitives не закрывают эти пункты плана.

### Address/reach и выражения

Автор: взятие адреса Structure само по себе не ставит её CODE в TranslationWork. Для `@Data` сохранить исходную identity. Для `@BadMethod` в `[]@` достаточно адреса; signature admission не компилирует тело. CODE становится работой при достигнутом известном call или явном включении programmer в entry array. Нативный callback имеет собственный ABI contract.

Различающие fixtures Luna переданы Terra Git-объектами: `p6_address_reach_contract.lm2` и `p6_address_signature_contract.lm2`; их приёмка пока только syntax. BadMethod с корректной сигнатурой и неизвестным CODE должен храниться как data, `keep` вернуть 42; включение его в entries или direct call должно диагностировать неизвестный вызов. Wrong `@Signature` отказывает при передаче без вызова тела.

Фактические исследования старого private пути:

- Binding входил в `@(...)` как DATA declaration и давал S9. Реальный trace подтверждён TinyCC, но это диагностика старого поведения.
- Ordinary `Target\run([@A,@B])` давал worklist `run,A,B`: лишний reach доказан диагностическим case.
- Private staged Binding/Expression для single и square-only прошёл компонентные проверки до **ожидаемого** `array_address_lowering` без частичного L1. Это не исполненный P6 и не public успех.
- Авторский triple, включая опыт с внешними commas в старом graph, оставался E17: free square поглощался как subscript. Отклонённая E17→alternative ветвь сохранена private `1eb642542893ef43f313db80c9d3389ea62ae784`, не запускалась/не публиковалась. Не возвращать её как эвристику по TYPE, `@` или числу formal.

Дальнейшее решение требует нового общего graph/grouping договора и обычных ROLE/actual/formal maps. В worker оригинал graph отсутствует, есть representation/IDs; текущие `e.methods`/synthetic Method/Lowered.record не сохраняют identity исходной Structure. Сквозной owner→product ID fixup/native entry/atomic install пока только проект. Глобальный registry исходных pointers не вводился. `sys.endturn` и выбранный platform loader в kernel не готовы.

### Snapshot, вызовы и именованный выход

Опубликованный исходный `1696dee4874ce3c7527500c64b3a73bea8ef9e45` (mapped ancestor N) содержит bounded `ArrayCommit` и detailed `ArraySnapshot` reason. Commit — owner-local, same canonical TYPE, не более одной dynamic axis, exact length/отдельные проверенные storage; до первой записи проверяет границы, потом Records.put, сохраняет descriptor/parent/TYPE/len/storage. GC fixture удерживает source/destination/snapshot и проверяет прежний A после source A→B. Это узкое подмножество, не общий Array assignment.

Snapshot reasons invalid/retain_refused/copy_refused сохраняют старый capture 0/1 API. Стадия refusal **не доказывает OutOfMemory**: allocation надо отличить от invalid shape/TYPE/region.

Контракт actual: written order, каждый вычисляется один раз; value snapshot до later actual effects, lmx-link сохраняет original. Formal places заполняются после успешной подготовки всех actual, в declaration order. Если подготовка отказала, later actual/body не вызываются; уже совершённые эффекты nested calls не откатываются. Direct call может временно привязать собственный frame в `e.cells` до actual; m=0 чужую binding не очищать, m=1 убрать только свою при завершении области, не освобождая живые aliases. Reference bridge имеет отдельный local Frame и не должен безусловно выполнять cell cleanup direct path.

Именованный выход:

- Доказанное allocation refusal → `OutOfMemory()` без payload/выделения. Static несовместимость TYPE/shape — compile diagnostic; runtime automatic checked admission использует имя `interpreter`. Не вводить новый `ArrayShapeMismatch` и автоматический satisfies для всех native L2 calls.
- Execution-owned state доступен через P5 Ctx; обычные nested calls делят канал, независимый entry имеет собственный state. Noarg name должен сопоставляться между translation units без allocation.
- Лексический catch может стоять до или после call. Выполняются finally только покидаемых областей в LIFO. Payload удерживается во время finally; новый выход может заместить старый. Ненулевого int недостаточно, чтобы выбрать handler.
- Calls.Body/Host должны передавать имя/payload до caller. Только неперехваченный root Message failure останавливает Thread/отклоняет такт и непубликованные письма.
- Первый допустимый срез — известное имя и нулевой payload. Достигнутый неподдержанный payload обязан получить lowering diagnostic, не теряться.

Private component carrier `57c34edc180c28768bc834065ee5ce7f7d939f32` прошёл `execution_exit`: noalloc counts, nested/suspend/resume, tokens/GC/close. Private Ctx ops/context и boundary catalogue тоже имели отдельные component результаты. **Binding→LowerJob→lexical handler/finally delivery не подключена.** В обычном Binding остаётся B9. Fixture `p5_named_exit_contract.txt` (`bc3a44c87d3976593dfb3d4b98442c2873c0ccb1`, старый private commit) требует first/signal effects, later/body=0, два finally trace213, handler и continuation; только syntax. Не заявлять её native PASS.

## 8. Проверочная дисциплина и продолжение после разрешения

Нативные проверки — один штатный targeted case за раз на WSL, общий `/opt/apps/LMX/build/lmx_dev/machine.lock.d`, pinned TinyCC, Linux/lp64, jobs/run-jobs/translate-jobs 1. Sampler 0.5 s, watchdog при tree PSS >= 1000000000 B. Неполную пробу явно фиксировать. Новый full GCC сейчас не требуется.

Pinned TCC: `/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc`, SHA-256 `fb07d3c3d5d2ee7fbc5821dbe870c7651aea8f41dc38c089c5dcbb266f62ba89`; нужен его `-B` lib path. Atomic library `/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0`, SHA-256 `d4a3c900a38ad280bb34003fbf8326fff53229d4bc4fc368bd48783b74680a36`.

При rewrite real native `l1_unit` PASS получен на новом ancestor `bdae63e1...`, report `verification-20261211-223245-8ce5d0eed9d7/report.json`, SHA-256 `0c5813f663ab09df4487d9e40f8ca12daea9f5a5ffc6935b8e47baab6d0278d4`. Все 210 recorded inputs byte-identical финальному N. Это проверенная эквивалентность входов, а не подмена фактического SHA прогона. Предшествующий precompiler refusal из-за пропущенной atomic library сохранён отдельно.

После правок норм — own-root настоящий Python stdio MCP, 9 tools, `server.stale=false`, exact source/text/hash затронутых rules, затем `check_docs_edit` 8 checks. Новые docs/runtime выходы не переименовывать задним числом в старые PASS. Смена одного Git HEAD не равна смене source inputs, но receipt должен честно указывать оба.

Порядок следующему координатору **только после новой команды автора**:

1. Прочитать эту передачу и проверить реальный main/remote, dirty primary, старые worktrees, живые процессы/lock. Сохранённые архивы и WIP не трогать.
2. При необходимости закончить обычную публичную квитанцию/map history из внешних проверенных данных. Серверную API-метрику и PR refs записать как незакрытую часть результата. Не повторять force/rewrite.
3. Принять и обычным FF опубликовать отделённый P2 срез a255 после сверки fresh base и входов; не тащить старую историю. Это инфраструктура переходов, не исключения.
4. Без потери old uncommitted WIP организовать отдельный безопасный новый-parent Git bridge P0, затем закрыть graph→TYPE/Binding/Printer/transfer путь и только после реальной приёмки публиковать. Не заменять общий editable graph временным AST.
5. Вернуться к общим Array actual/identity/owner materialization и именованным выходам по work_plan. Public sys зависит от этих общих механизмов. Терминальные частные fixtures и failing cases сохранить как данные, не скрывать сменой registry.
6. Продолжать этапы плана и обновлять статусы по фактическим результатам. Общую goal не отмечать complete: LMX и текущая P6 работа остаются незавершёнными.

Разрешённое сохранение Git описано в разделе 0. Остальные шаги не возобновлялись.
