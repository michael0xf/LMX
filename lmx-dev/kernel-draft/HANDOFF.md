# Продолжение черновика ядра

Исходники нового ядра остаются в `lmx-dev/kernel-draft/`. `src/` предназначен для принятого
замыкания самосборки. Эта передача описывает код и порядок проверки; она не является
отправленным другому исполнителю сообщением или приёмкой B1.

## Точка продолжения

- [kernel/](kernel/) и [tests/](tests/) — единственные редактируемые исходники данного черновика.
- [bootstrap-check.json](bootstrap-check.json) — весь source closure.
- [PORTING.md](PORTING.md) и [module-ledger.json](module-ledger.json) — точный donor, механизмы и открытые обязанности.
- [VERIFICATION.md](VERIFICATION.md) — source/native verdict и хеши входов/producer.
- [План Astra](../../design/astra/work_plan.md), [общие этапы](../../work_plan.md#stages), [CORE](../../docs/spec/CORE.md#kernel-from-scratch).

База донора — `74a9cd6c880d872e2c3d12a605a213e89b4c9995`. Восстановлено эффективное s5-дерево
по `start_pf_s5.sh`, включая закреплённый base stage и последовательность overlays.
Опись содержит 78 поддерживаемых runtime-модулей. Каждый source связан с Git blob, SHA
и цепочкой наложений. Отдельный L1-донор доставки также указан. Произвольный файл из
старого `selfbuild/` не заменяет эффективный donor без проверки его байтов.

Состояния PARTIAL/MAPPED подтверждают конкретный перенос и прочитанный механизм;
они не означают принятия всего прежнего модуля. Счётчики находятся в ledger. Старые
проверки `win-s5-19` и прежнего маленького черновика не наследуются переработанной версией.

## Договоры, которые сохраняются при расширении

1. Один stream стабильных чанков. TypeRef непосредственно перед value; размер и alignment
   задаёт описание. Интервал отвечает за принадлежность, а TYPE читается из записи. Пользователь арены спрашивает
   принадлежность по её страничному индексу (`held_value`), читатель чужой арены — обходом цепочек (`owns_value`).
2. TYPE и служебные таблицы — обычные данные. Начальный цикл конечен, family — адрес первичного
   описания. Блокировок в аренах нет (слова автора от 6 декабря): единственная синхронизация ядра — передача
   Message в ящик; публикация чанков согласована с чтением принадлежности. Storage принадлежит своему значению и не имеет
   дополнительного TYPE. Затравка создаёт все описания и строки замыкания при старте; после старта канонические таблицы
   только читаются ([что выдаёт затравка](README.md#bootstrap-output)).

   Атомарные связи чанков остаются из-за читателей чужих цепочек: `GraphTransfer\arena_address\find` проходит арену
   Thread, арены всех его предков и canonical (привязка графа предка, перенос и preflight reparent, пока предок
   может выделять на своей нити); `Service\…\registrable` и `unregister` читают арену ребёнка при усыновлении, когда
   ребёнок может идти на своей нити; `Retention\owner_value\read` через `Records\arena_item\valid` читает canonical
   (описания). На пути записи проверки описания нет.
3. Базовая запись `lmx` (описана в `layout.lm2`, пишется `@lmx`) содержит `parent`, `length`, `storage`. Message имеет четыре поля; Thread сохраняет
   этот префикс. Надзор — `Thread.parent` и единственный Array `Thread.children`. Арена
   не хранит счётчик детей или второе дерево надзора. Заголовок читают `length(S)` и `parent(S)`, пишет родителя
   `sys\changeParent(S P)`; поле читается прямо там, где объявление перекрывает имя.
4. Running, success и handoff_ready — независимые relaxed atomics. В отдельном общем handshake
   родитель отвечает через свой единственный `children`, обновляя `Thread.alive` ребёнка.
   Это правило каждой пары родитель/ребёнок. Первая stop-метка сохраняется, inherited
   deadline не начинает новый отсчёт. R0 использует те же механизмы: заглушка отвечает на его отметку и закрывает
   его по сроку, а хост ведёт R0 [циклом хоста](README.md#host-loop). Ход идёт в [контексте активаций](README.md#activation-context)
   своего Thread.
5. Методы группируются по полному DATA; вложенные срезы получают внешний кадр лексически.
   Повторный вход меняет общие места, нужные прежние значения сохраняются в CODE locals. В выданном C у каждого
   владельца DATA есть ячейка контекста активаций, и тело берёт его кадр прямым указателем.
6. C layouts и callback ABI порождаются из LMX-фактов. Нативная дверь выполняет машинное
   действие, а Thread/mail/ownership policy остаётся в LMX. `c.*`/`py.*` — атомы, поле
   нативной записи за местом LMX пишется `p\field`.
7. Independent immutable ветвь после допуска сохраняет исходный адрес и арену при merge.
   Каждое вхождение удерживается до смерти владельца; GC не обходит содержимое ветви.
   Ребёнок не переживает владельца сохранённой внешней ссылки. `Retention\arena_branch\check` — проверка замыкания
   для тестов; она не заменяет общий qualifier.
8. Языковой copy переносит адреса корневых slots, сохраняя parent целей. GraphTransfer —
   внутреннее глубокое конструирование с единым map, используемое переносом и будущим merge.
9. Collector сохраняет живые адреса; при ошибке mark не делает pruning/sweep. Continuations
   и RootHandle имеют явные ordinary execution tokens вне пользовательского Message.graph.
   Checkpoint откатывает незавершённое выделение/публикацию и не отменяет старые эффекты.
   Изменённая execution-root head запрещает rollback до освобождения памяти; вечную цепочку откат не освобождает.
10. Отступы строят graph. Return/end остаются обычными узлами, return действует на написанном
    месте. Многоуровневый dedent допустим в DATA и CODE без обязательного closing marker;
    `---` сохраняется, смысл end определяет семантический consumer.

Например, `return` остаётся соседом всего if/else:

```lm2
if: place = 0
    \result := length(item)
else:
    \result := \place
return: 0
```

## Написанные механизмы и открытые границы

| Область | Имеющийся перенос | Продолжение |
| --- | --- | --- |
| Физическая основа | Named views, единый stream, TypeRef-only uninit, Header/slots, checkpoint и attach, страничный индекс чанков | Остальные value families и consumers; индекс владельцев внешних ссылок (чужой читатель идёт по цепочке). |
| Types/names | Canonical context без затвора (владелец TYPE открыт, см. ниже), pointer/Array/uninit, оси, slot/declaration names | Full requirements/models, directed satisfies/implements/conversion, local-model lifetime и индекс. |
| Arrays/graph | Плотные primitive/pointer Arrays, reserve/resize/assignment, имена и metadata | By-value composites, used/selectors, source builder/codec и language-level consumers. |
| Message/Thread | Реальные записи, schedule/turn, children/prepared, stop/deadline, managers/OS lanes, settle/orphan; текущие нативные cases прошли | Расширять взаимодействия и переносить непокрытые source consumers. |
| Mail/service | Donor/target pair, monitors/cursor, staged publication, stable registry, ordinary Thread delivery; реестр Thread перечисляет только прямых детей | Доставка глубже прямых детей — через router Message ([семантика 15.5.2](../../html/LMX_semantics.en.md#messages)), в черновике его нет; полный language-level send/receive consumer, persistence и внешнее адресование. |
| Ownership/retention | Общий physical map, циклы/sharing, preflight/reparent, explicit external preparation | Source qualifier, full merge/implements proof tables, by-value arrays и wire restoration. |
| Collection | Typed worklists, strong roots/inbox snapshot, weak fixed point, stable chunk sweep; одна рабочая арена на арену, после первого хода без поисков и без выделений, кроме роста данных | Более точное отделение ключей в живом чанке и поддержка остальных interior/dense forms. |
| Executor | R0 через ordinary child construction, host settings/exit письма и общий lifecycle; [цикл хоста](README.md#host-loop) `open`, `run` или `step`/`renew`, `close` | Полный source program consumer; finite exit admission не заменяет implements. |
| Parser/binding/interpreter/translator | В ядре: парсер (перенос прежнего P0), построитель `sys\fromLmx` с типизацией литералов, строгий подпарсер G и первый шаг связывания P3a; временная Python-затравка переводит черновик | Перенести эти компоненты в само ядро, получить собственную генерацию и самосборку. |

Граница владельца TYPE и имён открыта: её владелец — служебный L3 Thread переводчика или интерпретатора, ответ записан в
[Б1](../../design/plan-first-item/CONTRACTS-B.md#b1-open). Новое описание другому Thread получает через Message; особых
случаев канонической арены не добавляется. Граница закрывается вместе с транслятором, когда появляется служебный Thread.

Неподдержанный GC interior pointer или dense composite возвращает partial до изменения
weak chains и освобождения чанков. Внешняя подготовка plain Message получает явный view
текущего Thread для происхождения известных immutable-ветвей. Неизвестные mutable ссылки
и физические Thread/native адреса на внешней границе отвергаются. Этот API не является
сетевым протоколом и не восстанавливает canonical types другого процесса.

<a id="external-copy"></a>
В очереди: материализующая копия внешней подготовки (`Reparent\home_moved_view_proposed_external_prepare\context\perform`
через `GraphTransfer\context_value\copy`). Она читает таблицу тел и данные арены, чей Thread может исполняться; в
черновике её зовут только проверки. Копию должен делать сам владелец источника, а результат — идти сообщением; это
исполняется вместе с форматом внешней передачи ([CORE §7](../../docs/spec/CORE.md)).

При присоединении арены неуспешного ребёнка сначала закрываются почта и lane, затем
удаляется членство. Его Message остаётся завершённым снимком с прежними TYPE, graph,
флагами и адресами; `slot.arena=0`, `state=done`. Следующий уровень join не получает
указатель на уже освобождённый KernelArena. Отдельного реестра завершённых Thread нет.
Самостоятельный stop и каскад ребёнок/внук прошли в текущем нативном прогоне
`ThreadCheck`/`OwnershipCheck`; это конечные случаи, перечисленные в VERIFICATION.

## Приёмка текущего замыкания

Подготовьте `build2/lmx_dev/acceptance-source-config.json` по
[рецепту воспроизведения](VERIFICATION.md#reproduce): source-фазе он задаёт бюджет 1800 секунд вместо обычных
300 и сохраняет текущие lock, busy markers, ограничения памяти и состояние допуска.

```sh
python -B lmx-dev/bootstrap/check_kernel_draft.py --config build2/lmx_dev/acceptance-source-config.json --timeout 900
```

Один `DraftAcceptance\run` переводится через настоящую службу и компилируется один раз.
Четырнадцать логических случаев выполняются изолированными процессами с выбранным
`LMX_KERNEL_TEST_CASE`; исходный entry каждого case остаётся в расписке. Драйвер сверяет
source/producer/manifest до и после, использует общий lock и пишет только в `build2/`.
Для адресного повтора задаётся `--case`, например `--case mail --case executor_mail`.

Служебный syntax/static/translate не исполняет программу. Native compiler и execution
идут отдельными шагами драйвера; ожидаемый watchdog SIGABRT имеет отдельный контроль
диагностики. Точные результаты и ограничения sanitizers берутся из VERIFICATION.
Исторический отчёт `verification-20261206-184228-6313fbe88276` (база `74a9cd6c8`) принят: **14/14 случаев**, `stale=false`,
совпадающие снимки source/producer/manifest. Source-проход занял 544.49 с, сборка GCC с
AddressSanitizer/UndefinedBehaviorSanitizer — 437.3 с. Проверка утечек в том запуске отключена;
полная самосборка и B1/B2/B3 в этот результат не входят. Прогоны по коммитам — в
[таблице VERIFICATION](VERIFICATION.md#part-b-native-runs).

## Дальнейший порядок

1. Сверить финальный отчёт с применённым деревом и повторить адресные cases при изменении
   общих представлений или producer. Закрывать донорскую обязанность по наблюдению и её consumers.
2. Дополнить TYPE/admission/place/owner операции, необходимые ближайшему source closure.
   Для каждого добавления вывести различающий случай из нормы, сохраняя уже принятую модель.
3. Перенести единый P0, square subparser и builder. Сохранять Frames, написанные parent,
   комментарии, скобки и границы при печати/повторном чтении. Потребители читают один чистый graph.
4. Перенести semantic checker и binding: общий DATA, lexical uninit, actual mapping, places,
   return/end и явный compile/endturn. Синтаксический graph не получает роль до потребления.
5. Собрать собственный translator/tool с точным manifest, ABI и списком build checks.
   Если closure потребляет исполняемую проверку, её исполнитель входит в ту же сборку;
   неподдержанную проверку нельзя молча пропускать.
6. После приёмки полного замыкания перенести один источник в `src/`. Получить B1→B2→B3 на
   WSL Ubuntu, сравнить B2/B3 побайтно, восстановить seed в чистом клоне. Затем удалять
   временную затравку и прежние деревья по плану. Сейчас эти поколения не получены.

### Физическая защита памяти — дальнейшая работа

По уточнению автора в план входит подключение средств защиты памяти по владельцу арены
и текущему актору. Shared immutable должны быть доступны только для чтения; чужие
изменяемые данные — недоступны. Это касается и stepped-акторов на одной OS lane:
граница прав меняется вместе с текущим актором, а не только с потоком ОС. Отдельно
проверяются transfer/attach, нативные двери и служебные права надзора.

Нынешняя реализация и её native проверки физическую изоляцию не предоставляют; общий
source qualifier также остаётся открытым. Конкретная библиотека пока не выбрана.
Ожидаемые проверки записаны в [дальнейшем плане](../../work_plan.md#actor-memory-protection-20261206).

## Служба разработки

Активная реализация — `tools/lmx_dev/entry.py serve`, временно Python. Для новых исходников
она автоматически выбирает bootstrap и ближайший manifest. Её девять tools включают
source checks, документационный аудит, live server status, catalogue/query, Markdown examples
и graph diff. Каталог получает graph export того же прохода, а source/producer/entry/data-model
снимок определяет свежесть строк. Документационный аудит сообщает существующие BOM, даже
когда прочие validators проходят; найденные факты не скрываются ради общего PASS.

После обновления файлов уже запущенная служба показывает stale. Reconnect запускает процесс
из клиентской команды; при старой команде нужен перезапуск сессии. Подробности и фактические
stdio проверки — в [документации службы](../../tools/lmx_dev/README.md) и
[её отчёте](../../tools/lmx_dev/VERIFICATION.md). Legacy implementation сохранена в
`tools/lmx_dev/previous-lmx-implementation/`; её permit/window и прикладной slot не подменяют
проверки новой линии.

## Продолжение носителя callback в P5

`sys\c\callback(ref payload)` принимает два операнда, а `Callback\maker\make`
получает также арену для записи LMX-пакета. Проект пока оставляет открытым,
откуда ресивер берёт эту арену. Синхронный вход в Thread и вход из ОС
предъявляют разные требования к моменту установки текущего Thread. Поиск
моста через `Lowered\reference_to_ref\bridge` выполняется до входа в метод,
который мог бы установить текущий Thread. [P5 §7.4](../../design/stage-3-translator/P5-LOWERING.md) · [Поиск моста](kernel/lowered.lm2)

| Место создания | Какая арена доступна и до какого момента |
| --- | --- |
| `Thread\arena_item\open_context` | Арена целевого Thread передана в метод. `turn` и `step` создают пакет до установки этого Thread как текущего. `Arena\arena\release_attached` освобождает пакет до освобождения чанков. [Thread](kernel/thread.lm2) · [Arena](kernel/arena.lm2) |
| `RunningWork\arena_entry_argument\prepare` | Запись работы сначала принадлежит донору. `Post` при приёме прикрепляет чанки и таблицу native к ребёнку и освобождает объект `KernelArena` донора. `launch` запускает носитель после передачи, `join` освобождает его до закрытия арены ребёнка. `RunningLane` также вызывает `prepare` с явной ареной. [RunningWork](kernel/running_work.lm2) · [RunningLane](kernel/running_lane.lm2) · [Post](kernel/post.lm2) · [Ownership](kernel/ownership.lm2) |
| `ProcessDeadline\arena_deadline\arm` | Арена исполнителя передана явно. Поток ОС начинает с пустым TLS. `disarm` дожидается потока и освобождает пакет до закрытия арены. [ProcessDeadline](kernel/process_deadline.lm2) · [Executor](kernel/executor.lm2) |

Следующий срез должен связать нативный вход с таблицей живой арены. Для
`RunningWork` можно проверить создание пакета при `launch` после присоединения
донора. Нужны проверки повторного синхронного входа и запуска из нового потока
ОС с подтверждением результата и освобождения.
