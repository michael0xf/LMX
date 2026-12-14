# Головы Frame в чистом графе прежней линии (этап 2)

Заметка Sonnet по заданию Opus, 7 декабря 2026 года. Только отчёт.

**Эталон.** Замороженные [`l2_graph_build.lm2`](../../../../dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_build.lm2) и
[`lmx_graph.lm2`](../../../../dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2) (слой s5/sonnet, хэши сверены с
FREEZE-FILES). Сборка `win-s5-19` построена из них: `p0 FILE flags` даёт дерево P0, `check FILE` — построенный чистый
граф без исполнения.

## 1. Коротко

Прежний граф хранил голову тремя способами:

- **строкой имени** самой Structure: простую голову, а также составную, взятую целым словом;
- **нигде**: литеральный TYPE объявления уходил в TypeRef записи, а имя элемента — объявленное имя;
- **Structure в поле 0 приложения** `[голова, "()", тело]`: TYPE с программным именем или вычисляемой частью, путь или
  индекс в голове.

## 2. Семь голов из задания

| Написано (в `D:`) | Что в графе | Где голова | Печать `check` |
|---|---|---|---|
| `point: 1 2` | Structure с полями `1`, `2` | строка имени `point` | `(point 1 2)` |
| `@Model: m` | приложение из трёх полей | поле 0: Structure вычисляемого TYPE из частей `@`, `Model` | `@Model(m)` |
| `@@int: pp` | запись отсутствия типа `@@int` | нигде: в TypeRef; имя элемента `pp` | `@@int: pp` |
| `[2][3]int: grid` | Array типа `[2][3]int` | нигде: в TypeRef; имя `grid` | `[2][3]int: grid [0 0 0 0 0 0]` |
| `[n + 1]int: a` | приложение | поле 0: части — квадратная запись с `(n + 1)` и `int` | `[(n + 1)]int: a` |
| `[]Model: list` | приложение | поле 0: пустая квадратная запись и `Model` | `[]Model(list)` |
| `x: .(d)myFunc(a b)` | отказ построителя | — | `operand depth requires its expression projection` |

Три смежных случая, без которых решение неполно:

| Написано | Что в графе | Где голова | Печать `check` |
|---|---|---|---|
| `@int: p @i` (значение вычисляется) | Structure класса «объявление типа `@int`» с полями `p`, `(@ i)` | строка имени — вся голова `@int` | `@int: p (@ i)` |
| `[2]int(1)` (не объявление) | Structure с полем `1` | строка имени `[2]int` | `([2]int 1)` |
| `a\b: 1` | приложение | поле 0: Structure пути | `a\b(1)` |

**`.(E)`.** Уже P0 даёт не одну голову: `Frame head="myFunc" {INLINE DEPTH}` с телом `d` и следом отдельная группа
`(a b)`. Двоеточную форму `.(d)myFunc: a b` прежний P0 не принимает вовсе (ошибка 6 в 3:15), хотя по грамматике 5.6
модификатор ставится «immediately before an operator symbol or Frame head».

**Одинаковые требования** прежний граф сводил к одной записи: `@(2)int` печатается `@@int`, `[]([2 3])int` —
`[2][3]int`. А `@(1 + 1)int` остаётся частями и печатается `@((1 + 1))int(pp)` — с лишней парой скобок, которая при
чтении дала бы другую структуру.

## 3. Код (дословно)

**Префиксная голова не путь, голова берётся целым словом:**

```
# --- l2_graph_build.lm2 2000–2011
        # A head that begins a prefix TYPE (`@Model`, `[]@Lib\T`) is no selector: with a program name as its base it
        # stays the written word for its consumer.
        const: (char@: written lm_graph_p0_data(text))
        int: prefixed (cast: (int) (written[0] = '@' || written[0] = '['))
        if: prefixed = 0 && (lm_graph_path_text(lm_graph_p0_data(text), lm_graph_p0_length(text)) != 0 || lm_graph_index_text(lm_graph_p0_data(text), lm_graph_p0_length(text)) != 0 || c.memchr((cast: (const: @) lm_graph_p0_data(text)), 96, lm_graph_p0_length(text)) != 0)
            status := lm_graph_build_selector(g, lm_graph_p0_data(text), lm_graph_p0_length(text), @ value)
            if: status != 0
                return: status
            if: c.lmx_graph_word_text(g, value) = 0
                return: lm_graph_build_application(g, parent, scope, value, lm_graph_p0_body(frame), (cast: (c.LmP0Trailer@) frame\trailer), out)
        ---
        head := lm_graph_p0_name_word(text)
```

**Слово головы — строка имени Structure; слово снимает обратные кавычки:**

```
# --- l2_graph_build.lm2 849–850
        if: status = 0 && head != 0 && c.lmx_graph_name_address(g, (cast: (@) result), head) != 0
            status := 1

# --- l2_graph_build.lm2 1118–1123
# `x` and x are one name: declarations, reserved words and closing targets use the same canonical boundary.
fn: lm_graph_p0_name_word (c.LmP0Text@: text) char@
    if: text = 0
        return: 0
    return: lm_graph_name_bytes(lm_graph_p0_data(text), lm_graph_p0_length(text))
end: lm_graph_p0_name_word
```

**Объявление с префиксной головой** (`lm_graph_build_typed_composition`, 1763–1907). Текст головы разбирается второй раз (`lm_p0_type_head`); TYPE без значения (1827), объявление, которое остаётся написанным (1873), Array (1884):

```
# --- l2_graph_build.lm2 1827–1829
            out[0] := c.lmx_types_uninit_composed(g\arena, reference)
            if: out[0] = 0 || c.lmx_graph_name_address(g, out[0], lm_graph_p0_name_word(name)) != 0
                return: 1

# --- l2_graph_build.lm2 1873–1877
            char@: spelled lm_graph_p0_name_word(head)
            if: spelled = 0
                return: 1
            ---
            return: lm_graph_build_sequence(g, parent, scope, lm_graph_p0_body(frame), spelled, 0, (cast: (c.LmP0Trailer@) frame\trailer), 0, reference, out)

# --- l2_graph_build.lm2 1884–1886
    if: initializer = 0 && lm_graph_array_type(g, reference) != 0
        # The declaration of an Array makes its instance at once (plan 29.12 step 2); no record of absence stands for it.
        rejected := lm_graph_array_instance(g, parent, reference, out)
```

**Вычисляемый TYPE и приложение:**

```
# --- l2_graph_build.lm2 1668–1675
    if: lm_graph_pieces_chain(source) = 0
        return: 0
    ---
    @: computed void 0
    rejected[0] := lm_graph_computed_type(g, scope, source, @ computed)
    if: rejected[0] != 0
        return: 0
    return: (cast: (c.Lmx@) computed)

# --- l2_graph_build.lm2 1743–1745
        actuals := c.lmx_graph_lmx(g, 0, count)
        application := c.lmx_graph_lmx(g, parent, 3U)
        op := c.lmx_graph_word(g, "()", 2U)

# --- l2_graph_build.lm2 1757–1758
    if: lm_graph_build_put(g, application, 0U, head) != 0 || lm_graph_build_put(g, application, 1U, op) != 0 || lm_graph_build_put(g, application, 2U, (cast: (@) actuals)) != 0
        return: 1
```

**Печать:** каноническое написание из TypeRef; объявление, оставшееся написанным, печатает голову из TypeRef, а не из строки имени; приложение вычисляемого TYPE — как `части: аргументы`.

```
# --- lmx_graph.lm2 5276–5278
# The canonical spelling of a description, one prefix per level (TYPE_DECLARATION_FORMS section 6): `@@int`,
# `[][5]char`, `[]@@@`, a model by its name, a row, c.X or absence description
# by its name. 0, or 1 for no type description of the graph's arena.

# --- lmx_graph.lm2 5883–5887
        if: lmx_graph_record_class(g, value) = c.LMX_TYPE_CTOR_DECLARATION
            c.Lmx@: described c.lmx_types_record_reference((cast: (c.LmxArena@) g\arena), value)
            c.Lmx@: head_type 0
            if: c.lmx_types_level((cast: (c.LmxArena@) g\arena), described, 0, 0, 0, @ head_type) = 0 || lmx_graph_dump_type_head(g, head_type, f) != 0
                return: 1

# --- lmx_graph.lm2 5902–5909
        if: lmx_graph_type_form(g, value) = 3
            @@: opened void lmx_graph_dump_enter(path, value)
            if: opened = 0
                return: 1
            status := lmx_graph_dump_token(g, lmx_graph_get_in(g, (cast: (c.Lmx@) value), 0U), f, opened)
            c.fputs(":", f)
            if: status = 0
                status := lmx_graph_dump_fields(g, (cast: (c.Lmx@) lmx_graph_get_in(g, (cast: (c.Lmx@) value), 2U)), 0U, f, opened)
```

## 4. Нормы

- [Грамматика](../../../../html/LMX_grammar.en.md) :130: «The head is stored separately from the body fields.»
- :299: «The head is retained in full. For example, `int: i 5` has head `int` and two fields; `@Model: ptr @myModel` has
  the complete head `@Model`.»
- :1272–1274: «Prefixes and their attached groups are retained as written. The base after a prefix may be absent. Each
  nested region uses the common parser. A bounded head retains its complete group.»
- :153: «The name includes the entire **token**, including its enclosing backticks. Thus bare `x` and exact `` `x` ``
  are different names.»
- [Семантика](../../../../docs/spec/LMX_semantics.en.md) :372: «Heads, fields, formals, actual names, paths, failure
  names and service operators use that same representation» — одна каноническая строка на написание.
- :381: «the text of the declaration is recovered unambiguously from the type, the value and the name, and that is how
  `sys\toLmx` prints it … A computed declaration `int: x f()` is not a leaf: in the graph it is the Structure `int`
  with the elements `x` and `f()`».
- [TYPE_DECLARATION_FORMS](../../../../docs/spec/TYPE_DECLARATION_FORMS.md) :364–365: «P0 preserves the complete head
  and count-expression region without computing it.»; :331–336: `@(2)T` и `@@T`, `[]([2 3])T` и `[2][3]T` — «The same
  requirement».
- [Ядро](../../../../docs/spec/kernel-implementation.en.md#no-service-structures): «The graph copies the structures
  written in the source completely; the only service items in them are the header fields `parent` and `length`».

Отдельного правила семантики о канонической печати типовых голов нет: печать выше опирается на таблицу равных
требований из `TYPE_DECLARATION_FORMS` и на :381.

## 5. Что отсюда следует для решения

1. Прежний выбор записи зависел от смысла: литерален ли TYPE, программное ли имя в основании, остаётся ли объявление
   написанным. Новый P0 смысла не знает, кроме замкнутого набора системных TYPE ([PORT](../../../../design/stage-2-parser/PORT.md),
   решение 5), поэтому правило должно быть синтаксическим плюс этот набор.
2. Служебное слово `()` прежнего приложения — добавка в написанную структуру против нормы ядра выше. Переносить его
   нельзя.
3. Голову с выражением нельзя хранить строкой имени: `[n + 1]int` и `[n+1]int` стали бы разными именами, то есть
   сохранилось бы оформление. Такой голове нужна Structure из частей. Отличить её от поля тела надо без добавленного
   слова, например типом самой записи, как прежний класс «вычисляемый TYPE».
4. Снятие обратных кавычек (`lm_graph_name_bytes`) не переносить: против грамматики :153.
5. Если части головы строит P0, то чтение частей `type_head` не уходит из P0 в этап 3, как записано в
   [P0-SCOPE](P0-SCOPE.md), а повторный разбор текста головы не нужен.
