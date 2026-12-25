# Codex: постоянная внутренняя адресация, 2026-11-08

Прямые уточнения автора — [журнал](https://gitlab.com/michael0xf/lmx/-/blob/6fed1308ba1c662c1f75aa0765a2cb85fb1c3edd/LMX_blog/2026-11-08.md), раздел «Уточнение: внутренний указатель сохраняется
и не делает i ссылкой языка». Исправлено прежнее пояснение Codex о перепривязке поля при первом присваивании.

## Реализация

`int: i` сохраняет цепочку слот → внутренний uninit:int-указатель → заранее выделенная int-ячейка.
Первое и последующие присваивания пишут в ту же ячейку, не меняют слот, указатель или физические типы.
`i` остаётся языковым int; ядро прозрачно читает обе формы и допускает их как int-аргументы.
Отдельно взятый @i адресует целевую ячейку. Прямая форма `int: i 0` сохранена; граф сигнатуры различает обязательный
формал и умолчание и не переписывается вызовами.

В lmx_graph_assign_int удалена перепривязка слота; value_int/read_int и допуск понимают внутреннюю косвенную форму.
Из deref_int удалён поиск «неинициализированного» владельца по соседним полям: такой поиск был неверным пояснением
Codex и не даёт основания судить о факте записи при постоянной форме. Состояние initialized не хранится.
Значение до записи не обещано; тесты не читают его и не требуют ни нуля, ни случайности, ни особой ошибки.
Обновлены обязательные инструкции, RU/EN спецификация, план и чек-лист. Исторические receipts сохранены.

## Проверки

Семь сценариев × interp/native/forced = **21/21**:

- indirect_int: прямое чтение5, сохранённая ссылка5, передача i и литерала в plusone дают6; defaultzero() даёт0;
  после i:7 прямое чтение и ссылка дают7, plusone(i) даёт8; сигнатуры остаются прежними;
- first_assign: последовательные записи и арифметика дают observed6 при сохранённой косвенной форме;
- saved_address с двумя обходами: значения5 и7 через адрес, взятый до первой записи;
- saved_address_unfilled: адрес можно взять без начального значения; байты значения не читаются;
- point_required: отсутствие обязательного аргумента отвергается (interp5, native/forced1);
- point_fields: прежний структурный допуск и умолчание дают31/42/32;
- nested_expressions: прежние результаты, включая обе формы a(5)/a:5 →36.

mutation **11/11**: отдельно сохранены слот, промежуточный указатель, целевой адрес/тип и native при первой и
следующей записи; проверки сброса native при изменении кода сохранены. method-mutation **8/8**: результаты61/59,
сброс при изменении требования и отсутствие сохранившейся активации. Общие бинарники собраны один раз.

## Tuple и воспроизведение

R = C:/Nyasha_Planet/LMX; P = R/build2/codex_fix250generationchain01; S = P/cold-graph309-codex01;
B = P/cold-candidate48/full48/g2/frontend; F = P/cold-graph309/fe309a/l2trans.exe.
TOOL = S/tool11/lmxtool-tool.exe; GRAPH = S/graph12/graph_trans-prod.exe; RT = S/rt09.

- P/pins/codex312-source01.sha256: 292 входа,
  548dfc40b61182312e321f2ad78867fb70e04aad3dfe8057cebceeadf318b083.
- RT/driver.o: 57e7da79c6b956a315b72d2e7e4717679684ece827f22419f2803edd684194e8.
- RT/driver-observe.o: 836b5dd7dcb51492ff0c41358d7db86480251a1d4778e69f8f7ddd469f75b98e.
- GRAPH: 321ce8cad09ea9ba1f12852af01a5db0293656ce04445e76699323ecfbde35dd.
- TOOL прежний: c618e7fd65ad0d96f6c0372d6da13b081e44a2a7450a5a9bd61be1a5423f0c1e.

```text
TOOL 0 entry 0 -- build-runtime R S B F rt09
TOOL 0 entry 0 -- build-graph R S B F RT graph12
TOOL 0 entry 0 -- graph-check R S B F RT GRAPH OUT SOURCE EXPECTED EXIT COUNT INTERPRETER-ANSWER
GRAPH 0 entry 0 -- mutation
GRAPH 0 entry 0 -- method-mutation S/tests/graph/point_take.lm2
```

Именованные receipts: S/check12-CASE/record.txt, P/pins/codex312-CASE12.log, S/rt09/record.txt,
S/graph12/record.txt. [Список архивных копий](records.list), [SHA оригиналов](records.sha256),
[SHA LF-копий](records-lf.sha256). Оригиналы не изменяются; LF-копии отражают формат Git index.
Архив содержит17 точных копий. Первый docs-check S/docs15 выявил CRLF в12 рабочих копиях receipts;
они восстановлены из LF index, оригиналы сохранены. Повторный S/docs16 — PASS: 35 парных разделов семантики,
14 случаев implements, 27 парных разделов грамматики, 44 дословные выдержки, 615 импортированных файлов,
22387 tracked files с корректным LF; 81 checks, 0 roots. Логи P/pins/codex312-docs15.log и codex312-docs16.log.
Scoped git diff --check — PASS.

## Остаток

Поддержанное подмножество — int/reference и существующие структурные аргументы. Другие примитивы, общие тела и
локальные места ещё переносятся. Диагностическая печать сохраняет форму int:i; это не полный codec текущего состояния:
полный toLmx/fromLmx обязан сохранить также содержимое T за постоянным указателем. Copy/merge/attach/GC, корни
Message/mail, две самогенерации, collector/3pass/FULL и §§8/8a открыты. Цель active, единственный writer/build — Codex.
