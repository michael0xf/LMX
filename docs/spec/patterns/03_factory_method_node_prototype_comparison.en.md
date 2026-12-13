# 03. Factory: LMX and seven other languages

A factory method separates constructing an object from using it.

## How the example works

`small` and `large` set a value of 10 or 20 and build a separate object from the fields of `Product`. The consumer `execute` reads the value and adds one. The two answers add up to 11 + 21.

The call `add1\demo()` returns **32**.

## 1. LMX

```lmx
Product:
    int: payload := 0
    return: int
    read:
        return: payload
    create:
        return: Product
        small:
            Product\int\payload := 10
            return: (merge(@Product, ()))
        large:
            Product\int\payload := 20
            return: (merge(@Product, ()))

add1:
    @: product := @Product
    return: int
    execute:
        return: product\read() + 1
    demo:
        import: Product
        int: first := execute(create\small())
        return: first + execute(create\large())
```

## 2. Python

Call `demo()`.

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

## 3. Java

Call `Example.demo()`.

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

## 4. C++

Call `demo()`.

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

## 5. C#

Call `Example.Demo()`.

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

## 6. TypeScript

Call `demo()`.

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

## 7. Go

Call `demo()`.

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

## 8. Rust

Call `demo()`.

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

## What the example shows

`merge` copies fields and the parentheses collect them into a single result. This keeps the first product intact when the factory builds the next one. The same consumer can use either.

## Source measurements

Compare the eight solutions to the same task. The last column divides each listing’s non-whitespace character count by the count for LMX. A ratio of 2 means the listing is twice as long. [Counting rules](COMPARISON_METHODOLOGY.en.md).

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

## Sources

[Method calls](../LMX_semantics.en.md#structural-call) · [Binding and references](../LMX_semantics.en.md#binding-places) · [Block boundaries](../LMX_grammar.en.md#levels)

[Collecting fields into a single object](../LMX_semantics.en.md#merge-two-forms)

- [Python `copy` documentation](https://docs.python.org/3/library/copy.html)
- [Microsoft documentation](https://learn.microsoft.com/en-us/dotnet/api/system.object.memberwiseclone)
- [ECMAScript: `Object.assign`](https://tc39.es/ecma262/multipage/fundamental-objects.html#sec-object.assign)
- [Rust documentation](https://doc.rust-lang.org/std/clone/trait.Clone.html)
- [Refactoring.Guru — Factory Method in Python](https://refactoring.guru/design-patterns/factory-method/python/example)
- [Refactoring.Guru — Prototype in Python](https://refactoring.guru/design-patterns/prototype/python/example)
