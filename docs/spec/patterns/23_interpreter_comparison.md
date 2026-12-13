# 23. Interpreter: LMX и семь других языков

Интерпретатор задаёт смысл выражения и позволяет вычислять его с разными данными.

## Как получается результат

Операция `add` складывает левое и правое значения. Выражение `(n add 3) add n` при `n = 2` даёт 7, а при `n = 5` даёт 13. Пример возвращает сумму этих результатов.

Вызов `operands\example\demo()` возвращает **20**.

## 1. LMX

<!-- counted-code: LMX -->
```lmx
operands:
    copy: sys\OPERANDS_TEMPLATE
    return: int
    add:
        return: \left + \right
    example:
        int: n
        return: int
        calculate:
            return: (n add 3) add n
        demo:
            return: calculate(2) + calculate(5)
```

### Какие данные получает операция

Первый вход `lmx` получает общий тип операции. `operatorPriority` разделяет левую и правую стороны, по одному аргументу с каждой стороны. Способ применения определяется присутствующими сторонами и `required`. Явный `depth` передают последним по имени.

<!-- uncounted-code: kernel-reference -->
```lmx
sys:
    OPERANDS_TEMPLATE:
        lmx: T
        @: left
        operatorPriority: "+"
        @: right
        required: left right
```

## 2. Python

Вызов `demo()`.

```python
def number(value):
    return lambda x: value

def variable():
    return lambda x: x

def add(left, right):
    return lambda x: left(x) + right(x)

def demo():
    v = variable()
    tree = add(add(v, number(3)), v)
    return tree(2) + tree(5)
```

## 3. Java

Вызов `Example.demo()`.

```java
interface Expr {
    int eval(int x);
}

record Number(int value) implements Expr {
    public int eval(int x) { return value; }
}

record Variable() implements Expr {
    public int eval(int x) { return x; }
}

record Add(Expr left, Expr right) implements Expr {
    public int eval(int x) { return left.eval(x) + right.eval(x); }
}

class Example {
    static int demo() {
        Expr variable = new Variable();
        Expr tree = new Add(new Add(variable, new Number(3)), variable);
        return tree.eval(2) + tree.eval(5);
    }
}
```

## 4. C++

Вызов `demo()`.

```cpp
#include <functional>

using Expr = std::function<int(int)>;

Expr number(int value) {
    return [value](int) { return value; };
}

Expr variable() {
    return [](int x) { return x; };
}

Expr add(Expr left, Expr right) {
    return [left, right](int x) { return left(x) + right(x); };
}

int demo() {
    auto v = variable();
    auto tree = add(add(v, number(3)), v);
    return tree(2) + tree(5);
}
```

## 5. C#

Вызов `Example.Demo()`.

```csharp
interface IExpr {
    int Eval(int x);
}

record Number(int Value) : IExpr {
    public int Eval(int x) => Value;
}

record Variable : IExpr {
    public int Eval(int x) => x;
}

record Add(IExpr Left, IExpr Right) : IExpr {
    public int Eval(int x) => Left.Eval(x) + Right.Eval(x);
}

static class Example {
    public static int Demo() {
        IExpr variable = new Variable();
        IExpr tree = new Add(new Add(variable, new Number(3)), variable);
        return tree.Eval(2) + tree.Eval(5);
    }
}
```

## 6. TypeScript

Вызов `demo()`.

```typescript
type Expr = { eval(x: number): number };

function number(value: number): Expr {
    return { eval: () => value };
}

function variable(): Expr {
    return { eval: x => x };
}

function add(left: Expr, right: Expr): Expr {
    return { eval: x => left.eval(x) + right.eval(x) };
}

function demo(): number {
    const v = variable();
    const tree = add(add(v, number(3)), v);
    return tree.eval(2) + tree.eval(5);
}
```

## 7. Go

Вызов `demo()`.

```go
package main

type Expr func(int) int

func number(value int) Expr {
    return func(int) int { return value }
}

func variable() Expr {
    return func(x int) int { return x }
}

func add(left, right Expr) Expr {
    return func(x int) int { return left(x) + right(x) }
}

func demo() int {
    v := variable()
    tree := add(add(v, number(3)), v)
    return tree(2) + tree(5)
}
```

## 8. Rust

Вызов `demo()`.

```rust
enum Expr {
    Number(i32),
    Variable,
    Add(Box<Expr>, Box<Expr>),
}

impl Expr {
    fn eval(&self, x: i32) -> i32 {
        match self {
            Self::Number(value) => *value,
            Self::Variable => x,
            Self::Add(left, right) => left.eval(x) + right.eval(x),
        }
    }
}

pub fn demo() -> i32 {
    use Expr::*;
    let tree = Add(
        Box::new(Add(Box::new(Variable), Box::new(Number(3)))),
        Box::new(Variable),
    );
    tree.eval(2) + tree.eval(5)
}
```

## Что показывает пример

Оба раза менялось только значение переменной. Смысл `add` определён один раз, поэтому одинаковые части выражения вычисляются по одному правилу.

## Подсчёт исходников

Сравним восемь решений одной задачи. В последнем столбце число непробельных символов поделено на длину примера LMX без пробелов и переносов строк. Значение 2 означает, что исходник вдвое длиннее. [Методика подсчёта](COMPARISON_METHODOLOGY.ru.md).

| Язык | Непробельных символов | Всего символов | Строк | К размеру LMX |
|---|---:|---:|---:|---:|
| LMX | 156 | 263 | 12 | 1.00× |
| Python | 185 | 247 | 13 | 1.19× |
| Java | 406 | 540 | 23 | 2.60× |
| C++ | 312 | 404 | 21 | 2.00× |
| C# | 379 | 509 | 23 | 2.43× |
| TypeScript | 324 | 421 | 19 | 2.08× |
| Go | 286 | 381 | 21 | 1.83× |
| Rust | 340 | 502 | 24 | 2.18× |

Общая таблица этой пятёрки доступна в [Excel](LMX_Comparison_19-23.xlsx) и [PDF](LMX_Comparison_19-23.pdf).

## Источники

[Вызовы методов](../LMX_semantics.ru.md#structural-call) · [Связывание и ссылки](../LMX_semantics.ru.md#binding-places) · [Границы блоков](../LMX_grammar.ru.md#levels)

- [GoF — Interpreter, intent, grammar, participants and sample code (MIT-hosted text)](https://people.csail.mit.edu/addy/pattern/pat5c.htm)
