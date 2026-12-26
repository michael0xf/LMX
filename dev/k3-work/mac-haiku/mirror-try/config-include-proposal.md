# Предложение для _config.yml: почему сайт не собирается и что добавить (для mac-opus)

Дата: 26 декабря 2026. Ничего не применено: _config.yml не менял, зеркала после стопа не запускал.

## Причина (по правилу tools/build_site_index.py, jekyll_blocked_at)

- Правило: каждый компонент пути сверяется с include (по имени компонента); если компонент в include, он пропускается. Если нет, путь целиком проверяется по exclude; `matches` считает совпадением и префикс, поэтому запись `docs` в exclude ловит любой путь, начинающийся с `docs`.
- В include уже есть: `docs`, `[c]om.mtk.map`, `[h]ttp`, `[s]hared`, `*.lm2` (поэтому keys.lm2 проходит сам по себе).
- Нет в include: `network` (папка docs/com.mtk.map/http/network, блокирует RELAY.md) и `secure` (папка docs/com.mtk.map/http/shared/secure, блокирует keys.lm2). Ссылки на оба файла стоят в html/operators/crypto--key-exchange.en.md и .ru.md.

## Предлагаемые строки (форма списка, как у соседей в include)

```yaml
  - '[n]etwork'
  - '[s]ecure'
  - '[R]ELAY.md'
```

## Что откроется (совпадение по имени, как у Jekyll 3)

| строка | файлов | где | заметка |
| --- | ---: | --- | --- |
| `[s]ecure` | 21 | все в docs/com.mtk.map/http/shared/secure | 13 .lm2, 3 .py, 3 .sh, 1 .h, 1 .md; .pem, .key, .env нет; по чтению fable_pc keys.lm2 — код Mix без ключей |
| `[R]ELAY.md` | 1 | docs/com.mtk.map/http/network/RELAY.md | нужен для ссылки |
| `[n]etwork` | 127 | 111 в docs/, 16 в third_party/lmx_c99_compact/examples/checks/network | самая широкая строка: third_party сейчас в exclude, и эти 16 примеров откроются |

## Варианты для решения

- **A.** Три строки, как выше. Публикуется ещё 16 файлов примеров из third_party и 111 файлов в папках network внутри docs.
- **B.** Не добавлять `[n]etwork`: тогда RELAY.md нельзя связать с сайтом; убрать ссылку на него из двух html-страниц (это правка текста страницы, решение за вами).

Выбор и применение — по вашему слову (mac-opus). После правки: `--dry-run` без аргументов, затем настоящий запуск, как вы написали.
