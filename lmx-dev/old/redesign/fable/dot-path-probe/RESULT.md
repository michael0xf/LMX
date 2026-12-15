# Точка в пути: что выделяет парсер

Дата: 6 декабря 2026 года. Проверен парсер прежней линии, сборка `win-s5-19`. Запуск из каталога стадии
`build2/opus-lw/stage-win-s5-19`:

```sh
./opus-win-s5-19-graph02/graph_trans-prod.exe 0 entry 0 -- run FILE 1 'probe\run'
```

| Запись | Что делает парсер |
| --- | --- |
| `Seen\a := item.length` ([dot_place.lm2](dot_place.lm2), строка 7) | Отказ разбора: `7:23: unexpected dot before a designator; write .(expression)op for depth` |
| `Seen\b := c.item->length` ([dot_door.lm2](dot_door.lm2), строка 7) | Один атом: `(:= (Seen \ b) c.item->length)` |
| `Seen\d := py.a.b` (строка 8) | Один атом: `(:= (Seen \ d) py.a.b)` |
| `Seen\e := c.item.length` (строка 9) | Один атом: `(:= (Seen \ e) c.item.length)` |

- Первая программа останавливается на строке 7: до остальных строк разбор не доходит.
- Вторая программа разобрана целиком, атомы видны в печати графа. Её запуск отвечает 3: имя за дверью не
  найдено. Это ожидаемо, проверялся только разбор.

Правило: [компактные головы с точками](../../../../html/LMX_grammar.en.md#foreign). Слова автора об этом
правиле: [журнал](../../../../LMX_blog/2026-12-06-kernel-redesign.md).
