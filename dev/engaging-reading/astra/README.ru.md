# Занимательное чтение: передача Astra, 15 декабря 2026

## Срез

- База выдаваемого патча: `da1787b9098d350cd202785ea0154cf0f75c05c1`. Повторный pull в конце работы перенёс только новую сводку `from_sol.md`; с документацией пересечений не было.
- Первоначальная опись и authored taxonomy сделаны на `3e03f1beacd1da4599f61fc87031db9949a35085`; это значение сохранено как provenance исходного среза.
- Коммитов и push не делали. Изменения предназначены для применения патчем.

## Результат

133 024 блока заменены одной описательной ссылкой: 66 512 в полной справке и 66 512 в compact cards. Из 880 просмотренных файлов меняются 860; двадцать обзорных файлов не содержат таких блоков.

В `html/reading/` созданы 70 тем в двух языках, два иерархических индекса и 280 SVG-рисунков. 140 исходных выдержек переведены абзацами для RU; каждая имеет прямую ссылку на место источника. Английская редакция отдельно различает самостоятельное объяснение и короткую точную цитату. Все первоначальные related-source URL и подписи сохранены в footer.

84 связи между темами представлены в обе стороны; 31 связь пересекает границы категорий. На обоих концах каждого leaf находятся все прямые родители из справки, индекса и других тем. Это постоянные ссылки; reader history и панель навигации не менялись.

Введение содержит «Занимательное чтение» / «Reading for the Curious» предпоследним пунктом. Уточнено объяснение Adapter и Observer, исправлены обе редакции примера с перестановкой аргументов, соответствующие книги и hashes pattern manifest. Правило английских технических терминов закреплено в AGENTS.md.

## Проверки

- `reading-tree-validation.json`: полный граф ссылок, source retention, source link после каждого абзаца, SVG и оба набора родителей.
- `reading-metadata-validation.json`: все 573 generated hashes и 365 translation output hashes; binding contracts не менялись.
- `mcp-smoke.json`: настоящий stdio MCP, `lmx-dev-stdlib`, `stale=false`, точные текст и SHA256 правила `astra.declarations`.
- `site-publication.json`: штатная подготовка сайта с поиском и проверка лимита 420 MiB.
- Повторный `build_reading_pages.py --check`: zero changes.
- 27 адресных tests reading modules/generator прошли; существующие method-help/build-method-help regression checks также прошли.
- SVG проверены реальным Inkscape render: все 136 RU/EN рисунков scientific/media части, затем 40 исправленных вариантов; дополнительно просмотрены схемы hash collision, lock order, Unicode, PDF, scientific dimensions и TCP framing. Исправлены ложные зависимости независимых inputs, scale Fourier, направление arrows, общая шкала media, query/nearest points и текстовые наложения.

Полная native сборка ядра и повторный upstream source scan не запускались: это документационная проекция. Scoped receipt честно отличает её от полного help render. Новая локальная браузерная проверка не заявляется: имеющийся Chromium launcher не содержит браузерного binary; проверены реальный Markdown DOM, локальные targets и rasterized SVG.

## Воспроизведение

Основные команды и структура источников описаны в `docs/core_catalog/reading/README.md`. Canonical inputs — topics/content/connections JSON; generated Markdown не является местом ручного редактирования. Все лицензионные сведения о статьях и переводах находятся в footer каждой страницы.
