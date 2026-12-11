# Design Patterns in Lingvamyxa

Each section illustrates a way to organize a program. Follow the calls and compare the result with the number in the table. The link beside each heading lets you compare solutions in eight languages.

## Contents

The order follows the companion files and serves navigation, rather than ranking industry popularity.

| No. | Pattern | Scenario | Result |
|---|---|---|---:|
| 1 | [Iterator](#iterator) | A user-defined loop and a local accumulator | 12 |
| 2 | [Strategy](#strategy) | Replace doubling with tripling | 25 |
| 3 | [Factory](#factory) | Copy a prepared prototype | 32 |
| 4 | [Adapter](#adapter) | Reconcile parameter order | 5 |
| 5 | [Observer](#observer) | Notify two stored subscribers | 11 |
| 6 | [Decorator](#decorator) | Compose a fixed wrapper chain | 63 |
| 7 | [Command](#command) | Modify explicitly supplied state | 4 |
| 8 | [Template Method](#template-method) | Replace steps in a fixed sequence | 35 |
| 9 | [Visitor](#visitor) | Obtain node actions from the caller's context | 12 |

## Reading the programs

**Structures group data and methods.** An executed structure uses its actual parent as DATA. Several methods can therefore share declarations of inputs, state, references, and `return`. Each method uses the fields it needs; this does not require an artificial container for `demo`. Working places belong to individual activations. A method invoked only for effects need not manufacture a numeric result merely because the group's DATA also describes the result used by another method. Its caller does not consume a result. [Calls and binding](../LMX_semantics.en.md#structural-call)

**References are ordinary values.** `@: selected @twice` initializes a reference with the method value `twice`; it does not call it. `selected := @thrice` changes that reference. Normal call admission and the selected method's DATA still govern invocation. `Name :: Data` remains available for an explicitly requested standalone signature requirement. None of these nine programs needs that additional contract.

**Receiver-side dynamic binding.** An unmarked declaration uses its ordinary own or lexical context. Only a receiving `dynamic` declaration enables same-named caller fields to take precedence over lexical sources; reading and autofill need no modifier on the caller field. A dynamic write to the selected caller place additionally requires that source field to be declared `dynamic` and must satisfy the ordinary write, admission, const/immutable and lifetime rules for that selected place. This permission neither changes an own place into an alias nor adds copy-back; explicit paths/references retain ordinary access rules. `dynamic: int: x` declares a typed input or local, and `dynamic: x` is a full declaration with a computed type. There is no separate unmarked declaration form with a computed type. In a callable's DATA either form contributes an ordinary formal argument; in CODE it creates an own local place. An own place receives an explicit actual, its ready/default description, or permitted autofill without becoming an alias. An external reference to a dynamic declaration in a lexical ancestor retains the ordinary caller-place and transitive-fallback rules. Ready own defaults are retained unless explicitly replaced. These examples pass ordinary helper inputs and mutable state explicitly; Visitor deliberately demonstrates receiving contextual declarations. [The common binding rule](../LMX_semantics.en.md#dynamic-lexical-overlay)

**DATA frames and CODE locals.** A method is a CODE Structure contained in DATA; there are no lexical function declarations inside executing CODE. A call reuses the already active frame of its exact DATA owner, including a sibling method with the same DATA and recursion; it creates a new DATA frame when none is active. CODE locals, control and result belong to the individual call. Every entry performs the full argument, binding and admission mechanism: an explicit actual updates the shared place, while omission keeps its ready retained value without restarting a default. Writes are visible directly, without restoration or copy-back on return. Active DATA frames remain available through arbitrary lexical depth; traversing inactive intermediate DATA does not activate it. Non-dynamic CODE locals are not captured, and a returned CODE reference alone does not preserve an exited frame. [Retained DATA frames](../LMX_semantics.en.md#retained-data-frame)

**Lexical access and ordinary places.** `node\` explicitly selects lexical binding; it is not a parent operator. Unmarked receiving names already follow ordinary lexical rules. The examples use `node\` for state that must persist in the graph. Bare assignments act on the place selected for the current execution; a newly declared local has its own place. [Binding rules](../LMX_semantics.en.md#binding-places)

**Syntax preserves structure.** A blank physical line, including a whitespace-only line, ends the whole ordinary syntactic block at the virtual level −1 above root. Inner `---` remains useful for closing a nested structure while retaining its enclosing root; Visitor uses it. EOF closes the final ordinary block. Protected lexical forms retain their own rules. [Block boundaries](../LMX_grammar.en.md#levels)

**Declarations and imports retain their roles.** A supplied declaration form can be executed repeatedly while its body uses the resulting place, as in Iterator. `import` exposes const root declarations from DATA, including user structures; it neither imports ordinary mutable variables nor changes a method's actual parent. Factory uses it to expose `create`. [Declarations and import](../LMX_semantics.en.md#declaration-arguments)

A binary operator binds one left and one right occurrence. In `(a b) op (c d)`, each side remains a separate group that the method consumes according to its contract. An array `S` retains its boundary inside an expression: `1 + 2 + S + 4` groups as `1 + 2 + (contents of S) + 4`. With `S1: 3` and `S2: 5`, `1 + 2 + S1 S2 + 4` contains two Expressions and produces the LMX group `(6 9)`. Every group is itself LMX: both a structure and an array. When evaluating an Expression, the runtime removes single-element wrappers: `(((1)))` → `1`, `(((1 2 3)))` → `(1 2 3)`. The graph retains all Structures as written; nothing is unwrapped in it. Grouping does not execute undemanded arguments or replay effects; the consumer determines whether to read a value, a place or an unevaluated form. The target method's DATA is established before argument binding. [Common algorithm](../EXPRESSION_GROUPING.md).

<a id="iterator"></a>

## 1. Iterator — a user-defined loop

Iterator returns one item at a time and remembers where to resume.

`numbers\next` advances `position` and returns 1, 2 and 3. The loop in `cycles\iterate` passes each number to a body that doubles it and adds it to the running total. That gives 2 + 4 + 6.

[Compare eight solutions](01_iterator_comparison.en.md)

```lmx
cycles:
    @: iteration
    @: body
    iterate:
        while: 1
            iteration()
            catch:
                Stop:
                    break
            ---
            body()

numbers:
    int: position 0
    return: int
    next:
        throws: Stop
        if: node\position >= 3
            throw: Stop()
        node\position += 1
        return: node\position
    demo:
        node\position := 0
        int: total 0
        cycles\iterate: int: item numbers\next()
            item *= 2
            total += item
        return: total
```
**Call:** `numbers\demo()`. **Expected result: 12.**

The iterator owns its position, while `cycles\iterate` repeatedly executes a supplied declaration and body. The demonstration belongs alongside `next` in `numbers`.

`node\position` selects the lexical graph field, so successive calls observe the updated position. `demo` resets it and creates local `total`. Passing `int: item numbers\next()` preserves the declaration form; each `iteration()` executes it and establishes or updates the place used by `body()`.

The body doubles 1, 2, and 3 and accumulates 2 + 4 + 6. The next request raises `Stop`. `catch` covers the whole loop body, so a `Stop` raised by the processing body also ends the loop. Zero remains a possible element value; it is not an end marker.

The qualified call `cycles\iterate:` avoids importing a single name. The local accumulator requires no graph publication.

[Eight-language comparison: 01_iterator_comparison.md](01_iterator_comparison.md).

<a id="strategy"></a>

## 2. Strategy — a replaceable operation

Strategy lets the caller choose how a value will be computed.

`selected` holds a method reference. With `twice` it turns 5 into 10. Replacing the reference with `thrice` turns the same 5 into 15. The example adds both answers.

[Compare eight solutions](02_strategy_comparison.en.md)

```lmx
strategy:
    int: value
    @: operation @twice
    return: int
    twice:
        return: value * 2
    thrice:
        return: value * 3
    apply:
        return: operation(value)
    demo:
        @: selected @twice
        int: first apply(5 selected)
        selected := @thrice
        return: first + apply(5 selected)
```
**Call:** `strategy\demo()`. **Expected result: 25.**

The Python functions `twice`, `thrice`, `apply`, and `demo` become methods of one group. Its DATA describes the numeric input, the default operation reference, and the result.

`@: selected @twice` initializes the driver's reference. `apply(5 selected)` explicitly fills `value` and `operation`; `operation(value)` then passes the numeric input to the chosen method. These methods reuse the same active DATA: the explicit numeric actual is processed again and updates its common value place. CODE locals remain separate.

After `selected := @thrice`, the second call returns 15 instead of 10, giving 25 overall. On a new independent DATA activation, `apply(5)` uses the default `twice`. Inside the still-active shared DATA, omission preserves the operation most recently supplied explicitly. A same-named CODE local does not silently replace it.

The reference changes, the consumer stays fixed, and no separate signature declaration is required for this concrete scenario. The group's extra fields need not be used by every arithmetic method.

[Eight-language comparison: 02_strategy_comparison.md](02_strategy_comparison.md).

<a id="factory"></a>

## 3. Factory — products copied from a prototype

A factory method separates constructing an object from using it.

`small` and `large` set a value of 10 or 20 and build a separate object from the fields of `Product`. The consumer `execute` reads the value and adds one. The two answers add up to 11 + 21.

[Compare eight solutions](03_factory_method_node_prototype_comparison.en.md)

```lmx
Product:
    int: payload 0
    return: int
    read:
        return: payload
    create:
        return: Product
        small:
            Product\payload := 10
            return: (merge(@Product, ()))
        large:
            Product\payload := 20
            return: (merge(@Product, ()))

add1:
    @: product @Product
    return: int
    execute:
        return: product\read() + 1
    demo:
        import: Product
        int: first execute(create\small())
        return: first + execute(create\large())
```
**Call:** `add1\demo()`. **Expected result: 32.**

The author's `Product` structure supplies the prototype, its reader, and two factory methods. The consumer and its demonstration share `add1`.

`Product\payload` selects the persistent prototype field, initialized to 0. Each factory sets its value before `(merge(@Product, ()))` creates a separate product. `execute` reads the supplied product and adds one: the two calls return 11 and 21.

If both products are retained, their readers continue to return 10 and 20 after the second creation; the prototype itself contains 20. `import: Product` exposes `create`, while `execute` is already available in its own group.

This combines factory methods and prototype copying. The comparison concerns one numeric payload and usable product methods; it does not equate other languages' shallow copies with every behavior of a general LMX graph copy.

[Eight-language comparison: 03_factory_method_node_prototype_comparison.md](03_factory_method_node_prototype_comparison.md).

<a id="adapter"></a>

## 4. Adapter — reconciling argument order

Adapter reconciles two ways to call the same operation.

The old library takes the amount to subtract first. In `subtract(8 3)` the adapter receives `left = 8` and `right = 3`. It calls the library as `legacy\subtract(right left)`.

[Compare eight solutions](04_adapter_comparison.en.md)

```lmx
legacy:
    int: right
    int: left
    return: int
    subtract:
        return: left - right

adapter:
    int: left
    int: right
    return: int
    subtract:
        return: legacy\subtract(right left)
    demo:
        return: subtract(8 3)
```
**Call:** `adapter\demo()`. **Expected result: 5.**

The legacy method declares `right` before `left`. The adapter presents `left` before `right`, retaining two DATA descriptions because the different orders are the interface mismatch being resolved.

`subtract(8 3)` gives the adapter `left = 8` and `right = 3`. It delegates `legacy\subtract(right left)`, sending 3 to the legacy first input and 8 to the second. The result is 5.

Calling `legacy\subtract(8 3)` directly would instead produce −5. Equal primitive types do not establish the intended meanings of positions.

`demo` directly calls the adapter. The unused intermediate callable variable and its extra type declaration have also been removed from the other languages. The adapter still performs real delegation; the arithmetic has not been replaced with a different standalone implementation.

[Eight-language comparison: 04_adapter_comparison.md](04_adapter_comparison.md).

<a id="observer"></a>

## 5. Observer — two subscribers and shared state

An observer receives an event and decides what to remember about it.

`notify` passes 3 and then 8 to two handlers. `remember` replaces the last value and `accumulate` adds to the running total. After the second event, `last` is 8 and `total` is 11.

[Compare eight solutions](05_observer_comparison.en.md)

```lmx
observer:
    int: value
    int: last 0
    int: total 0
    @: first @remember
    @: second @accumulate
    return: int
    remember:
        node\last := value
    accumulate:
        node\total += value
    notify:
        first(value)
        second(value)
    demo:
        node\last := 0
        node\total := 0
        notify(3)
        notify(8)
        return: node\total
```
**Call:** `observer\demo()`. **Expected result: 11.**

The state, handlers, stored references, notifier, and demonstration form one `observer` group, following the Python scenario's two handlers over one state.

`first` initially refers to `remember`; `second` refers to `accumulate`. Each `notify` receives an explicit event value and passes it explicitly to both handlers; the full argument mechanism updates the same active DATA value place at each entry. The handlers write persistent state through lexical `node\last` and `node\total`.

After event 3, both state fields are 3. After event 8, `last` is 8 and `total` is 11. `demo` resets them before the sequence, making another run repeatable. Notifications and handlers are effect-only calls; their results are not consumed.

The two stored subscription slots and delivery order remain explicit. Dynamic subscriber collections, unsubscription, queues, and failure policies are beyond this example.

[Eight-language comparison: 05_observer_comparison.md](05_observer_comparison.md).

<a id="decorator"></a>

## 6. Decorator — wrappers with shared DATA

A decorator wraps an operation to add a step of its own.

`with_three(10)` passes 10 to `with_one`, which calls `base`. As the calls return, `base` doubles 10, `with_one` adds 1 to 20, and `with_three` multiplies 21 by 3.

[Compare eight solutions](06_decorator_comparison.en.md)

```lmx
transform:
    int: value
    return: int
    base:
        return: value * 2
    with_one:
        return: base(value) + 1
    with_three:
        return: with_one(value) * 3
    demo:
        return: with_three(10)
```
**Call:** `transform\demo()`. **Expected result: 63.**

The methods share one declaration of `value` and the numeric result. The published statistics count the current full listing, including explicit arguments.

`demo` supplies 10 to `with_three`. The calls `with_one(value)` and `base(value)` explicitly pass the next method's declared input. Each activation has its own working value. Results return through the chain as 20, 21, and 63.

The wrappers genuinely delegate and extend the preceding result. No state is written to the graph. The outer call is direct, so neither a separate callable variable nor an additional signature is needed; the comparison makes the same simplification in the other languages.

The chain is fixed in these definitions. Building an arbitrary chain at runtime would require additional representation and logic, which this scenario does not include.

[Eight-language comparison: 06_decorator_comparison.md](06_decorator_comparison.md).

<a id="command"></a>

## 7. Command — actions on explicitly supplied state

Command gives an action a value that can be stored and passed to an invoker.

`CommandState` holds a number, initially zero. The first call to `invoke` uses the default `add_two` to reach 2. The second call supplies `@twice`, which doubles the updated number.

[Compare eight solutions](07_command_comparison.en.md)

```lmx
CommandState:
    int: value 0

commands:
    @: state
    @: command @add_two
    return: int
    add_two:
        state\value += 2
    twice:
        state\value *= 2
    invoke:
        command(state)
    demo:
        @: state (int: value 0)
        invoke(state)
        invoke(state, @twice)
        return: state\value
```
**Call:** `commands\demo()`. **Expected result: 4.**

The driver copies CommandState with `value = 0`. `invoke(state)` executes its default `add_two`, then `invoke(state, @twice)` chooses the second command; both change the same state's value, producing 4.

`state` is an ordinary declared input of the command group. `invoke` calls `command(state)`, passing the same reference. Both commands address `state\value` explicitly; no intermediary needs to establish a dynamic alias. Every demo creates a fresh state object.

This step matters: mere transitive reachability through the older fallback can supply a copy instead. Sharing a lexical group alone does not turn that copy into a writable alias.

The example executes synchronously and explicitly supplies its state reference. Queues, undo, and serialization are outside the scenario.

[Eight-language comparison: 07_command_comparison.md](07_command_comparison.md).

<a id="template-method"></a>

## 8. Template Method — a fixed sequence of chosen steps

Template Method fixes the order of the steps while allowing the actions at those steps to vary.

`execute` passes the result of `prepare` to `finish`. In both calls `increment` turns 4 into 5. The first call doubles that value with `twice` and the second squares it with `square`. We add 10 and 25.

[Compare eight solutions](08_template_method_comparison.en.md)

```lmx
pipeline:
    int: value
    @: prepare
    @: finish
    return: int
    increment:
        return: value + 1
    twice:
        return: value * 2
    square:
        return: value * value
    execute:
        value := prepare(value)
        return: finish(value)
    demo:
        int: first execute(4, @increment, @twice)
        return: first + execute(4, @increment, @square)
```
**Call:** `pipeline\demo()`. **Expected result: 35.**

The arithmetic steps, `execute`, and `demo` share one group. The driver passes `increment` and either `twice` or `square` as explicit step arguments.

`execute(4, @increment, @twice)` supplies the numeric input and two callable inputs to the common active DATA. `prepare(value)` processes its explicit actual 4 and returns 5. The assignment updates the shared value place; `finish(value)` processes the explicit 5 in that same DATA. The CODE entries have separate locals and results.

With `twice`, the result is 10. Passing `square` for the next run returns 25, making 35 overall. Each run begins with its explicit input 4, and the source graph's numeric field is unchanged.

The sequence remains preparation followed by finishing. Step references and numeric inputs are explicit arguments; each call processes them fully against the reused DATA places.

[Eight-language comparison: 08_template_method_comparison.md](08_template_method_comparison.md).

<a id="visitor"></a>

## 9. Visitor — actions supplied by the caller context

Visitor groups the operations for different kinds of elements in one place.

The number calls `on_number` for the value 3. The pair calls `on_pair` for 4 and 5. A `dynamic` declaration allows a handler or a value to be looked up by name in the calling context. The methods in `Actions` produce 3 and 9.

[Compare eight solutions](09_visitor_comparison.en.md)

```lmx
Nodes:
    return: int
    on_number:
        throws: NoAction
        throw: NoAction()
    on_pair: copy(@on_number)
    Number:
        int: value 3
        return: int
        accept:
            throws: NoAction
            dynamic: on_number
            return: on_number()
    ---
    Pair:
        int: left 4
        int: right 5
        return: int
        accept:
            throws: NoAction
            dynamic: on_pair
            return: on_pair()

Actions:
    return: int
    on_number:
        dynamic: value
        return: value
    on_pair:
        dynamic: left right
        return: left + right
    demo:
        int: result 0
        result := Nodes\Number\accept()
        result += Nodes\Pair\accept()
        catch:
            NoAction:
                result := -1
        ---
        return: result
```
**Call:** `Actions\demo()`. **Expected result: 12.**

`Actions` directly contains `on_number`, `on_pair`, and `demo`. The method names are available in the caller's root namespace; creating extra reference variables for them is unnecessary.

`Number\accept` declares `dynamic: on_number` in CODE and selects the unmarked `Actions\on_number` supplied by its caller context. That action declares `dynamic: value` in CODE, obtains a computed-type local from `accept`, and returns 3. `Pair\accept` and its action do the same for `on_pair`, `left = 4` and `right = 5`, returning 9. These own local declarations are read only and do not add formal inputs to the nullary callbacks. The driver adds the results to obtain 12.

Fallback actions remain in `Nodes`, below caller-context selection in priority. Removing `Actions\on_pair` makes the lexical fallback raise `NoAction`; the driver's handler sets the result to −1.

The inner `---` keeps `Number` and `Pair` inside `Nodes`. Both fallback behavior and two-stage choice remain: node kind selects an action name, and context selects its implementation. The example visits two nodes rather than implementing general tree traversal.

[Eight-language comparison: 09_visitor_comparison.md](09_visitor_comparison.md).

## Expected distinguishing checks

These are expected behaviors for checking an implementation, not a report of LMX execution.

| Case | Expected behavior |
|---|---|
| Nine main entry calls | 12, 25, 32, 5, 11, 63, 4, 35, 12 |
| Repeat Iterator | Returns 12 again after resetting position and creating local total |
| Pass the iteration form | No element is obtained until `iteration()` executes it |
| Strategy: `apply(5)` | Uses the ready `twice` default |
| Strategy: change `selected` | Explicitly supplying `thrice` changes the result to 15 |
| Retain both Factory products | Readers return 10 and 20; the prototype contains 20 |
| Bypass Adapter with the same argument order | Legacy calculation returns −5 |
| Two Observer events | Four handler calls; `last = 8`, `total = 11` |
| Decorator input 10 | Delegated results are 20, 21, then 63 |
| Command's two invocations | One original local place changes 0 → 2 → 4 |
| Repeat Command demo | A new local counter produces 4 again |
| Replace Template Method's finishing step | Sequence is unchanged; results are 10 and 25 |
| Remove `Actions\on_pair` | Visitor fallback raises `NoAction`; result is −1 |
| Unmarked receiving declaration | Caller fields do not replace its ordinary lexical source or fill an omitted input |

## Complete source-length comparison

[Excel](LMX_Comparison_2026-11-20.xlsx) · [PDF](LMX_Comparison_2026-11-20.pdf)

The metric is **non-whitespace characters**, calculated as `sum(not ch.isspace() for ch in code)`. Each measured program includes declarations, imports, necessary language wrappers, and its demonstration method. The separate external entry call, printing, test harness, Markdown, and runtime implementation are excluded. Whitespace is omitted only from the measurement, not from the usable source.

The following figures come from all 72 programs in the nine companion files. The LMX blocks above are identical to their measured counterparts. The ratio row divides each language's combined total by 2097; a value above 1 means a longer combined listing.

| Pattern | LMX | Python | Java | C++ | C# | TypeScript | Go | Rust |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Iterator | 287 | 363 | 524 | 375 | 389 | 413 | 391 | 424 |
| Strategy | 207 | 204 | 428 | 304 | 360 | 345 | 318 | 305 |
| Factory | 324 | 328 | 411 | 297 | 395 | 394 | 390 | 364 |
| Adapter | 161 | 160 | 203 | 165 | 209 | 217 | 179 | 165 |
| Observer | 232 | 425 | 565 | 469 | 552 | 543 | 468 | 662 |
| Decorator | 138 | 140 | 197 | 153 | 203 | 213 | 176 | 151 |
| Command | 204 | 185 | 317 | 252 | 250 | 210 | 214 | 281 |
| Template Method | 247 | 305 | 543 | 376 | 458 | 478 | 397 | 381 |
| Visitor | 463 | 482 | 717 | 627 | 597 | 619 | 716 | 713 |
| **Total** | **2263** | **2592** | **3905** | **3018** | **3413** | **3432** | **3249** | **3446** |
| **Total / LMX** | 1.000× | 1.145× | 1.726× | 1.334× | 1.508× | 1.517× | 1.436× | 1.523× |

These numbers describe the displayed programs. Names are not normalized, Python omits optional annotations, and identical static guarantees are not claimed. The examples compare concrete scenarios: two Observer subscriptions, a fixed Decorator chain, two Visitor visits, and one numeric field in Factory products.

Command's other versions use local callbacks or a local receiver; LMX explicitly supplies a state reference. All versions preserve the same sequence of state changes. The shortened Adapter and Decorator omit their unused callable indirection in every language. Factory inlines the once-used second result in every language.

Foreign-language execution and static-review details are recorded in the individual comparisons. Source counting does not establish LMX execution or runtime performance.

## Sources and agreement

- [Binding and structural calls](../LMX_semantics.en.md#structural-call): actual parent DATA, ordinary references, defaults, receiver-side `dynamic`, and ordinary own/caller places.
- [Supplied declarations](../LMX_semantics.en.md#declaration-arguments) and [import](../LMX_semantics.en.md#import-receiver): the declaration/body behavior of `iterate` and root const imports.
- [Blank-line block termination](../LMX_grammar.en.md#levels): complete root termination and retained inner `---` boundaries.

The current examples also follow the author's lexical `node` clarification and the instruction to use the Python programs as architectural prototypes. Each section links to its full eight-language comparison. The Russian edition contains the same nine LMX programs, entry calls, expected results, and comparison figures.

[S]: ../LMX_semantics.en.md#merge-two-forms
