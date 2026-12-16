# LMX: мобильный reader, ссылки и package notation

База патча: `886b99ea1338345209dc5ad2df144b2599fab2a7`, `origin/main` после pull.
Дата: 15 декабря 2026. Работа подготовлена локально для передачи патчем.
Commit и push не выполнялись.

## Что изменено

### Изображения и introduction

Иллюстрации сохраняют естественный размер, пока помещаются в колонку текста,
и пропорционально уменьшаются на узком экране. В `html/viewer.css` и CSS
standalone preview действуют `width: auto; max-width: 100%; height: auto`.
Горизонтальный scroll-контейнер, ранее нужный для `max-width: none`, удалён.
Предварительное резервирование размеров SVG сохранено, чтобы загрузка рисунка
не сдвигала непрочитанный текст. Обычные Markdown PNG/SVG используют такое же
ограничение ширины. Версия reader и связанных navigation imports повышена до v55.

На introduction ссылка «Документы проекта LMX» ведёт к `#project-documents`.
Якорь вставлен внутрь существующего абзаца, поэтому не добавляет номер строки.
Настоящий Markdown-renderer проекта подтвердил абзац **41** в обеих редакциях:
«Два уровня абстракции и гибридное исполнение…» / “Two levels of abstraction
and hybrid execution…”. Возврат из более глубокой страницы сохраняет прежнюю
запомненную точку departure. Механизм named anchors учитывает высоту toolbar.

### Одна точка и package paths

Документация и примеры используют первую точку на границе package:

```lmx
import: math.*
math.cephes\sqrt(81.0)
crypto.monocypher\crypto_aead_lock(...)
sys.c\layout
```

По дополнительному указанию автора lexer принимает одну точку после **любого**
обычного identifier, например `obj.field`, `custom_package.item` и
`import: custom_package.*`. Наличие имени и его смысл определяются при name
resolution. В JS frontend нет whitelist пакетов. Алфавит обычных identifiers
не расширялся: используется прежний ALPHA/ALNUM.

Следующие структурные шаги записываются через `\`: `library.member\child`.
Прежние foreign chains `c.item.length`, `c.item->length`, `py.a.b` сохранены.
Отрицательные fixtures, в которых `item.length` раньше считалось ошибкой,
переведены на действительно неподдерживаемую вторую native точку.

Python formatter использует inventory из 35 известных roots только для
аккуратной миграции существующей документации. Локальные `net\layers`,
`result\bestnorm`, `db\scalar` и поля локального `io` остаются структурными
путями. Независимый review поймал и исправил две первоначальные коллизии:
учебное `math\T` и grouped declaration `TjpgNative\Transfer: io` в JPEG-примере.

Обновлены canonical grammar/semantics, самостоятельные reader books, текущие
справочники и их generators; 228 отдельных example sources, 181 library snippet
и 1 670 group snippets. Пересобраны 362 полные страницы для 33 256 методов и
66 512 compact method cards. В signatures заменены 65 414 точных indexed RHS
ссылок в 181 файле; повторная scoped проверка не требует изменений.
Подробный охват и сохранённые local/historical cases описаны в
`PACKAGE-NOTATION-20261215.md`.

### Занимательное чтение

Все 71 темы в RU/EN содержат по три коротких LMX-примера: 426 опубликованных
code blocks. Удалена строка «Пример и операции» со ссылками на declarations.
Примеры показывают действие непосредственно в тексте; у 100 примеров на язык
сохранена полезная ссылка «Полный пример» на настоящий example program.

Из двух видимых related-materials списков каждой страницы исключены direct
binding-source URLs. Опись исходных источников остаётся в
`reference_context.json.gz`. Итог проверки: 14 924 скрытые adapter-source
записи в двух редакциях, 43 226 отображаемых related-source записей и все
133 024 backlinks к местам входа из справки. Ссылки на статьи и method help
сохранены; фильтрация выполняется по target URL, а не по слову Adapter.

В пояснении terminal обнаружены четыре настоящих CR-символа, уже находившихся
в исходной базе. Canonical JSON теперь содержит видимую запись `\r`;
обе Markdown-страницы снова являются обычным LF-текстом. Generator отклоняет
неэкранированные control characters до записи результатов.

### Читаемые URL

Навигация сохраняет формат v2 и чтение прежних Base64-ссылок. Новые ссылки
используют короткие aliases для reading pages и текущих заголовков, например:

```text
trail=v2:intro.ru;p3l40;@introduction.ru|reading/index.ru;p3l45|reading/encryption.ru;p4l96
```

`html/reading-navigation-titles.mjs` генерируется из taxonomy и содержит
144 title entries. Произвольные подписи остаются буквальными; URL/tuple
разделители экранируются обратимо. Точный пример пользователя стал короче
с 577 до 263 символов при Node WHATWG URL serialization. Позиции breadcrumb,
arrival и hash сохранены. Браузер может повторно percent-encode Unicode при
копировании URL; обычные reading routes избегают этого разрастания благодаря
aliases. `%D0…` в исходном примере являлось URL encoding, а не Base64.

### Публикация

Из `.github/workflows/pages.yml` удалён искусственный порог 420 MiB и аварийное
завершение при его превышении. Размеры файлов по-прежнему печатаются в отчёте.
Контрольная подготовка сайта выполняется штатным `--publish-committed` в отдельную
директорию; сайт на GitHub не публиковался. Результат и фактический размер
готового дерева записаны в `mobile-evidence/site-publication.json`.

Source-file provenance пересчитан относительно известного HEAD. Изменённые
исходники пока отмечены как unpinned: будущий commit ещё не существует.
После собственной фиксации изменений `tools/build_site_index.py
--refresh-source-files` привяжет Git-ссылки к этому новому commit.

## Проверки

| Проверка | Результат |
| --- | --- |
| Navigation, arbitrary dotted names, repair cases | 60/60 PASS |
| Reading generators/routes/metadata/examples/art tests | 42/42 PASS |
| Package notation, method help, types, signatures: адресные tests | 70/70 PASS |
| Изменённый отрицательный graph documentation fixture | 1/1 PASS |
| Синтаксис встроенных примеров reading | 426/426 accepted |
| Reading tree и все прямые reference origins | PASS; 133 024 origins, потерь нет |
| Reading regeneration | PASS; changed_files = 0 |
| Reading metadata | PASS; 573 generated hashes, 365 translation output hashes |
| Canonical grammar/semantics, specification, manifests, links, LF | PASS через документационный audit |
| Точные тексты и hashes правил через MCP stdio | PASS; 3 правила, compiler window закрыт |
| Signature package projection повторно | PASS; 181 inspected files, 0 changes |
| `git diff --check` | PASS |

Документационный audit выполнялся с отдельным Git index предлагаемого патча:
исходный index ещё содержал две terminal-страницы с CR. Обычный index не менялся.
Проверены 66 635 tracked files; 2 362 manifest entries актуальны. Семь устаревших
pins для уже закоммиченных pattern documents исправлены отдельно: их содержимое
в этом патче не менялось и совпало с HEAD; `patterns/MANIFEST.sha256` проверен.
Прежние и новые hashes сохранены в `mobile-evidence/spec-manifest-refresh.json`.

Все машинные результаты находятся в `mobile-evidence/`. Подготовку и проверку
патча удостоверяет отдельный delivery verification JSON рядом с patch archive;
он не включён в собственный patch, чтобы не создавать рекурсивный hash.

## Границы проверок и прежние ошибки

Реальный mobile browser прогон не выполнен: локальный Chromium оказался
launcher без binary; cloud browser не видит локальный сервер, а официальный
Playwright CDN вернул 403. Screenshot и browser PASS не заявляются.
Готов `tests/viewer/reading_mobile_browser.mjs`: он проверяет ширины
320/375/1280 px, PNG/SVG, aspect ratio, overflow, paragraph 41 и перенос URL в
чистый browser context. Его можно запустить с установленным Chromium:

```sh
node tests/viewer/reading_mobile_browser.mjs --output-dir build/viewer-reading-mobile
```

227 из 228 отдельных изменённых examples проходят syntax check. В
`docs/core_catalog/examples/more_science_retain_tiny_increment.lm3:18` остаётся
прежнее `! number...`: prefix operator отделён пробелом. Проверка исходного
HEAD воспроизводит ту же ошибку в той же позиции; исправление этой записи не
входило в перенос package notation. Оба результата сохранены в
`standalone-example-syntax.json`.

В полном старом parser/highlighter наборе остаются те же девять failures:
восемь AST expectations и одно ожидание подсветки прежних `fn :` / `sub ()`.
До правки было 52 PASS / 9 FAIL, после добавления focused cases — 59 PASS /
те же 9 FAIL. Адресные тесты нового поведения проходят.

Syntax checks не доказывают name/type admission или исполнение LMX.
Native compilation, kernel acceptance и execution этой работой не заявляются.
