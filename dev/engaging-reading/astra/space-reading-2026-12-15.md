# «Занимательное чтение»: новые объяснения, LMX и маленькие миры

Рабочая база после `git pull --ff-only origin main`: **`da5f5430bf9785cbd82603ed6aa804fbe039bc05`**. Изменения подготовлены для patch; коммит и push не выполнялись.

## Что получает читатель

Все **71 темы** доступны на RU и EN. У каждой теперь пять объясняющих разделов, шесть содержательных схем и три коротких LMX-фрагмента рядом с соответствующими схемами. Иллюстрации показывают конкретные данные, порядок действий, пространство, время либо границу применимости операции. Маленькие персонажи украшают свободные места и не заменяют содержание схемы.

| Двуязычная запись | До | После |
| --- | ---: | ---: |
| Темы | 70 | 71 |
| Разделы с объяснениями | 210 | 355 |
| Содержательные схемы | 210 | 426 |
| Вставки LMX examples | 0 | 213 |
| Выбранные source passages | 140 | 212 |

Числа не суммируют языковые версии. 426 схем дают **852 локализованных SVG**, а 213 вставок содержат 203 различных фрагмента LMX: некоторые полезные короткие фрагменты используются в нескольких темах. Полная опись тем и границы покрытия: [space-coverage-2026-12-15.md](space-coverage-2026-12-15.md).

Примеры проверены по исходникам и объявлениям адаптеров. В тексте явно указаны необходимые значения, уже открытые handles, callback context, ownership и lifetime. Небольшой фрагмент не выдаётся за самодостаточную исполняемую программу. Отдельный обзор всех 213 вставок и 394 anchors: [space-snippet-semantic-review.json](space-snippet-semantic-review.json).

Среди исправленных деталей: найденный JSON item сохраняется перед проверкой; `atomic_add` возвращает прежнее значение; regex object не обещает независимый lifetime при static storage; Redis reply требует проверки; Mongo cursor отдаёт borrowed document; QR encoding меняет свой рабочий buffer. В численных примерах уточнены units, assumptions, topology и значение результата.

## Иллюстрации и шрифт

Сохранена согласованная палитра: спокойный голубой фон `#7ca5ca`, teal `#61bbcb`, gold `#e7bb5f`, sage `#a2c893`, lavender `#b79ad4`, тёмный ink `#0e1a2d`. На тёмных cells используется светлый текст. **Nunito Black, 28 px для основных надписей и 36 px для заголовка**: размер текста не уменьшается ради размещения. Холст подстраивается под смысл и количество подписей.

Каждый самостоятельный SVG сохраняет полный лицензионный текст именно для встроенных font subsets. Лишний текст лицензии DejaVu исключён там, где этот шрифт не используется; изображения и встроенные шрифты от этого не меняются.

В геометрических схемах координаты используют одинаковый масштаб по осям. В частности, Sobol points показаны в настоящем unit square; R-tree использует согласованные bounds; FFT подписывает конкретные bins и scaling. Проверка signature изображает три независимых inputs, сходящихся к verification. Числовые labels и небольшие таблицы сделаны компактнее.

На reading index восемь тематических иллюстраций каждой языковой версии — **точные копии настоящих схем** с половиной исходных width и height. Внутренние SVG geometry, text и viewBox сохранены; посторонних абстрактных рисунков больше нет. Прототипы зафиксированы в [reading_teasers.py](../../../docs/core_catalog/tools/reading_teasers.py).

## Четыре коллекции и разнообразие

В банке **262 маленьких изображения**: 146 Monster Builder, 66 Planets, 14 Jumper и 36 Splat. Среди Planets сохранены все десять исходных готовых миров; остальные получены сборкой исходных слоёв. В Monster Builder сохранены знакомые голубой двуглазый и зелёный одноглазый персонажи. Животных, зайцев и изображений ранений в рабочем банке нет.

На каждой основной схеме **2–7 украшений**, среди которых минимум **два персонажа**, и представлены не менее двух коллекций. Планета либо cloud не засчитываются как персонаж. Одинаковые RU/EN схемы получают одинаковый набор. Внутри шести схем одной темы изображения не повторяются. Все 262 изображения используются; частоты распределены без отдельной привилегии маленькой исходной коллекции.

Уменьшенные PNG занимают вместе **370 437 bytes**; оригиналы и recipes сохранены отдельно для воспроизводимости. Offline rebuild проверен побайтово. Ссылки и права находятся в самом конце reading index; notice страниц также остаётся после навигации и связанных материалов. Доказательства происхождения и проверки банка: [verification.json](space-assets-evidence/verification.json), [selection-minimum-two.json](space-assets-evidence/selection-minimum-two.json).

## Video и общая навигация

Новая [тема video frames](../../../html/reading/video-frames.ru.md) отделена от audio. Перенесены три source concepts и пять library components; общая опись остаётся **286 concepts и 181 components**. Глава связывает timestamps, decode/display order, reference frames, YCbCr, container/codec и seek. Примеры непосредственно используют PL_MPEG и nestegg; наличие ссылки из h264bsd, minih264 или jo_mpeg не означает отдельной полной демонстрации их работы.

Сохранены двусторонние связи между темами: всего **87**. Ссылки из полной и компактной справки ведут в те же leaf pages, что и дерево reading index. «Связанные материалы» показаны в начале и конце. Полный список абсолютных входов из справки остаётся внизу; parent links занимательного чтения — с обоих концов. Правовая часть следует после всех этих ссылок.

## Изменения генератора

Canonical source — `content_*.json`, taxonomy и connections; Markdown, SVG, context и receipts получаются генерацией. Добавлены контракты для contextual examples, source anchors и пар example/figure. Языковые миниатюры проверяются как точные уменьшенные копии; общая проверка учитывает настоящих персонажей, смешение коллекций и повторы.

Два необходимых перехода сделаны явно:

1. Переименованная или разделённая тема может заменить только **точную прежнюю ссылку в прежнем document/language/method anchor**. Старый H1 при первом переходе сверяется с generation receipt. После генерации validator снова требует только текущую taxonomy. Старые source URLs/labels сохраняются, origins и актуальные references вычисляются заново.
2. Удалённые assets выводятся из прежней projection input inventory явным списком. Их SHA-256 остаются в retired ledger; прежние report keys восстанавливаются. Required/current/existing inputs исключить нельзя. Binding contracts и retained evidence не изменяются; новая опись не выдаётся за полный повтор исторических scans.

## Проверки и практические пределы

Фактические результаты итогового прохода собраны в [space-final-validation.json](space-final-validation.json). Это проверка структуры чтения, incoming links, reciprocal links, источников, layout, code syntax, воспроизводимой генерации, HTML и публикационного размера.

Syntax check подтверждает разбор фрагментов текущим JS parser. Source/API review — отдельная ручная сверка contracts и пояснений. **Native compilation, полная semantic acceptance и выполнение 213 фрагментов не заявляются.** Kernel/runtime code этим patch не меняется.

Команды воспроизведения из корня репозитория:

```sh
python -B docs/core_catalog/tools/build_reading_pages.py --write
python -B docs/core_catalog/tools/build_reading_pages.py --check
python -B docs/core_catalog/tools/validate_reading_pages.py
python -B tools/lmx_dev/entry.py check-doc-examples html/reading/*.md --limit 1000
python -B docs/core_catalog/tools/build_reading_preview.py --language ru --output reading-preview.html
python -B tools/build_site_index.py --refresh-sitemap
python -B tools/build_site_index.py --publish-to _site --publish-committed
```

Для иллюстраций используются bundled fonts и зафиксированные Python dependencies; построение не скачивает изображения. Patch упакован с binary Git changes и проверяется строгим применением к указанной базе в отдельном index; обычный index и история Git не изменяются.
