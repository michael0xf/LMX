# 09. Visitor: LMX и семь других языков

Посетитель собирает в одном месте действия для элементов разного вида.

## Как получается результат

Число вызывает `on_number` и передаёт значение 3. Пара вызывает `on_pair` для значений 4 и 5. Объявление `context` разрешает найти по имени нужное действие и данные в контексте вызова. Действия из `Actions` дают 3 и 9.

Вызов `Actions\demo()` возвращает **12**.

## 1. LMX

```lmx
Nodes:
    return: int
    on_number:
        throws: NoAction
        throw: NoAction()
    on_pair: copy(@on_number)
    Number:
        int: value := 3
        return: int
        accept:
            throws: NoAction
            context: lmx: on_number
            return: on_number()
    ---
    Pair:
        int: left := 4, right := 5
        return: int
        accept:
            throws: NoAction
            context: lmx: on_pair
            return: on_pair()

Actions:
    return: int
    on_number:
        context: int: value
        return: value
    on_pair:
        context: int: left right
        return: left + right
    demo:
        int: result := 0
        result := Nodes\Number\accept()
        result += Nodes\Pair\accept()
        catch:
            NoAction:
                result := -1
        ---
        return: result
```

## 2. Python

Вызов `demo()`.

```python
class NoAction(Exception):
    pass

class Actions:
    def on_number(self, n):
        raise NoAction()

    def on_pair(self, a, b):
        raise NoAction()

class NumberNode:
    value = 3

    def accept(self, actions):
        return actions.on_number(self.value)

class PairNode:
    left = 4
    right = 5

    def accept(self, actions):
        return actions.on_pair(self.left, self.right)

def demo():
    actions = Actions()
    actions.on_number = lambda n: n
    actions.on_pair = lambda a, b: a + b
    try:
        result = NumberNode().accept(actions)
        result += PairNode().accept(actions)
    except NoAction:
        result = -1
    return result
```

## 3. Java

Вызов `Example.demo()`.

```java
import java.util.function.IntUnaryOperator;
import java.util.function.IntBinaryOperator;

class Example {
    static class NoAction extends RuntimeException {}

    static class Actions {
        IntUnaryOperator onNumber = n -> { throw new NoAction(); };
        IntBinaryOperator onPair = (a, b) -> { throw new NoAction(); };
    }

    static class NumberNode {
        int value = 3;

        int accept(Actions actions) {
            return actions.onNumber.applyAsInt(value);
        }
    }

    static class PairNode {
        int left = 4;
        int right = 5;

        int accept(Actions actions) {
            return actions.onPair.applyAsInt(left, right);
        }
    }

    public static int demo() {
        Actions actions = new Actions();
        actions.onNumber = n -> n;
        actions.onPair = (a, b) -> a + b;
        int result;
        try {
            result = new NumberNode().accept(actions);
            result += new PairNode().accept(actions);
        } catch (NoAction error) {
            result = -1;
        }
        return result;
    }
}
```

## 4. C++

Вызов `demo()`.

```cpp
#include <functional>

struct NoAction {};

struct Actions {
    std::function<int(int)> onNumber = [](int) -> int {
        throw NoAction{};
    };
    std::function<int(int, int)> onPair = [](int, int) -> int {
        throw NoAction{};
    };
};

struct NumberNode {
    int value = 3;

    int accept(const Actions& actions) const {
        return actions.onNumber(value);
    }
};

struct PairNode {
    int left = 4;
    int right = 5;

    int accept(const Actions& actions) const {
        return actions.onPair(left, right);
    }
};

int demo() {
    Actions actions;
    actions.onNumber = [](int n) { return n; };
    actions.onPair = [](int a, int b) { return a + b; };
    int result;
    try {
        result = NumberNode{}.accept(actions);
        result += PairNode{}.accept(actions);
    } catch (const NoAction&) {
        result = -1;
    }
    return result;
}
```

## 5. C#

Вызов `Example.Demo()`.

```csharp
using System;

static class Example {
    class NoAction : Exception {}

    class Actions {
        public Func<int, int> OnNumber = n => throw new NoAction();
        public Func<int, int, int> OnPair = (a, b) => throw new NoAction();
    }

    class NumberNode {
        int value = 3;

        public int Accept(Actions actions) {
            return actions.OnNumber(value);
        }
    }

    class PairNode {
        int left = 4;
        int right = 5;

        public int Accept(Actions actions) {
            return actions.OnPair(left, right);
        }
    }

    public static int Demo() {
        var actions = new Actions();
        actions.OnNumber = n => n;
        actions.OnPair = (a, b) => a + b;
        int result;
        try {
            result = new NumberNode().Accept(actions);
            result += new PairNode().Accept(actions);
        } catch (NoAction) {
            result = -1;
        }
        return result;
    }
}
```

## 6. TypeScript

Вызов `demo()`.

```typescript
class NoAction extends Error {}

type Actions = {
    onNumber?: (n: number) => number;
    onPair?: (a: number, b: number) => number;
};

class NumberNode {
    value = 3;

    accept(actions: Actions): number {
        if (!actions.onNumber) throw new NoAction();
        return actions.onNumber(this.value);
    }
}

class PairNode {
    left = 4;
    right = 5;

    accept(actions: Actions): number {
        if (!actions.onPair) throw new NoAction();
        return actions.onPair(this.left, this.right);
    }
}

function demo(): number {
    const actions: Actions = {
        onNumber: n => n,
        onPair: (a, b) => a + b
    };
    try {
        let result = new NumberNode().accept(actions);
        result += new PairNode().accept(actions);
        return result;
    } catch (error) {
        if (error instanceof NoAction) return -1;
        throw error;
    }
}
```

## 7. Go

Вызов `demo()`.

```go
package main

import "errors"

var noAction = errors.New("NoAction")

type Actions struct {
    onNumber func(int) int
    onPair func(int, int) int
}

type NumberNode struct {
    value int
}

func (node NumberNode) accept(actions Actions) (int, error) {
    if actions.onNumber == nil {
        return 0, noAction
    }
    return actions.onNumber(node.value), nil
}

type PairNode struct {
    left int
    right int
}

func (node PairNode) accept(actions Actions) (int, error) {
    if actions.onPair == nil {
        return 0, noAction
    }
    return actions.onPair(node.left, node.right), nil
}

func demo() int {
    actions := Actions{
        onNumber: func(n int) int { return n },
        onPair: func(a, b int) int { return a + b },
    }
    first, err := (NumberNode{value: 3}).accept(actions)
    if err != nil {
        return -1
    }
    second, err := (PairNode{left: 4, right: 5}).accept(actions)
    if err != nil {
        return -1
    }
    return first + second
}
```

## 8. Rust

Вызов `demo()`.

```rust
struct NoAction;

#[derive(Default)]
struct Actions {
    on_number: Option<fn(i32) -> i32>,
    on_pair: Option<fn(i32, i32) -> i32>,
}

struct NumberNode {
    value: i32,
}

impl NumberNode {
    fn accept(&self, actions: &Actions) -> Result<i32, NoAction> {
        let action = actions.on_number.ok_or(NoAction)?;
        Ok(action(self.value))
    }
}

struct PairNode {
    left: i32,
    right: i32,
}

impl PairNode {
    fn accept(&self, actions: &Actions) -> Result<i32, NoAction> {
        let action = actions.on_pair.ok_or(NoAction)?;
        Ok(action(self.left, self.right))
    }
}

pub fn demo() -> i32 {
    let actions = Actions {
        on_number: Some(|n| n),
        on_pair: Some(|a, b| a + b),
    };
    let result = (|| {
        let first = NumberNode { value: 3 }.accept(&actions)?;
        let second = PairNode { left: 4, right: 5 }.accept(&actions)?;
        Ok::<i32, NoAction>(first + second)
    })();
    result.unwrap_or(-1)
}
```

## Что показывает пример

Элемент выбирает подходящее действие, а посетитель задаёт вычисление. Если обработчика нет, запасной метод сообщает `NoAction`, и пример возвращает −1 вместо суммы.

## Подсчёт исходников

Сравним восемь решений одной задачи. В последнем столбце число непробельных символов поделено на длину примера LMX без пробелов и переносов строк. Значение 2 означает, что исходник вдвое длиннее. [Методика подсчёта](COMPARISON_METHODOLOGY.ru.md).

| Язык | Непробельных символов | Всего символов | Строк | К размеру LMX |
|---|---:|---:|---:|---:|
| LMX | 484 | 850 | 39 | 1.00× |
| Python | 482 | 673 | 33 | 1.00× |
| Java | 717 | 1080 | 42 | 1.48× |
| C++ | 627 | 883 | 43 | 1.30× |
| C# | 597 | 957 | 41 | 1.23× |
| TypeScript | 619 | 881 | 40 | 1.28× |
| Go | 716 | 991 | 49 | 1.48× |
| Rust | 713 | 965 | 43 | 1.47× |

## Источники

[Вызовы методов](../LMX_semantics.ru.md#structural-call) · [Связывание и ссылки](../LMX_semantics.ru.md#binding-places) · [Границы блоков](../LMX_grammar.ru.md#levels)

- [Refactoring.Guru — Visitor](https://refactoring.guru/design-patterns/visitor)
- [Refactoring.Guru — Visitor in Go, conceptual example](https://refactoring.guru/design-patterns/visitor/go/example)
