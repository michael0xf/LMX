# Проверка переработанного черновика ядра

## Полная приёмка WSL с раздельными очередями, 11 декабря 2026 года

На `90bdeb70be6a706a92293225a4119bac6fd06497` в WSL Ubuntu прошли **53 из 53**
случаев, каждый отдельной программой: Linux LP64, GCC, ASan и UBSan,
`stale=false`. Пакетный перевод — три процесса; четыре работника компиляции и два
работника исполнения — раздельные очереди. Полное время отчёта — **1072,12 с**.
Отчёт: `/opt/apps/LMX/build/kernel-draft/verification-20261211-111451-101986b633be/report.json`.

Парная проверка пяти случаев на этом же SHA: общий пул из трёх работников —
155,49 с, раздельные очереди 4/2 — 158,10 с. Оба прогона прошли, порядок,
вердикты, коды и SHA-256 C и манифестов совпали (`compare_reports.py
--same-outputs`, 0 различий). Это малый набор, а не оценка полного цикла.

Предыдущий полный прогон с общим пулом 3/3 на `32f256c91` занял 1633,00 с;
сравнение отчётов показало 0 различий в вердиктах и кодах. Это историческое
сравнение разных SHA, а при старом прогоне параллельно шла уборка, поэтому разницу
времени нельзя приписывать только расписанию. Цель в 900 с пока не достигнута.

На новом полном прогоне 215 проб системной памяти через пять секунд дали минимум
`MemAvailable` 962,5 МиБ; между пробами значение могло быть ниже. Сбор PSS и
приватной памяти процессов начат с середины прогона, его максимум не является
полным пиком. ASan/UBSan не означают проверки утечек для случаев без leakCheck.
Текущий `stale` не учитывает все runtime fixtures; их инвентаризация и включение в
снимок входов — отдельная работа.

Команда: `.venv/lmx-dev/bin/python -I -B lmx-dev/bootstrap/check_kernel_draft.py
--config /opt/apps/LMX/build/lmx_dev/config.json --target-os linux --data-model lp64
--cc gcc --translate-jobs 3 --jobs 4 --run-jobs 2`.

Дата: 6 декабря 2026 года. База Git: `74a9cd6c880d872e2c3d12a605a213e89b4c9995`.
Проверяется полное замыкание [bootstrap-check.json](bootstrap-check.json): **53 LM2**, из них
39 модулей ядра и 14 файлов проверок, включая общий dispatcher. Все исходники находятся
в `lmx-dev/kernel-draft/`; `src/` и seed этим прогоном не изменяются.

<a id="selected-calls-20261211"></a>
## Два входа одного графа, 11 декабря 2026 года

На `6b380e763a9bfcc7d2e1287ec01e254b2bf45abb` проверены общая очередь `Translation` и её командный драйвер на Windows, модель `llp64`, MinGW GCC 13.1, без санитайзеров. В отчёте `verification-20261211-111604-b86a34059687` обе проверки `lower_case` и `lower` прошли с кодом 0 и `stale=false`. Для `--lowered c_call_one_actual` черновик напечатал C, GCC собрал его, программа вернула ожидаемые 7.

В обоих запусках `LMX_KERNEL_TEST_MODULES` указывал на один файл. Проверенный `lower_case` находил путь из `LMX_LOWER_ENTRY` в построенном графе и передавал в очередь адрес найденного метода. [Входной граф](tests/translation-entries.txt)

| Вход | Результат |
| --- | --- |
| `Case\keep` | Порождены L1 и C. Два вызова `Leaf\value` используют одно тело. GCC собрал программу, она вернула 42. |
| `Case\select` | Достигнут `Bad\read`. Второе объявление `v` в его DATA дало `B4`, драйвер вернул 3. Драйвер не создал выходных L1 и C для этого входа. |

Внутренняя проверка `lower` также продолжила перепись с метода, следующего за отказом в очереди. Итоги пары записаны в `selected-entries/results.json` рядом с отчётом. [Обход от адреса и оставшаяся работа P6](../../design/stage-3-translator/DESIGN.md#selected-call-translation)

### Выбор платформенных входов P6 на WSL

На `45bf1f7aead932b1738e24e24a8341a12b25f137` штатная проверка WSL Ubuntu
на Linux LP64 с закреплённым TinyCC 0.9.27 (`fb07d3c3d5d2ee7fbc5821dbe870c7651aea8f41dc38c089c5dcbb266f62ba89`)
завершилась `passed`, `stale=false`. Обычные случаи `lower_case` и `lower`, а также
`--lowered base` прошли перевод, компиляцию и исполнение с кодом `0`. Случай
`--lowered c_call_one_actual` прошёл перевод и компиляцию с кодом `0` и исполнился
с кодом `7`. Официальный отчёт находится в
`/opt/apps/LMX/build/kernel-draft/verification-20261211-151158-b0664f085813/report.json`.

Прежний отказ `frame_head` возникал, потому что список выбранной ветви `os:` не
передавался в общий стек обхода тела. Этот путь исправлен девятью строками
`kernel/lower.lm2`. Постоянный тест `win_only` проверяет, что ошибка
непереключённой ветви не блокирует выбранную цель. Квитанция находится в
`/opt/apps/LMX/build/wsl-queue/p6-os-45bf/receipt.json`. `Program.platform` даёт
`17` при выборе `win` и `25` при выборе `linux`. `Program.win_only` даёт `17` при
выборе `win`, а при выборе `linux` получает lowering-код `3` с `B1/Missing`.
Все три скалярные программы фактически исполнялись под Linux LP64 ABI при выборе
ветвей `win` и `linux`. Эти результаты подтверждают внутренний путь P6. Подключение
публичных `sys\compile` и `sys\translate`, а также компиляторного L3 Thread ещё предстоит.

### Запуск выбранного метода через MIR

На Windows проектная команда [c99.py](../c99.py) из `e77a87913b0923dbeb67da0bb41c0c82691e259f`
собрала неизменённый `lowered-c_call_one_actual/program.c` из отчёта WSL
`verification-20261211-113522-29edf592701a`. SHA-256 C
`2b5b435ed55771bda184147b248fbd65e671522b8eed6ec1f27e9c39f943d5a1`.
Сборка MIR завершилась кодом 0, интерпретатор `-ei` и JIT `-eg` вернули 7.
Модуль занимает 2052 байта, его SHA-256
`3833e0dbd915590f0e0983f202af08a1aca7de1de61afeae0c9f3da874158dcb`.
Переменная `$mingw` задаёт корень MinGW GCC 13.1, `$c2m` — путь к собранному
компилятору. [Исходный коммит c2m](https://github.com/vnmakarov/mir/commit/b1360f38e4e041b3f79a34e4ddee965214b5eace)

```powershell
$source = 'program.c'
$module = 'program.bmir'
python -I -B lmx-dev/c99.py $source -o $module --target mir --cc $c2m --cflag=-O0 `
  --cflag=-D_MSC_VER=1920 --cflag=-D__USE_MINGW_ANSI_STDIO=0 `
  "--cflag=-I$mingw/lib/gcc/x86_64-w64-mingw32/13.1.0/include" `
  "--cflag=-I$mingw/x86_64-w64-mingw32/include"
& $c2m $module -ei
& $c2m $module -eg
```

Тот же C через `c99.py --target native --profile fast --cc gcc` на Windows
собрался и вернул 7. Файл PE занимал 44 627 байт. Для Linux LP64 на том же C
отдельный отчёт WSL фиксирует ошибку GCC `unknown type name ‘uintptr_t’`.

## TranslationMap и TranslationResult в штатном lower, 11 декабря 2026 года

Все приведённые ниже отчёты относятся к WSL Ubuntu, Linux x86_64, LP64 и закреплённому
TinyCC 0.9.27 с SHA-256 `fb07d3c3d5d2ee7fbc5821dbe870c7651aea8f41dc38c089c5dcbb266f62ba89`.
Каждый перечисленный случай прошёл перевод, компиляцию и исполнение с кодами `0/0/0`
и `stale=false`. Это проверка программ черновых компонентов, не B1/B2/B3 и не самосборка.
Санитайзеры в этом профиле выключены. Файлы отчётов лежат в
`/opt/apps/LMX/build/kernel-draft/<run>/report.json`.

| Git HEAD и случай | Снимок входов SHA-256 | Отчёт и SHA-256 `report.json` |
| --- | --- | --- |
| `aaf622159da974fe8bb33ee4259994031be0c167`, `lower` и `ownership` | `lower` `55f7cbbbdaf7335eb9a5cda5423edb86e78bfee6594c3b69e6b0aff2d8e3074e`; `ownership` `c0db87ba15c19092baf2754274fc2398e4124702a6ba244fbe0dafa95c31ec2c` | `verification-20261211-154142-0d66dd0dceae/report.json`, `a39cc67a6e009dc067f83ecebeff6d60b38a04cebef6149c1d0a112d84e72d0b` |
| `d9d73e341e1d10b22d53c401f7f9613055cef65d`, `lower` | `3cb5ae6a9e031e172f0ba3e53d6b970921fef6f306aac3806a221e89b9c4bc00` | `verification-20261211-154631-7e3aceea03a9/report.json`, `abb175f7efd9ecc176aec06c0f2970fba2cb797f37c09fa7cb412aa7bca61a76` |
| `2765190a7bc13e39becffdd0f307ee2fa16fb66c`, `lower` | `0171ffa7797abfb16c207a29c6e4803f3ca89e5e23dcc38d3eab4386cef33884` | `verification-20261211-160353-3dc877694584/report.json`, `8704f65c32a6cb5ed8a6e9e153cbfea5783d6951e32ce4a709373ead4372024d` |
| `bbcff91061795f6ad803fcb714f5998805d86f69`, `lower` | `904cec06494def4d3fd0d802a1b3676d892365321315eac8a665d847404c7e21` | `verification-20261211-161700-45c1809267a5/report.json`, `74199964947e75cf907d58a2bff1b4b0a3fcbe46df57ebe2cb70ee487add04ff` |

Вызванный из `TranslationCheck\run` тест `TranslationMapCheck\run` открывает карту
для одного материализованного корня в его физической owner arena. Он сверяет
идентичность исходных узлов, повторный ID и упорядоченные наблюдения полей, затем
проверяет разрешение ссылок после `seal` и освобождение карты до освобождения owner
arena. Это прямой тест компонента. Он не проходит через публичный `sys`-приёмник,
donor или Thread.

В `d9d73e341` отказ выделения проверен на росте массива вхождений. Тест задаёт
согласованные большие `occurrence_count` и `occurrence_room`, после чего настоящий
`calloc` возвращает NULL. Карта отмечает отказ, наблюдение возвращает ноль, а
`seal` отказывает. Журнал исполнения содержит `translation map: allocation refusal checked`.
В `case.environment` самого `report.json` переменной `LMX_P6_MAP_OOM` нет,
поэтому её наличие подтверждают код теста и эта строка stdout. Проверка не покрывает
ранние выделения `TranslationMap\arena_roots\open` для состояния карты, root token,
scratch и набора допущенных узлов. Отдельные тесты переполнения не вызывают этот
реальный отказ `calloc`.

Отчёт `2765190a7` проверяет успешный `TranslationResult`: содержимое `l1` остаётся
доступным после освобождения job и перезаписи освобождённых буферов. Отдельно проверен
отказ с правилом `B1`. Следующий отчёт на `bbcff9106` проверяет в отдельном подслучае
fallback без правила как `translation_failed` и подключает `TranslationResultInvalidCheck\run` через
`TranslationCheck\run` в обычный `lower`. Сюда входят шесть отказов invalid-args
теста. Тот же lower также проверяет scoped roots и IDs, порядок записей с повтором,
неизвестную запись, конфликт узла, отказ `B1` для container 4 и index 0, а также
отдельную output arena.

Первоначальный commit invalid-args теста `a3a66f000a659b8034d6c24d543fd34a5d4f2ffc`
с SHA-256 файла `47ece61e15ff6bcce27973f7ecdd79c1eb6a1c2025f64ccc1027e160e70e4774`
получил только Python-bootstrap syntax PASS в MCP, run
`20261211-130130-46773c44c902`. После подключения теста его исполнение входит в
отчёт на `bbcff9106` выше.

SHA-256 исходников по снимкам отчётов: `kernel/translation_map.lm2` —
`dfd8018b88d114b3e142874d59558b1a9492d92d314409841a14c304213189e2` во всех четырёх
прогонах; `tests/translation_map.lm2` — `e143b8ce4c0218598ecbd332e4ee382b18346eb334b4a132c8e3f8a5c16cf02b`
на `aaf622159` и `69967041505ddda493fc2cf114fd3ea422806aaab646586f8bd6a6e518df3de4`
с `d9d73e341`; `kernel/translation_result.lm2` и `tests/translation_result.lm2` —
`34464c8221ba8cc2402f9ebc6a5737ac11022c1a0d92489c3d0238f94b15be79` и
`f6c9f1819094e7f9191b88b1a21350104640ad433c5c2526db36facc8dee2413` на `2765190a7`,
затем `a6e3bb82ad432a66db24c3133c2844397a0e81c0797d90203865f0f130eb683b` и
`5ae1b9674c5768066580819dc6ab8b4623404f2b8d8f995076b6988a0de76d7c` на `bbcff9106`.
В этом снимке `tests/translation.lm2` имеет SHA-256
`034612f8c93d0804708ab1cc3822a15c9fcf0ada75e3e149a0afbf48e2efcd2d`,
`kernel/translation_worker.lm2` —
`4cd93758d7740c52e5576fcf50f086718f4365bd1b177f8c25775d79f7907d8e`, а
`tests/translation_worker.lm2` —
`adc590004e2e4bdf97548dfe4106b4f5466b5e39d08d293e3dc501a028798b5f`.

<a id="child-thread-owned-replies-20261211"></a>
## Дочерний Thread и ответы владельца в штатном lower, 11 декабря 2026 года

На `f8892e768cf385c188bd4c18998c9dce27f58d40` штатный WSL-прогон
Linux x86_64, LP64, профиль `fast` прошёл на закреплённом TinyCC 0.9.27
с SHA-256 `fb07d3c3d5d2ee7fbc5821dbe870c7651aea8f41dc38c089c5dcbb266f62ba89`.

| Случай | Перевод, сборка, исполнение | Результат |
| --- | --- | --- |
| `lower` | `0/0/0` | `passed`, `stale=false` |
| `mail` | `0/0/0` | `passed`, `stale=false` |

Путь отчёта — `/opt/apps/LMX/build/kernel-draft/verification-20261211-165528-7159afeb886f/report.json`, его SHA-256 — `13c5f924f0c0223c007379814d1354f01f22ba2390ef76360141cc9fc76f2322`. SHA-256 верхнеуровневого снимка входов — `5b20308f0527eff7760ed6203a3a523c8309bfef5b03d77a969bfeffc82be953`; `inputsBefore` и `inputsAfter` совпали.

В случае `lower` `TranslationCheck\run` вызвал `TranslationServiceStartCheck\run`, который проверил настоящий дочерний Thread/lane Executor и два запроса. Он также проверил L1 для успешного ответа, `entry_unknown` без L1 и штатное закрытие службы. Случай `mail` исполнил общий `MailCheck\run`. В `lower` также вошли проверки guard, FIFO и отказа attach. В отчёте HEAD до и после совпадает с закреплённым коммитом, tracked diff пуст; `git status` перечисляет untracked файлы `executor-mail-stderr.bin`, `executor-mail-stdout.bin` и `executor-mail-verdict.bin`.

Опубликованный тест `a1430dafc` получил только Python-bootstrap syntax PASS и не входил в прогон `f8892e768`. Позднее он исполнился в `lower` на `cf65b4961`, как записано ниже. После принятого обмена через Thread следующим срезом был owner-side packet с `TranslationMap` и representation IDs. Публичные приёмники, общий путь actuals, lazy loading и multi-owner в проверке Thread не участвовали.

<a id="translation-packet-owner-20261211"></a>
## Owner-side TranslationPacket в штатном lower, 11 декабря 2026 года

На `cf65b4961bec2dde39397709e950b58b8fd8506f` штатная проверка прошла на Linux x86_64, LP64, профиль `fast`, с закреплённым TinyCC 0.9.27 и SHA-256 `fb07d3c3d5d2ee7fbc5821dbe870c7651aea8f41dc38c089c5dcbb266f62ba89`. Оба случая прошли перевод, компиляцию и исполнение с кодами `0/0/0`, `warnings=0` и `stale=false`.

| Случай | Перевод, компиляция, исполнение | Результат |
| --- | --- | --- |
| `lower` | `0/0/0` | `passed`, `stale=false` |
| `mail` | `0/0/0` | `passed`, `stale=false` |

Отчёт `/opt/apps/LMX/build/kernel-draft/verification-20261211-174641-dae576a9dd25/report.json` имеет SHA-256 `d7b1402058a66a99a4387b873ae06d4b4b26addbe8019a35bffa0cddc8cb399d`. SHA-256 снимка входов до и после равен `96f439500b1b0002e7af6e026154460959f0e0fc7c1a081dff05405800ef23b2`. HEAD до и после совпал с `cf65b4961bec2dde39397709e950b58b8fd8506f`, tracked diff пуст. Память измерялась с интервалом 0.5 секунды: 411 отсчётов, без неполных снимков, максимум PSS дерева процессов `836712448` байта.

Вызванный из `TranslationCheck\run` тест `TranslationPacketOwnerCheck\run` сверяет один материализованный корень в одной физической owner-arena. Он проверяет, что контейнер `roots` не получает ID узла, alias двух слотов, цикл, фактический parent скопированного child, порядок entry `child, root, child` и повторный ID. Отдельный случай передаёт entry вне допущенных roots, ожидает отказ `prepare` и проверяет освобождаемость исходной arena. SHA-256 файла `tests/translation_packet_owner.lm2` — `f0558666bc65d5e4d5d411222396b83571bfe9d0aa560d3d2247aaf6ddf5c215`. Рядом выполнялся `TranslationPacketSmokeCheck\run`.

В `lower` `TranslationCheck\run` отдельно вызвал `TranslationServiceStartCheck\run` для проверки дочернего Thread/lane и двух запросов, а также `TranslationServiceCheck\arena_roots_keep_value_to_int\check`. Последний вызывает `TranslationServiceMailCheck\arena_asker_service\check`; тест `a1430dafc` проверил удержание payload донором до `take`, удержание получателем после `take` и сохранение соседних писем. Отдельный случай `mail` выполнил общий `MailCheck\run`. В этой приёмке проверен материализованный пакет одного owner-графа. Публичный `sys`-приёмник, ленивый provider и несколько owner-arena остаются непроверенными границами.

В сквозной проверке `TranslationServiceStartCheck` два пакета прошли через дочерний service Thread. `Program.good` с `return: 7` получил успешный результат, а `Program.bad` с `return: Missing` — диагностику `B1`. Container ID из диагностики разрешился через `TranslationMap\map_id_to_ref_lmx\resolve(packet\map, container)` в исходный узел `bad\return`.

<a id="actual-attempt-callback-20261211"></a>
## ActualAttempt callback API в штатной targeted-проверке, 11 декабря 2026 года

На `b9fbee01f7e9b1b7a21c1ef20658a56ab6900bc6` случай `actual_attempt` выполнил перевод, компиляцию и запуск с кодами `0/0/0`, `warnings=0` и `stale=false`. Цель — Linux x86_64 LP64, профиль `fast`, закреплённый TinyCC 0.9.27 с SHA-256 `fb07d3c3d5d2ee7fbc5821dbe870c7651aea8f41dc38c089c5dcbb266f62ba89`.

Отчёт `/opt/apps/LMX/build/kernel-draft/verification-20261211-182950-dbbe41f4c1ff/report.json` имеет SHA-256 `d20142ed25fcdc1dd5dcd1c167c0035b6adaa9547d368b3e0d88194a6e631306`. SHA-256 снимка входов до и после совпадает: `bfd0bb309d19b4c551b14c72a248605f16cc716339732aa6254746665f4d6170`. HEAD до и после совпадает с указанным коммитом. POSIX TLS был включён. Загрузчик разрешил `libatomic.so.1` в файл SHA-256 `d4a3c900a38ad280bb34003fbf8326fff53229d4bc4fc368bd48783b74680a36`, одинаковый до и после запуска.

`ActualAttemptCheck\run` проверил изолированный callback API в одной owner-arena: producer и отказ вычислялись один раз за попытку, новая попытка вычисляла их заново; `VALUE` и `PLACE` проверялись в обоих порядках; resolver вызывался один раз, прежний снимок сохранялся, а повторное чтение после записи возвращало 9. Получение `BODY` не исполняло тело, два вызова меняли счётчик с 0 на 2. Проверены refusal, повторный вход close из reader и освобождение attempts и удержанных записей. Измеритель с интервалом 0.5 секунды получил 68 полных отсчётов; пик PSS дерева процессов составил `583027712` байт. Эта targeted-проверка покрывает private callback API. Она не расширяет прежнюю полную проверку 53+2 и не проверяет общий `Expression`, публичный `sys` или sequence-приёмник.

### Группировка P0 и fixed P5

В отчёте `/opt/apps/LMX/build/kernel-draft/verification-20261211-190002-2b3713cf2fc2/report.json` (SHA-256 `1a6a113501f100ae83df98fdb6e4a508c7e2582d1f844a8eb25d5d36e91ba327`) случаи `parser_set` и `lower_run` прошли перевод, компиляцию и исполнение с кодами `0/0/0`, `warnings=0` и `stale=false`. SHA-256 снимка входов до и после — `b6386eafb1f2a5cc3d30c4560201d1634ecda7d541e06b13fd0914f10d3e4eaf`. Отдельное сравнение сверило 1245 Git-хешей исходников и 12 артефактов/журналов.

В P0 исполнены четыре точные формы группировки. Все 22 native-пробы fixed P5 прошли, включая `named_actual_effect_order0` и `nested31`; журнал `terra-p5-groups-8012-probes-retry.log` имеет SHA-256 `57e6e7fe4fcf0f882dc87bceb82fd2851400d7e84b4671c784264bdb7c069bf3`. Измеритель памяти дал 244 отсчёта с интервалом 0,5 секунды, без неполных снимков; пиковый PSS дерева процессов составил `694151168` байт. Эта квитанция подтверждает группировку P0 и fixed P5. Копирование Array и публичный P6 этим прогоном не проверялись.

## Последовательные проверки на WSL, 11 декабря 2026 года

Ubuntu, Linux LP64, GCC, ASan и UBSan, по одному работнику компиляции и
исполнения. Отчёты в `/opt/apps/LMX/build/kernel-draft/<id>/report.json`.

| Проверка | Закреплённый коммит | Результат и ID отчёта |
| --- | --- | --- |
| P5 | `708878ccf252be2dcd9fb0167f639e93b04f041c` | `lower_case`, `lower`, `lower_run`, `lower_draft` прошли. У `--lowered base` коды перевода, сборки и запуска `0/0/0`. У `--lowered c_call_one_actual` перевод `0`, сборка `1` с `unknown type name ‘uintptr_t’` на строке 438, до ожидаемого кода 7 дело не дошло. `verification-20261211-113522-29edf592701a`, `stale=false`. |
| Watchdog | `068f4c6c70542131a8f97fa7415bf376d88855a0` | `executor` прошёл, `verification-20261211-114840-9cd316fcc98a`, `stale=false`. Отдельная сборка `ExecutorCheck\watchdog\run` с отказом первого `pthread_join` дала `0/0/0` и строку `watchdog join retry: PASS`. Журналы в `build/wsl-queue/watchdog-068f4c6/`. |
| `ldouble` | `c61e8ed1cfad10d2a2585a1fd69888cfaaf56995` | `printer` прошёл, `verification-20261211-115119-d805290fd5ac`, `stale=false`. `DBL_MANT_DIG=53`, `LDBL_MANT_DIG=64`, поэтому контроль различает прямое чтение `0.1` как `ldouble` и расширение уже округлённого `double`. |
| Callback и Thread | `5bb40f9d7b17e3f3dc60330c66cfb8481910b9a2` | `callback` и `thread` прошли, для `thread` включена проверка утечек. У `--lowered base` коды `0/0/0`. `verification-20261211-115346-b4406db4d34a`, `stale=false`. |

Супервизор записал `QUEUE_COMPLETE` и `FINAL_LOCK_FREE` в
`/opt/apps/LMX/build/lmx_dev/terra-queue-supervisor.log`.

### Защита Records

На `0a63189ae5bd9cfd92d3c81b4eeb7a0836869d20` в WSL Linux LP64 с GCC, ASan и UBSan прошли `physical`, `arrays`, `base` и `printer`. Коды перевода, сборки и исполнения каждого случая `0/0/0`. Отчёт `verification-20261211-123553-b8b7adf834e5` имеет `stale=false`. В `physical` форма 8/10 отвергается до записи. Для двух записей 8/5 проверено обнуление заполнения в обеих записях.

### Повтор P5 с заголовками используемых реестров

На `960d10a32e17ff12c89db42f8895317433294cfb` в WSL Linux LP64 с GCC,
ASan и UBSan прошли `lower_case`, `--lowered c_call_one_actual` с кодами
`0/0/7` и `--lowered base` с кодами `0/0/0`. Отчёт
`verification-20261211-120918-f70240ada1c1`, `stale=false`.

### Короткая проверка профиля native fast

На `086eb789f5c7735c1702886b1f5217a1f8f9f3e2` отдельный Windows-запуск
`check_kernel_draft.py --target-os win --data-model llp64 --case base --profile fast --cc gcc`
через MinGW GCC 13.1 закончил сборку и запуск с кодами `0/0`, `stale=false`.
Отчёт `verification-20261211-120108-93b62b8c0ccf` указывает профиль `fast` и
отключённые санитайзеры.

На WSL пакет Ubuntu Jammy TinyCC `0.9.27+git20200814.62c30a4a-1` отказал при компиляции сохранённого `base` от `708878ccf`. На объявлении с `__thread` получено `';' expected (got "void")`, запуск не состоялся. Журнал `/opt/apps/LMX/build/lmx_dev/terra-tcc-fast.log`.

<a id="p2-posix-tls-wsl-20261211"></a>
### POSIX TLS в P2 на WSL

На `340548acdd5b7d4e1e00b1e98fd5d5fbbf283041` проверка Linux LP64 с GCC,
ASan и UBSan завершилась `passed` при `stale=false`. Хостовый `lower_case`
и `l1_unit`, `l1_receivers` прошли перевод, сборку и запуск с кодами
0/0/0. Для C, напечатанного P5, коды перевода, сборки и запуска составили
0/0/0 у `base` и 0/0/7 у `c_call_one_actual`. Во всех командах компиляции
есть `-DLMX_USE_PTHREAD_TLS=1`, при компоновке передан `-pthread`.

Напечатанный C `base` содержит типизированное состояние потока,
`pthread_key_create`, `pthread_getspecific` и присваивание через
`LMX_TLS_PLACE`. В C `c_call_one_actual` этих объявлений и вызовов нет.
Срабатываний ASan и UBSan не зарегистрировано.
Отчёт `/opt/apps/LMX/build/kernel-draft/verification-20261211-130529-1aa7304e1f91/report.json`.

На Ubuntu Jammy TinyCC `0.9.27` штатный `base` на `f017603d5` с POSIX TLS
успешно прошёл исходный перевод и остановился при компиляции C на
`__ATOMIC_ACQUIRE` с кодом 1. Отчёт
`/opt/apps/LMX/build/kernel-draft/verification-20261211-125749-9da8b7021ec8/report.json`.
[Точечная проверка TinyCC и libatomic](../../dev/wsl_acceptance/terra/TINYCC_ATOMIC_RECEIPT.md)

Проверка отказов POSIX TLS в C затравки на `896ec1ee5` прошла на Linux
через GCC и GNU ld `--wrap`. Обычный запуск завершился кодом 0, каждый
из четырёх отказов — кодом 70 со своим сообщением. При отказе привязки
освобождён ровно выделенный TLS-блок. При отказе отсоединения
привязанный блок не освобождается перед выходом процесса. Посторонние
вызовы аллокатора переданы исходным функциям. [Тест и команды](../../dev/acceptance/posix_tls_faults/README.md)

На `432ed1000b3b799f949e745a58ce0a1dda4dd665` тот же отказной контроль
прошёл на C, действительно напечатанном P2. `l1_unit` на закреплённом
TinyCC прошёл 0/0/0 при `stale=false`. Затем отдельная программа с
GNU ld `--wrap`, GCC, ASan и UBSan проверила пять режимов. Обычный режим
дал код 0 и одно освобождение блока. Отказы создания ключа, выделения,
привязки и отсоединения дали код 70 и ровно одну соответствующую
диагностику каждый. Число освобождений блока составило 0, 0, 1 и 0.
Все прочие вызовы аллокатора переданы исходным функциям. В режиме отказа
отсоединения обнаружение утечек отключено для блока, оставшегося привязанным
до выхода процесса. SHA‑256 исходного C до и после проверки совпал —
`520411dae5beb0a3791262043d6355d6a397a087db53196ed6e3a2e245927ff1`.
Отчёт генерации `verification-20261211-143217-175a72675548`.
Квитанция с командами и исходами режимов
`/opt/apps/LMX/build/wsl-queue/p2-fault-432/receipt.json`.

<a id="wsl-tinycc-short-20261211"></a>
### Штатный короткий запуск TinyCC на WSL

На `62c2d4adac75edb5272bc7173fa30777c58979fa` штатная команда с
`--case base --lowered base --lowered c_call_one_actual --jobs 1 --run-jobs 1`
прошла за 158 секунд при `stale=false`. Цель Linux LP64, профиль `fast`.
Машинная настройка выбрала Jammy TinyCC 0.9.27 с SHA‑256
`fb07d3c3d5d2ee7fbc5821dbe870c7651aea8f41dc38c089c5dcbb266f62ba89`.

| Случай | Перевод / сборка / запуск | Байты C |
| --- | --- | ---: |
| Хостовый `lower_case` | 0 / 0 / 0 | 19 583 203 |
| Обычный `base` | 0 / 0 / 0 | 7 732 590 |
| P5 `base` | 0 / 0 / 0 | 381 496 |
| P5 `c_call_one_actual` | 0 / 0 / 7 | 22 800 |

Хост и оба `base` использовали абсолютный путь к закреплённой `libatomic`.
Загрузчик до и после запуска выбрал один и тот же файл с SHA‑256
`d4a3c900a38ad280bb34003fbf8326fff53229d4bc4fc368bd48783b74680a36`.
В P5 `c_call_one_actual` отсутствуют опции `libatomic`, а `DT_NEEDED`
содержит только `libc.so.6`.

За 313 срезов с шагом 0,5 с не было пропусков чтения PSS. Наблюдаемый
пик дерева составил 666 043 392 байта, поддерева компилятора —
30 402 560 байт. Отчёт
`/opt/apps/LMX/build/kernel-draft/verification-20261211-133055-f9a186cd9925/report.json`.
Сводка памяти `/opt/apps/LMX/build/lmx_dev/terra-launcher-short-memory-summary.json`.

<a id="wsl-tinycc-full-first-20261211"></a>
### Первый полный штатный запуск TinyCC на WSL

На `62c2d4adac75edb5272bc7173fa30777c58979fa` запуск Linux LP64 с тем же
закреплённым TinyCC занял 762 секунды. Все 53 обычных случая прошли
перевод и компиляцию. При исполнении прошли 49 из 53. Обе программы
из P5 прошли с кодами 0/0/0 и 0/0/7. Общий итог `failed`, `stale=false`.

- `lexer` завершился с кодом 24 при сверке байтов входа. Из 1162 строк
  эталона этому снимку не соответствуют два файла, изменённые в `114d500bc`.
  Сканер из ранее принятого GCC-прогона воспроизвёл обе старые пары хешей
  и вычислил новые. В `fbf732ee5` обновлены только эти две строки.
  [Эталон](tests/lexer-reference.txt)
- `binding_draft` и `expression_draft` дали код 3 и отказ B6 при
  объявлении локальной C-записи `L1CUses`. Явная форма C-типа опубликована
  в `a77f81f13` и прошла Windows `l1_unit`.
- `forms` дал код 3: положительный пример ждал вывода неиспользуемого
  TLS-поля. Пример читает поле с `9f5eddaf6` и прошёл Windows `forms`.

При одном работнике перевода, одном компиляции и одном исполнения
наблюдаемый максимум PSS дерева составил 820 460 544 байта,
поддерева компилятора — 33 343 488 байт. Отдельные
`VmHWM` составили 824 737 792 байта у затравки, 208 396 288 у P5,
40 534 016 у компиляции и 198 877 184 у исполняемых проверок.
Сэмплер записал 1502 среза с шагом 0,5 с. Одна проба была неполной,
пиковый срез полон.

Отчёт `/opt/apps/LMX/build/kernel-draft/verification-20261211-133438-d3dd8bcf03d6/report.json`.
Сводка памяти `/opt/apps/LMX/build/lmx_dev/terra-tinycc-full-memory-summary.json`.

После трёх исправлений на `fbf732ee5cf992c1e21a7b4f60674dfaa903fed2`
целевые `lexer`, `forms` и `binding_draft` прошли на том же
TinyCC с кодами 0/0/0 у каждого, `stale=false`. Связывающий тест прошёл
139 модулей и связал по 2058 методов в двух целевых проходах. Наблюдаемый
пик PSS дерева — 636 720 128 байт за 249 полных срезов.
Отчёт `/opt/apps/LMX/build/kernel-draft/verification-20261211-134905-4ee1f002b086/report.json`.

<a id="wsl-tinycc-full-repeat-20261211"></a>
### Полный повтор на TinyCC после исправлений

На `fbf732ee5cf992c1e21a7b4f60674dfaa903fed2` прошли все 53 обычных
случая Linux LP64. У каждого перевод, компиляция и исполнение вернули 0.
Программы из P5 прошли с кодами 0/0/0 для `base` и 0/0/7 для
`c_call_one_actual`. Итог `passed`, `stale=false`. Во всех 55 записях
аргументы компиляции начинаются одним закреплённым префиксом TinyCC
0.9.27 с `-B`. SHA‑256 входов до и после запуска совпал —
`c27cd447195e8b81fdfe86b98a4667676c51225705e7771b8461ae3562882d58`.
Это прогон отдельных проверок чернового ядра.

Прогон занял 750,72 секунды при одном работнике перевода, компиляции
и исполнения на каждой стадии. 53 файла C заняли в сумме 653 324 788
байт. Размеры C из P5 составили 381 496 и 22 800 байт соответственно.
Наблюдаемый максимум PSS дерева — 820 212 736 байт, поддерева
компилятора — 33 756 160 байт. Наблюдаемые максимумы `VmHWM`
составили 824 389 632 байта у затравки, 207 290 368 у P5,
38 879 232 у TinyCC и 189 652 992 у исполняемых проверок. Из 1480
срезов с шагом 0,5 секунды один был неполным, пиковый срез полон.
Пик между двумя срезами мог быть выше.

Отчёт `/opt/apps/LMX/build/kernel-draft/verification-20261211-135256-8557ff142d46/report.json`.
Срезы памяти `/opt/apps/LMX/build/lmx_dev/terra-tinycc-full2-memory.jsonl`.

<a id="wsl-tinycc-checked-comparison-20261211"></a>
### Контроль результатов полного TinyCC-прогона

На том же `fbf732ee5cf992c1e21a7b4f60674dfaa903fed2` отдельный профиль
GCC `checked` с ASan и UBSan прошёл 53/53 обычных случая и обе программы
P5. Коды составили 0/0/0 для обычных случаев и P5 `base`, 0/0/7 для P5
`c_call_one_actual`. Итог `passed`, `stale=false`. SHA‑256 входов до и
после совпал с полным TinyCC-прогоном —
`c27cd447195e8b81fdfe86b98a4667676c51225705e7771b8461ae3562882d58`.
Сравнение `compare_reports.py --toolchain-control --same-outputs`
завершилось кодом 0 и нашло 0 различий. Сверены охват, коды, C всех
55 продуктов и манифесты замыканий 53 обычных случаев.

Контроль занял 1443,84 секунды при одном работнике каждой стадии.
Наблюдаемый пик PSS дерева составил 1 559 531 520 байт, поддерева
компилятора — 935 863 296 байт. Из 2801 среза с шагом 0,5 с восемь
неполны, пиковый срез полон. Измерения обоих профилей и границы покрытия
записаны в [методике памяти](../../design/acceptance-speed/MEMORY.md).
Отчёт `/opt/apps/LMX/build/kernel-draft/verification-20261211-140638-381554c168f9/report.json`.
Сравнение `/opt/apps/LMX/build/lmx_dev/terra-gcc-tinycc-compare-both.log`.

<a id="tinycc-bootstrap-windows"></a>
### Атомарные операции, TLS и ABI Windows-затравки TinyCC

Проверен TinyCC `0.9.28rc master@e89d00a` из пакета UCRT64
`0.9.27.r1485.g79ba9908-1`. У Windows `lower_case/translated.c`
19 453 357 байт, SHA-256
`668593db94e40c80d0e914b8b8677de66517bb27fe131b93b0b20c4b17e7d6e0`,
отчёт `verification-20261211-115613-1740a13da195`. [Пакет MSYS2](https://packages.msys2.org/packages/mingw-w64-ucrt-x86_64-tcc)

- Исходная сборка останавливается на `__ATOMIC_RELAXED`. С собственным
  `stdatomic.h` пакет предоставляет `__atomic_load_n` и `__atomic_store_n`.
  В `libtcc1.a` есть размерные атомарные операции. С одним этим заголовком
  компоновка затравки отказывает на `__atomic_exchange_n` и `GetTickCount64`.
- В двухпоточном контроле с `atomic_exchange_explicit` и публикацией указателя
  с release/acquire TinyCC и MinGW трижды дали `publication=1 updates=200000`.
  `__thread` и `_Thread_local` дали независимые адреса и значения в обоих
  рабочих потоках и главном потоке. У `__declspec(thread)` сборка прошла,
  при запуске все три потока разделили один адрес. Действующая ветвь
  генератора для TinyCC использует `__thread`.
- Диагностический заголовок с типизированным атомарным обменом и импорт
  настоящего `GetTickCount64` дали PE в 10 203 136 байт из тех же C-байтов.
  Системный DLL и отдельный `.def` дали одинаковый исход исполнения затравки
  `0xC0000005`. Типизированный импорт возвращает 64-битное монотонное время.
  [Договор WinAPI](https://learn.microsoft.com/en-us/windows/win32/api/sysinfoapi/nf-sysinfoapi-gettickcount64)
- TinyCC вернул `sizeof(long double)=8` и выравнивание 8 при
  `LDBL_MANT_DIG=64` и `LDBL_MAX_EXP=16384`. Арифметика и `strtold` округлили
  `1 + 2^-60` до 1. MinGW на том же входе дал размер и выравнивание 16
  и сохранил прибавку в обеих проверках. Инструментированный запуск TinyCC
  перед записью в `Records` остановился с `bytes=8 held=10 sizeof_ld=8`.

При допуске новой затравки сверять тип и ширину атомарного места, прежнее
значение обмена и порядок памяти. SDK должен объявлять и связывать
используемые функции с полной шириной результата. Числовой ABI проверяется
по размеру, выравниванию, мантиссе, экспоненте, арифметике, `strtold`, печати
и переходам через C ABI, включая varargs. Для отдельного профиля binary64
требуется явно объявленный ABI, согласованный на всех этих границах.
Контроль `Thread` должен подтверждать изоляцию TLS и восстановление текущего
контекста после выхода из callback. [ABI и инициализаторы](../../design/stage-3-translator/P5-LOWERING.md#73-известные-отклонения-и-ограничения-стадии)

## Проверка P5 и ссылок на методы от 11 декабря 2026 года

На коммите `104746b245a9d285c8459e7df2aaf61f0189b812` в WSL Ubuntu
прошли пять проверок `lower_case`, `lower`, `lower_run`, `binding_draft` и `callback`
с целью `linux`, моделью `lp64`, GCC, ASan и UBSan. У всех код сборки и запуска `0`,
`stale=false`. В `--lowered base` перевод черновиком, сборка напечатанного им C
и запуск завершились с кодами `0/0/0`. Отчёт находится в
`/opt/apps/LMX/build/kernel-draft/verification-20261211-103551-877b7a085d06/report.json`.

В исходном наборе мутационной проверки совпали результаты всех 21 C-пробы,
включая пять проб `ref_*`. Изменённый вариант собрался. При запуске он завершился
кодом `1` после срабатывания ASan на чтении за концом 46002-байтного буфера.
При печати ожидаемого правила `LowerCheck` передал `puts` срез эталона без
завершающего NUL. Стенд не успел записать ни одного из восьми ожидаемых отказов.
Журнал находится в
`/opt/apps/LMX/build/reference-signature-mutation-icr10r_f/mutated-lower.log`, строка 1454.

```bash
.venv/lmx-dev/bin/python -I -B lmx-dev/bootstrap/check_kernel_draft.py \
  --config build/lmx_dev/config.json --target-os linux --data-model lp64 --cc gcc \
  --jobs 1 --run-jobs 1 --case lower --case lower_run --case binding_draft \
  --case callback --lowered base
.venv/lmx-dev/bin/python -I -B lmx-dev/redesign/sonnet/lowering/verify_signature_mutation.py \
  --config build/lmx_dev/config.json \
  build/kernel-draft/verification-20261211-103551-877b7a085d06/report.json
```

### Повтор с выводом правила по его длине

На коммите `dac30d815abf2c8f158221b7a90cb9080534937d` в WSL Ubuntu `lower`
и `lower_run` прошли на `linux/lp64` с GCC, ASan и UBSan. У обоих код сборки
и запуска `0`, `stale=false`. Сошлись все 21 контрольная C-проба.

Мутант с отключённым сравнением сигнатур завершился кодом `3`. Зарегистрировано
ровно восемь отказов `refuse_reference_signature_*`
(`count`, `type`, `result`, `default`, `write`, `actual`, `array_extent`, `nested`).
ASan и UBSan ошибок не обнаружили. Отчёт находится в
`/opt/apps/LMX/build/kernel-draft/verification-20261211-105921-19d0ac5743ee/report.json`,
журнал мутанта — в
`/opt/apps/LMX/build/reference-signature-mutation-oh3r0pel/mutated-lower.log`.

При повторе использованы `--case lower --case lower_run` с тем же конфигом.
Путь к новому `report.json` передан в `verify_signature_mutation.py`.

<a id="part-b-native-runs"></a>
## Прогоны после правок части Б

Полные native-прогоны на WSL Ubuntu, клон `/opt/apps/LMX`, после `git pull --ff-only`:
`python3 -B lmx-dev/bootstrap/check_kernel_draft.py --config build2/lmx_dev/acceptance-source-config.json --timeout 900`. Сборка — GCC 11 с AddressSanitizer и UndefinedBehaviorSanitizer. Раздел
[«Source/native результат на базе 74a9cd6c8»](#current-result) описывает исторический прогон на базе `74a9cd6c8`.
Последний подходящий прогон — `verification-20261207-121723-2a1a6c342dbe` (база `ce8d44455`, PASS 14/14); его строка
есть в таблице выше.

| Коммит | Что вошло | Результат | Время, с | Предупреждения C |
| --- | --- | --- | ---: | --- |
| `fa9353eca` | Б1 (затвор убран), Б3, четыре дескриптора, Б4 шаг 1 | PASS 14/14 | 1136 | 819 |
| `df225b536` | блокировки вне почты убраны, Б4 шаги 2–3, переделка (a) и (b) | FAIL 12/14: `memory` — UBSAN, чтение типа через адрес, который не является записью (`Collection\state_value_ref_byte_to_int\scan`); `ownership` — код 602, утверждение об отказе чужой обычной записи | 1110 | — |
| `2343638fa` | исправление сборщика: одна проверка членства до любого чтения; тест `fa3c4932b` | PASS 14/14 | 1119 | 815: 814 `-Wtype-limits` от цепочки выбора типа литерала (решение E [затравки](../../design/plan-first-item/GENERAL-FORM-BOOTSTRAP.md)), 1 `-Wint-to-pointer-cast` в намеренной отрицательной проверке `PhysicalCheck` |
| `30bc8d3e8` | Б2: ветви `os` платформы, цель и модель данных — явный вход перевода; правки затравки E, D2, A1, A2, B1–B2, C1–C3 | PASS 14/14 (цель `linux`, `lp64`) | 1210 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck`; `-Wtype-limits` — 0 |
| `1e6b6004e` | сверка Г: решения R1, R3, R6–R8 по местам, приложение — все строки решены ([решения](../../design/plan-first-item/RECONCILIATION-RULINGS.md)) | PASS 14/14 (цель `linux`, `lp64`) | 1274 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `aaf1ff92e` | S39: резерв первым изменением в публикации и усыновлении, сброс подготовленного списка после отказа publish | PASS 14/14 (цель `linux`, `lp64`) | 2358 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `e3a3a431d` | имена групп по таблице v2 ([GROUP-NAMES](../../design/plan-first-item/GROUP-NAMES.md)), 451 → 424 группы | PASS 14/14 (цель `linux`, `lp64`) | 1855 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `a03355441` | задание автора: типы LMX без `c.`, `c.*` только в методах-обёртках (`Memory`, `Platform`), операторы `sizeof` и `offsetof`, `f(a b c)`, закрытия `---` по таблице прежнего P0; запоминание исходов вызова в затравке (H12) | PASS 14/14 (цель `linux`, `lp64`) | 708 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `ce8d44455` | П2 и П7 проекта исправлений: один шаг Thread, у каждого Thread свой менеджер и реестр своих детей; проверка описания вне пути записи, монитор почты уступает процессор | PASS 14/14 (цель `linux`, `lp64`) | 823 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `bb0b52d17` | операторы `sys\alignof` и `sys\offsetof`, `sys\alignof` во всех местах (82 приёма и 7 записей ушли); косвенный вызов только по взятой ссылке (H16) | PASS 14/14 (цель `linux`, `lp64`) | 1208 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `b995ab85f` | П1 проекта исправлений (`efecf7341`): затравка без блокировки — описания типов и строки при старте, после старта таблицы только читаются; в C нет `lm_gate`, `pthread_mutex`, `CRITICAL_SECTION` | PASS 14/14 (цель `linux`, `lp64`) | 888 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `8c5001769` | П4 проекта исправлений: один результат анализа на узел выражения (тип, место, допуск, цель вызова, сопоставление фактических, статическое значение), одна таблица операторов, присваивание привязано к месту слева, `sizeof`/`sys\alignof`/`sys\offsetof` — узлы-операторы; C замыкания `038db18f…` тот же у `b307f944e` (запись или дерево) | PASS 14/14 (цель `linux`, `lp64`) | 557 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `0c5fad2de` | вложенные помощники по каталогу (59 групп, 224 вызова путём от вызывающего, правило 8 для трёх имён); строковый литерал в месте-указателе остаётся деревом (`cff36c1ca`) | PASS 14/14 (цель `linux`, `lp64`) | 563 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `28ce8a3f8` | основная часть П3: контекст активаций на арене Thread, прямой вход хода, вызов по типизированной ссылке через хеш (П5.4) | **FAIL 13/14**: `running` вышел с кодом 42 (`tests/running.lm2:226`); повтор случая: 2 из 20 запусков с кодом 42, на `0c5fad2de` — 0 из 20; плавающая ошибка, внесённая П3, исправляется в П3б | 554 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `972f4dd13` | исправление плавающего `running`: возраст отметки, до которой показание часов ещё не дошло, равен 0 (одно правило `Clock\stamp_now\read` для опроса детей, ожидания расписания и предела сирот); тест с фиксированными показаниями | PASS 14/14 (цель `linux`, `lp64`); `running` повторён 100 раз — 100 из 100 с кодом 0 | 569 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `263738e09` | П3б: одна черновая арена сборщика на арену, сбрасывается при каждой сборке; очередь, посещённые, чанки и типы — хеши по адресу; утечка арены почтового ящика при разборе исправлена | PASS 14/14 (цель `linux`, `lp64`); `thread` под LeakSanitizer (`detect_leaks=1`) — без утечек; `running` повторён 50 раз — 50 из 50 | 536 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `ef22b55bb` | индекс страниц чанков у арены для её пользователя: сборщик и проверки владения на ходу находят чанк по странице, а не обходом списка; обходы чужих арен считаются в `c.lmx_searches()`; на ходу — 0 поисков | PASS 14/14 (цель `linux`, `lp64`) | 577 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `6e5f81145` | П5, шаг 1: владелец DATA — статик C, заполняется один раз после построения графа; исправлено обращение по нулевому владельцу при слиянии свободной арены (тест `run_free`) | PASS 14/14 (цель `linux`, `lp64`); `measure_c.py`: проходов от корня 33 927 → 4 364, в телах, обёртках, кадрах и геттерах — 0 (все в построении графа и заполнении статиков); C 26,9 → 25,7 МБ | 491 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `1e092dfda` (голова `d14c1e640`) | П5, шаг 2: одна ячейка на владельца DATA в контексте активаций; кадр ставится только в пустую ячейку и восстанавливается тем, кто его поставил | PASS 14/14 (цель `linux`, `lp64`) | 501 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `a3a725900` | П5, шаги 3–5: тело берёт на входе по указателю C на лексического владельца; значения по умолчанию заполняют функции поля по лексической цепочке владельца; принимающий кадр 6.1.3 заполняется цепочкой своего владельца; `e->bindings`, `lm_bound`, `frame_*` и `get_*` убраны | PASS 14/14 (цель `linux`, `lp64`) | 473 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `151a0e04f` | проход операторов: 214 чтений `length` и 29 чтений `parent` — запросы `length(S)` и `parent(S)`, 23 записи заголовка — `sys\changeParent(S P)`; места найдены анализом самой затравки; 27 чтений остались там, где видимое объявление `parent` затеняет запрос; `parent` и `length` — обычные имена, `node` не переопределяется (семантика 13.2) | PASS 14/14 (цель `linux`, `lp64`) | 499 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `8b6ca84f7` | цикл исполнителя `Executor\item_entry\run` ждёт слот между ходами R0, а не крутится; отказ хода R0 даёт `invalid`; случаи `driven`, `refused`, `renewed` в `tests/executor.lm2` | PASS 14/14 (цель `linux`, `lp64`); `executor` повторён 50 раз — 50 из 50 | 495 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `2bc1817ed` | пункты журнала приёмки: `sizeof`, `c.sizeof`, `sys\alignof`, `sys\offsetof` распознаёт анализ по цели вызова, а не парсер по имени (`3449e7904`); проверки модели выхода в `executor_mail`, которую пишет только ядро, сняты по R1 (`2bc1817ed`); копия внешней подготовки — в очереди (`HANDOFF.md#external-copy`) | PASS 14/14 (цель `linux`, `lp64`) | 526 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `c1637eca7` (голова `60b0df1a1`) | А2: пять `@c.` в методах ядра (`process_deadline` arm и disarm, `running_work` launch, join и prepare) убраны за обёртки `Platform`; `@c.` остались только в шести строках `platform.lm2` | PASS 14/14 (цель `linux`, `lp64`); `measure_c.py`: 395 606 строк, 23 151 209 байт C; `lm_find`, `lm_bound`, `get_` — 0; 251 поиск TYPE по имени, все при старте | 532 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `dfd7cee8f` (голова `e608c4629`) | этап 0: ворота форм `lmx-dev/gate/`; `Platform` получил чтение каталога (`path\open_directory`, `directory\close`, `directory_to_ref_char\next_name`) и отчёт строки; затравка выдаёт runtime обратного вызова для объявленного TYPE | PASS 14/14 (цель `linux`, `lp64`); тесты ворот `tests.test_gate` на WSL на `1673b853f` — 6 из 6 | 536 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `ebe182531` (с `1673b853f`) | затравка: `(` и `[` относятся к элементу перед ними, только когда касаются его; через пробел — своя группа (грамматика: «`[]Model: arr [Model Model]` — The first body's two fields are the name `arr` and a square group»); C черновика и ворот побайтно тот же на обеих целях | PASS 14/14 (цель `linux`, `lp64`); полный набор затравки на WSL на `a0224843c` — 332 из 332 | 489 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `dddbf472c` (с `a922010ca`) | затравка: `const:` на объявлениях, входах, результатах и приведениях; `;` закрывает только текущую короткую форму (грамматика :1296) | полный набор затравки: FAIL — 341 тест, 1 провал и 8 ошибок с одной причиной: `a922010ca` дал `_side_refusal` аргумент `role`, а вызов для `?:` в `semantic.py:516` остался прежним; черновик не прогонялся | 66 | — |
| `047737061` | исправление вызова `_side_refusal` для `?:`; сигнатуры между `a922010ca~1` и головой сверены | полный набор затравки: 341 из 341 | 69 | — |
| `c4d452db4` | одно правило `;` для анализа и графа (`syntax.region_segments`); одна проекция для любой записи объявления (`tests/test_projection.py`) | полный набор затравки: 343 из 343 | 67 | — |
| `8c89d2fc8` (с `c4d452db4`) | этап 1: порядок первичных описаний (`physical.lm2`, коды 90–99), владелец арены (`memory.lm2`, коды 5 и 7); `[][]int` и `[](2)int`, резерв (`arrays.lm2`, `aa2e65934`) | PASS 14/14 (цель `linux`, `lp64`), `verification-20261208-000242-464bf431b747` | 508 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` (сначала записано 0 — ошибка подсчёта Opus) |
| `11e8beefc` (с `e699c1c43`) | затравка: хвост после `;` на строке и в скобках, пустая строка заканчивает деление | полный набор затравки: 343 из 343 | 62 | — |
| `a24215c32` | ворота, строка 7: объявление `KernelArena` на корневом уровне; COVERAGE и EVIDENCE этапа 1 | полный набор затравки, `test_gate` включительно: 343 из 343 | 61 | — |
| `74fef8435` | приёмка этапа 1 на голове: черновик без изменений с `8c89d2fc8`; затравка — хвост после `;` (`e699c1c43`); ворота, строка 7 обобщена (`6957e5ed4`) | PASS 14/14 (цель `linux`, `lp64`), `verification-20261208-002138-9cc265bfe3cb`; полный набор затравки на `6957e5ed4` — 343 из 343 | 482 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `3cfd88c48` | этап 2, шаг 1 — лексер: `kernel/text.lm2`, `kernel/scan.lm2` (24 определения прежнего P0); случай `lexer` сверяет каждый ответ во всех позициях 728 файлов `tests/parser/current` с прежними функциями (`tests/lexer-reference.txt`) | PASS 15/15 (цель `linux`, `lp64`), `verification-20261208-010010-f94a46c0bf36`; полный набор затравки на `c295539aa` — 343 из 343 | 511 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `4bcd2320b` | неиспользуемая таблица комментариев убрана из ядра (комментарии — поля `#`, PORT, шаг 2, решение 5) | PASS 15/15 (цель `linux`, `lp64`), `verification-20261208-014045-dfc3b0d951aa` | 534 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `12c9072fe` (с `0f82fc908`) | этап 2, шаг 2: строка имени держит запись — привязка записи, перенос делит канонические строки и копирует Structure частей, удержание читает тип | PASS 15/15 (цель `linux`, `lp64`), `verification-20261208-015629-ec0c20acb4a2` | 534 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `be73464bd` (с `1b09ee6e2`) | этап 2, шаг 2: контекст типов — одна namespace-Structure системных TYPE; первичные `name`, `decimal`, `hex`, `octal`, `quoted`; сборщик спрашивает описание, без списков | PASS 15/15 (цель `linux`, `lp64`), `verification-20261208-021333-6a6a8ee09072` | 565 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `98a2e3096` (с `1f35cd9ab`) | этап 2, шаг 2: поле `numeric` описания типа (четыре первичные метки) и одно точное преобразование литерала в значение TYPE; `@int: p 0` — дерево (PORT, решения 6–7) | PASS 15/15 (цель `linux`, `lp64`), `verification-20261208-022833-907e0ea5b610` | 562 | 3: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck`; два `-Wsign-compare` в `Types\arena_type_record_negate` (unsigned long long против int) — передано Sonnet на исправление |
| `8dfb4f4e8` (с `9fcb73503`) | затравка по решению 7 PORT: число, отданное указателю, — дерево; в замыкании черновика 65 объявлений из записи стали вычисляемыми полями, C ворот побайтно тот же | PASS 15/15 (цель `linux`, `lp64`), `verification-20261208-025956-1322a9b89320`; полный набор затравки — 344 из 344 | 617 | 3: намеренный `-Wint-to-pointer-cast` и два `-Wsign-compare` из `1f35cd9ab`, ещё не исправленные |
| `52eb0fe2b` (с `576afc3fb`) | решение 7 исправлено: числовой литерал, отданный указателю, — снова запись; имя и `@имя` — деревья | PASS 15/15 (цель `linux`, `lp64`), `verification-20261208-034309-392beed2ee98`; полный набор затравки — 345 из 345 | 593 | 3: намеренный `-Wint-to-pointer-cast` и два `-Wsign-compare` из `1f35cd9ab` |
| `3732fcb88` (с `b9d8463ec`) | этап 2, шаг 2 — выходной слой: `kernel/parser.lm2` (открытые тела во временной арене, закрытые — Structures с именами и строками объявлений; записи по решениям 6–7), `kernel/literal.lm2`; случай `parser_output` сверяет граф с деревом прежнего P0 по строкам STEP2-PLAN; оба `-Wsign-compare` исправлены | PASS 16/16 (цель `linux`, `lp64`), `verification-20261208-035939-1bedc784ee4e`; полный набор затравки — 347 из 347 | 996 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `18294f790` (с `34e0e58ef`, `18469de7a`) | затравка: строка, отданная указателю, — запись-указатель на массив `[n]char` в арене; Array-литерал из допустимых литералов — запись (правило «запись, если компилируется», автор, 8 декабря) | PASS 16/16 (цель `linux`, `lp64`), `verification-20261208-051408-41b12fd92c2b`; полный набор затравки — 360 из 360 | 896 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `ecd52b297` | этап 2, шаг 3: уровни, ограды, пустая строка, комментарии как поля `#`, чтение по частям; случай `parser_stream` — 88 исходников целиком, побайтно, по семь и с разрывом в каждом месте против деревьев прежнего P0 (где он расходится с грамматикой — по грамматике) | PASS 17/17 (цель `linux`, `lp64`), `verification-20261208-053948-f5b60651a61b`; полный набор затравки — 366 из 366 | 1047 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `0fcc88cb3` | этап 2: правило записи в ядре — модуль `Admission` (одна функция допуска литерала на семейство, для построителя и этапа 3), строка-указатель с описанием «строка из n символов», списки `[...]` — записи, NUL за протяжённостью для двери C | PASS 17/17 (цель `linux`, `lp64`), `verification-20261208-061913-46fcb95783ce`; полный набор затравки на `328372503` — 367 из 367 | 1207 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `e3c634874` | этап 2, шаг 4: чтение полей P0 — выражения, квадратная скобка как Structure `[`, разделители с правилом запятой автора, `.(E)` отдельным полем (решение автора 8 декабря); случай `parser_set` — все 392 записи шага 4 набора автора | PASS 18/18 (цель `linux`, `lp64`), `verification-20261208-091751-38b094840fc1`; полный набор затравки — 367 из 367 | 1746 (машина была на пределе памяти) | 2: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` и новое сравнение `size_t` со знаковым числом (`translated.c:565600`), к устранению |
| `3384e1d75` (с `3018d9930`) | затравка проверяет и переводит только дерево вызовов от входа: метод, ссылка на который берётся в достижимом коде, тоже достижим; ошибка в недостижимом коде отказа не даёт (семантика, #explicit-compilation) | Windows/MinGW 13.1, `llp64`, без санитайзеров (короткая проверка Haiku): PASS 18/18; MemoryCheck: тел методов 806 → 259, C 31,6 → 26,9 МБ | 1054 (перевод) + 98 (gcc) | 2: `-Wint-to-pointer-cast` и сравнение `size_t` со знаковым числом в печати графа теста (исправление — в 4b) |
| `ff60f99d0` | этап 2: квадратные скобки и головы читает общий парсер (решение автора 8 декабря): подпарсера нет, двоеточие без головы — атом, число не бывает головой; `parser_set` — 385 записей набора автора, 9 ждут переписывания | PASS 18/18 (цель `linux`, `lp64`), `verification-20261208-112047-cbca928a6def`; полный набор затравки — 367 из 367; в том же прогоне проверен переход затравки на дерево вызовов | 1610 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `e66c9abfa` (с `48832f2a7`, `22a636421`, `5bb7581d3`, `bd770fde1`) | приёмка по случаям (автор, 8 декабря: «приёмку черновика переводить по случаям, а не одной программой на все 18; -- всегда так делайте»): каждый случай переводится от своего входа, компилируется и исполняется отдельно; граф выводится таблицей данных; проверка потоков затравки — общий мемо; каталог SQLite — индексы внешних ключей; `#` отключает структуру | PASS 18/18 (цель `linux`, `lp64`), `verification-20261208-140039-cb0721d737db`; перевод случая 21–42 с, `ownership` 79 с, `executor` 76 с, `parser_stream` 225 с, `parser_set` 352 с | 1478 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `2decd75ea` (с `5852ad2ad`, `4a39c810f`) | этап 2, шаг 5: многострочные скобки и Mix своими потоками, метки Mix внутри строк — поле `{N` за атомом строки (автор, 11 ноября и 8 декабря), `#` отключает структуру, записи набора автора переписаны по правилам 8 декабря | `parser_set` PASS (526 записей), `verification-20261208-153401-492267ee37ef`, 479 с; остальные 17 случаев — PASS на `4a39c810f` (`verification-20261208-150300-efc1b65f83d8`), где `parser_set` падал на трёх записях из-за ошибки генератора эталона («1.» → «1»), исправленной в `2decd75ea` | — | 0 |
| `1deaafd95` | проверка потоков затравки переиспользует регион без вызовов по следу (`ParserStreamCheck`: 217 → 47 с, пик 805 → 269 МБ) | PASS 18/18 (цель `linux`, `lp64`), `verification-20261208-155806-bb7020954d8c`; набор тестов затравки — 369 из 369 | 832 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `d1eb577bb` | таблицы имён ядра — один индекс по корзинам для написаний, имён слотов и объявлений; строки остаются данными графа (разбор 80 000 строк разных имён — 0,78 с вместо больше 120 с на 40 000) | PASS 18/18 (цель `linux`, `lp64`), `verification-20261208-162351-1434b6cff14c` | 790 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `1f1ba30cb` (с `36fd7bc14`, P1 Haiku `28af134aa`) | первые шаги построителя: `sys\fromLmx`, разрешение квадратных скобок при построении графа — отменено автором в тот же день (смысл скобок — семантика компиляции и интерпретации, [журнал](../../LMX_blog/2026-12-08-square-meaning-at-compile.md)); прогон фиксирует состояние до отмены | PASS 20/20 (цель `linux`, `lp64`), `verification-20261208-171339-8b08e578168b` | 1015 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `b56e1ed67` (P1 Haiku `659b729d3`) | этап 3, P1: таблица преобразований на канонических дескрипторах, строки по адресам дескрипторов через общий индекс; опись прежнего ядра и аудит общности парсера | PASS 20/20 (цель `linux`, `lp64`), `verification-20261208-175329-15e1c8a8a0b4` | 1102 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `9e82efdcd` (с `ce68e6434`, `8df0bec94`, `79c55da4b`, `e84f7aaf4`) | программа парсера: квадратные скобки читаются как написаны (`a[i]` = `a [i]`), разрешения скобок в построителе нет, `sys\toLmx` (случай `printer`); слово — байты вне запрещённого набора; «значение или дерево» — проход построителя, парсер не знает TYPE; печать: байты выравнивания `long double` и пустые строки | PASS 20/20 (цель `linux`, `lp64`), `verification-20261208-184919-569f5ca30d1d`; прогон на `27ef2996e` (`verification-20261208-181354-4b1d73462144`) дал 19/20: `printer` падал из-за неопределённых байтов записи `2.5L` на Linux | 1149 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `2d1b84fff` (с `abb203dbd`, `35c4cd2ea`) | общее правило определённых байтов записей (выравнивание обнуляет один помощник записи); набор парсера вырос (семейства пробелов Haiku) | PASS 20/20 (цель `linux`, `lp64`, WSL), `verification-20261208-190921-93024bce04bb` | 1070 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `8412acec3` (с `14d16466e`, `143e6ede8`) | квадратные скобки приклеиваются как `@` (`arr[`), `@` — символ слова, пути — поток атомов; `---` в многоуровневых отступах черновика; набор парсера 775 случаев, 26 пропусков в `parser-set-skips.tsv` | PASS 20/20 (цель `linux`, `lp64`, WSL), `verification-20261208-200739-28fbbf80261d` | 902 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `988877521` (с `b5b4aad24`) | парсер в своём L3 Thread: его запускает R0, `sys\fromLmx` спрашивает сообщением, имена переинтернирует построитель получателя (случай `parser_service`, весь набор парсера идёт через службу); набор — все 801 запись без пропусков; печать `#` составной головы; корень присоединённой арены пуст после сращивания | PASS 21/21 (цель `linux`, `lp64`, WSL), `verification-20261208-221223-0177ef478730` | 1154 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `5317a0c2d` (с `4201c81d4`, `c6c815b6f`, `77046fa0e`) | приёмка этапа 2: S5 — таблицы имён не квадратичны (строк таблиц на строку источника: 95 при 4000 имён, 73 при 16000, граница 200); S2 — построитель не разрешает имена (необъявленные головы строятся как написаны); P4 — генератор набора падает без отсылки к каталогу у различающейся пары (NS-45) | PASS 21/21 (цель `linux`, `lp64`, WSL), `verification-20261208-223441-9edf06512ac0` | 1151 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `a81e1b5d0` (с `b46a6380d`) | один список знаков (вызов перед `(` делает только слово, `.(` — голова Frame); `base_follows`; имена `][` и `)[` — по уточнению автора отменены (`4e8e837ed`), откат у Sonnet | PASS 21/21 (цель `linux`, `lp64`, WSL), `verification-20261208-225623-08795fb1d28a` | 1140 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `bae4c68b9` (с `555447fd8`) | откат имён `][`, `)[`, `}[` по уточнению автора: после `)`, `]`, `}` квадратная скобка свободная; `starts_multiline_quote` и прочие имена сканера без «python»; символьная константа остаётся головой | PASS 21/21 (цель `linux`, `lp64`, WSL), `verification-20261208-232510-f738f00a30df` | 1185 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `7a92473c1` | типы литералов в построителе `sys\fromLmx`: парсер проверяет только написание, тип по суффиксу и величине даёт построитель; новый случай `parser_random` (генератор случайных исходников, вторая версия) | 21 из 22 (цель `linux`, `lp64`, WSL), `verification-20261209-001358-2a2e10ede1e1`; падает только `parser_random` — на найденном им дефекте парсера `@[` (у Sonnet) | 1345 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `fab4fd1e9` | затравка: вызов вычисляет все actuals по порядку до связывания с DATA (`kernel-implementation.en.md#retained-data-frame`); новый случай `places` | 21 из 22 (цель `linux`, `lp64`, WSL), `verification-20261209-013451-f6166b543959`; падает только `parser_random` — на известных дефектах парсера (ведущая точка числа, двойная точка в слове, маркер на вложенном уровне), у Sonnet | 1390 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `b163f8280` (с `77cba32e2`, `b47b05d61`, `a5bd8bd59`) | строка для указателя — обычный Array и `char*` на его первый символ, указатель в storage держит Array; `[]@char`; восьмеричный ноль печатается `0`; серия `@` берёт квадрат, как слово | 21 из 22 (цель `linux`, `lp64`, WSL), `verification-20261209-020138-8c2342274a44`; падает только `parser_random` — на известных дефектах парсера (ведущая точка числа, двойная точка в слове) | 1393 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `3165bb085` (с `16e8ad59c`) | парсер: число с ведущей точкой в строке, двойная точка внутри слова, маркер на уровень ниже самого глубокого открытого уровня (грамматика 2.6.1) | 21 из 22 (цель `linux`, `lp64`, WSL), `verification-20261209-022937-4e6e11d5019b`; падает только `parser_random` — переполнение таблицы в самом генераторе (ASan, исправлено в `516d794e1`) | 1254 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `4fa6425f6` (с `3082689c7`, `c433a86d3`) | число читается как препроцессорное число C, `0x` — одно поле; Frame — одно поле при запятой, как бы ни звалась его голова; построитель берёт группу как инициализатор Array (ARRAY_STORAGE 4.3) | 21 из 22 (цель `linux`, `lp64`, WSL), `verification-20261209-025530-b401045da9a7`; падает только `parser_random` — ошибки генератора в семействах 9 и 10, исправляются | 1386 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `992493fb7` | парсер: в вертикальном теле из нескольких строк строка со знаком на своём уровне — анонимная Structure (грамматика 2.3); дамп печатает символ широкой строки как UTF-8 его кода | 21 из 22 (цель `linux`, `lp64`, WSL), `verification-20261209-035538-4b39f3de3e96`; падает только `parser_random` — его ожидания на этом хэше ещё прежние (исправлены в `cf3816eb4`, `08976f214`) | 1458 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `3ee7a150c` (с `ebee2cd09`, `b96741004`, `5002097d1`) | байт 0 вне сырого текста и комментариев — отказ 30; строка из одних неактивных полей не считается; этап 3, G1 — роли DATA и CODE (случай `grammar`) | 22 из 23 (цель `linux`, `lp64`, WSL), `verification-20261209-042509-602c63f35399`; `parser_random` прошёл; падает `grammar` — UBSan: `memcpy` с нулевым указателем и счётом 0 в `Memory\destination_source_count\copy` (исправлено в `d8a5b4987`: копирование, перенос, заполнение и сравнение при счёте 0 ничего не делают) | 1473 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `bb54462a6` (с `d8a5b4987`, `27c6984d1`, `dfb97768a`) | Memory: копирование, перенос, заполнение и сравнение при счёте 0 ничего не делают; G2–G3: вхождения, пути, вызовы, объявления, квадраты; новый случай `c_call_one_actual` (дверь C, `labs`) | 23 из 24 (цель `linux`, `lp64`, WSL), `verification-20261209-050148-16ccdd9bc19f`; `c_call_one_actual` даёт 7; падает `grammar` — тест сравнивал текст через `strlen` над Array без нуля после него (исправлено в `e93172a9b`) | 1528 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `6de1e1281` (с `e93172a9b`, `9675e4a50`, `5b1ef9138`) | тест `grammar` сравнивает текст по длине; G4: поле `.(E)`; P2: `l1_graph` (чтение графа L1) и первый срез `l1_text` | **PASS 26 из 26** (цель `linux`, `lp64`, WSL), `verification-20261209-052825-35656c4a5565`; среди них `parser_random`, `grammar`, `c_call_one_actual`, `l1_graph`, `l1_text` | 1699 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `df27d5850` (с `796038f1c`, `3abeaedce`, `93913b2fa`) | G5 — отказы без имён; G6 — проверка форм на всём черновике (`grammar_draft`); S9; P2: `l1_state` (TYPE, SCAN) | 27 из 28 (цель `linux`, `lp64`, WSL), `verification-20261209-055836-a265e01ceae1`; `grammar_draft` прошёл; падает `l1_state` — выход 24: `L1State\types\system\name` теряет счёт и ищет TYPE через `Memory\text\measure` по хранилищу имени без нуля после него (передано Haiku) | 1952 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `66d403f00` (с `0b77b94ea`, `630a13ab3`) | P3a: ячейка результата в каждом узле разметки G; P2: поиск системного TYPE по длине и байтам без измерения и без записи в каноническую арену, `heads\same` со счётом; формы заголовков по L1_spec | **PASS 28 из 28** (цель `linux`, `lp64`, WSL), `verification-20261209-065525-130d8bde9ffd`; среди них `grammar_draft`, `l1_state`, `l1_text`, `l1_graph` | 2095 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `fdf68a6a7` (с `9cc7a6786`) | P3a: `kernel/binding.lm2` — первое слово ссылки ищется в самом графе, вид и цель в ячейке результата узла, отказы B1 и B4; две поправки G по обходу всего черновика; P2: реестр методов указывает на цель | **PASS 29 из 29** (цель `linux`, `lp64`, WSL), `verification-20261209-074541-75924812cff5`; среди них `binding`, `grammar_draft` | 2464 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `34107a39a` (с `068672fda`, `0f2fb14f7`, `4bf3c015a`, `c709269f1`) | парсер: `.5` — число и в начале строки, `==` — два атома `=`; затравка отвергает `==`; записи `foreign` (`timespec`, `time_t`) с проверками C99; P2: печать объявлений L1 | **PASS 29 из 29** (цель `linux`, `lp64`, WSL), `verification-20261209-082830-129a5e86e03e` | 2271 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `137dec97f` (с `55f781610`, `f6e5c777d`, `5e9f429d9`) | правило типа-двери по записи C-интерфейса и `binding_draft`; аудит Астры: A5 (допуск нуля в `sys\changeParent` общим допуском), A6 (абсолютный срок процесса), A7 (ёмкость при удалении) | 29 из 30 (цель `linux`, `lp64`, WSL), `verification-20261209-091333-36c23f1666b6`; `binding_draft` прошёл; падает `thread` (выход 96) — A7 требовал арену родителя, а тест обнулял слот; A7 откачен в `8a9efc281` и перенесён в A2 Sonnet | 2533 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `31592a730` (с `278a7d3bc`, `8a9efc281`, `106346746`) | аудит Астры A1: сборщик без реестра TYPE, ссылка на тип читается из записи; откат A7; генератор: `.5` в начале строки, `..5`, `. 5`, `==` как два `=`; P2: печать перечислений | **PASS 30 из 30** (цель `linux`, `lp64`, WSL), `verification-20261209-095653-dbc72ece268e`; `thread` снова зелёный | 2582 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `2aa24db7f` (с `03cfd8c41`, `6985f887c`) | аудит Астры A2 с A7 (подготовка до первого изменения, `keep`) и A9 (одна граница собственных байтов) | 29 из 30 (цель `linux`, `lp64`, WSL), `verification-20261209-104340-e858122a3619`; падает `ownership` — тест отказов выделения задаёт `chunk_size` `SIZE_MAX/2` и ждёт NULL от `malloc`, а ASan по умолчанию прерывает (`allocation-size-too-big`); исправлено в `a2a1f4118` (`allocator_may_return_null=1` для таких случаев, ядро не тронуто) | 2877 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `f0f99a326` (с `a2a1f4118`, `80a4cde5d`, `c42f7405f`, `96f62d632`) | ASan возвращает NULL для случаев отказа выделения; P3b — шаги путей (B2, B3, B5); печать: отступ после комментария, тест печати считает каждый исходник; генератор с новыми формами | **PASS 30 из 30** (цель `linux`, `lp64`, WSL), `verification-20261209-113604-06af9a75054c`; `ownership` снова зелёный | 2608 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `cd67c6c12` (с `c959a0c96`, `46f3df5f0`) | P3c, части 1 и 2: голова вызова связывается как первое слово (B6, B9), правило `cast: (T) \x`, ветвь `os` по цели перевода (B8), проверка связывания по дереву вызовов; P2: прототипы и отказ массивов языка в C-записях | **PASS 30 из 30** (цель `linux`, `lp64`, WSL), `verification-20261209-122833-b317ec304977` | 2759 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |
| `881762ed8` (с `d964670ca`, `25a373688`, `dea17d4d1`) | P3d: слова квадратных скобок связаны, оператор по шаблону; приёмники C `sys\c\include`, `sys\c\layout`; общее правило унарной операции в документах | **PASS 30 из 30** (цель `linux`, `lp64`, WSL), `verification-20261209-140549-dc6ec9fd0e9b` | 5700 | см. отчёт |
| `9d4dacb81` | R1: подпарсер G удалён, связывание на ресиверах по чистому графу; правило строк убрано из парсера; 132 запятые черновика | **PASS 33 из 33** (цель `linux`, `lp64`, WSL), `verification-20261209-174237-e8cccc987e2f` | 2613 | см. отчёт |
| `9be9b37d8` | P4a: группировка выражений (kernel/expression.lm2), журнал чтения связывания, 51 случай и проверка по черновику | **PASS 35 из 35** (цель `linux`, `lp64`, WSL), `verification-20261209-182854-e86591744de3` | 3014 | см. отчёт |
| `6d913a5e5` (с `560229985`, `9906472aa`) | P4: операция по пути, условная форма и разделители среза; P2: печать операторов, вызовов, `:=`, функций, локальных объявлений, платформенная часть (ветка POSIX запущена) | **PASS 37 из 37** (цель `linux`, `lp64`, WSL), `verification-20261209-192832-8e2c1c2b2f81` | 3288 | см. отчёт |
| `0a72e3a3c` (с `0b8f450f1`, `85b6ef097`) | P4c: фактические и формальные, E10–E13, E17, связывание хранит результаты между входами; P2: вызовы методов единицы по C-имени полного пути, `l1_unit`, `l1_callee` | **PASS 39 из 39** (цель `linux`, `lp64`, WSL), `verification-20261209-202843-09117b00a1a4` | 3491 | см. отчёт |
| `fe0a7e4e1` (с `f4ed24c16`, `c555479db`) | P4b3: квадратная скобка-операция и Frame со значением как срез, E14; P2: `break`/`continue`, C-литералы тех же байтов, приведение к указателю, двери `c.` | **PASS 39 из 39** (цель `linux`, `lp64`, WSL), `verification-20261209-212837-9f946aaf7bb9` | 3648 | см. отчёт |
| `7dfed73e1` (с `db0bbecba`, `714b3d194`, `2ea9946e1`, `b35574c79`, `bae436a8b`) | P4d1–P4d3: типы узлов, допуск с таблицей преобразований в словах набора, договор присваивания E8; P2: носитель обратного вызова на LMX, печать функций, локальные объявления в одной строке | **PASS 40 из 40** (цель `linux`, `lp64`, WSL), `verification-20261209-224401-ea5ca17a2547` | 3766 | см. отчёт |
| `6e04229c6` (с `00c621da0`, `a3f428282`, `d0e0c3df6`) | P4e1: Static, значения узлов, Extent в построителе, E18; дочерний Thread: случаи `child`, `callback`, поиск типа по написанию через каноническую арену | **PASS 43 из 43** (цель `linux`, `lp64`, WSL), `verification-20261209-235903-3227e204fbf5` | 4081 | см. отчёт |
| `2107d75da` (с `384fd7423`, `d6c751c00`, `cd4dee308`, `6d8cfed59`, `b4e04b1f9`) | P4e целиком: один обход, PRIORITY операций-слов (E19, B10, отрицательный PRIORITY), вызов через сигнатуру (B7), `\[N]name` без имён | **PASS 43 из 43** (цель `linux`, `lp64`, WSL), `verification-20261210-011359-8d98b00dcb7a` | 3991 | см. отчёт |
| `01377bda8` (с `80a9a763f`, `bd60689e5`, `3aecc682c`) | P3f: каждая скобка головы — свой список (B1, группировка, типизация, Extent), разбор как любой скобки, договор размера (E20, E21) | **PASS 43 из 43** (цель `linux`, `lp64`, WSL), `verification-20261210-022839-b12e2e4cd0ad` | 3884 | см. отчёт |
| `64d6328b5` (с `16994ce36`) | P4f: сверка группировки с разборщиком seed (57193 списка совпали), пробные ошибки | **PASS 43 из 43** (цель `linux`, `lp64`, WSL), `verification-20261210-045711-a20d26841687` | 4345 | см. отчёт |
| `c3d667b9f` (с `1e4df61f7`) | Счётчики в Thread, R0 текущий для проверок и цикла исполнителя | **FAIL: 41 из 43**: `ownership` и `executor` — heap-use-after-free под ASan: текущий Thread указывает в освобождённую арену (Ownership\arena\release) и в кусок, освобождённый сборкой (Collection\arena_thread\collect); на Windows без ASan не видно; исправление у Haiku (цель `linux`, `lp64`, WSL), `verification-20261210-065457-a9a3296e665a` | 4673 | см. отчёт |
| `235c89d7a` | Текущий Thread возвращается при выходе и держится сборкой; `ownership` и `executor` больше не падают под ASan | **FAIL: 44 из 47**: `lexer` (эталон отставал от вырезания Mix из слова, исправлено `d886a58b1`), `binding_draft` и `expression_draft` (B3 — нет запятой после строк присваивания, исправлено `f25cc6916`) (цель `linux`, `lp64`, WSL), `verification-20261210-082242-5416ff975f4a` | 4836 | см. отчёт |
| `8f2df4f58` (с `d886a58b1`, `c40b2f887`, `f25cc6916`, `f644a6838`, `f03f76a1c`) | Исправления лексера и B3; счётчики через TLS без зависимости Memory от Thread; P5a: Lower пишет единицу; P2: H1 `else`, H2 локальная запись | **PASS 49 из 49** (цель `linux`, `lp64`, WSL), `verification-20261210-094346-5d60e2953e38` | 5062 | см. отчёт |
| `c0c091cec` (с `2232ad02b`, `145b8b8b8`) | P5b: вызовы методов (кадр до actuals, actuals по порядку, ячейка возвращается там, где кадр создан), сквозные пробы протокола вызова | **PASS 50 из 50** (цель `linux`, `lp64`, WSL), `verification-20261210-111358-b95cd5bbb91e` | 5454 | см. отчёт |
| `ec3bc8678` (с `38be2620a`, `899ef6090`) | P5c/P5e: перепись Lower по всему черновику (`lower_draft`); P2: H3, H5, `else` с несколькими операторами | **FAIL: 50 из 51**, `lower_draft` — ASan global-buffer-overflow в `LowerDraftCheck\census_row\count`: сравнение длиной правила + 1 с более коротким литералом; исправлено `06f1be371` (цель `linux`, `lp64`, WSL), `verification-20261210-125837-3bc6ef03a575` | 5710 | см. отчёт |
| `145b8bc2c` (с `06f1be371`, `7ae1d039f`) | Перепись Lower: 1971 из 1991 методов, сравнение в переписи по длине; единица несёт include, записи раскладки и tls; P2: `@b` — операнд | **PASS 52 из 52** (цель `linux`, `lp64`, WSL), `verification-20261210-144341-b3b34648fbe4` | 6200 | см. отчёт |
| `2b29d6fe6` (с `eb1fd2d15`, `5c365b382`, `2dced6f14`, `cf337cfc2`, `3daedf8fc`) | P2: H8 десятичные числа с плавающей точкой, H9 приведение к `@`/`@@`; ответ RunningWork по почте, `join` по своему билету, статус `empty` у выборочного приёма | **FAIL: 51 из 52**, `l1_text` — выход 62: проверка ждёт, что у `lmx` нет написания в C, а H4 (`65ed1feaa`) дал ему `Lmx`; ожидание устарело по H4, исправление у Haiku (цель `linux`, `lp64`, WSL), `verification-20261210-162840-1f06225eebde` | 6363 | см. отчёт |
| `e3dc419d5` (с `c02970cc0`, `230a454cc`) | `l1_text` по H4; P3: `sys\X` связывается как члены модуля `sys`; затравка: приёмник `sys\bindNatives` | **FAIL: 50 из 53**, `running`, `running_reply`, `running_loop` — ASan heap-use-after-free в `RunningWork\item\join`: запись `\work_fields\child := 0` после освобождения арены ребёнка; исправлено `c60149745` (цель `linux`, `lp64`, WSL), `verification-20261210-191302-d82c85260edc` | 6544 | см. отчёт |
| `32f256c91` | Проект ускорения: пакетный перевод с тремя процессами, компиляция и исполнение в общем пуле из трёх работников | **PASS 53 из 53**, Linux LP64, ASan+UBSan, `verification-20261211-094245-2322b6e0f9db`, `stale=false` | 1633 | 16; см. отчёт |
| `c2f0737e6` (с `b0e501956`) | C9: знаки по общему списку, точка внутри слова — байт слова, дверей `c.`/`py.` у парсера нет, правила пары `?`/`:` нет | PASS 20/20 (цель `linux`, `lp64`, WSL), `verification-20261208-193910-aea0cbc15a83` | 958 | 1: намеренный `-Wint-to-pointer-cast` в `PhysicalCheck` |

Историческая база на `1d2c45923` — 53/53 за `7376,49` с; порядок, вердикты и коды совпали. На `32f256c91`
три случая при переводе с одним и тремя процессами дали одинаковые C, манифесты и журналы исполнения. При полном
замере шла очистка старых сборочных каталогов. Четыре отчёта с проверенными SHA артефактов и журналами сохранены в
`C:/Nyasha_Planet/lmx_acceptance_evidence/terra-20261211.tar.gz`, SHA-256
`9f384e63cad6855718c2125838d3e86bf0b99015bd8ad1194453e0258d5d79df`.

Отчёты в клоне WSL: `build2/kernel-draft/verification-20261206-234420-e5408d704333/` (FAIL),
`build2/kernel-draft/verification-20261207-004708-864059e0cef9/` (PASS),
`build2/kernel-draft/verification-20261207-021624-cf0be94084c0/` (PASS, Б2) и
`build2/kernel-draft/verification-20261207-083133-177ddcae1dde/` (PASS, сверка Г),
`build2/kernel-draft/verification-20261207-092901-adf7c94d1e86/` (PASS, S39) и
`build2/kernel-draft/verification-20261207-101547-77a0e998fbb6/` (PASS, имена групп),
`build2/kernel-draft/verification-20261207-111958-eae9dedaccb3/` (PASS, задание автора о `c.*`),
`build2/kernel-draft/verification-20261207-121723-2a1a6c342dbe/` (PASS, П2 и П7),
`build2/kernel-draft/verification-20261207-123425-a5e6b785f548/` (PASS, `sys\alignof` и H16),
`build2/kernel-draft/verification-20261207-125511-d5a350480420/` (PASS, П1),
`build2/kernel-draft/verification-20261207-152739-d0e4b8cf0ff4/` (PASS, П4),
`build2/kernel-draft/verification-20261207-154915-4256b899644a/` (PASS, вложения),
`build2/kernel-draft/verification-20261207-173211-2ac42dc6bf0b/` (PASS, П3 с исправлением часов),
`build2/kernel-draft/verification-20261207-174738-58ca948c776d/` (PASS, П3б),
`build2/kernel-draft/verification-20261207-181927-6374d133bc6a/` (PASS, индекс страниц),
`build2/kernel-draft/verification-20261207-182922-6f82f9b697df/` (PASS, П5 шаг 1),
`build2/kernel-draft/verification-20261207-183921-3f66f7d658e0/` (PASS, П5 шаг 2),
`build2/kernel-draft/verification-20261207-184809-dd58eb5b1c87/` (PASS, П5 шаги 3–5),
`build2/kernel-draft/verification-20261207-190352-f78e1311bbda/` (PASS, проход операторов),
`build2/kernel-draft/verification-20261207-192413-06182e5bc0be/` (PASS, цикл исполнителя),
`build2/kernel-draft/verification-20261207-195344-559224e1c889/` (PASS, пункты журнала приёмки),
`build2/kernel-draft/verification-20261207-201606-56936227faff/` (PASS, А2),
`build2/kernel-draft/verification-20261207-210224-af2326a51e00/` (PASS, ворота форм),
`build2/kernel-draft/verification-20261207-211347-94f0945e8550/` (PASS, группы через пробел). Время 2358 и 1855 с
получено при параллельной нагрузке на машину. Во всех прогонах PASS входы
до и после совпали, `stale=false`.

ThreadSanitizer по П1 (WSL, gcc 11.4, тот же C прогона `verification-20261207-125511-d5a350480420`, сборка
`-O1 -g -fsanitize=thread`): случаи `running`, `thread`, `executor`, `executor_mail`, `mail` завершились с кодом 0,
предупреждений ThreadSanitizer нет; тест затравки `CallbackContexts.test_forks_share_canonical_records_and_keep_private_allocations`
под ThreadSanitizer проходит. Среда исполнения TSan из gcc 11 не размещает теневую память при случайном размещении
адресов ядра WSL2 («FATAL: ThreadSanitizer: unexpected memory mapping»), поэтому программы запускаются через
`setarch $(uname -m) -R`.

<a id="part-b2-windows-build"></a>
### Короткая проверка Б2 на цели Windows

Те же исходники, цель `win` с моделью данных `llp64`, переведённая на хосте Windows и собранная MinGW GCC 13.1.0
(`x86_64-posix-seh`) на `-O0` **без санитайзеров**. Полная проверка с ASAN/UBSAN остаётся на WSL. Исходники совпадают
побайтно с коммитом `60d85eda0` (части Б2: `f4db5fa52` затравка, `a7faad81e` служба и драйвер, `e353b61ad` документы).

```text
python -B lmx-dev/bootstrap/check_kernel_draft.py --target-os win --data-model llp64 --no-sanitizers --cc C:/Qt/Tools/mingw1310_64/bin/gcc.exe
```

| Показатель | Значение |
| --- | --- |
| Результат | **PASS 14/14**, `stale=false`, входы до и после совпали (SHA-256 снимка `013f29c6bd11d1745f3b5656006ca7754540e99fdf073af4bac1e4d3c61f1f1f`) |
| Перевод службой (цель `win`, `llp64`) | 823,2 с, `execution=completed`, `result=passed` |
| Сборка C | 54,0 с, `-std=c99 -O0 -Wall -Wextra`, без санитайзеров |
| Предупреждения C | **1**, `-Wint-to-pointer-cast` в намеренной отрицательной проверке `PhysicalCheck`; `-Wtype-limits`: **0** (на WSL до правки E было 814) |
| Тринадцать обычных случаев | exit 0 (0,10–0,22 с каждый) |
| `deadline_expiry` | ожидаемый exit **3** (`EXPECTED_EXIT` для `win`: `abort()` под MinGW), диагностика дедлайна в stderr; вместе с `Platform\carrier_callback` ветви `win:` это единственный случай, где её сторож действительно срабатывает |

Отчёт: `build2/kernel-draft/verification-20261207-014522-ad5c757f1eb5/report.json`. Два замечания об этом прогоне.
Первая попытка (`…013403…`) дала `indeterminate`: проверка устаревания в службе сравнивала явную цель с целью манифеста;
исправлено до коммита `a7faad81e`, регрессия `test_a_check_with_an_explicit_target_is_not_reported_stale`. Две вещи,
найденные именно сборкой под Windows: члены `stdout`/`stderr` записи `ExecutorExitFields` — макросы C (переименованы
в `standard_output`/`standard_error`), а `c._getcwd` и `CreateThread(0, 0, …)` требуют описанного ABI и аргументов NULL.

<a id="review-fix-counters"></a>
### Счётчики `measure_c.py` по пакетам проекта исправлений

[Проект исправлений](../../design/plan-first-item/REVIEW-FIXES.md); цель `linux`, `lp64`, всё замыкание вместе с
проверками. Это статические места в C, а не число исполнений.

| Счётчик | П2: до (`f6065a512`) | П2: после | П1: до (`bb0b52d17`) | П1: после |
| --- | ---: | ---: | ---: | ---: |
| строк C | 386 226 | 393 990 | 393 203 | 396 112 |
| байт C | | | 27 984 485 | 25 176 653 |
| `lm_find(` | 18 987 | 19 593 | 19 469 | 19 469 |
| `lm_bound(` | 398 | 403 | 403 | 403 |
| `lm_gate_enter(` | 10 | 10 | 10 | 0 |
| `lm_callback_create(` | 5 | 5 | 5 | 5 |
| поиск TYPE по имени `lm_type*(e, "…")` | 70 110 | 71 336 | 71 307 | 231 |
| строки таблицы native | 149 | 154 | 154 | 154 |

Рост П2 — новые методы общего шага и новые случаи проверки; вход в контекст меняет П3. После П1 все 231 оставшихся
поиска по имени стоят в стартовом коде (`lm_types_init`, `lm_register_methods`); новых строк C — объявления 1 495
статиков и их заполнение.

Счётчики П5 (тот же `measure_c.py`, цель `linux`, `lp64`): до — `ef22b55bb`, после шага 1 — `6e5f81145`, после шага 2 — `d14c1e640`, после шагов 3–5 — `a3a725900`.

| Счётчик | до П5 | шаг 1 | шаг 2 | шаги 3–5 |
| --- | ---: | ---: | ---: | ---: |
| строк C | 418 298 | 421 146 | 409 007 | 391 612 |
| байт C | 26 939 400 | 25 741 071 | 24 075 308 | 22 923 313 |
| `lm_find(` | 21 134 | 21 169 | 0 | 0 |
| `lm_bound(` | 423 | 423 | 423 | 0 |
| `get_*` | 3 363 | 3 365 | 3 365 | 0 |
| проход от корня `e->root->storage[` | 33 927 | 4 364 | 4 364 | 4 364 |
| из них в телах, обёртках вызова, кадрах и геттерах | 28 442 | 0 | 0 | 0 |

После П5 проходы от корня стоят только в построении графа (`lm_build_graph`, 3 274) и в заполнении статиков владельцев; `lm_outer` берёт кадр за одно обращение (элемент массива внешних кадров вызывающего или ячейка), обхода нет.

П2 с П7 прошли прогон на WSL (строка `ce8d44455`). П2 меняет поведение в двух местах, по общему механизму и R2:
- отказ границы хода R0 заглушка сообщает как `invalid`, а не как `done`;
- закрывающийся Thread снимает отметки сирот со своих детей на любом уровне (раньше это делал только выход для R0, и сироты
  были только у R0).

<a id="current-result"></a>
## Срез P2 (метки и переходы L1), 11 декабря 2026 года

Срез P2 проверен и опубликован: проверен `d77d6592133f418b03fdb3220b922f4ccf7e4970` —
четыре TinyCC-расписки на закреплённом TinyCC (`verification-20261212-014232-8cf84127db29`,
`-014323-b992019b8a35`, `-014400-73e83954fb06`, `-014439-e352bf45a786`; каждая —
`compiler.family = tcc`, профиль `fast`, путь `/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc`,
SHA-256 `fb07d3c3d5d2ee7fbc5821dbe870c7651aea8f41dc38c089c5dcbb266f62ba89`, закреплённая
libatomic `d4a3c900a38ad280bb34003fbf8326fff53229d4bc4fc368bd48783b74680a36`, входы
до/после равны (`inputsBeforeSha256` = `aeac3436188ee5b94a8d3924bf7184c07eb571be4fb3e258c0715447587af561`);
опубликован `4080d7b1c678cbe04ee207a7951452f27c0222c0` (родитель `98979c079`, обычный FF
без force); входы равны — patch-id `fb6da561522e37f1aa4f117aa6126c7fd790d854` одинаков у
a2558994b, d77d65921 и 4080d7b1c, различий по 16 путям нет. Прогоны на GCC `checked`
с санитайзерами (verifications-20261212-{012014,012308,012632,012814}-*) — не в
приёмке. Открытым остаётся доказательство OOM при отказе аллокатора (не выполнялось)
и переходы через finally в P5.

## binding_draft на main: запятая, закрывающая выражение, 12 декабря 2026 года

`binding_draft` был красен на main двумя одинаковыми отказами B2 в
`kernel/array_snapshot.lm2`, метод `detailed`: строка 88 `link\value := made` без запятой,
строка 89 с ведущей `\` читались как одно выражение, и шаг `snapshot_out` требовался как
член `made` (грамматика, [раздел 11](../../docs/spec/LMX_grammar.en.md#separators), :474 и
:502 — запятая завершает выражение). Проба-различитель: с запятой —
`verification-20261212-050256-882d78dad363` PASSED; без —
`verification-20261212-050531-5cf1ceb219a0` FAILED (те же 2). «problems: 2» — один отказ ×
два круга приёмки (win, linux). Датировка: написание внесено `a62691104` (там случай ещё
зелёный — `verification-20261212-050755-1a3b230bb140`; у родителя `c7c86b6f1` файла не было,
`verification-20261212-051000-f2728517d36c` PASSED); красным случай стал на `10276e7ca`
(`verification-20261212-051215-c8621c37fd81`, тот же B2). Правка — одна запятая
(`link\value := made,`); проверен `a4a2121db05dbcc1682c9e646492ce89c1beae15`:
`binding_draft` PASSED `verification-20261212-051627-4e77df9624fd` (SHA-256 отчёта
`bfbb0f0f461c5f5a543649776b849208767ebc41e5fa225cd8a752e12693031a`, входы
`b3b03845c7f002cefc6fd1f8ab655616afb846ff6e4921ed131301e73f156ba4`) и полный список
случаев `--all-cases --lowered base --lowered c_call_one_actual` — 62 случая плюс оба
lowered, все passed — `verification-20261212-051837-64b163edac16` (SHA-256 отчёта
`e711dbca9cf17f4f472a542cb51e0b014212c1ac42cbce65259ea9fc432caf3b`, входы
`69e8641486700995630e25675e97595b92a53ff046de100732f0f0715313789a`); оба на закреплённом
TinyCC, `compiler.family = tcc`, профиль `fast`, входы до/после равны. Опубликован
`e8c2c2e01e0e35efc450e2a3625cde90b8e8e41f` (правка; отчёт пакета
`0660062441e9da6d4ac1eecedbe3bb0b63065e27` поверх; обычный FF, перерождение
`a4a2121db`+`78b216d7e` на `edba2aff2`). Копии семи report.json и лог пробы без запятой —
вне репозитория: `C:/Users/mtkra/.codex/receipts/dr1-20261212/`. [Отчёт
пакета](../../dev/plan-lead/helper/REPORT-DR1-20261212.md).

## Срез вхождения S1+S2 (терминал `]field` и его потребители), 12 декабря 2026 года

Проверен `2db8ca3f8601b7efb5dd4b5fd0ba10a0d39f311b` (перерождение среза на main с
D-R1); опубликованы `09f12e79061aaae5aa05fc36144c0054c2f651e8` (срез S1+S2),
`2db8ca3f8601b7efb5dd4b5fd0ba10a0d39f311b`
(записка фактов P0-ADJACENCY-FACTS), `8ef8404ef887b44d82760c585db887535917023a`
(документы: REPORT-D12 с расписками,
строки отказов в COMPILE-REFUSALS, ссылка NS-48) — обычный FF
`adddea6de70ee14005e0666635e4d7dac2baecd1..8ef8404ef887b44d82760c585db887535917023a`.
Собственные случаи среза: `p0_right_tail` (восемь режимов вхождения, включая
`[k]field`, `[a;b]field`, `struct\ [i]field`, цепочку и edited-trip переименования через
граф) и `p0_square_terminal` (метки TYPE-голов 0–4 и статусы `SquareParts`) — PASSED
(`verification-20261212-043651-6e6579382859`). Приёмочный полный список на дереве
публикации: `verification-20261212-061812-891586dee1a9` — **passed, 64 случая, 0
отказов**, включая binding_draft и expression_draft, lowered base и lowered
c_call_one_actual PASSED; закреплённый TinyCC, `compiler.family = tcc`, профиль `fast`,
входы до/после равны (`548803970e536d80203d1bb767bcd4ad6b24cae86e3ce2412bf4d38404cf8d2f`),
SHA-256 отчёта `abbae3eb2c4406542deb9c1769a29748990d4adbb885287f42ee6f0c1749e695`.
Предварительный прогон на самом дереве среза (`526e22f70`, без запятой D-R1):
`verification-20261212-054610-16be673f6268` — 62 из 64, красны ровно binding_draft и
expression_draft. Первый запуск приёмочного прогона
(`verification-20261212-060712-69044ba74346`) погиб вместе со снятым средой супервизором
фоновой задачи (нехватка памяти) и не считается; перезапущен отцеплённо. Изменение
одиннадцати случаев `path_occurrence` (tests/binding-reference.txt): было — связывание
вхождения, стало — именованный отказ `occurrence_role_unsupported` (fail-closed: у
выбранного вхождения после известного пути нет роли и провайдера слотов источника);
связывание возвращается срезом S5 (провайдер вхождения, сразу после S3). Четыре записи
эталона разбора взяты из нормы (`t233_f13_after_index`, `prefix_type_reference_arrays`,
`prefix_type_and_index_roles`, `spacing5_sq_6`) и пара «только пробелом» занесена как
NS-48. Копии report.json прогонов 061812, 054610, 043651, 043739 — вне репозитория:
`C:/Users/mtkra/.codex/receipts/d12-20261212/`. [Отчёт
пакета](../../dev/plan-lead/helper/REPORT-D12-20261212.md).

## Source/native результат на базе 74a9cd6c8 (исторический)

Последний подходящий прогон: `verification-20261207-121723-2a1a6c342dbe` (база `ce8d44455`, WSL, PASS 14/14,
`stale=false`). Ниже — прогон на базе `74a9cd6c8` с его собственной базой и расписками.

**Source PASS:** полное замыкание `DraftAcceptance\run` переведено действующей службой
за **544,490 с**; `execution=completed`, `result=passed`, `exitCode=0`, `stale=false`.
Расписка: `build2/lmx_dev/runs/20261206-154229-2feb7ff02ac9/receipt.json`.

Общий native-прогон находится в
`build2/kernel-draft/verification-20261206-184228-6313fbe88276/report.json`.
**Native PASS: 14/14**, `stale=false`, `cancelled=false`. Один C99 executable собран GCC
с pthread, AddressSanitizer и UndefinedBehaviorSanitizer за **437,300 с**. Все тринадцать
обычных случаев вернули 0; watchdog завершился ожидаемым SIGABRT с требуемой диагностикой.
Успех прежнего черновика из шести программ к этой переработке не переносится: приведённый
результат получен заново на текущих исходниках.

| Case | Native exit | Исполнение, с | Результат |
| --- | ---: | ---: | --- |
| `base` | 0 | 0.402 | PASS |
| `physical` | 0 | 0.302 | PASS |
| `names` | 0 | 0.415 | PASS |
| `graph_tables` | 0 | 0.301 | PASS |
| `arrays` | 0 | 0.201 | PASS |
| `places` | 0 | 0.207 | PASS |
| `mail` | 0 | 0.302 | PASS |
| `memory` | 0 | 0.201 | PASS |
| `ownership` | 0 | 0.506 | PASS |
| `thread` | 0 | 0.401 | PASS |
| `running` | 0 | 0.301 | PASS |
| `executor` | 0 | 0.403 | PASS |
| `executor_mail` | 0 | 0.301 | PASS |
| `deadline_expiry` | −6 (ожидаемый SIGABRT) | 0.201 | PASS |

В журналах native cases нет сообщений AddressSanitizer или UndefinedBehaviorSanitizer
о нарушениях. Единственное предупреждение C-компилятора — `-Wint-to-pointer-cast` при
намеренном преобразовании малого integer в pointer в отрицательной проверке `PhysicalCheck`.
Оно сохранено в журнале и не выдаётся за отказ либо доказательство общих pointer conversions.

Зафиксированы 89 входов: LM2, Python producers, manifest и выбранная конфигурация.
Снимки до и после побайтно совпали. SHA-256 обоих снимков:

```text
a4edaf30431d625e4d184af10704dec6c8c8ca48effd272c92f14636e1e5fd30
```

Выданный C содержит 28 932 352 байта; его SHA-256:

```text
8fe163edcce2a4352cf6cfd1ec6c7265d0311d8a6c5d91f9ec3f79f52bd94793
```

SHA-256 executable:

```text
275ced3ff818a833470bba23df24e03f516b28382160b297dfcdd2c1b89578da
```

SHA-256 окончательного `report.json`:

```text
5daf01361e027a8a5e3d6510fb6704898b3f240151d2d3c2f6f1bed535508ef0
```

## Что именно проверяет драйвер

[check_kernel_draft.py](../bootstrap/check_kernel_draft.py) использует настоящий Runner службы
`lmx-dev`. Он переводит один entry `DraftAcceptance\run` с полным manifest, проверяет расписку
службы и побайтное совпадение C с её closure manifest, затем один раз компилирует выданный C.
Четырнадцать логических случаев выполняются отдельными процессами. Выбор
`LMX_KERNEL_TEST_CASE` читает обычный LMX dispatcher; исходный entry каждого case сохраняется
в отчёте. Служебная фаза `translate` сама не исполняет LMX или C-компилятор.

Драйвер фиксирует все LM2, manifest, Python producers затравки и службы, конфигурацию,
команду и версию C-компилятора, C и executable hashes. После выполнения он снова читает
входы. Изменённый снимок, отказ, timeout или неожиданный выход исключают PASS.
Исходники и generated C не подменяются между source и native проверками.

Перевод и native работа используют общий machine lock. Окно прежнего компилятора не
открывается. Все результаты находятся в уникальном `build2/kernel-draft/verification-*/`.
`--case` ограничивает исполнение, но сохраняет проверку полного source closure.

## Проверяемые договоры

| Case / исходный entry | Различающее наблюдение |
| --- | --- |
| `base` / `DraftChecks\run` | Конечное начальное связывание, настоящий `lmx`, единый writer, непосредственный TypeRef и каноническое имя. |
| `physical` / `PhysicalCheck\run` | Выравнивание prefix/value, смешанный поток, TypeRef-only uninit, рост без перемещения живых адресов, raw backing без дополнительного TYPE и отказ неверной физической формы. |
| `names` / `NamesCheck\run` | Канонизация имён, имя слота, обратная ссылка объявления Structure, сохранение parent и отдельные локальные состояния при общем canonical context. |
| `graph_tables` / `GraphTablesCheck\run` | Перекрывающиеся slots, физические адреса, внешние native/comment associations и запрос без выделения памяти. |
| `arrays` / `ArrayCheck\run` | Канонический TYPE по осям, fixed/dynamic/zero extent, capacity, resize и assignment с сохранением существующего места. |
| `places` / `PlacesCheck\run` | Общий активный DATA, обновление actual, лексически связанный uninit, отдельные CODE locals, рекурсия и настоящие read/write/address места. |
| `mail` / `MailCheck\run` | Неразделимая donor/target пара, отказ без потери владения, cursor/snapshot, staged publication, selective receive, stable registry и доставка через обычный промежуточный Thread. |
| `memory` / `MemoryCheck\run` | Конструкторный checkpoint, raw storage, живые имена и weak metadata, непрозрачная для GC retained-ветвь, явные execution roots и partial до sweep для неподдержанной формы; страничный индекс арены после отката, сборки и присоединения держит ровно её блоки. |
| `ownership` / `OwnershipCheck\run` | Единый relocation map, циклы/алиасы, lexical parent, сохранение immutable адреса, preflight/reparent, явная внешняя подготовка Thread и plain Message, orphan retention и многоуровневое присоединение неуспешных арен. |
| `thread` / `ThreadCheck\run` | Все сочетания независимых флагов, общий parent heartbeat, нулевая отметка часов, сохранение первого stop/deadline, самостоятельная остановка, каскад ребёнок/внук, Host/Body outcome и failed-arena handoff. |
| `running` / `RunningCheck\run` | Настоящие pthread lanes, собственные активации и TLS, восстановление вложенного stepped контекста, общий защищённый TYPE/name context, join и disarm deadline; DATA группы родителя не меняется шагом ребёнка через менеджер; после первого хода ни один ход вместе со сбором не берёт память из кучи и не ищет ни в таблицах, ни по цепочкам блоков, рост рабочей арены сбора считается отдельно. |
| `executor` / `ExecutorCheck\R0` | R0 как обычный ребёнок структурной OS-заглушки, prepared publication, result, success release, failed-child attach и общее закрытие. |
| `executor_mail` / `ExecutorMailCheck\run` | Host settings через inbox R0, typed exit, отказ неверного sender/type, точные байты stdout/stderr, включая NUL, receipt и fallback. |
| `deadline_expiry` / `RunningCheck\expired` | Отдельный процесс получает ожидаемый SIGABRT и точную диагностику истёкшего общего deadline. |

У Message поля `running`, `success`, `handoff_ready` проверяются как независимые relaxed
атомики. Протокол публикации, mailbox monitor, join и parent heartbeat имеют собственные
обязанности; порядок чтения этих трёх флагов не является синхронизацией между ними.
Родство задаётся `Thread.parent` и единственным Array `Thread.children`, включая связь R0
с OS-заглушкой. Ни особого heartbeat R0, ни счётчика детей в арене не вводится.

Каскад проверяет общий унаследованный deadline, закрытие почты и lane, удаление членства,
присоединение `success=0` арен через два уровня и сохранение физических адресов данных.
После присоединения прежний Thread остаётся terminal Message snapshot: его `slot.arena=0`
и `state=done` не позволяют повторно обратиться к освобождённому дескриптору арены.

Для `independent: immutable` используется допуск с заранее сохранённой физической описью.
Ветвь остаётся read-only в исходной арене до смерти владельца. GC сохраняет её интервалы,
не обходя и не проверяя повторно содержимое. Поиск чужого владельца опирается на эту опись,
не на изменяемый список чужих чанков. Внутренние mutation guards и physical retention
не объявляются полным source qualifier или физической изоляцией памяти.

## Исправления, обнаруженные при выполнении

Первый общий native diagnostic выполнял backend lowering без полного flow verdict.
Он нужен был для локализации ошибок и не принимал исходники. В снимке
`build2/kernel-draft/native-diagnostic-20261206-173434-f4789de6/` C99-компиляция с ASAN/UBSAN
прошла, 11 из 14 случаев дали ожидаемые исходы. Три отказа исправлены до окончательного прогона:

- `MailCheck` выявил захват изменяемого registry в граф почтового ребёнка. Теперь Deliver
  создаёт собственный пустой graph и получает свой Thread из current context; клиентская
  связка registry/API остаётся в арене вызывающего. Проверка чужих mutable DATA сохранена.
- `MemoryCheck` ошибочно требовал Structure declaration backreference для Array. Контроль
  теперь отдельно проверяет имя слота Array, отказ неверной регистрации и обратную ссылку
  настоящей Structure; затем проверяет сохранение всех этих данных при GC.
- `OwnershipCheck` дал `FAIL605`: до публикации членства новый ребёнок не видел разрешённую
  immutable-ветвь будущего родителя. Preflight теперь учитывает предложенную цепочку родителей
  через существующие retained proofs. Временное изменение parent и допуск чужих mutable DATA
  не требуются.

Ранее source checker также обнаружил использование DATA уже завершившегося соседнего
вызова в проверочных программах. Общие setup/run/cleanup сгруппированы внутри действующего
`owned\all` или `suite\all`. Свойства лексического связывания не менялись ради проверок.

## Затравка и служба

Полный набор временной затравки: **193/193 PASS**, 21,316 с, без пропусков. Он включает
native callback с новым активным состоянием, TLS, атомики правильной ширины, типизированные
API и отрицательные проверки неинициализированных actual после кешированного доказательства.
Отдельно проверены сохранение всех исходных позиций при удалении повторных фактов
разрешения и побайтно одинаковый C при включённой и выключенной диагностике анализа.
Повторное доказательство ацикличного поддерева нативных helpers допускается только при
готовых входах без отслеживаемого алиаса, проверенных свободных lexical полях и отсутствии
уже активного вложенного DATA. Четыре различающие пробы проверяют пропущенный actual,
неинициализированную цель известного алиаса, обновление активного общего DATA и отсутствие
лексического значения в новом входе. Это кеш проверки; вызовы в выдаваемом C сохраняются.
Точные ожидания и границы — в [отчёте затравки](../bootstrap/VERIFICATION.md).

Полный набор Python-службы: **73 теста — 72 PASS и один существующий Windows-only skip**,
34.071 с, exit 0. Настоящий MCP stdio проверяет объявленные девять tools, live status,
source route и точный Markdown/sectionHash правил. Фактические source-only расписки,
документационный аудит и ограничения находятся в
[отчёте службы](../../tools/lmx_dev/VERIFICATION.md).

После последней правки producer адресно повторены `test_new_sources` и `test_graph_tools`:
**18/18 PASS**, 6,266 с. На том же принятом export каталог содержит 53 файла, 122 855 узлов,
4196 деклараций, 17 103 references и 2502 C symbols. Полные множества деклараций с учётом
кратности и C symbols совпали с Program/Backend; producer совпал, `staleFiles=0`.
Это read-only сравнение сохранённого экспорта, нового перевода для него не запускали.
Расписка: `catalogue-acceptance.json` рядом с общим report.

<a id="reproduce"></a>
## Воспроизведение

Полный source closure этого черновика требует увеличенного бюджета проверки. В текущем
прогоне задано 1800 секунд для source phase и 900 секунд для C-компиляции. Обычный source
timeout службы равен 300 секундам. Из корня репозитория в Linux/WSL создайте отдельную
конфигурацию проверки, сохранив существующие lock, busy markers и ограничения памяти:

```sh
.venv/lmx-dev/bin/python -B - <<'PY'
from pathlib import Path
import json

root = Path.cwd()
base = root / "build/lmx_dev/config.json"
config = json.loads(base.read_text(encoding="utf-8")) if base.exists() else {
    "version": 1,
    "runs": str(root / "build/lmx_dev/runs"),
    "lock": str(root / "build/lmx_dev/machine.lock.d"),
    "busy_markers": [],
    "memory_start_mb": 0,
    "memory_floor_mb": 0,
}
config.setdefault("bootstrapSourceChecks", {})["timeout"] = 1800
target = root / "build/lmx_dev/acceptance-source-config.json"
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(json.dumps(config, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
PY
.venv/lmx-dev/bin/python -B lmx-dev/bootstrap/check_kernel_draft.py --config build/lmx_dev/acceptance-source-config.json --timeout 900
```

Существующее отключение source checks, если оно записано в исходной конфигурации, сохраняется.
Permit/window этим действием не изменяются. Драйвер включает выбранную конфигурацию в хеши
входов. Для адресного повторения к той же команде добавляются, например,
`--case thread --case ownership`; source closure при этом остаётся полным.

## Платформа и пределы

Проверяемая среда: Linux, Python 3.12.16, GCC/cc 14.2.0 (Debian 14.2.0-19), LP64.
Драйвер использует C99, `-O0 -g0`, pthread, AddressSanitizer и UndefinedBehaviorSanitizer
с остановкой на нарушении. LeakSanitizer включён только для случая `thread`; утечки остальных случаев и отсутствие
всех конкурентных гонок этой конфигурацией не доказываются. Windows/MSVC и другие машинные модели не проверены.

Нативные component cases не являются переносом всего прежнего ядра. В точной описи 78
поддерживаемых runtime-модулей: 28 PARTIAL, 50 OPEN; отображение 31 MAPPED и 47 NEEDS_MAP.
Реализованные механизмы и оставшиеся обязанности сопоставлены с donor в
[PORTING.md](PORTING.md) и [module-ledger.json](module-ledger.json).

Открыты полный TYPE admission и source qualifier, by-value composites, source parser/codec,
общий binding, interpreter, собственный translator/build consumer, полный semantic merge,
wire encoding и восстановление canonical TYPE другого процесса. GraphTransfer предоставляет
физическое конструирование, а не замену языкового copy. Физическая защита памяти акторов
записана отдельным следующим этапом и пока не реализована.

**B1, B2, B3, fixed point, новый seed и восстановление самосборки в чистом клоне — NOT_RUN.**
Эти проверки и дальнейший перенос выполняются по [HANDOFF.md](HANDOFF.md) и общему плану.

## Срез S5a-1 (выбор вхождения: связывание, тип, именованный отказ понижения), 12 декабря 2026 года

Срез S5a-1 проверен и опубликован: проверен `bb2948ff1b773d93b9e7021a4c1ea25e466e39c9` —
полная приёмка `verification-20261212-170343-e3672bc962ce` на закреплённом TinyCC: **64 из 64
случаев passed**, lowered `base` и `c_call_one_actual` passed, `compiler.family = tcc`,
путь `/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc`, SHA-256 компилятора
`fb07d3c3d5d2ee7fbc5821dbe870c7651aea8f41dc38c089c5dcbb266f62ba89`, закреплённая libatomic
`d4a3c900a38ad280bb34003fbf8326fff53229d4bc4fc368bd48783b74680a36`, флаги POSIX-TLS
(`-DLMX_USE_PTHREAD_TLS=1`, `-pthread`), входы до/после равны (`inputsBeforeSha256` =
`8892fb94e4d8bd67a9dd2aef0befe9685ec4819cfa2ff182e1dd0805a4b73615`), stale false, дерево чистое,
23 мин 21 с; SHA-256 report.json расписки
`51d99977ebb7ea8a88eda8e39371077769467fc1a1686580cce1624fa476bec7`. Первая полная приёмка того
же состояния: `9ec840347e066a97575a684050af4f7cde92a889`, прогон
`verification-20261212-163733-be9079187a71` — те же 64 из 64, те же входы
(`inputsBeforeSha256` тот же), SHA-256 report.json
`6ff26bc3da9a7b13df0362c169830ad6b823620e2e6cfc812b94b67c40ebcd2d`. Опубликован
`806d603dabe27121ce8d2e623bc79b3d1d2bb455` — те же 14 коммитов среза, переставленные ведущим на
`c38d2097b753fdf54a41e9c29e1adba588bf5f3b` (обычный FF без force); переноску расписки на
публикационный коммит доказал ведущий по собственному списку входов расписки: 1511 файлов,
каждый blob байт-в-байт равен (exit 0 его инструмента).

Адресная расписка именованного отказа lowered-случая на `bb2948ff1`:
`verification-20261212-170048-0c945170cd4c` — `struct_occurrence` (вход `D\run`) отказывает
с `occurrence_lowering_pending` (methods lowered 0, methods refused 1), входы равны, stale
false — документированное состояние S5a-1 до S5a-2. Четырёхслучайная проверка финального
состояния счётчика (`binding`, `binding_draft`, `expression_draft`, `lower`):
`verification-20261212-162412-63759f4ec1bb` — passed. Диагностические расписки границы B5
(инструментированный throwaway-дерево, копии у ведущего):
`verification-20261212-152227-58420e3f2751` (два слота счёта названы) и
`verification-20261212-162049-b0c50f5183b0` (флаг доходит, литерал назван).

Изменения поведения: одиннадцать path_occurrence-случаев связывания возвращены (девять
байт-в-байт к ожиданиям до S1+S2 из `2b652c93e`; refuse_negative/refuse_floating переименованы,
B2; word-случай — отметка выбора в run time); двенадцатый случай
`path_occurrence_structure_beyond`; `duplicate_data` B4 → B5 (одноимённые места одного DATA
связываются, доступ без вхождения — B5); `tests/translation.lm2:100` B4 → B5 (та же норма);
новый различающий случай `member_structure_bare_in_code` (refused B5: счёт ведёт уровень
НАЙДЕННОГО слова — `walk\place = stands\local`, устанавливает `walk_slot_level\found`; один
функция-счётчик `walk_level_word_occurrence\count` с флагом coded для B5 и нумерации, флаг
передаётся в `declares`; двенадцать вызовов в `binding`, `expression`, `lower`, `lower_ref`
передают 0 явно). Реестр lowered-only случаев драйвера (`LOWERED_ONLY`); `struct_occurrence`
отказывает именованным отказом до S5a-2. Отчёт среза:
[REPORT-S5A](../../dev/plan-lead/helper/REPORT-S5A-20261212.md).

## Срез S5a-2 (понижение постоянного вхождения), 12 декабря 2026 года

Срез S5a-2 проверен и опубликован: проверен `6f67c4a2e7a10479d264ab5772d3c5fd6667697f` —
полная приёмка `verification-20261212-192319-94d7fe610b3b` на закреплённом TinyCC: **64 из 64
случаев passed**, lowered `base` (0 = 0), `c_call_one_actual` (7 = 7) и `struct_occurrence`
(0 = 0) passed, `compiler.family = tcc`, tcc 0.9.27 с аргументом `-B`
`/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc`, SHA-256 компилятора
`fb07d3c3d5d2ee7fbc5821dbe870c7651aea8f41dc38c089c5dcbb266f62ba89`, входы до/после равны
(`fa891f06525fb05c…`), stale false, дерево чистое, 19:23:19–19:49:11 UTC (26 минут); SHA-256
report.json расписки
`7ccc37ef8ba5e287bdd65600802f59f0fee0ec09961daab3f3825725c54b7958`. Первая полная приёмка
раннего состояния: `15d60353f3fa9df8f500fd4f4776755685d6ce0a`, прогон
`verification-20261212-174537-78319bfc577e`, 64 из 64, SHA-256 report.json
`e70c8ae41222ddc4d98b7bb55e0311262c31898d281de49a9f9321705ffa52b1`. Опубликован
`bbbb98e38f3f5ffa22b27b7e532f16ac9257a03e` — три коммита среза
(`15d60353f` срез, `3b2374fdb` собственная проверка ведущего, `6f67c4a2e` исправление
находки проверки — выход из цикла имени места при отказе счёта), переставленные helper-ом на главный
момент обычным FF без force (пересечение входных путей с грязными и неотслеженными файлами
чекаута пусто, проверено списками); переноску расписки доказал ведущий по собственному списку
входов расписки: 1512 файлов, каждый blob байт-в-байт равен, exit 0 его инструмента.

Изменения поведения: lowered `struct_occurrence` зелёный end to end с полным телом раздела 10
(каждое вхождение читает своё, запись через выбранное место меняет только его, адрес выбранного
места написан и прочитан, соседи держат значения; код выхода — номер несостоявшейся проверки);
отказы `occurrence_expression` (число-выражение до S5b), `member_name` (слово члена потеряно) и
новый `member_name_clash` (встреча имён C мест одного DATA) — в таблице COMPILE-REFUSALS; восемь
случаев эталона понижения (lower-reference.txt :2408–2693: occurrence_read, _first, _middle,
_write, _address, _name_once, refuse_occurrence_expression, refuse_member_name_clash); пятый
вход счёта (`coded`) у вызывающих понижения; одна запись имени `name_<номер>`
(`Lower\lmx_size_t_text_to_int\spell` + `Lower\arena_lmx_size_t_to_lmx\numbered`). Отчёт среза:
[REPORT-S5A2](../../dev/plan-lead/coder/S5A2-20261212.md) (на дереве среза; находки F1–F11).
