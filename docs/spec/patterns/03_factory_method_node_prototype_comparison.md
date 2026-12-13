# 03. Factory: LMX и семь других языков

Фабричный метод отделяет создание объекта от работы с ним.

## Как получается результат

Методы `small` и `large` задают значение 10 или 20 и собирают из полей `Product` самостоятельный объект. Метод `execute` читает значение полученного объекта и прибавляет единицу. Сумма двух ответов равна 11 + 21.

Вызов `add1\demo()` возвращает **32**.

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

Вызов `demo()`.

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

Вызов `Example.demo()`.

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

Вызов `demo()`.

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

Вызов `Example.Demo()`.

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

Вызов `demo()`.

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

Вызов `demo()`.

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

Вызов `demo()`.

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

## Что показывает пример

В `merge` поля копируются, а скобки собирают их в один результат. Поэтому второй вызов фабрики сохраняет значение первого продукта. Оба продукта можно передать одному и тому же потребителю.

## Подсчёт исходников

Сравним восемь решений одной задачи. В последнем столбце число непробельных символов поделено на длину примера LMX без пробелов и переносов строк. Значение 2 означает, что исходник вдвое длиннее. [Методика подсчёта](COMPARISON_METHODOLOGY.ru.md).

| Язык | Непробельных символов | Всего символов | Строк | К размеру LMX |
|---|---:|---:|---:|---:|
| LMX | 324 | 516 | 23 | 1.00× |
| Python | 328 | 461 | 24 | 1.01× |
| Java | 411 | 701 | 35 | 1.27× |
| C++ | 297 | 443 | 27 | 0.92× |
| C# | 395 | 640 | 29 | 1.22× |
| TypeScript | 394 | 546 | 27 | 1.22× |
| Go | 390 | 503 | 29 | 1.20× |
| Rust | 364 | 526 | 30 | 1.12× |

## Источники

[Вызовы методов](../LMX_semantics.ru.md#structural-call) · [Связывание и ссылки](../LMX_semantics.ru.md#binding-places) · [Границы блоков](../LMX_grammar.ru.md#levels)

[Как собрать поля в один объект](../LMX_semantics.ru.md#merge-two-forms)

- [документации Python `copy`](https://docs.python.org/3/library/copy.html)
- [документации Microsoft](https://learn.microsoft.com/en-us/dotnet/api/system.object.memberwiseclone)
- [ECMAScript: `Object.assign`](https://tc39.es/ecma262/multipage/fundamental-objects.html#sec-object.assign)
- [документацию Rust](https://doc.rust-lang.org/std/clone/trait.Clone.html)
- [Refactoring.Guru — Factory Method in Python](https://refactoring.guru/design-patterns/factory-method/python/example)
- [Refactoring.Guru — Prototype in Python](https://refactoring.guru/design-patterns/prototype/python/example)
