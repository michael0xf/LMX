# Тело и объявление, переданные методу как аргумент: `iterate` (книга, автор, ядро, примеры)

Запрос fable_pc (страница для Opus, ground для дизайна). Только чтение; код не менял, ничего не запускал. Дословные строки с `файл:строка`; наше отмечено; факты, без выводов о том, что делать.

Четыре строки — в конце.

## A. Книга

### A1. Разделы 7.7 и 7.7.1 (известны; здесь — только сопутствующие места)

```text
 1176  A declaration Structure supplied as an actual is **a DATA Structure**. The supplied value is the complete form, including its internal name and initializer. Passing it does not execute the initializer. This applies equally to `item :int expression` and `int(item := expression)`. An ordinary `Producer()` actual remains a CODE call, and an anonymous Structure is passed under its actual receiving contract rather than called merely because it is a Structure.
```

```text
 1192  When the receiving method executes the supplied declaration, the declared place joins its root CODE namespace. This does not add a field to the source DATA or CODE. The associated body uses that same place and the live source places of the supplied context; entering the body neither repeats the initializer nor copies the place. The retained declaration remains separate from its latest computed value, and its physical parent remains the original argument Structure. Retaining the form does not extend a finished activation's lifetime.
 1193  
```

```text
 1256  Executing the supplied declaration creates a local place; the associated body uses it under the receiving method's rules. The source declaration and its parent remain unchanged until an explicit graph write.
```

### A2. Пример 7.7.1 целиком (`LMX_semantics.en.md:1200–1222`)

 1196  #### 7.7.1. An iterator expressed through those two arguments
 1197  
 1198  ```lmx

```lmx
 1199  cycles:
 1200      @: iteration body
 1201      iterate:
 1202          while: 1
 1203              iteration()
 1204              catch:
 1205                  Stop:
 1206                      break
 1207              ---
 1208              body()
 1209  
 1210  numbers:
 1211      position :int 0
 1212      return: int
 1213      next:
 1214          throws: Stop
 1215          if: \position >= 3
 1216              throw: Stop()
 1217          \position += 1
 1218          return: \position
 1219      demo:
 1220          \position := 0
 1221          total :int 0
```

### A3. Место про тело, пример `cycles\iterate` по именованным аргументам (`:1243–1258`)

```text
 1241  The named equivalent supplies the same two arguments:
 1242  
 1243  ```lmx
 1244  cycles\iterate(
 1245      iteration := (item :int numbers\next()),
 1246      body := (
 1247          item *= 2
 1248          total += item
 1249      )
 1250  )
```

### A4. `break`, `return`, `throw` внутри переданного тела — что книга говорит

```text
 1239  Consequently demo returns 12, with four next calls, three body executions and final position 3. The catch covers iteration in that loop block, and break terminates the loop. No Stop escapes this path. Passing the declaration, reading item again and entering body add no extra next call.
```

```text
 1663  
 1664  This rule applies to normal completion, `return`, `throw`, `break`, `continue`, `redo`, `retry`, diagnostic termination, stopping and cancellation.
 1665  
```

```text
 1634  Without a label, `break`, `continue` and `redo` select the nearest active loop, while `retry` selects the nearest active `retryable` block. A nested loop does not intercept `retry`, and a `retryable` block does not intercept loop transfers. The graph retains the loop body as written, with no hidden `retryable` block.
 1635  
```

```text
 1723  Failure delivery is different at the control boundary: it enters the selected handler point without adding an ordinary call activation, preserving the surrounding `return`, `break`, and `continue` targets. Its continuation is after the whole catch. Both forms use common binding and execution while retaining their proper control boundary.
```

```text
 1265  `return: int` in DATA describes the requirement for an int result. Each activation obtains its own result when `return: value` executes in CODE. Bare return exits without a value; ordinary completion of the body likewise leaves the call without a return value.
 1266  
```

Прямой фразы «что делает `break` или `return` внутри переданного тела» в книге, по поиску, **нет**. Ближайшее — правила выхода по всем областям (`:1664`) и правило «nearest active loop» (`:1634`).

### A5. Тело, переданное как аргумент, и место вызывающего (17.3, 17.2, 15.7.1)

```text
 3482  Explicitly retained raw source occurrences and associated declaration/body arguments keep the live source context required by their contracts. This is a specific way of passing a region for later consumption, not implicit lookup into unrelated CODE activations. It cannot revive an ended activation. Once the owning DATA activation ends, a later call creates new places from ordinary sources; keeping a CODE reference alone neither captures nor prolongs the old frame. Explicit partial, copy and merge retain only what their own contracts state.
 3483  
```

```text
 3761  At any depth, declared inputs and locals belong to their call. A lexically bound free name accesses the outer owner’s actual place directly, without a temporary copy or write-back.
 3762  
```

```text
 3476  Free names follow lexical links at any depth, including already reached CODE locals in the active owner. This access needs no `context` and does not activate skipped intermediate branches. An unrelated caller’s CODE local of the same name does not suffice. In the absence of an active owner the usual value source rules apply. Permission for contextual lookup and permission to write directly are checked separately.
```

```text
 2934  Reusable native method implementations can likewise be held in an explicitly supplied immutable typed Array. A method implementation has no lexical parent; each actual callable occurrence supplies its own Structure and context. An accompanying index is not its identity. Mutable callable occurrences and their contexts are copied normally; only the admitted reusable implementation is terminal.
```

```text
 3436  ### 17.2. Common headers and call-owned places
 3437  
 3438  Each call, including recursive and reentrant calls, owns the inputs declared in its DATA, CODE locals, control state and result. A common header describes the same set of inputs for several methods. The declaration determines the write target. The filling source determines the initial value.
 3439  
 3440  The call maps arguments, establishes bindings and checks `required`. Admission depends on the [execution mode](#admission). Initializers run on demand. Consider two independent fragments.
 3441  
 3442  ```lmx
 3443  Example:
 3444      x :int 1
 3445      return: int
 3446      change:
 3447          x := 10
```

### A6. Руководство (`html/LMX_semantics_guide.en.md:855–868`)

```text
  859  `while` repeats its body while its condition is true. `next` declares the Stop failure with throws, and throws it when position has reached 3. The covering Stop handler in catch ends that loop with break. These control operations consume ordinary conditions and bodies.
  860  
  861  `cycles` is declared before numbers, so its bare name is visible in demo. The call supplies two Structures positionally: `item :int numbers\next()` becomes iteration, and the following body becomes body. Sending these arguments makes no extra call to next.
```

```text
  865  The supplied body uses the obtained item and the working place total from its original numbers\demo context. Addition changes that call's actual live total. The body's physical parent remains the written argument Structure: access to working variables does not move the body in the graph.
```

### A7. Грамматика: циклы как рецепторы (`html/LMX_grammar.en.md`)

По поиску `for:` и `while:` в `html/LMX_grammar.en.md` — совпадений нет (0).

## B. Слова автора

### B1. `AUTHOR-WORDS.md` (мой указатель)

- строка 213: «Пустое DATA: вызов без actual получает значение из лексического связывания (`f() # f получило a=1`)».
- строка 125: «Кадр автозаполняет лексически связанные объявления; запись в кадр не меняет значение в графе».
- строка 136: «Лексическое связывание кадра: неинициализированные переменные могут оказаться лексически связанными».
- строка 267: «Утверждение «лексическое связывание отменяет неинициализированную переменную» — убрать».
- строка 142: «Модификатор `const` на объявлении Structure в кадре бессмыслен; прямой доступ через `\` модификаторы не меняет».

В `AUTHOR-WORDS.md` слов «cycles», «iterate», «замыкание», «break» нет (grep: 0).

### B2. Блог (`LMX_blog/`, все даты)

- `2026-12-20-kernel-graph-built-by-commands.md:31–35` — «На фразу «код методов — одна функция на метод»: «что значит это фраза? Я не вводил ограничение на число генерируемых Си функций из метода LMX» (автор, 20 декабря). Ответ агента на строке 52: «Число функций C, которые порождаются из одного метода LMX, не ограничено.» (наше).
- `2026-12-08-square-brackets-general-parser.md:20`, `2026-12-08-square-operation-first.md:44` — про общий namespace; «cycles» и «iterate» не упоминаются.
- `2026-12-07-operators-in-sys.md:11` — «Вы можете добавлять любые операторы, кладите их в sys\ и хоть миллион сколько вам надо» (автор; о том, что в sys\ кладут новые операторы, а не о телах).
- Слова «замыкание», «iterate», «cycles» в `LMX_blog/`: `2026-12-01-lmx-revision.md`, `2026-12-07-until-like-end.md`, `2026-12-09-old-parser-is-the-reference.md` — совпадения по «break» или «body» словом, не по теме итераций (проверено по строкам).

### B3. Удалённый журнал (отдельно; `git show 3324c44b8^:…`)

- `LMX_blog/2026-11-23.md:66–80` (пример автора, дословно внутри записи): `cycles\iterate: int: item numbers\next()` и `cycles: @: iteration; @: body; iterate: while: 1 …`.
- `LMX_blog/2026-11-23.md:116–118` (наш текст, пересказ): «Имя, не объявленное ни в методе, ни в его лексических родителях, — не ошибка записи … связывается при вызове с местом вызывающего … Транслятор не отказывает методу за такое имя; отказ возникает при исполнении, если имя не дал никто.»
- `LMX_blog/q/fable-self-answers-20261110.md:3475–3507` (вопрос и ответ агента, наше): «В семи программах автора за вызовом `cycles\iterate: int: item numbers\next()`…».

## C. Что делает ядро сегодня (чтение)

### C1. Вызов через указатель на метод: `callback.lm2`, `calls.lm2`, `tests/callback.lm2`

```text
    2  # A packet belongs to the selected current Thread's arena. A temporary execution root keeps it alive until a synchronous
    3  # owner publishes it in its graph or an asynchronous caller releases it after joining. The native carrier/accessor is separate.
    4  
    5  immutable:
    6      Callback:
    7          import: @layout
    8          arguments:
    9              argument :@
   10              return: int
   11          maker:
   12              arena :@KernelArena
   13              entry :@Callback_Entry
   14              argument :@
   15              return: @KernelLmx
   16              make:
```

```text
    1  immutable:
    2      Calls:
    3          import: @layout
    4          Body :: @(Calls\body_data)
    5          Host :: @(Calls\host_data)
    6          # THE ONE SIGNATURE BY WHICH A NATIVE METHOD IS CALLED FROM OUTSIDE ITS C (fable_pc, 23 December; agreed with mac): the places of the actuals, the place of the
    7          # result, the place of a failure; it answers the method's own status. The writer of a unit makes one such thunk for each distinct C signature
    8          Thunk :: @(Calls\thunk_data)
    9          thunk_data:
   10              actuals :@@
   11              result :@
   12              failure :@
   13              entry :@
   14              return: int
```

```text
   28              target :@Callback_Entry @(probe\inner)
   29              if: Thread\ref_lmx\current() != owner || CallbackCheck\owner\bridge(owner) != (cast: (@) target)
   30                  return: 1
   31              return: 8
   32          ---
   33          # the outer entry: it runs as its owner, enters a nested packet (the argument) synchronously, and gets its Thread back after it
   34          outer:
```

Что лежит в указателе во время исполнения (по тексту): адрес входа (`Callback_Entry`, `@(probe\inner)`), в тесте сверяется `CallbackCheck\owner\bridge(owner) != (cast: (@) target)` (`tests/callback.lm2:31` и `:34`). Тело как структура с контекстом — `body_data` (`calls.lm2:24–29`: `arena`, `lexical`, `result`). Полный ответ «указатель держит только вход или вход с контекстом» по тексту не получен: нужна проверка `Calls\Body` в `walk`.

### C2. Скрытые входы внутреннего метода (`walk.lm2`)

```text
 7079          # THE PLACES OF AN OWNER THAT A GROUP BELOW IT NEEDS. A place of an owner is a hidden formal of a group below it (the lexical frame of the owner: its DATA is filled by the actuals of the caller, so the place is
 7080          # no place of the graph). «Операция получает те значения, которые действительно требуются её контракту» (html/LMX_semantics.ru.md:558): a group needs a place only where a method of it names the place,
 7081          # or names a group or a method (below the same owner, found as the walk finds it, by the levels of its Structure) that needs it; every other group takes no formal for it, so that a method of it has the one
 7082          # TYPE its signature says and its address is an ordinary function. The names of the cells are read once for each Structure met; the table lives in the state of the walk (needs) and is given back with it
```

```text
 7591          # THE ENTRY OF A METHOD WITH HIDDEN FORMALS (fable_pc, 21 December: «lexical lookup can select a place in an active outer lexical owner … Without an active owner ordinary declaration sources and binding rules apply»,
 7592          # html/LMX_semantics.en.md:1608, with :1604). A method reached by address has no active owner: the address is that of an entry with the public signature of its group, which makes each hidden place itself,
 7593          # fills it by the one fill (hidden: its own graph place, else its ready number) and calls the method with the addresses
 7594          state_entry_to_int:
```

```text
 7792              # the hidden formals that the owner up gives to the group holder: `lm_name :@TYPE` for each place of the owner that no nearer declaration shadows (the question the calls ask), from the graph;
 7793              # 0 written; 1 where a refusal was made; 2 where memory is short
 7794              hidden:
```

```text
 8885                      # places it needs has hidden formals, which a TYPE of its own does not know: its address is that of its entry
 8886                      named_method :@KernelLmx out\container
 8887                      if: state\flat != 0 && Walk\state_slot_to_int\callable(state (cast: (@@) @named_method)) != 0
 8888                          owner_above :@KernelLmx named_method\parent\parent
 8889                          hidden_places :int 0
 8890                          while: owner_above != 0 && owner_above\parent != 0 && hidden_places = 0
 8891                              # a place of an owner above is a hidden formal of the group only where a method of the group needs it (Walk state_owner_to_int needed): the address of a method that needs none is an ordinary function
```

Тесты: `lmx-dev/kernel-3/tests/root_hidden.lm2:1–12` (шапка: «the hidden input of an active frame wins over a declaration of the root of the same name (LMX_semantics :3583)»), `tests/thread.lm2` (второй файл по поиску `hidden`).

### C3. Вызов, за которым идёт объявление с телом: отказ в обходе

```text
 8305                  if: field = Printer\field\frame
 8306                      return: framed()
 8307                  if: field = Printer\field\declaration
 8308                      return: Walk\state_form_to_int\note(state "declaration")
 8309                  if: field = Printer\field\square
 8310                      # what the square stands after is told by the shadow (state wanted)
```

```text
 8346                          return: Walk\state_form_to_int\note(state "operand_noname_spelling")
 8347                      return: Walk\state_form_to_int\note(state "operand_noname_record")
 8348                  if: name != 0 && length(name) != 0U && Walk\state_slot_to_int\spelled(state slot) = 0
 8349                      state\wanted := name
 8350                      return: Walk\state_form_to_int\note(state "declaration")
 8351                  written :@KernelLmx Records\value\type_of((cast: (@byte) slot@))
```

Место, где строится слово «declaration»: `walk.lm2:8348 (на 8355c3dd6)` (ветка `type:` в `state_slot_out_to_int`, для ячейки-объявления как операнда; вызывающий — `state_slot_out_to_int`), `walk.lm2:8390 (на 8355c3dd6)` (ветка `literal:`, имя без значения), `walk.lm2:11720 (на 8355c3dd6)` (`spelled:`). Текст отказа в тесте e089 — «declaration iterate in numbers\demo» (см. D).

### C4. `break` внутри `catch` внутри `while` (L1)

```text
  770                  # break and continue are the bare words of their C statements (no value, no operand)
  771                  if: name_is\check(name "break") != 0
  772                      word\add("break;\n")
  773                      return: at + 1U
  774                  if: name_is\check(name "continue") != 0
  775                      word\add("continue;\n")
```

По тексту `break` печатается как `break;` (`l1_emit_stmt.lm2:770–773`). Как `catch` со `Stop:` превращается в C (ветка `catch`), по чтению не проследил; `walk.lm2:9668` перечисляет `catch` среди слов управления (`if else while return break continue until include end throw catch`).

### C5. Интерпретатор: та же форма

```text
 1282                  if: word != 0 && Printer\arena_name_word\equals(arena word "break") != 0
 1283                      return: Interpreter\flows\broken
 1284                  if: word != 0 && Printer\arena_name_word\equals(arena word "continue") != 0
 1285                      return: Interpreter\flows\continued
 1286                  # a block with no name, `---`: its statements in their order, as the translator writes them
```

```text
 1677                          return: Interpreter\state_rule_to_int\refuse(state "a declaration of this form is not interpreted yet")
 1678                      type := Interpreter\state_word_to_ref_lmx\typed(state head)
 1679                      # two cells are the colon and the TYPE: a place with no value
 1680                      if: length(holder) = 2U
```

Интерпретатор отвечает `flows\broken` на слово `break` (`interpreter.lm2:1282–1283`); объявление внутри блока-аргумента отказывает `a declaration of this form is not interpreted yet` (`interpreter.lm2:1677`, `1733`, `1764`) при неверной длине холдера.

## D. Программы и результаты

### D1. `dev/k3-work/examples/programs/e089.lm2` целиком

```lmx
include: "<stddef.h>"

# e089: example 89 (LMX_semantics.en.md:1199)
cycles:
    @: iteration body
    iterate:
        while: 1
            iteration()
            catch:
                Stop:
                    break
            ---
            body()

numbers:
    position :int 0
    return: int
    next:
        throws: Stop
        if: \position >= 3
            throw: Stop()
        \position += 1
        return: \position
    demo:
        \position := 0
        total :int 0
        cycles\iterate: item :int numbers\next()
            item *= 2
            total += item
        return: total

E089:
    import: @layout
    return: int
    run:
        differs :int 0
        got :int numbers\demo()
        if: got != 12
            Platform\text_code\line("e089 demo, book 12" (cast: (int) (got)))
            differs := 1
        if: numbers\position != 3
            Platform\text_code\line("e089 final position, book 3" (cast: (int) (numbers\position)))
            differs := 1
        return: differs
```

### D2. `dev/k3-work/examples/programs/e090.lm2` целиком

```lmx
include: "<stddef.h>"

# e090: example 89 (LMX_semantics.en.md:1199); example 90 (LMX_semantics.en.md:1244)
cycles:
    @: iteration body
    iterate:
        while: 1
            iteration()
            catch:
                Stop:
                    break
            ---
            body()

numbers:
    position :int 0
    return: int
    next:
        throws: Stop
        if: \position >= 3
            throw: Stop()
        \position += 1
        return: \position
    demo:
        \position := 0
        total :int 0
        cycles\iterate(
            iteration := (item :int numbers\next()),
            body := (
                item *= 2
                total += item
            )
        )
        return: total

E090:
    import: @layout
    return: int
    run:
        differs :int 0
        got :int numbers\demo()
        if: got != 12
            Platform\text_code\line("e090 demo by named actuals, book 12" (cast: (int) (got)))
            differs := 1
        if: numbers\position != 3
            Platform\text_code\line("e090 final position, book 3" (cast: (int) (numbers\position)))
            differs := 1
        return: differs
```

### D3. Строки в последнем прогоне книг (`dev/k3-work/texts/books/run-d91c2a732.txt`, единственный такой файл)

```
e089 REFUSED 15: a form is not written yet: declaration iterate in numbers\demo
e090 REFUSED 15: a form is not written yet: declaration iteration in numbers\demo
e104 REFUSED 15: a form is not written yet: call_method type in E104\run
e105 REFUSED 15: a form is not written yet: name pixel in E105\run
e107 REFUSED 15: a form is not written yet: call_method type in E107\run
```

Прогон — на коммите `d91c2a732` (декабрь 23). Новее прогона в `dev/k3-work/texts/books/` нет.

### D4. Другие примеры и тесты, которые передают объявление или тело методу

- `lmx-dev/kernel-3/tests/callback.lm2` (ссылка на вход, `:25–40`) — см. C1.
- `lmx-dev/kernel-3/tests/root_hidden.lm2` — скрытый вход, см. C2.
- `dev/k3-work/examples/programs/e086.lm2:16` (`priority_fn :@PrioritySignature @(Priorities\lookup)`) — указатель на метод в поле, см. книгу 15.7.1.
- `dev/k3-work/examples/programs/e087.lm2:13` (`chosen :@SelectSignature @(First\select)`) — указатель на метод.
- `dev/k3-work/examples/programs/e085.lm2:12` (`sumPtr :@SumSignature @(SumContext\sum)`) — указатель на метод; вызов `sumPtr(a := 2, b := 3)` в :19.

## Четыре строки

1. В книге прямой фразы о том, что делают `break` или `return` внутри переданного тела, **нет** (поиск по разделам 7.7, 8.1, 10.x, 15.7.1, 17.2–17.3). Ближайшее: правило «nearest active loop» (`html/LMX_semantics.en.md:1634`) и правило выхода по областям (`:1664`). Слово автора по этому вопросу в `AUTHOR-WORDS.md` и блоге не найдено.
2. Что держит указатель на метод во время исполнения: по тексту — адрес входа с контекстом тела (`calls.lm2:24–29` `body_data`; `tests/callback.lm2:31, 34`); полный ответ по коду не получен.
3. Скрытые входы: `walk.lm2:7089–7093`, `7601–7603`, `7832–7834`, `7713–7768` (номера на 8355c3dd6) — по тексту комментариев; для метода через указатель отдельного пути в walk нет: «the address is that of an entry with the public signature of its group, which makes each hidden place itself» (`walk.lm2:7601–7603 (на 8355c3dd6)`; см. также `8727–8748`) — то есть для метода, взятого по адресу, есть вход, который сам делает скрытые места. Прямого теста на это по поиску не нашлось (`root_hidden.lm2` — только прямой вызов).
4. Точный отказ e089 сегодня (прогон `d91c2a732`, `texts/books/run-d91c2a732.txt`): `REFUSED 15: a form is not written yet: declaration iterate in numbers\demo`; e090 — `…declaration iteration in numbers\demo`. Место: `walk.lm2:8348 (на 8355c3dd6)` (ветка `declaration`, для объявления как операнда вызова).

Оговорки: строки взяты по поиску и проверены по номерам; «что держит указатель» и полный маршрут `break` в `catch` по коду не прослежены (нужен прогон или отдельный проход); e089/e090 в более новых прогонах не проверялись (новее нет).
