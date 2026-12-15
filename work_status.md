# Сводки работы LMX

Раз в три часа по команде Astra Luna готовит и публикует сводку LMX. Здесь указаны задачи, исполнители, ветки, пути, проверки и препятствия. Передача Sol от 11 декабря сохранена ниже.

## ASTRA-LMX-20261215T205538Z — сводка на 15 декабря 2026, 17:55:38 (Сан-Паулу)

Номинальный срез — 17:55:38 BRT. На этот момент main был `8cb50ef4379941a5be262425f94e1ce2cf9fba02`. Windows Git и MCP сверены до 18:04 BRT, поздние ответы владельцев помечены отдельно. Перед публикацией `fetch` обнаружил более новый `c943a81d23f03cdd57ee16aa3f8a5a43b6da0842`. Он добавляет только состояние C4 plan в `dev/k3-frames/sonnet/C4-S3A-PLAN-1215.md` и не меняет `work_status.md`. Новые сборки и тесты не запускались. WSL не вызывался, поскольку актуальный GO Haiku отсутствует. Текущий статус WSL поэтому не подтверждён. Сводка основана на прямых ответах, локальных квитанциях и read-only описи Windows, а не является полной инвентаризацией всех незаписанных задач.

### Краткий баланс

- С прошлого опубликованного среза пять завершённых и опубликованных результатов: B1, DATA-contract/D6b, удаление 18 expression-кейсов по решению R2, карта отказов 27-entry net и план C4. Кроме них в `main` опубликованы два явно незавершённых D2 WIP-среза.
- В перечне открытых работ 11 направлений: Terra D1, CASES review, Haiku D2, Sonnet C7, Printer/C4, names-index, kind, performance/probes, Luna CASTDOCS, Opus WSL-FULL и Luna WSL sync. Семь ожидают зависимость, слот или GO: D1 connection, Terra roundtrip gate, Printer/C4, names-index slot, CASTDOCS, WSL-FULL и WSL sync. В счёт входят отдельные ворота, это не общий счёт всего проекта.
- На номинальном срезе четыре чистые Windows-копии сопровождения были на `8cb50ef`: Haiku `haiku-f1-8cb`, Astra `astra-k3-progress` и `astra-occ-1213`, а также исходное дерево Luna `luna-from-sol-test`. До публикации main продвинулся на `c943a81d2`. Два дерева Astra fast-forward до `c943a81d2` с сохранением sparse-настроек. Публикационное дерево Luna также создано на `c943a81d2`. `haiku-f1-8cb` оставлено на `8cb50ef` до уточнения владельца, исходное дерево Luna хранит черновик записи. Другие чистые либо pinned worktrees автоматически не обновлялись.
- Для уточнения сведений ожидаются ответы Opus, Haiku и Sonnet по ID ниже. У Terra запрошено уточнение нового расхождения между owner update и локальным HEAD.

### Main и опубликованные изменения

За период main перешёл с `9b5543fe2` на `8cb50ef43`. В числе опубликованных результатов:

- `99bc0c709` — Binding DATA contract и D6b scope. `3b76e1d64` и предшествующие ему коммиты содержат B1 lookup-проверки и отдельные negative controls.
- `acd9e7faf` — по решению R2 удалены 18 expression-кейсов с numeric user priority.
- `9553ee51e` — карта 98 отказов 27-entry net по десяти классам причин.
- `82f630e35` — план C4/S3A и три подтверждённых решения Opus. После среза commit `c943a81d2` дополнил статус кодовой ветки `k3-c4 @ 1bdd9d820`: она не запускалась, два пункта оставлены открытыми. C4 ждёт зелёной проверки Printer.
- `5ec0101de` и `8cb50ef43` — D2 slices a и b. Оба коммита помечены WIP и не означают полной приёмки D2.
- `31dccd3b4` — правила настроек сообщений между Codex-чатами.

### Открытые направления

1. **Terra — D1, отдельные кадры вызова.** Позднее Terra сверила reflog и исправила время своего прежнего ответа: на 17:55:38 BRT HEAD был `cf186aba8` (коммит в 17:55:07), `293d14e3b5a3` появился в 17:56:36, а `b4e9578dd193` — в 18:02:44. Поздняя read-only опись около 18:04 показала `b4e9578dd193`, чистый статус, 40 ahead / 8 behind `origin/main`. На точный момент среза dirty status неизвестен, отдельной квитанции или постоянного журнала нет. Terra подтвердила эти времена по Git reflog в ответе на `ASTRA-LMX-20261215T205538Z-TERRA-PATH`. Дерево не обновляла.

   Отдельные pinned ворота не доказывают полный D1. `terra-d1-main-9553/LMX` на `6474fb92aeb5` имеет static `20261215-172626-2af15c7cf43a` и translate `20261215-172902-5efd8287185b`, оба PASS, `stale=false`, GCC и ShapePreparationCheck завершились с кодом 0. Квитанции лежат в `C:/Users/mtkra/.codex/worktrees/terra-d1-main-9553/LMX/dev/k3-frames/terra/shared-relation-gate-647/`. `terra-d1-mask-gate/LMX` на `9ebd5e4843f5` имеет static `20261215-173615-e8e20fc96ad0`, translate `20261215-173833-db48add9abad`, GCC и ShapePreparationCheck PASS. Это подтверждает запись writer и текст, но не L1 roundtrip. `terra-d1-roundtrip-gate/LMX` на `aef5147138e6` подготовлен, не запущен, ожидает Haiku. Полный D1, p01–p04, F, escape и native roundtrip остаются незапущенными.

2. **Terra — CASES manual review.** Batch на Windows snapshot `C:/Users/mtkra/AppData/Local/Temp/terra-cases-e31-kpfdfvzq` завершил 71/71 входов с exit 0. Это распакованный snapshot на `e31c205993567d308ff8fed91343b898c38bbd9b`, не Git worktree. Квитанции — `reports/<case>/receipt.json`, доказательство входов — `reports/source-evidence.json`. Merge-отчёт `merged-sibling-frame.json` имеет SHA256 `9dc5e0d3e9d5504eec055f9611f6481e7c559418a3255acc7e6cdc14c0fa3161`, missing=0, 19 unresolved, 12 opaque. Merge завершился exit 1 из-за неполного покрытия двух recursive contexts, а не из-за провала 71 запуска. Следующий шаг — ручной разбор unresolved/opaque по указанию Opus.

3. **Haiku — D2 и последующие прогоны.** Локальная Windows-копия `C:/Nyasha_Planet/worktrees/haiku-d2-3b76` была на detached `49f4aee01348`, чистая, 2 коммита впереди и 2 позади `origin/main`. Переводы binding/expression для D0, D1 и D2 прошли по два случая каждый, `stale=false`, квитанции `20261215-170440-2fc18edcc8fb`, `20261215-171250-6c0eb8144db4`, `20261215-171851-b824efd623c6` в `C:/Nyasha_Planet/LMX/build/lmx_dev/coordinated-windows-runs/`. Это не подтверждает native приёмку. Другой кандидат `haiku-rebuild-0758` на `5dd081fccb07` чистый, 12 ahead / 23 behind, но Opus ранее не принял его и запретил перенос до полного net и native сравнения. Не обновляла ни один кандидат.

4. **Sonnet — C7, Printer, names-index, kind и измерения.** Локальная опись показала чистые detached деревья `C:/Nyasha_Planet/worktrees/k3-c7` на `6d263e64d4c3` (1 ahead / 11 behind), `k3-print` на `a4fce4a78f46` (1 ahead / 14 behind), `k3-names3` на `7ed4a9a61b78` (1 ahead / 14 behind) и `k3-kind2` на `d790e98e5cea` (2 ahead / 0 behind). `k3-map` на `76cf00a54bed` чистый, 2 ahead / 14 behind, хранит C4 plan, который уже есть в main. Ранее Sonnet сообщал, что C7 и Printer приняты чтением, но не запускались, names-index прошёл только static, kind был только на стадии чтения. Расхождение по текущему worktree kind и актуальному SHA включено в прямой запрос Sonnet. Все перечисленные деревья сохранены без fast-forward.

   В `k3-perf`, `k3-perf2` и `k3-probe` имеются локальные scratch-правки печатных тестов. Их нельзя включать в публикацию. C4 реализация остаётся зависимой от зелёного Printer batch. Подтверждения Sonnet по текущим путям, состоянию и журналам пока нет.

5. **Luna — CASTDOCS.** Windows worktree `C:/Users/mtkra/.codex/worktrees/luna-k3-castdocs-carry/LMX` закреплён на `d1098330e538`, сейчас 35 позади main, восемь изменённых путей, без собственных коммитов. Незакоммиченные файлы: два canonical `.lm3` примера в `docs/core_catalog/examples/`, четыре `html/operators` страницы, `tests/parser/current/t236_h01_cast_path_operand.lmx` и `t236_h06_exact_name_path.lmx`. Haiku сообщил, что предыдущее окно выполнило только `build_site_index --refresh-adapter-help`; `build_method_help`, `merge_doc_examples --site` и приёмки не завершены. Дерево оставлено как есть. Публиковать пока нечего.

6. **Opus — полная WSL-приёмка.** В последней информации Haiku на 17:03 BRT WSL-FULL ещё не был начат. Более позднего прямого подтверждения Opus и GO для чтения WSL нет. Запрошены актуальный pin, полный путь запуска и журналы по `ASTRA-LMX-20261215T205538Z-OPUS-PATH`. Ранее объявленный, но не подтверждённый текущим запуском wrapper — `C:/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/b79b4933-abc1-4eae-98f7-6361633964ee/scratchpad/wsl_n/wsl_full.sh`, предполагаемые WSL-логи — `/opt/apps/LMX/build/opus-runs/k3-full-g1*.log`. Это плановые пути, а не подтверждение, что запуск состоялся. В плане `work_plan.md#kernel-3-state-20261215` по-прежнему записан старый результат приёмки на `a7c2a325d`: 51/71 проходов и 19 отказов. Он не является текущим результатом на `8cb50ef`.

7. **Luna — WSL sync/inventory.** `wsl.exe` не запускался. В предыдущих сообщениях Haiku давал WAIT до завершения WSL-FULL Opus, остановки Ubuntu и свободной памяти не ниже установленного порога. На номинальный срез текущего GO нет. Состояние WSL-копии после последней подтверждённой ревизии поэтому остаётся неизвестным. Часовой sync принадлежит существующему расписанию Astra. Отдельный таймер Luna не создавался.

### Pull и препятствия

После дополнительного fetch публикационное дерево и два чистых дерева Astra fast-forward до `c943a81d23f03cdd57ee16aa3f8a5a43b6da0842`. `haiku-f1-8cb` остаётся на `8cb50ef`, а исходное Luna-дерево содержит незакоммиченный отчётный черновик. Shared checkout `C:/Nyasha_Planet/LMX` не трогала: он остаётся на `ee4a1af36c0e`, имеет 331 modified/untracked запись, один локальный коммит и 163 коммита отставания от main. Fast-forward невозможен, ранее обнаружен committed конфликт в `AGENTS.md`. Другие кандидаты с незакоммиченными или untracked gate-артефактами, отставшие проверки и evidence-only pins не обновлялись. Это сохраняет снимки и чужую работу.

Живой `lmx-dev service_status` на общей Windows-копии вернул `stale=false`, `pipelineBusy=false`, `compilerWindow=closed`, worker PID `7376`. Указанный backend поддерживает только частичный `python-bootstrap`; полный kernel-3 runtime acceptance ожидает WSL и не предоставляется этим MCP транспортом. Следовательно, зелёный service status не заменяет нативную приёмку.

### Прямые уточнения и ограничения

Через почтальера одним сообщением запрошены текущие пути, SHA, статус и логи у Opus (`ASTRA-LMX-20261215T205538Z-OPUS-PATH`), Haiku (`…-HAIKU-PATH`) и Sonnet (`…-SONNET-PATH`). Ответы не поступили к публикации. Terra подтвердила SHA на номинальном срезе и отсутствие точной квитанции dirty status. Если поздние ответы остальных владельцев придут, передать их Astra и внести только в следующую сводку по её отдельной команде. WSL остаётся непроверенным из-за отсутствия GO Haiku.
## ASTRA-LMX-20261215T175435Z — сводка на 15 декабря 2026, 14:54:35 (Сан-Паулу)

Срез составлен по готовым сообщениям Opus, Sonnet, Terra и Haiku, Git, предыдущему MCP `service_status` и имеющимся отчётам. Сама сводка не запускала проверок или сборок. На срезе в отдельном окне шёл ранее разрешённый набор CASTDOCS. Для этого отчёта WSL не вызывался, поэтому состояние WSL-копии не обновлено.

### Краткие числа

- Опубликованы шесть K3 gate-срезов — M item 3 с `parser_random`, D1(s), DOCTOOLS, FrameName/collision, D6 и g1/NET #2. Также в опубликованной истории есть обновление `work_plan.md` `d1098330e`, предок main `9b5543fe2`.
- Одно завершённое выполнение CASES содержит 71 из 71 квитанций с exit 0, но итоговая сводная проверка не принята. Остались 19 unresolved, 12 opaque и неполное покрытие двух recursive contexts.
- На срезе выполнялся один набор генераторов Luna. Ещё пять последующих направлений перечислены ниже, часть из них ожидала окна или зависимости. Это инвентарь по доступным сообщениям, не полный счёт проекта.

### Завершённые публикации

- **M item 3 и `parser_random`.** Windows, `C:\Nyasha_Planet\worktrees\k3-gate-i3b`, в запуске detached `78db5fe8b`, опубликован `315c112f4`. Пять gate-проверок прошли. `parser_random` прошёл `translate` в run `20261215-120610-95fda93fa814`. Отчёты — `C:\Nyasha_Planet\LMX\build\lmx_dev\coordinated-windows-runs`.
- **D1(s).** Windows, `C:\Nyasha_Planet\worktrees\k3-gate-s1`, detached `6ba8f6936`, опубликован `ab76191ff`. Binding `20261215-120042-3bbd37401c87` и base `20261215-120458-7a44b3ab0b92` прошли.
- **DOCTOOLS.** Windows, worktree `C:\Nyasha_Planet\worktrees\doc-gate`, опубликован `989c08e0b`. Генераторные проверки и `merge_doc_examples --site --check` прошли. Приёмку проверил Opus.
- **FrameName и collision gate.** Windows, `C:\Nyasha_Planet\worktrees\k3-gate-pub2`, опубликован `aaa533347`. Base translate run `20261215-134226-e1f724de729c`, CollisionAssertions 141009 и 141220 прошли, native завершился с exit 0.
- **D6.** Windows, `C:\Nyasha_Planet\worktrees\k3-gate-d6`, run-head `dbf143af7`, опубликован `f4d64750d`. Восемь translate-входов и native-проверки прошли. Отчёты Haiku — `C:\Users\mtkra\AppData\Local\Temp\claude\6d92abb4660ab27f\scratchpad\d6pair\diffs.txt` и `natives_d6.json`.
- **g1 / NET #2.** Windows, `C:\Nyasha_Planet\worktrees\k3-g1i`, detached `8f1174a4a`, опубликован `9b5543fe2`. Translate прошёл 26/26, native завершён, итог Opus — 18 PASS. Отчёт Sonnet — `C:\claude\new\relay\SONNET-K3-G1-NET-REPORT-1215.sonnet.out.txt`, журналы находятся под `C:\Users\mtkra\AppData\Local\Temp\claude\6d92abb4660ab27f\8270bbe9-b963-4602-8e14-d1b0ec0459f2\scratchpad\s23`.

### Незавершённая работа и очередность

- **Luna — CASTDOCS.** Windows, `C:\Users\mtkra\.codex\worktrees\luna-k3-castdocs-carry\LMX`, detached база `d1098330e`. На срезе после завершения `build_site_index --refresh-adapter-help` работал `docs/core_catalog/tools/build_method_help.py`; остальные генераторы и проверки ещё не выполнены. Окно Haiku было 25 минут с расчётным пиком 2500 MiB. В дереве оставались четыре согласованных исходных файла и четыре сгенерированные страницы `html/operators/{db-redis,document-markup}.{en,ru}.md`; локальных коммитов не было. Журнал окна — `C:\Users\mtkra\AppData\Local\Temp\luna-castdocs-d109-20261215`.
- **Terra — CASES manual review.** Windows snapshot `C:\Users\mtkra\AppData\Local\Temp\terra-cases-e31-kpfdfvzq`, не Git checkout. Содержимое закреплено на `e31c205993567d308ff8fed91343b898c38bbd9b`, архив SHA256 `d3cdbc2b86b953f3ffdaa28cd638bc448ee528b4a41e511fa2c07a5b1f5fc430`. Batch-driver `batch_driver.py`, evidence `reports\source-evidence.json`, per-case receipts `reports\<case>\receipt.json`. 71 вход завершился с exit 0, входы не изменены. Итог `merged-sibling-frame.json` SHA256 `9dc5e0d3e9d5504eec055f9611f6481e7c559418a3255acc7e6cdc14c0fa3161`. В нём missing=0, 26 старых `parser_random` candidates, 19 unresolved, 12 opaque. `PlacesCheck` не покрывает два recursive contexts, поэтому merge завершился exit 1. Следующий шаг — ручной review, batch повторять не нужно.
- **Sonnet — DATA-contract.** Windows, `C:\Nyasha_Planet\worktrees\k3-dc`, detached `16c95f532` на опубликованной базе `9b5543fe2`, clean и committed. Код и `tests/data_contract.lm2` готовы, static checks прошли. Translate/native ожидают GO Haiku. Sonnet также сообщил открытый D6b `case head_extent_unwritten_then_written`; следующим планом идут D6b, names-index и performance measurement.
- **Terra — D1.** Windows, `C:\Users\mtkra\.codex\worktrees\terra-d1-9b-wip\LMX`, detached `e2eb8ea21914cc8551fa99be6ad5717d27380586`, tree `85388518e023593d661ab927204fd1dd4f8ae5cd` поверх `9b5543fe2`. WIP сохранён, не опубликован. Отказ `lowerer` для separate invocation frames остаётся. CALL-target accessor пока `unknown`, пока не подключены DATA-contract facts. ShapePreparationCheck подготовлен в `dev\k3-frames\terra\shape-preparation-gate-e2eb\preparation.json` и `bootstrap-check.json` на 188 inputs, manifest SHA256 `2899fea12d255b4cee85b4e77969ee1aa8a1b32b5f9ae7a5309c9e7d78cbf990`. Receipt для gate ещё отсутствуют. Ожидание — GO Haiku после Luna, затем static, translate и GCC native.
- **Haiku — очередь native/translate.** Windows. `C:\Nyasha_Planet\worktrees\haiku-rebase-9b5` на `a36683c58`, clean, 11 commits поверх `9b5543fe2`. `C:\Nyasha_Planet\worktrees\haiku-main-9b5` на `9b5543fe2`, clean. D6 8/8 translate и native завершены. Следом планировались шесть stack entries и два base translates, затем Opus WSL acceptance. Driver `scratchpad\slot9\slot9_driver.py` указан без полного абсолютного пути; он написан, но main package отсутствует, TranslationCheck registry tests ещё не написаны.
- **Opus — полная WSL-приёмка.** Предыдущий WSL N запуск остановили в 13:31 из-за памяти, он не завершён и не засчитан. Новый полный запуск по `9b5543fe2` ожидал окна после Luna, Terra ShapePreparationCheck и Haiku stack. Windows wrapper — `C:\Users\mtkra\AppData\Local\Temp\claude\6d92abb4660ab27f\b79b4933-abc1-4eae-98f7-6361633964ee\scratchpad\wsl_n\wsl_full.sh`; заявленные WSL-логи — `/opt/apps/LMX/build/opus-runs/k3-full-g1*.log`. Фактический WSL-статус этой сводкой не проверялся.

Последний доступный MCP `service_status` показывал `compilerWindow=closed`, `pipelineBusy=false`, accepted closure без permit. Этот ответ не привязан к 14:54:35 и приведён только как last-known. Последняя ранее проверенная WSL-копия была `/opt/apps/LMX`, `main` на `989c08e0b`, clean. Её актуальность относительно `9b5543fe2` в этом срезе не проверялась из-за запрета Astra вызывать WSL без отдельного GO.

## ASTRA-LMX-20261215T145753Z-TEST — пробная сводка, 15 декабря 2026, 12:05 (Сан-Паулу)

Срез снят около 15:05 UTC из текущих сообщений, `lmx-dev service_status`, Git и доступных отчётов. Это пробная сводка, без новых сборок, запусков агентов или изменения плана.

### Числа по доступным данным

- Очередь Haiku содержит один этап Opus, удерживающий окно, шесть следующих этапов до Luna и одну ожидающую задачу Luna. Отдельно остаются две незавершённые задачи Luna — завершение CASTDOCS и перепись потребителей старой печати для Sonnet. Это неполный счёт по доступным сообщениям.
- DOCTOOLS прошёл три коротких Python-теста из трёх. Полная Windows-генерация и её проверка не запускались.
- Последняя записанная полная WSL-приёмка ядра 3 сообщает 51 успешный случай из 71 и 19 отказов. `executor_watchdog` требует GNU ld и отдельной проверки GCC. Отчёт в `work_plan.md` указан как `verification-20261215-131814-c13b09c0badf`; ожидаемый файл в текущем `/opt/apps/LMX` не найден.

### Main и рабочие деревья

- Публичный `origin/main` — `310ad6a7355c74feb85c5d59dd90d71bbc6cbf7a`. После прежнего среза `e31c20599` добавлены `fc373707c` о передаче ресурсной координации Haiku и `310ad6a73` об адресе Codex. В `work_plan.md#kernel-3-state-20261215` ещё сказано, что функции Sol переданы Sonnet. Это расхождение с более новыми сообщениями и `AGENTS.md` не исправлялось в этой пробной сводке.
- Windows общий checkout `C:\Nyasha_Planet\LMX` — ветка `main`, HEAD `ee4a1af36c0e7d242852a3e99ae645c15dd1fc2e`, один коммит впереди и 107 позади нового `origin/main`, 331 изменённый или неотслеживаемый путь. Среди них `from_sol.md`, `AGENTS.md`, `AGENT_RULES.md` и исходники kernel-3. Дерево не трогалось.
- WSL `/opt/apps/LMX` — `main` на `8b5268d82dc5768ca7b9a7d28cadf890e84a3a3a`, чистое и три коммита позади актуального публичного main. В этой задаче WSL не обновлялся.
- Luna DOCTOOLS исходное дерево `C:\Users\mtkra\.codex\worktrees\luna-doctools\LMX` — detached `b2144c9db87132fa46acb8caa6b2e26a008752db`, восемь коммитов позади main, пять изменённых путей. Приёмочное дерево `C:\Users\mtkra\.codex\worktrees\luna-doctools-accept\LMX` — detached `e31c205993567d308ff8fed91343b898c38bbd9b`, два коммита позади main, те же пять DOCTOOLS-путей. Оно подготовлено для будущего окна, генераторных выходов пока нет.
- CASTDOCS сохранён в `C:\Users\mtkra\.codex\worktrees\luna-k3-castdocs\LMX` — detached `09835dbb2bb75b909ffe231a21e543f8e9e2d580`, 106 коммитов позади main, 15 изменённых путей. Коммита и публикации нет.
- Дерево Sonnet для печатающего модуля `C:\Nyasha_Planet\worktrees\k3-printer` — detached `cfe49d37c08400dbdb3de447a064d64eb01aea94`, один коммит впереди и 65 позади main, чистое. Запрошенная Luna перепись потребителей пока не начата. Дерево Haiku `C:\Nyasha_Planet\worktrees\k3-item3-native` — detached `c3892366bcc3167b38e209dd0e7b5d3ebe8f27d8`, шесть впереди и 56 позади main, чистое; текущий статус связанной переписи неизвестен.
- Сводка редактируется в отдельном чистом дереве `C:\Users\mtkra\.codex\worktrees\luna-from-sol-test\LMX` на `310ad6a7355c74feb85c5d59dd90d71bbc6cbf7a`. `git pull --ff-only origin main` ответил `Already up to date`.

### Очередь, исполнение и окна

- По последнему ответу Haiku этап Opus M item 3 удерживает машинную блокировку, PID `22232`. Следом идут M D1 с двумя translate, Haiku BindingCheck `fb46e6fdc` и D2 trace, Terra FrameNameCheck, Sonnet g1b suite с оценкой 60–90 минут и Terra CASES Python batch. Для DOCTOOLS Haiku прислал `WAIT`, без GO, с оценкой ожидания 2–3 часа. Точные пути Opus M и Terra CASES в сообщении не приведены. Дерево `C:\Nyasha_Planet\worktrees\k3-slice-s-5a24` имеет HEAD `fb46e6fdc935c635577e067880264f29685cd298` и чистое состояние. Дерево `C:\Nyasha_Planet\worktrees\k3-g1b` имеет HEAD `c939013c31d150a8d19ec3a16d6ad159439ae9a7` и чистое состояние.
- Haiku сообщил о 6968 МиБ свободной памяти на момент своей проверки. Для заявленного пика DOCTOOLS 2500 МиБ он требует минимум 6596 МиБ свободной памяти при GO. Запрос `REQUEST-START Luna DOCTOOLS Windows 15 2500` доставлен через почтальона Claude `lmx_uds`; ответ — `WAIT`. Генераторы не запускались.
- Снимок MCP около 11:58 Сан-Паулу: `stale=false`, `compilerWindow=closed`, разрешения для accepted closure нет. Верхний `pipelineBusy=false`, вложенный `sourceChecks.pipelineBusy=true`. Профиль source checks — частичный `python-bootstrap`, runtime отсутствует; worker PID `24372`. Состояние блокировки из MCP и сообщение Haiku расходятся, это не выяснялось.

### Отчёты и следующий шаг

- Полная приёмка по `a7c2a325d` записана в плане. Ссылка на отчёт — `verification-20261215-131814-c13b09c0badf`; доступный файл на текущем WSL checkout не обнаружен. Отдельный GCC отчёт упоминается как `verification-20261215-130603-972d40c03521`, точный путь не указан.
- Terra структурный отчёт доступен по `C:\Users\mtkra\.codex\worktrees\k3-c-fix\LMX\build\lmx_dev\terra-sibling-random-0bb\report.json`. Для `ParserRandomCheck\\run` в нём 26 кандидатов и 8 unresolved; это структурное наблюдение, не execution proof.
- Следующий шаг DOCTOOLS — дождаться GO и подготовить отдельное дерево уже от актуального `310ad6a` с теми же пятью исходными файлами, затем выполнить заявленную Windows-генерацию. Приёмочное дерево на `e31c205` закреплено и осталось позади main. После DOCTOOLS в очереди Luna остаются CASTDOCS и незапущенная перепись печатных потребителей.

## 15 декабря 2026, 10:27 (Сан-Паулу)

- **Срез C и проверки Terra.** Первый полный TinyCC для `a55772adb` завершился с `rc=1`. На `50e59eede` pure suite Terra выполнил 815 тестов без новых отказов или ошибок относительно составной базы `a55772adb`; прежние 154 failures и 118 errors остались. Opus уточнил, что `GraphDump` полагался на общий кадр. Terra передала исправление `8c4cb886f`, в котором `whole` возвращает результат `walk()`.
- **Публикации и приёмка Opus.** Печать, ссылки и одиночное объявление Sonnet опубликованы на `f4b0ef4d8` после шести translate. Стек C-fix, places и GraphDump опубликован на `a7c2a325d` после четырёх translate без диагностик. В Ubuntu WSL, `/opt/apps/LMX`, checked GCC для этого стека завершён с отчётом `verification-20261215-130603-972d40c03521`: `parser_service` и `actual_attempt` прошли, `parser_set` и `parser_output` сохранили прежние отказы, `parser_random` всё ещё даёт null в `strcmp`. Полный TinyCC сейчас идёт на `5a2459061089475c4b2f4dd563ba48cc9fcc1088`, отчёт `/opt/apps/LMX/build/kernel-3/verification-20261215-131814-c13b09c0badf/report.json`.
- **Структурный отчёт Terra.** Windows, `C:/Users/mtkra/.codex/worktrees/k3-c-fix/LMX`. Пилот `73f18b80` нашёл контрольный случай GraphDump на `4d0b9c336`, после `8c4cb886f` кандидат исчез. На `0bb67586` `DraftChecks\run` завершился с 0 кандидатами, 0 unresolved и 0 incomplete; `ParserRandomCheck\run` выдал 26 / 8 / 0 соответственно (JSON `build/lmx_dev/terra-sibling-random-0bb/report.json`). Это результаты структурного анализа. Следующий одиночный отчёт ждёт 4608 МиБ (tool `7728d7ba`, исходники `bf26da7b`), полный CASES отдельно.
- **Ресурсы и очередь.** На сверке Windows — 3146 МиБ свободно и свободная Windows-блокировка; WSL занят приёмкой. Очередь Sonnet L1, Haiku item 3 (`453704538` в `C:/Nyasha_Planet/worktrees/k3-item3-a7c2`) и генерация DOCTOOLS остаются без новых тяжёлых допусков.

## 15 декабря 2026, 09:25 (Сан-Паулу)

- **Приёмка C в WSL, Opus.** В `/opt/apps/LMX` на `8c2e019b4` ещё выполняется `c_call_one_actual` (PID 35440, процесс активен). В логе `/opt/apps/LMX/build/opus-runs/k3-C-a55772adb-full.log` видны отказы `l1_unit` и `lowered-base`; итоговой строки `check_kernel_draft rc` пока нет. Отдельный GCC p01–p04 удержан.
- **Окно Terra.** Suite на `50e59eede62ed3c551c8ef0a5ad0434361116fb1` готов в `C:/Users/mtkra/.codex/worktrees/k3-c-fix/LMX`. Terra получила допуск начать сразу после завершения приёмки Opus при свободных блокировках и доступных 4096 МиБ в Windows. Opus сообщит итог Terra и Sol одновременно. На сверке доступно 5630 МиБ, обе блокировки заняты. Suite пока ждёт.
- **Очередь Windows.** После suite Terra идут M печати Sonnet, M C-fix, затем item 3 на `14a357303` в `C:/Nyasha_Planet/worktrees/k3-gate-i3` (пять translate Opus и нативные пробы Haiku) и DOCTOOLS. Допуск для item 3 ещё не открыт.

## 15 декабря 2026, 08:21 (Сан-Паулу)

- **Kernel-3, срез C.** Terra передала Opus частный кандидат `8d063de5`. На контрольном `fce0a6c63` полный suite выполнил 807 тестов и выявил один новый отказ `test_m1_qualified_code_locals`; static и translate `L1EmitExprCheck` прошли по квитанциям `20261215-073225-d4f6081528eb` и `20261215-073427-cb0cb93ba193`. Opus поставил четыре translate для среза C в очередь на `fb46c74c9` в `C:/Nyasha_Planet/worktrees/k3-gate-C`.
- **Приёмка C в WSL.** Opus запустил полный прогон TinyCC в `/opt/apps/LMX` на `8c2e019b4` (код `a55772adb` плюс сводка Sol). Лог — `/opt/apps/LMX/build/opus-runs/k3-C-a55772adb-full.log`. По последнему отчёту, результат ещё не получен. Отдельный GCC p01–p04 ждёт завершения приёмки; после него запланирована проверка печати Sonnet.
- **Очередь Windows.** Terra ждёт окна для pure suite C-fix на утверждённом `50e59eede` со сравнением ID с `a55772adb`. Рабочее дерево — `C:/Users/mtkra/.codex/worktrees/k3-c-fix/LMX`. Затем Opus выполняет три translate печати Sonnet на `0d28bc3e2` в `C:/Nyasha_Planet/worktrees/k3-gate-c2` и четыре translate C-fix. Последний замер для этой очереди показал 4061 МиБ свободной памяти и занятый sourceChecks.
- **Haiku.** В `C:/Nyasha_Planet/worktrees/k3-item3-native` прошли static для callback, executor R0 и watchdog. Прерванный child static не дал квитанции, parser service static был отложен. Opus снял временную паузу для Sonnet и Haiku после освобождения предыдущего окна Terra.
- **Luna.** В `C:/Users/mtkra/.codex/worktrees/luna-k3-castdocs/LMX` сохранены 15 правок CASTDOCS. Проверка разобрала 1506 из 1506 примеров, аудит `20261215-064738-04b92106d79f` отклонён из-за CRLF в четырёх HTML. В `C:/Users/mtkra/.codex/worktrees/luna-doctools/LMX` Luna готовит DOCTOOLS для одинакового результата генерации на Windows и Linux. Полная генерация ожидает освобождения ресурсов после проверок C-fix.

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
