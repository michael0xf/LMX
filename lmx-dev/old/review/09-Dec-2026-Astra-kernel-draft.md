# Astra: повторный аудит черновика ядра с учётом independent immutable

**Дата:** 9 декабря 2026 года.

**База после `git pull --ff-only --no-stat origin main`:** `0f2fb14f71a7ef37329576fc54d3b8dcf0451657`, ветка `main`.

**Предыдущая проверенная база:** `8b6c65e0bbb3a5fe2e1fe05728a4f0b374ef1cbd`.

**Объём:** повторное исследование `lmx-dev/`, сопоставление с действующей нормой и редизайном Fable, адресные диагностические пробы. Материал фиксирует места для исправления; приёмку этапа и исправление производственного кода он не объявляет.

## 1. Уточнение автора и исправление прежнего вывода

Автор в этом поручении уточнил:

> достаточно просто не удалять старые дескрипторы типов и не перемещать адреса. Я вводил правило: independent immutable сборщик мусора обходит стороной.

Это основание повторной проверки. Опубликованный TYPE неизменяем, его адрес стабилен, его память не освобождает GC. Для чтения типа собственного значения достаточно уже записанного TypeRef. Читать неизменяемые метаданные, необходимые для обхода этого значения, допустимо; включать сам дескриптор и его независимую ветвь в граф собираемых объектов не требуется. Время жизни метаданных относительно зависимых записей также прямо закреплено в [L2 §6][arena-contract].

**Снята прежняя рекомендация считать отдельную службу типов обязательным исправлением A1.** Для найденного пути достаточно устранить зависимость GC от изменяемого глобального перечня TYPE. Не требуется замораживать весь перечень навсегда, если готовые описания не меняются. Не требуется общий mutex. Создание новых описаний само по себе не делает небезопасным чтение старых.

Само замечание A1 сохраняется в более точной форме: GC всё ещё строит ненужный ему снимок изменяемого списка и использует его для проверки «известности» TypeRef. Устойчивость адресов дескрипторов не превращает чтение меняющейся головы этого списка в чтение неизменяемых данных.

## 2. Результат и пересмотр прежних пунктов

На этой базе отмечены **восемь самостоятельных текущих проблем реализации**: четыре группы воспроизведены, четыре прослежены по исходникам. **Отдельно D1 — противоречие в проектном требовании P3**, ещё не установленный исполнимый дефект. Число относится к проверенным областям, не ко всем возможным ошибкам проекта.

| Пункт | Результат повторной проверки |
| --- | --- |
| A1: canonical TYPE registry | Сохранилось лишнее чтение реестра сборщиком; обязательность службы типов как исправления снята |
| A2: поздние выделения после prepare | Сохранилось: move, adopt, публикация детей/outbox |
| A3: `.5` | Прежние inline-примеры исправлены; начало строки ещё противоречит уточнённой норме |
| A4: Python принимал `==` | **Исправлено**, проверено заново; не входит в текущие восемь |
| A5: текстовый специальный случай `0` | Сохранилось, повторно воспроизведено |
| A6: сдвиг deadline | Сохранилось |
| A7: потеря учтённой capacity | Сохранилось |
| E3/E4: TYPE и машинное представление литерала в P0 | **Перенесены в Builder**; старый статус `code pending` устарел |
| A8: P0 отвергает `==` | Отдельное текущее расхождение с правилом от 9 декабря: P0 должен сохранить два атома `=` |
| A9: конец owned storage | Новая проверенная несогласованность: владелец one-past найден, Retention и GraphTransfer отказывают |
| D1: `Name :: @метод` в проекте P3 | Ошибочное требование к DATA-описанию сигнатуры; отмечено отдельно от runtime |

[Машиночитаемые результаты](2026-12-09-recheck/evidence.json) содержат входы, фактические выводы, статусы переводов и компиляций, хеши артефактов и сверенных правил. Ни один результат старой базы не выдан за новый прогон.

## 3. A1 — GC зависит от изменяемого реестра TYPE

**Приоритет:** высокий. **Доказательство:** текущая цепочка вызовов; TSan и падение не воспроизводились.

| Место в `kernel-draft/kernel/` | Наблюдение |
| --- | --- |
| `collection.lm2:22–33,46` | Создание набора `types`, обход `canonical.type_rows`, сохранение набора в состоянии GC |
| `collection.lm2:527–533` | `known` проверяет TypeRef по этому набору |
| `collection.lm2:579,621,651,683` | Потребители проверки «известности» |
| `layout.lm2:514–522` | Поле `CollectionFields.types` |
| `types.lm2:442–452` | Добавление дескриптора меняет голову `type_rows` |
| `builder.lm2:196,218` | Построитель может запросить новый pointer/Array TYPE |

Служба парсера работает на отдельной OS-нити. После отправки ответа она завершает обычный ход со сборкой; получатель после взятия ответа вызывает Builder. Публикация ответа не упорядочивает последующее чтение списка GC отправителя относительно последующей записи Builder получателя. Нужен ранее не встречавшийся TYPE; второй клиент службы для этого не требуется. [Запуск службы][parser-start], [Builder после ответа][parser-read], [список GC][gc-type-set], [изменение головы][type-link].

**Нужно отделить уже правильное от лишнего.** Сборка canonical-арены пропускается, sealed chunks исключаются из собираемой цепочки: [collect][gc-canonical], [find][gc-sealed]. Поэтому обвинение «GC освобождает все общие TYPE» не установлено и не выдвигается. Проблема в дополнительном чтении чужого изменяемого списка ради индекса известных адресов.

**Направление исправления:** убрать построение этого снимка и зависимость от него, согласовав всех потребителей `known`. Для корректной записи читать её стабильный неизменяемый TypeRef; вопросы принадлежности собираемой памяти решать механизмом владения. Сохранить пропуск `independent immutable`. Удаление одного цикла с оставлением пустого `types` сломает все проверки `known` и исправлением не является.

**Условие закрытия:** в GC нет обхода изменяемого глобального списка ради распознавания TYPE; существующие дескрипторы читаются непосредственно; создание нового TYPE при работающей службе не добавляет такого чтения обратно. Ввод службы типов, atomic-головы или общего mutex не является условием закрытия A1.

## 4. A2 — reserve не подготавливает сами записи регистрации

**Приоритет:** высокий. **Доказательство:** порядок текущих действий и отказов; принудительный OOM не запускался.

`Thread.reserve` резервирует массивы, но `Service.place` позднее выделяет запись регистрации и четыре её поля. Это остаётся отказоспособной частью: [Service.place][service-place]. Правило R7 требует готовить необходимую память до видимых изменений: [R7][r7].

| Путь | Место | Последствие отказа регистрационного выделения |
| --- | --- | --- |
| Перемещение | `thread.lm2:362–367` | Старый родитель уже удалён, новый append может отказать |
| Усыновление сироты | `orphan.lm2:86–94` | Результат append игнорируется; состояние schedule/manager/сироты меняется, возвращается успех |
| Завершение хода | `turn.lm2:40–45`, `child.lm2:113–126` | Staged уже перенесён в outbox; commit может отказать после публикации предыдущих детей |

[Move][move], [adopt][adopt], [turn][turn], [commit][child-commit]. Речь об outbox, не о доказанной доставке адресату. Три последствия считаются одним корнем, а не тремя независимыми находками.

Позднее выделение частично признано в [перечне исключений][allocation-exceptions]. Но его описание устарело, а безусловное обещание «отказ ничего не меняет» для этих составных путей неверно. Тест сравнивает адреса backing-массивов и не устанавливает отсутствие выделения отдельных записей: [ownership test][ownership-test].

**Направление исправления:** в подготовительной фазе создавать регистрационные записи со всеми полями, затем только присоединять готовое. Проверить отказ на каждом таком выделении: parent, membership, registry, prepared и outbox не должны оказываться частично опубликованными; adopt не должен возвращать ложный успех.

## 5. A3 — число с начальной точкой всё ещё зависит от позиции

**Приоритет:** средний. **Доказательство:** свежий нативный `ParserStreamCheck`.

Текущая грамматика говорит, что точка перед цифрой начинает число в любом месте; `..5` означает число `.5` на уровне 1: [§14][dot-norm], [§15][level-norm]. Это также явно записано в [PORT, уточнение от 9 декабря][parser-rule].

| Вход | Фактический результат на этой базе | Оценка |
| --- | --- | --- |
| `x: 0.5` | Один атом `0.5` | Положительный контроль |
| `x: .5` | Один атом `0.5` | Прежний дефект исправлен |
| `x: 1 .2` | Атомы `1`, `0.2` | Прежний дефект исправлен |
| `.5` отдельной строкой | Безымянная Structure с атомом `5` | Точка ошибочно стала уровнем |
| `A:` и ниже четыре пробела, `.5` | В A атомы `.`, `5` | Ошибочное разбиение числа |
| `A:` и ниже `..5` | `REFUSED 13 2:3 source level increase must be one step` | Вместо числа на уровне 1 прочитан лишний уровень |
| `c:` и ниже четыре пробела, `.5 .5` | В c атомы `.`, `5`, `0.5` | Одинаковая запись получает разный разбор по позиции |

Два места поддерживают один дефект: `Scan.level_dot_at` не останавливает ведущую зону перед `.digit`, а `compact_piece` содержит отдельное исключение для точки в начале строки. [Первое место][level-dot], [второе место][line-dot].

Новый эталон `dot_numbers` уже закрепляет неправильный результат `.`, `5`, `0.5`: [parser-stream-reference.txt:555–575][dot-golden]. Это сопровождающий дефект приёмки, не отдельная единица в счёте.

**Направление исправления:** применить единое правило `.digit` и в leading zone, и после отступа. Обновить ожидание по грамматике. Сохранить отдельный приоритет `.(`: свежий положительный контроль `x: 1.(2)+3` даёт `1`, Frame `.` с `2`, `+`, `3`.

## 6. A4 закрыто; A8 — отдельный ранний отказ P0 на `==`

**A4, прежняя затравка:** исправлено. `syntax.py:269–270` теперь отказывает на `==` с точным сообщением, оператор убран из семантических таблиц. Свежая проба перевода принимает `1 = 1` и отвергает `1 == 1`. [Lexer затравки][bootstrap-equality], [отказной тест][bootstrap-equality-test].

**A8, текущий P0:** приоритет средний; воспроизведено нативно. В [новом уточнении][parser-rule] два слоя явно разделены: P0 читает `==` как два атома `=`, транслятор отвергает несуществующее сравнение.

Но `kernel/scan.lm2:24–33` сохраняет специальный отказ: [Scan][p0-equality]. Вход `x: 1 == 1` даёт `REFUSED 6 1:6 unexpected character in field list`. Требуемые поля P0 — `1`, `=`, `=`, `1`.

**Направление исправления:** убрать семантический запрет из P0, оставив отказ у транслятора. Новая операция `==` не вводится. Это новое замечание к границе слоёв по норме от 9 декабря, а не повтор закрытого обвинения против Python.

## 7. A5 — `changeParent` допускает орфографию `0`

**Приоритет:** средний. **Доказательство:** повторены анализ, проверка входа и генерация C затравкой.

В `bootstrap/compiler.py:1206–1213` по-прежнему сравниваются `written.kind` и `written.value` с `("number", "0")`: [ветка changeParent][parent-check].

| Второй аргумент | Результат |
| --- | --- |
| `0` | C выдан |
| `0x0` | Отказ: `the new parent is a Structure reference or 0` |
| `0U` | Тот же отказ |
| `(1 - 1)` | Тот же отказ |
| `z`, где `int: z 0` | Тот же отказ |

Для основного вывода достаточно эквивалентных целых `0` и `0x0`: допуск зависит от текста токена. Вопросы вычисления произвольного выражения для этого доказательства не нужны. [Правило очистки parent][parent-norm].

**Направление исправления:** применять общий семантический допуск нулевого адреса/значения, а не расширять частный перечень написаний нуля. Сгенерированный C этих аналитических проб не исполнялся; неправильный отказ происходит до машинной компиляции.

## 8. A6 — относительный остаток перезапускает абсолютный deadline

**Приоритет:** средний. **Доказательство:** преобразование данных по коду, без таймингового опыта.

`Executor.close:227` задаёт абсолютный предел. `ProcessDeadline.arm:12,22` сохраняет оставшуюся длительность; после подготовки и запуска OS-нити `watch:84` вычисляет новый предел как `now() + wait_ms`. [Arm][deadline-arm], [watch][deadline-watch].

Если исходный срок D, остаток измерен в t0, а watcher начал в t1, его срок стал `D + (t1 - t0)`. Задержка подготовки продлевает отведённое время. Это не связано с погрешностью последующего шага опроса.

**Направление исправления:** сохранять исходный абсолютный monotonic deadline и от него вычислять остаток. Условие закрытия — проверка задержанного старта watcher, различающая исходный предел и новый полный остаток.

## 9. A7 — ручной shrink теряет учтённую ёмкость

**Приоритет:** низкий. **Доказательство:** правила представления Arrays и операция удаления.

`Thread.remove:261` напрямую уменьшает length. Для полного массива отдельная строка reserve отсутствует: `Arrays.put:289–297`. При отсутствии строки `Arrays.read:157–161` считает capacity равной текущей length. Поэтому после shrink storage физически остаётся, но его прежняя ёмкость больше не учитывается. [Удаление][children-remove], [чтение capacity][capacity-read], [хранение reserve][capacity-put].

Последствие — повторное выделение backing при следующем добавлении, хотя место было. Потеря пользовательских данных не установлена.

**Направление исправления:** сохранять резерв по общему договору Arrays при уменьшении длины. Если создание строки reserve требует памяти, подготовить её до изменения дерева; не воспроизвести A2 в исправлении A7.

## 10. A9 — физический one-past поддержан не всеми потребителями owned storage

**Приоритет:** средний. **Доказательство:** отдельная нативная [диагностическая проба](2026-12-09-recheck/one_past_probe.lm2), перевод через сервис и компиляция GCC завершились успешно; процесс вернул 0.

Новый `Arena.find` явно включает адрес сразу после всего физического storage: сравнение отказывает только при `offset > bytes`. [Arena:232–250][owned-end]. Но далее:

- `Retention.contains:67` использует `< bytes`; окончательная проверка `214–216` отвергает конец диапазона.
- `GraphTransfer:209–219` сначала правильно переносит указатель с сохранением смещения; затем обязательный repair вызывает `find:124` с тем же строгим `< bytes`. Для собственного не-eternal source repair отказывает, и внешний copy возвращает 0.

[Retention][retention-end], [первый перенос][transfer-first], [поиск пары][transfer-find], [repair][transfer-repair], [обязательность второго прохода][transfer-finish].

Проба использует dynamic Array со storage ровно четыре байта и обычную typed pointer record. В одном и том же графе сначала стоит указатель на второй байт, затем — на `storage + 4`, без разыменования. Подтверждено:

| Наблюдение | Результат |
| --- | --- |
| Interior pointer: Retention и GraphTransfer | Оба успешны; указатель копии имеет правильное смещение |
| One-past: поиск владельца Array и исходной арены | Оба успешны |
| One-past: Retention | Отказ |
| One-past: GraphTransfer | Отказ |

Программа возвращает 0 **при подтверждении описанного нынешнего поведения**. Это диагностическая проба, не нормативный тест, утверждающий, что эти отказы правильны. Кодами 10–12 отделены сбои положительного контроля, 20/21 — неподтверждение соответствующего отказа.

**Направление исправления:** согласовать допустимую границу через уже известный owned region и смещение. Не заменять все сравнения `<` на `<=`: конец Array storage и границы соседних обычных записей имеют разные договоры. Не утверждается, что это новая регрессия: прежний код мог вообще не поддерживать такую форму; установлен дефект завершённости нового механизма.

## 11. D1 — проект P3 подменяет DATA сигнатуры адресом метода

**Приоритет:** исправить до реализации P3c. **Статус:** противоречие проекта действующей норме; исполнимый запрет B7 не установлен.

`P3-BINDING.md:24,100,129,146` требует `Name :: @метод`, а B7 отказывает, когда цель — не метод. То же требование закреплено в `COMPILE-REFUSALS.md:173`: [P3][signature-design], [B7][signature-refusal].

Но `::` потребляет DATA-описание: самостоятельный шаблон, группу объявлений или готовое описание сигнатуры. Пример нормы — `SumSignature :: @SumData`; у SumData не обязан быть CODE. [Семантика:1400–1405][signature-norm], [реализация сигнатур][signature-implementation].

```lmx
SumData:
    int: a
    int: b
    return: int
SumSignature :: @SumData
```

Формальные callable-кандидата действительно могут читаться из его `parent(C)` при последующем сопоставлении. Это не меняет правую часть самого объявления `::` на CODE-цель.

**Направление исправления:** переписать контракт и пример B7 на приём DATA-описания; отделить создание сигнатуры от последующей проверки callable-кандидата. Неполноту P3c не выдавать за уже наблюдённый отказ исполнения.

## 12. Что исправлено и что не является новым нарушением редизайна

E3/E4 реализованы в общей цепочке: P0 сохраняет написание (`parser.lm2:396–408`), Builder вызывает типизацию (`builder.lm2:55–56,72–82`), Literal выбирает TYPE и строит значение (`literal.lm2:212–319`). P0 ещё проверяет форму wide-записи общим helper без выходного буфера; это не создание wchar_t payload в P0. [Parser][literal-parser], [Builder][literal-builder], [актуальное решение PARSER-THREAD][literal-closed].

`ACCEPTANCE.md:83–84,100,128` с прежним `code pending` отстало от кода; HANDOFF:93 тоже неточно объединяет Parser/Builder/G/Binding с ещё будущим переносом. Это следует обновить, но не суммировать как новые алгоритмические дефекты. [Старая таблица][old-acceptance], [HANDOFF][old-handoff].

Общее направление исправленного Fable сохраняется: чистый граф, плоское представление, общий поток записей, обычные Thread и Message, временные данные переводчика в разрешённой роли. Незавершённые P2/C и P3b–e сами по себе не являются нарушениями: границы указаны в планах. Не найдена причина заменять весь редизайн. A1 как раз требует убрать лишнюю зависимость; D1 требует поправить конкретный контракт до его воплощения. [Граница временного runtime/compiler state][core-runtime].

## 13. Выполненные проверки и повторение

### Сервис и нормы

Через штатный stdlib-адаптер `tools/astra_mcp` вызваны реальный `service_status` и `get_spec_rule`. `stale=false`; тексты и SHA-256 четырёх разделов сверены с рабочими Markdown: `kernel.redesign`, `kernel.value_record`, `L2_spec_en.md#arena`, `expression.notation`. Использован существующий backend; разрешения, конфигурация и исходники сервиса не изменялись. Прямое уточнение автора выше применяется дополнительно.

### Парсер

```sh
python3 -B tools/lmx_dev/entry.py check lmx-dev/kernel-draft/tests/parser_stream.lm2 --phase translate --entry 'ParserStreamCheck\run'
```

Перевод прошёл за 23,255 с; GCC — за 4,556 с, exit 0. Использованы `-std=c99 -O0 -Werror=implicit-function-declaration -pthread` и `-lm`. Это компонентная диагностическая сборка, не самосборка ядра.

Для каждого из десяти входов из evidence.json создан отдельный внешний `LMX_KERNEL_TEST_ROOT` с файлом `lmx-dev/kernel-draft/tests/parser-stream-reference.txt`. Заголовок — `== case source_bytes 0 0`, затем LF и исходные байты. Нулевой ожидаемый размер намеренно включает печать фактического дерева: exit 7 и `failed case` здесь ожидаемы. Штатный полный parser suite этим не запускался.

### One-past

```sh
python3 -B tools/lmx_dev/entry.py check lmx-dev/review/2026-12-09-recheck/one_past_probe.lm2 --phase translate
```

Замыкание задаёт соседний `bootstrap-check.json`: kernel и сама проба, entry `OnePastProbe\run`, Linux/LP64. Перевод прошёл за 11,921 с, GCC с теми же флагами — за 2,232 с. Процесс завершился с exit 0 и двумя диагностическими строками, сохранёнными в evidence.json.

После каждого перевода путь C находится в `artifactFiles` ответа сервиса. Его компилируют отдельным вызовом GCC; C и бинарники в этот патч не включены. Хеши C/бинарников и пути исходных receipts сохранены в evidence.json.

### Затравка

Для A4/A5 вызваны `model.analyze`, `model.resolve`, `flow.validate_entry`, `Backend.compile` на входах из evidence.json, ABI LP64, target Linux, entry `probe\run`. C этих проб получен в памяти, но не исполнялся. Это отличает неправильный допуск/отказ исходника от поведения готовой программы.

Полные B2/B3, восстановление seed, TSan, fault injection OOM и тайминговая проба watchdog не запускались. В A1/A2/A6/A7 указаны именно выводы по текущему коду.

### Проверка оформления

`check-docs-edit` выполнен для этого отчёта и индекса review: `stale=false`. Прошли build_semantics, verify_documentation, оба render, manifest, catalogue и проверка байтов. Общий результат — `rejected`: глобальный `check_docs` остановился на `README.ru.md → projects/README.md`, поскольку `projects/` не включён в используемый sparse checkout. Сам файл присутствует в проверенной Git-ревизии; это ограничение данного запуска, не находка в проекте. Полное прохождение общего документационного gate не заявляется.

Дополнительно проверены все 47 ссылок отчёта на закреплённую ревизию — существование файлов и границы указанных строк, локальные ссылки на доказательства, JSON и UTF-8/LF всех пяти файлов патча. Показания документационной проверки сохранены в evidence.json. Отчёт не изменяет нормативные документы.

## 14. Порядок исправления

1. Удалить зависимость GC от изменяемого перечня TYPE, сохранив стабильный TypeRef и пропуск independent immutable.
2. Подготавливать регистрационные записи до видимых составных изменений.
3. Довести P0 до принятой грамматики для начального `.digit` и последовательности `==`; ожидания выводить из нормы.
4. Устранить текстовый допуск нуля, сдвиг срока и потерю учтённого резерва.
5. Согласовать one-past между владельцем storage, удержанием и переносом.
6. Исправить проект DATA-сигнатур до P3c и обновить сводки уже выполненных E3/E4.

Каждое замечание закрывается конкретным изменением и проверкой указанного условия. Старые наблюдения остаются привязанными к своей базе; готовность отдельного механизма не объявляет принятой всю самосборку.

[arena-contract]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/docs/spec/L2_spec_en.md#L383-L396
[parser-start]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/lmx-dev/kernel-draft/kernel/parser_service.lm2#L29-L49
[parser-read]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/lmx-dev/kernel-draft/kernel/parser_service.lm2#L144-L152
[gc-type-set]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/lmx-dev/kernel-draft/kernel/collection.lm2#L22-L46
[type-link]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/lmx-dev/kernel-draft/kernel/types.lm2#L442-L452
[gc-canonical]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/lmx-dev/kernel-draft/kernel/collection.lm2#L331-L338
[gc-sealed]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/lmx-dev/kernel-draft/kernel/collection.lm2#L450-L460
[service-place]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/lmx-dev/kernel-draft/kernel/service.lm2#L187-L204
[r7]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/design/plan-first-item/RECONCILIATION-RULINGS.md#L77-L98
[move]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/lmx-dev/kernel-draft/kernel/thread.lm2#L348-L367
[adopt]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/lmx-dev/kernel-draft/kernel/orphan.lm2#L77-L94
[turn]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/lmx-dev/kernel-draft/kernel/turn.lm2#L38-L45
[child-commit]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/lmx-dev/kernel-draft/kernel/child.lm2#L110-L127
[allocation-exceptions]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/lmx-dev/kernel-draft/PORTING-RECONCILIATION-SITES.md#L731-L756
[ownership-test]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/lmx-dev/kernel-draft/tests/ownership.lm2#L650-L661
[dot-norm]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/docs/spec/LMX_grammar.en.md#L493
[level-norm]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/docs/spec/LMX_grammar.en.md#L558
[parser-rule]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/design/stage-2-parser/PORT.md#L106
[level-dot]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/lmx-dev/kernel-draft/kernel/scan.lm2#L298-L302
[line-dot]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/lmx-dev/kernel-draft/kernel/scan.lm2#L1362-L1366
[dot-golden]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/lmx-dev/kernel-draft/tests/parser-stream-reference.txt#L555-L575
[bootstrap-equality]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/lmx-dev/bootstrap/syntax.py#L264-L273
[bootstrap-equality-test]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/lmx-dev/bootstrap/tests/test_operator_refusal.py#L48-L54
[p0-equality]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/lmx-dev/kernel-draft/kernel/scan.lm2#L23-L33
[parent-check]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/lmx-dev/bootstrap/compiler.py#L1206-L1213
[parent-norm]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/docs/spec/LMX_semantics.en.md#L245
[deadline-arm]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/lmx-dev/kernel-draft/kernel/process_deadline.lm2#L9-L37
[deadline-watch]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/lmx-dev/kernel-draft/kernel/process_deadline.lm2#L79-L95
[children-remove]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/lmx-dev/kernel-draft/kernel/thread.lm2#L246-L267
[capacity-read]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/lmx-dev/kernel-draft/kernel/arrays.lm2#L149-L161
[capacity-put]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/lmx-dev/kernel-draft/kernel/arrays.lm2#L279-L298
[owned-end]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/lmx-dev/kernel-draft/kernel/arena.lm2#L232-L250
[retention-end]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/lmx-dev/kernel-draft/kernel/retention.lm2#L53-L70
[transfer-first]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/lmx-dev/kernel-draft/kernel/graph_transfer.lm2#L193-L219
[transfer-find]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/lmx-dev/kernel-draft/kernel/graph_transfer.lm2#L110-L127
[transfer-repair]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/lmx-dev/kernel-draft/kernel/graph_transfer.lm2#L367-L390
[transfer-finish]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/lmx-dev/kernel-draft/kernel/graph_transfer.lm2#L433-L457
[signature-design]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/design/stage-3-translator/P3-BINDING.md#L94-L101
[signature-refusal]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/design/stage-3-translator/COMPILE-REFUSALS.md#L173
[signature-norm]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/docs/spec/LMX_semantics.en.md#L1397-L1410
[signature-implementation]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/docs/spec/kernel-implementation.en.md#L686-L701
[literal-parser]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/lmx-dev/kernel-draft/kernel/parser.lm2#L396-L408
[literal-builder]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/lmx-dev/kernel-draft/kernel/builder.lm2#L55-L82
[literal-closed]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/design/stage-2-parser/PARSER-THREAD.md#L64-L66
[old-acceptance]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/design/stage-2-parser/ACCEPTANCE.md#L81-L84
[old-handoff]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/lmx-dev/kernel-draft/HANDOFF.md#L87-L97
[core-runtime]: https://gitlab.com/michael0xf/lmx/-/blob/c15d3733e9e51cd9ae6d0fafb3f6604a645f9a51/docs/spec/CORE.md#L296-L309
