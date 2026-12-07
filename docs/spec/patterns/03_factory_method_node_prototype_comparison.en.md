# 03. Factory: LMX and seven other languages

November 21, 2026 · Aligned with the documentation in docs

## Task and scope

The author's Product/create and the add1 consumer are preserved. The demonstration method is placed beside execute in add1; a separate Demo is unnecessary.

**Expected result: 32.**

These are factory methods that copy a prototype. The comparison covers the independence of one numeric field and the ability to call read on the product. The general graph semantics of copy are not equated with shallow copying of arbitrary nested objects in other languages.

## LMX architecture

Like Python's Product, the original structure contains payload, read, and factory methods that first write a value and then return a copy. execute and demo are grouped in add1. The first result is retained, while the second participates in the sum immediately.

The structure provides the shared DATA of related methods. A method accesses the fields it needs; the remaining fields do not require a separate wrapper for demo. An ordinary reference `@: name method` retains method without calling it; `name(...)` calls the selected Structure. The program still uses the types of declared fields and the rules of specific calls. [Binding and references](../LMX_semantics.en.md#binding-places)

A blank line closes the root syntactic block. An internal `---` is retained where the enclosing structure must continue. `node\` selects a lexical relationship, rather than a traversal to parent. [Block boundaries](../LMX_grammar.en.md#levels)

## Source measurements

The main metric is the **number of non-whitespace characters**: `sum(not ch.isspace() for ch in code)`. Whitespace is excluded only from the measurement; the source retains its required formatting. The total size and number of physical lines are also provided. Normalization: LF, no leading or trailing blank lines, and one LF after the final line.

The entire displayed listing is counted: declarations, imports, required language wrappers, methods, and the demonstration. The external invocation, main, printing, test harness, Markdown, and runtime/standard-library implementation are excluded. Names are not normalized. Python omits optional annotations; equivalent static guarantees are not claimed. The table measures these programs, rather than a theoretical minimum for each language.

| Language | Non-whitespace characters | Total characters | Lines | Relative to LMX size |
|---|---:|---:|---:|---:|
| LMX | 313 | 503 | 23 | 1.00× |
| Python | 328 | 461 | 24 | 1.05× |
| Java | 411 | 701 | 35 | 1.31× |
| C++ | 297 | 443 | 27 | 0.95× |
| C# | 395 | 640 | 29 | 1.26× |
| TypeScript | 394 | 546 | 27 | 1.26× |
| Go | 390 | 503 | 29 | 1.25× |
| Rust | 364 | 526 | 30 | 1.16× |

A ratio greater than 1 means a longer listing by non-whitespace character count.

## 1. LMX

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
External invocation: `add1\demo()`. It is excluded from the measurement.

Product\payload selects the prepared field of the Product prototype, initially 0. Each method writes 10 or 20, then `merge(@Product, ())` copies the source. The explicit group `(merge(@Product, ()))` collects the field stream into one returned product, keeping the products independent. The original receiver form remains in the graph; the result is received through the namespace. [Copying and field streams](../LMX_semantics.en.md#composition) The consumer's product field explicitly receives the created product. demo need not access every field of its DATA. import: Product exposes create, while execute is already visible in its own DATA.

small returns a product with payload = 10, and large one with payload = 20; the consumer returns 11 and 21. If both products are retained, the later large does not change the first product's value. After the sequence, the original prototype contains 20.

## 2. Python

```python
from copy import copy

class Product:
    def __init__(self):
        self.payload = 0

    def read(self):
        return self.payload

    def small(self):
        self.payload = 10
        return copy(self)

    def large(self):
        self.payload = 20
        return copy(self)

def execute(product):
    return product.read() + 1

def demo():
    prototype = Product()
    first = execute(prototype.small())
    return first + execute(prototype.large())
```
External invocation: `demo()`. It is excluded from the measurement.

## 3. Java

```java
class Example {
    static class Product {
        int payload;

        Product() {}

        Product(Product other) {
            payload = other.payload;
        }

        int read() {
            return payload;
        }

        Product small() {
            payload = 10;
            return new Product(this);
        }

        Product large() {
            payload = 20;
            return new Product(this);
        }
    }

    static int execute(Product product) {
        return product.read() + 1;
    }

    public static int demo() {
        Product prototype = new Product();
        int first = execute(prototype.small());
        return first + execute(prototype.large());
    }
}
```
External invocation: `Example.demo()`. It is excluded from the measurement.

## 4. C++

```cpp
struct Product {
    int payload = 0;

    int read() const {
        return payload;
    }

    Product small() {
        payload = 10;
        return *this;
    }

    Product large() {
        payload = 20;
        return *this;
    }
};

int execute(const Product& product) {
    return product.read() + 1;
}

int demo() {
    Product prototype;
    int first = execute(prototype.small());
    return first + execute(prototype.large());
}
```
External invocation: `demo()`. It is excluded from the measurement.

## 5. C#

```csharp
static class Example {
    sealed class Product {
        int payload;

        public int Read() {
            return payload;
        }

        public Product Small() {
            payload = 10;
            return (Product)MemberwiseClone();
        }

        public Product Large() {
            payload = 20;
            return (Product)MemberwiseClone();
        }
    }

    static int Execute(Product product) {
        return product.Read() + 1;
    }

    public static int Demo() {
        var prototype = new Product();
        int first = Execute(prototype.Small());
        return first + Execute(prototype.Large());
    }
}
```
External invocation: `Example.Demo()`. It is excluded from the measurement.

## 6. TypeScript

```typescript
class Product {
    payload = 0;

    read(): number {
        return this.payload;
    }

    small(): Product {
        this.payload = 10;
        return Object.assign(new Product(), this);
    }

    large(): Product {
        this.payload = 20;
        return Object.assign(new Product(), this);
    }
}

function execute(product: Product): number {
    return product.read() + 1;
}

function demo(): number {
    const prototype = new Product();
    const first = execute(prototype.small());
    return first + execute(prototype.large());
}
```
External invocation: `demo()`. It is excluded from the measurement.

## 7. Go

```go
package main

type Product struct {
    payload int
}

func (product Product) read() int {
    return product.payload
}

func (product *Product) small() Product {
    product.payload = 10
    return *product
}

func (product *Product) large() Product {
    product.payload = 20
    return *product
}

func execute(product Product) int {
    return product.read() + 1
}

func demo() int {
    prototype := Product{}
    first := execute(prototype.small())
    return first + execute(prototype.large())
}
```
External invocation: `demo()`. It is excluded from the measurement.

## 8. Rust

```rust
#[derive(Clone)]
struct Product {
    payload: i32,
}

impl Product {
    fn read(&self) -> i32 {
        self.payload
    }

    fn small(&mut self) -> Self {
        self.payload = 10;
        self.clone()
    }

    fn large(&mut self) -> Self {
        self.payload = 20;
        self.clone()
    }
}

fn execute(product: Product) -> i32 {
    product.read() + 1
}

pub fn demo() -> i32 {
    let mut prototype = Product { payload: 0 };
    let first = execute(prototype.small());
    first + execute(prototype.large())
}
```
External invocation: `demo()`. It is excluded from the measurement.

## Changes in this revision

Both products are created through return: (merge(@Product, ())): merge emits a field stream, and the explicit group collects one returned product. Lexical node and the short demonstration are preserved.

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

- [Python `copy` documentation](https://docs.python.org/3/library/copy.html)
- [Microsoft documentation](https://learn.microsoft.com/en-us/dotnet/api/system.object.memberwiseclone)
- [ECMAScript: `Object.assign`](https://tc39.es/ecma262/multipage/fundamental-objects.html#sec-object.assign)
- [Rust documentation](https://doc.rust-lang.org/std/clone/trait.Clone.html)
- [Refactoring.Guru — Factory Method in Python](https://refactoring.guru/design-patterns/factory-method/python/example)
- [Refactoring.Guru — Prototype in Python](https://refactoring.guru/design-patterns/prototype/python/example)
