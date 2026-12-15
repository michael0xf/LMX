# `;` после закрытой короткой формы: строка и скобки (этап 2)

Заметка Sonnet по заданию Opus, 7 декабря 2026 года.

**Эталон.** Деревья напечатал прежний P0: `graph_trans-prod.exe 0 entry 0 -- p0 FILE flags` из сборки `win-s5-19`
(sha256 бинаря `f0b01294…`). Её парсер — замороженный слой pf/sonnet,
[`dev/pointer_forms/sonnet/src/l2src/p0_parser.lm2`](../../../../dev/pointer_forms/sonnet/src/l2src/p0_parser.lm2)
(sha256 `7a17e118…`, [FREEZE-FILES](../../haiku/stage-0/FREEZE-FILES.tsv)). Запись `semicolon_short_tail` эта сборка
печатает байт в байт. Строка драйвера `l2_eternal_driver: …` в конце вывода опущена. Более старые сборки (`p0a402`,
29 ноября) для эталона не годятся: в `f(a; b)` они ещё не делят тело на сегменты.

## 1. Четыре случая

**1. `head: arg0; arg1` — строка вертикального тела** (`Body:`, под ним строка):

```
structure fields=1 ##
  frame head="Body" body=structure fields=2 ## {COLON}
    frame head="head" body=structure fields=1 ## [SEMICOLON] {COLON INLINE SEPCLOSED}
      atom "arg0" ## [SEP]
    structure fields=1 ##
      atom "arg1" ##
```

**2. `(head: arg0; arg1)`:**

```
structure fields=1 ##
  structure fields=2 ##
    frame head="head" body=structure fields=1 ## [SEMICOLON] {COLON INLINE SEPCLOSED}
      atom "arg0" ## [SEP]
    atom "arg1" ##
```

**3. `(print: a b c; D E f)`:**

```
structure fields=1 ##
  structure fields=4 ##
    frame head="print" body=structure fields=3 ## [SEMICOLON] {COLON INLINE SEPCLOSED}
      atom "a" ##
      atom "b" ##
      atom "c" ## [SEP]
    atom "D" ##
    atom "E" ##
    atom "f" ##
```

**4. `print: a b c; D E f` — строка** (в корне; под `Body:` то же):

```
structure fields=2 ##
  frame head="print" body=structure fields=3 ## [SEMICOLON] {COLON INLINE SEPCLOSED}
    atom "a" ##
    atom "b" ##
    atom "c" ## [SEP]
  structure fields=3 ##
    atom "D" ##
    atom "E" ##
    atom "f" ##
```

## 2. Решающие строки `p0_parser.lm2`

| Строки | Что делают | Случаи |
|---|---|---|
| 5265, `lm_p0_parse_fields_into` | строка разбирается с флагом `ALLOW_HEADLESS_AFTER_SEPARATOR` | 1, 4 |
| 4679 и 4735 (скобки), 4539 и 4950 (составная форма) | содержимое скобок разбирается без этого флага | 2, 3 |
| 4253–4254, `lm_p0_parse_append_node_and_update` | с флагом: после формы, закрытой `;`, ждать безголовую группу | 1, 4 |
| 4328–4345 | следующее поле, если это не `(` и не явная форма, открывает группу до `;` или конца уровня | 1, 4 |
| 2207–2237, `lm_p0_segment_standalone` и `lm_p0_group_segments` | тело делится на сегменты, только если есть `;` не после формы, которую она сама закрыла | все четыре: деления нет |

## 3. Одно правило или контекст

**Контекст меняет результат.** Одним правилом четыре случая не описать, нужны два.

1. **Общее для строк и скобок.** `;`, закрывшая короткую форму, ничего не делит. Если есть другая `;`, тело делится,
   и каждый сегмент, кроме таких закрытых форм, — структура: `(a; f: b)` даёт `(a)` и `(f: b)`,
   `(print: a b c; D E f;)` даёт `print` и `(D E f)`.
2. **Только строка.** Безголовый хвост после закрытой формы тоже становится структурой (случаи 1 и 4). Явная форма не
   оборачивается: `y: f(a); g(b)` даёт `y` и `g(b)`.

Область деления вертикального тела ограничена пустой строкой (`lm_p0_finish_segments`, 2959–3009): `a;`, пустая
строка, `b` даёт `(a)` и атом `b`. Отсекатель `---` и комментарий её не ограничивают.

**Грамматика.** Комментарий EBNF «In ordinary physical short-line form … exposes the following segment»
([:1297–1300](../../../../html/LMX_grammar.en.md)) говорит именно о строке. Для скобок (:1333–1335) сегменты делит
только `;` без открытой короткой формы. Этим два комментария различают контексты так же, как P0. Предложение 2.3
(:332) говорит о «bounded or vertical body with no open short form» без этого различия. По нему `D E f` в скобках
можно прочесть и как сегмент, а хвост строки после закрытой формы в нём не назван.

Затравка читает по этим двум правилам с `c4d452db4`. Пустая строка как граница деления добавлена вместе с этой
заметкой: до этого она обернула бы `b` в структуру. Её проекция совпадает с деревьями прежнего P0 на всех 12 пробах:
четыре случая выше (четвёртый — в корне и под `Body:`), `(print: a b c; D E f;)`, `(a; f: b)`, `f(a; b)`,
`y: f(a); g(b)`, тело `1;`/`2` и две пробы с пустой строкой.
