# 01. Iterator: LMX и семь других языков

Итератор выдаёт элементы по одному и сам помнит, где остановился.

## Как получается результат

`numbers\next` увеличивает поле `position` и возвращает 1, 2 и 3. Цикл `cycles\iterate` передаёт каждое число в тело, где оно удваивается и прибавляется к сумме. Получаем 2 + 4 + 6.

Вызов `numbers\demo()` возвращает **12**.

## 1. LMX

```lmx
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
```

`\position` обозначает поле, которое сохраняется между вызовами `next`. Перед обходом `demo` обнуляет позицию. Обработчик `Stop` завершит цикл и в том случае, если об окончании сообщит тело цикла.

Если убрать удвоение и оставить одно присваивание, для суммы 1 + 2 + 3 пишут `[total := total + item]`. Квадратные скобки передают одну структуру на место `body`. Без них обычный метод `cycles\iterate` искал бы вход с именем `total`. Круглые скобки этого не меняют. Управляющий ресивер ядра `each` сам разбирает чистый граф и исполняет `total := total + item` как тело цикла.

## 2. Python

Вызов `demo()`.

```python
class Numbers:
    def __init__(self):
        self.position = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.position >= 3:
            raise StopIteration
        self.position += 1
        return self.position


def iterate(iteration, body):
    while True:
        try:
            body(next(iteration))
        except StopIteration:
            return


def demo():
    numbers = Numbers()
    total = 0

    def body(item):
        nonlocal total
        item *= 2
        total += item

    iterate(numbers, body)
    return total
```

## 3. Java

Вызов `Example.demo()`.

```java
import java.util.NoSuchElementException;
import java.util.function.IntConsumer;
import java.util.function.IntSupplier;

class Example {
    static class Numbers {
        int position;

        int next() {
            if (position >= 3) {
                throw new NoSuchElementException();
            }
            return ++position;
        }
    }

    static void iterate(IntSupplier iteration, IntConsumer body) {
        while (true) {
            try {
                body.accept(iteration.getAsInt());
            } catch (NoSuchElementException stop) {
                return;
            }
        }
    }

    public static int demo() {
        Numbers numbers = new Numbers();
        int[] total = {0};
        iterate(numbers::next, item -> {
            item *= 2;
            total[0] += item;
        });
        return total[0];
    }
}
```

## 4. C++

Вызов `demo()`.

```cpp
#include <functional>

struct Stop {};

struct Numbers {
    int position = 0;

    int next() {
        if (position >= 3) {
            throw Stop{};
        }
        return ++position;
    }
};

void iterate(std::function<int()> iteration, std::function<void(int)> body) {
    while (true) {
        try {
            body(iteration());
        } catch (const Stop&) {
            return;
        }
    }
}

int demo() {
    Numbers numbers;
    int total = 0;
    iterate([&] { return numbers.next(); }, [&](int item) {
        item *= 2;
        total += item;
    });
    return total;
}
```

## 5. C#

Вызов `Example.Demo()`.

```csharp
using System;

static class Example {
    sealed class Stop : Exception {}

    sealed class Numbers {
        int position;

        public int Next() {
            if (position >= 3) {
                throw new Stop();
            }
            return ++position;
        }
    }

    static void Iterate(Func<int> iteration, Action<int> body) {
        while (true) {
            try {
                body(iteration());
            } catch (Stop) {
                return;
            }
        }
    }

    public static int Demo() {
        var numbers = new Numbers();
        int total = 0;
        Iterate(numbers.Next, item => {
            item *= 2;
            total += item;
        });
        return total;
    }
}
```

## 6. TypeScript

Вызов `demo()`.

```typescript
class Stop extends Error {}

class Numbers {
    position = 0;

    next(): number {
        if (this.position >= 3) {
            throw new Stop();
        }
        return ++this.position;
    }
}

function iterate(iteration: () => number, body: (item: number) => void): void {
    while (true) {
        try {
            body(iteration());
        } catch (error) {
            if (error instanceof Stop) {
                return;
            }
            throw error;
        }
    }
}

function demo(): number {
    const numbers = new Numbers();
    let total = 0;
    iterate(() => numbers.next(), item => {
        item *= 2;
        total += item;
    });
    return total;
}
```

## 7. Go

Вызов `demo()`.

```go
package main

type Numbers struct {
    position int
}

func (numbers *Numbers) next() (int, bool) {
    if numbers.position >= 3 {
        return 0, false
    }
    numbers.position++
    return numbers.position, true
}

func iterate(iteration func() (int, bool), body func(int) bool) {
    for {
        item, ok := iteration()
        if !ok || !body(item) {
            return
        }
    }
}

func demo() int {
    numbers := Numbers{}
    total := 0
    iterate(numbers.next, func(item int) bool {
        item *= 2
        total += item
        return true
    })
    return total
}
```

## 8. Rust

Вызов `demo()`.

```rust
struct Numbers {
    position: i32,
}

impl Numbers {
    fn next(&mut self) -> Option<i32> {
        if self.position >= 3 {
            return None;
        }
        self.position += 1;
        Some(self.position)
    }
}

fn iterate(mut iteration: impl FnMut() -> Option<i32>,
           mut body: impl FnMut(i32) -> Option<()>) {
    while let Some(item) = iteration() {
        if body(item).is_none() {
            return;
        }
    }
}

pub fn demo() -> i32 {
    let mut numbers = Numbers { position: 0 };
    let mut total = 0;
    iterate(|| numbers.next(), |mut item| {
        item *= 2;
        total += item;
        Some(())
    });
    total
}
```

## Что показывает пример

Следующий вызов `next` сообщает об окончании через `Stop`. Так источник определяет длину последовательности, а тело цикла отвечает за обработку одного элемента.

## Подсчёт исходников

Сравним восемь решений одной задачи. В последнем столбце число непробельных символов поделено на длину примера LMX без пробелов и переносов строк. Значение 2 означает, что исходник вдвое длиннее. [Методика подсчёта](COMPARISON_METHODOLOGY.ru.md).

| Язык | Непробельных символов | Всего символов | Строк | К размеру LMX |
|---|---:|---:|---:|---:|
| LMX | 269 | 538 | 27 | 1.00× |
| Python | 363 | 579 | 33 | 1.35× |
| Java | 524 | 858 | 36 | 1.95× |
| C++ | 375 | 595 | 34 | 1.39× |
| C# | 389 | 731 | 36 | 1.45× |
| TypeScript | 413 | 687 | 35 | 1.54× |
| Go | 391 | 592 | 33 | 1.45× |
| Rust | 424 | 665 | 33 | 1.58× |

## Источники

[Вызовы методов](../LMX_semantics.ru.md#structural-call) · [Связывание и ссылки](../LMX_semantics.ru.md#binding-places) · [Границы блоков](../LMX_grammar.ru.md#levels)

- [Refactoring.Guru — Iterator in Python: Conceptual Example](https://refactoring.guru/design-patterns/iterator/python/example)
