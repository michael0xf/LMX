# 09. Visitor: LMX and seven other languages

November 21, 2026 · Aligned with the documentation in docs

## Task and scope

Actions directly contains the on_number/on_pair methods and demo. They form the action context received by the called accept; additional signature descriptions, Demo, and reference copies are unnecessary.

**Expected result: 12.**

Two visits select an action according to the node kind and available context. Both NoAction handlers are preserved. Storing and recursively traversing an arbitrary tree are excluded.

## LMX architecture

The shared rejection body is defined once in on_number; on_pair obtains it through an ordinary copy of fields. accept declares dynamic: on_number or dynamic: on_pair in CODE and receives the handler from the caller's namespace. The handlers likewise declare the value/left/right they read in CODE; the nullary signatures remain unchanged. Actions has no source modifiers.

Python separates Actions from NumberNode and PairNode. In LMX, these correspond to Actions and two nodes in Nodes. The action methods are already available in demo's context; additional reference copies and renaming node fields are unnecessary.

The structure provides the shared DATA of related methods. A method accesses the fields it needs; the remaining fields do not require a separate wrapper for demo. An ordinary reference `@: name method` retains method without calling it; `name(...)` calls the selected Structure. The program still uses the types of declared fields and the rules of specific calls. [Binding and references](../LMX_semantics.en.md#binding-places)

A blank line closes the root syntactic block. An internal `---` is retained where the enclosing structure must continue. `node\` selects a lexical relationship, rather than a traversal to parent. [Block boundaries](../LMX_grammar.en.md#levels)

## Source measurements

The main metric is the **number of non-whitespace characters**: `sum(not ch.isspace() for ch in code)`. Whitespace is excluded only from the measurement; the source retains its required formatting. The total size and number of physical lines are also provided. Normalization: LF, no leading or trailing blank lines, and one LF after the final line.

The entire displayed listing is counted: declarations, imports, required language wrappers, methods, and the demonstration. The external invocation, main, printing, test harness, Markdown, and runtime/standard-library implementation are excluded. Names are not normalized. Python omits optional annotations; equivalent static guarantees are not claimed. The table measures these programs, rather than a theoretical minimum for each language.

| Language | Non-whitespace characters | Total characters | Lines | Relative to LMX size |
|---|---:|---:|---:|---:|
| LMX | 462 | 829 | 40 | 1.00× |
| Python | 482 | 673 | 33 | 1.04× |
| Java | 717 | 1080 | 42 | 1.55× |
| C++ | 627 | 883 | 43 | 1.36× |
| C# | 597 | 957 | 41 | 1.29× |
| TypeScript | 619 | 881 | 40 | 1.34× |
| Go | 716 | 991 | 49 | 1.55× |
| Rust | 713 | 965 | 43 | 1.54× |

A ratio greater than 1 means a longer listing by non-whitespace character count.

## 1. LMX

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
External invocation: `Actions\demo()`. It is excluded from the measurement.

The names on_number and on_pair are available in the namespace of Actions\demo without source modifiers. The receiving dynamic declaration in accept's CODE selects the handler from caller-context; the Nodes fallback remains at lower priority. In the handler's CODE, dynamic: value or dynamic: left right create their own local values with types computed from accept's context. These declarations are not part of the callback's DATA and do not change its nullary signature; no node-context write occurs here. Removing Actions\on_pair selects Nodes\on_pair, which raises NoAction; catch sets -1.

Number passes value = 3 through the current context; Pair passes left = 4 and right = 5. The handlers return 3 and 9. Removing Actions.on_pair selects Nodes.on_pair, raises NoAction, and makes demo return −1.

## 2. Python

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
External invocation: `demo()`. It is excluded from the measurement.

## 3. Java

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
External invocation: `Example.demo()`. It is excluded from the measurement.

## 4. C++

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
External invocation: `demo()`. It is excluded from the measurement.

## 5. C#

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
External invocation: `Example.Demo()`. It is excluded from the measurement.

## 6. TypeScript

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
External invocation: `demo()`. It is excluded from the measurement.

## 7. Go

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
External invocation: `demo()`. It is excluded from the measurement.

## 8. Rust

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
External invocation: `demo()`. It is excluded from the measurement.

## Changes in this revision

The dynamically selected handlers and lexical fallback with NoAction are preserved. Links to the rules have been moved to docs.

The other seven listings are unchanged from the uploaded archive.

## Verification

LMX was checked against the rules in docs: DATA/CODE roles, arguments, binding, lexical node, and syntactic boundaries. For copy/merge, the result stream and explicit grouping are taken into account. The expected results refer to this model.

The original revision reported execution of Python, Java, C++, and TypeScript and static inspection of C#, Go, and Rust. Their listings are unchanged; this revision claims no new runs. The LMX core was not run here.

The metrics are recalculated directly from the eight main source blocks. The external invocation and test harness are excluded.

## Sources for rules and examples

- [Binding](../LMX_semantics.en.md#binding-places), [structural calls](../LMX_semantics.en.md#structural-call), and the optional standalone [`Name :: DATA` contract](../LMX_semantics.en.md#fn-signature).
- [Supplied declarations](../LMX_semantics.en.md#declaration-arguments) and [importing root const declarations](../LMX_semantics.en.md#import-receiver).
- [A blank line closes a root block](../LMX_grammar.en.md#levels).

Previously used online examples of the pattern's roles are retained as sources. The programs shown are adaptations of a shared scenario, rather than verbatim copies or measurements of those pages' length.

- [Refactoring.Guru — Visitor](https://refactoring.guru/design-patterns/visitor)
- [Refactoring.Guru — Visitor in Go, conceptual example](https://refactoring.guru/design-patterns/visitor/go/example)
