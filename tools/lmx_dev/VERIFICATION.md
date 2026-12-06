# Проверка Python-сервера lmx-dev — 6 декабря 2026

Python-прототип обновлён до функций действующей LMX-реализации и дополнен
проверками нового дерева через временный переводчик. LMX-исходники сервера
сохранены в `previous-lmx-implementation/`. Их алгоритмы и код старого ядра
не переписывались.

## Сопоставление функций

| Возможность | Состояние Python |
| --- | --- |
| Четыре MCP tools, stdio initialize/list/call, CLI spec/status | Сохранены, проверены настоящим stdio |
| Точный Markdown, source lines, sectionHash и working-tree revision | Сохранены; текст и SHA-256 сверены с файлами |
| Legacy closures, producer pins, stage manifests, scoped permit | Сохранены; отрицательные контроли до запуска процесса |
| Atomic machine lock, busy markers, память, cancellation/timeout | Сохранены; отмена убивает потомков и завершает расписку |
| Sandbox-build CLI и отдельный общий слот | Перенесены из LMX; работает при закрытом или занятом core-слоте |
| Incident categories, stderr/journal, MCP advice/_meta/serverIssue/isError | Перенесены; отказ исходника не становится ошибкой сервера |
| Новое дерево `src/` и `lmx-dev/` | Автоматически выбирает `python-bootstrap` |
| Полное замыкание | Ближайший `bootstrap-check.json` либо один явный файл |
| Syntax | Parser затравки, без семантического/исполняющего прохода |
| Static | Анализ и полный lowering subset в памяти; C отбрасывается |
| Translate | Настоящий `bootstrap.py` выдаёт C и closure manifest |
| Legacy smoke/selfHost | Сохранены под прежним permit; в этом поручении не запускались |

Новый маршрут не открывает старое окно и не подставляет старые producers после
отказа затравки. Он берёт общий machine lock. Проверки файлов не компилируют C,
не вызывают тесты LMX и не запускают application entry.

## Выполнено

```sh
python -B -m unittest discover -s tools/lmx_dev/tests -p 'test_*.py' -v
python -B tools/lmx_dev/verify.py \
  --rule syntax.completion --rule call.return_completion \
  --rule kernel.redesign --rule coding.first_build_forms --rule plan.stages
```

Среда: Linux, Python 3.12, FastMCP 3.4.11. Полный прогон после исправлений
parser/semantic boundary и передачи entry в общий analyze:
**56 тестов: 55 пройдены, одна существующая проверка Windows junction
пропущена на Linux; 25.733 с, exit 0.** В него входят все 10 методов
проверки нового маршрута. После последующего исправления bootstrap getter
для непотребляемого тела затронутая часть повторена на окончательных Python
producers: **10/10, без пропусков, 4.386 с, exit 0.** Остальные функции службы
после полного прогона не менялись.

Через настоящий MCP stdio проверены initialize, список четырёх tools,
service_status, три фазы нового check_file, отказ с расположенной диагностикой
и incident metadata. Контрольная программа могла бы создать файл при запуске;
ни одна проверка её не исполнила. Translate вызывает настоящий bootstrap
один раз, без повторного предварительного анализа. Неизвестный, неоднозначный
и начинающийся с дефиса явный entry дают notRun в static и translate.

Для пяти перечисленных rule IDs отдельно сверены источник, якорь, строки,
полный текст и SHA-256 рабочего Markdown после окончательного упрощения
границ блоков. Правила syntax.completion и call.return_completion описывают
необязательное явное закрытие в DATA и CODE, исходный уровень return и
семантический обработчик необязательного end. В этой проверке старое
compilerWindow осталось closed; программы не исполнялись.

Тесты нового маршрута различают:

- отсутствие legacy config/permit и возможность source-only проверки;
- неизвестный entry и отсутствие неявного выбора Main;
- несколько файлов manifest, включая отказ в невызываемом методе;
- запрет выхода manifest за пределы репозитория;
- общий lock новой и старой линии;
- изменение входа во время проверки → stale/indeterminate;
- неподдержанный `.lm3` и явно отключённый маршрут → notRun;
- отсутствие выдаваемого C в static и наличие C/manifest в translate.

Реальные W3 producers, archived LMX executable, Windows process tree и новая
самосборка ядра в этом прогоне не собирались и не исполнялись. Паритет двух
служб проверен по перенесённым функциям и контрактным контролям; оба серверных
executable для сравнения не запускались.

## Настоящий MCP stdio на черновике ядра

После успешного нативного driver6 проведена отдельная сессия активного
Python-сервера: initialize, список четырёх tools, service_status,
get_spec_rule и три вызова check_file. В каждом вызове переданы только файл
`lmx-dev/kernel-draft/tests/base.lm2` и phase. Автоматический маршрут выбрал
python-bootstrap, ближайший bootstrap-check.json, entry `DraftChecks\run`
и полное замыкание **15 LM2** из kernel/ и tests/.

| Фаза | Результат | Время | Расписка в build2/lmx_dev/runs/ |
| --- | --- | ---: | --- |
| syntax | passed | 0.201 с | `20261206-112856-5ed081c62d7e/receipt.json` |
| static | passed | 9.717 с | `20261206-112856-a877e9b644d3/receipt.json` |
| translate | passed | 9.924 с | `20261206-112906-c1580d9d061d/receipt.json` |

Снимки всех входов и Python producers совпали между тремя фазами.
Состав closure.json точно совпал с полным списком manifest; stale=false.
SHA-256 выданного C проверен по самим байтам:

```text
ff219d6441c1a73af2cc211e2c338fec4b63641e4801a59da3f14734f8a656c1
```

Это тот же C, который нативный driver6 уже собрал и исполнил для base в
`build2/kernel-draft/verification-20261206-141837-494abf76b761/`.
Сам check_file подтвердил `executesProgram=false`: его три результата
доказывают разбор, статическую проверку и перевод. Нативные проверки шести
программ описаны в [проверке черновика](../../lmx-dev/kernel-draft/VERIFICATION.md).

После сессии sourceChecks.pipelineBusy=false, старое compilerWindow=closed.
Оба раздела grammar#parser-semantic-boundary и semantics#completion-semantics
сверены с исходными строками и sectionHash через get_spec_rule в этой же
stdio-сессии. Машинный отчёт текущего рабочего прогона:
`/tmp/lmx-kernel-draft-mcp-verification.json`.
