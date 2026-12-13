# 17. Memento: LMX and seven other languages

A memento stores an object’s state so the object can restore it later.

## How the example works

The editor saves snapshots at 5 and 9, then changes the value to 13. We restore the first and then the second snapshot. To show both readings, we put the first in the tens place and the second in the units place.

The call `Editor\demo()` returns **59**.

## 1. LMX

```lmx
Editor:
    int: value
    int: state := 0
    return: int
    set:
        node\int\state := value
    read:
        return: node\int\state
    history:
        @: snapshot
        return: Editor
        save:
            return: (merge(@Editor, ()))
        restore:
            node\int\state := snapshot\int\state
    ---
    demo:
        set(5)
        @: first := history\save()
        set(9)
        @: second := history\save()
        set(13)
        history\restore(snapshot := first)
        int: low := read()
        history\restore(snapshot := second)
        return: low * 10 + read()
```

## 2. Python

Call `demo()`.

```python
from copy import copy

class Editor:
    def __init__(self):
        self.state = 0

    def set(self, value):
        self.state = value

    def read(self):
        return self.state

    def save(self):
        return copy(self)

    def restore(self, snapshot):
        self.state = snapshot.state

def demo():
    editor = Editor()
    editor.set(5)
    first = editor.save()
    editor.set(9)
    second = editor.save()
    editor.set(13)
    editor.restore(first)
    low = editor.read()
    editor.restore(second)
    return low * 10 + editor.read()
```

## 3. Java

Call `Example.demo()`.

```java
class Example {
    static class Editor {
        int state;

        void set(int value) {
            state = value;
        }

        int read() {
            return state;
        }

        Editor save() {
            Editor snapshot = new Editor();
            snapshot.state = state;
            return snapshot;
        }

        void restore(Editor snapshot) {
            state = snapshot.state;
        }
    }

    public static int demo() {
        Editor editor = new Editor();
        editor.set(5);
        Editor first = editor.save();
        editor.set(9);
        Editor second = editor.save();
        editor.set(13);
        editor.restore(first);
        int low = editor.read();
        editor.restore(second);
        return low * 10 + editor.read();
    }
}
```

## 4. C++

Call `demo()`.

```cpp
struct Editor {
    int state = 0;

    void set(int value) {
        state = value;
    }

    int read() const {
        return state;
    }

    Editor save() const {
        return *this;
    }

    void restore(const Editor& snapshot) {
        state = snapshot.state;
    }
};

int demo() {
    Editor editor;
    editor.set(5);
    auto first = editor.save();
    editor.set(9);
    auto second = editor.save();
    editor.set(13);
    editor.restore(first);
    int low = editor.read();
    editor.restore(second);
    return low * 10 + editor.read();
}
```

## 5. C#

Call `Example.Demo()`.

```csharp
static class Example {
    sealed class Editor {
        int state;

        public void Set(int value) {
            state = value;
        }

        public int Read() {
            return state;
        }

        public Editor Save() {
            return (Editor)MemberwiseClone();
        }

        public void Restore(Editor snapshot) {
            state = snapshot.state;
        }
    }

    public static int Demo() {
        var editor = new Editor();
        editor.Set(5);
        var first = editor.Save();
        editor.Set(9);
        var second = editor.Save();
        editor.Set(13);
        editor.Restore(first);
        int low = editor.Read();
        editor.Restore(second);
        return low * 10 + editor.Read();
    }
}
```

## 6. TypeScript

Call `demo()`.

```typescript
class Editor {
    state = 0;

    set(value: number): void {
        this.state = value;
    }

    read(): number {
        return this.state;
    }

    save(): Editor {
        return Object.assign(new Editor(), this);
    }

    restore(snapshot: Editor): void {
        this.state = snapshot.state;
    }
}

function demo(): number {
    const editor = new Editor();
    editor.set(5);
    const first = editor.save();
    editor.set(9);
    const second = editor.save();
    editor.set(13);
    editor.restore(first);
    const low = editor.read();
    editor.restore(second);
    return low * 10 + editor.read();
}
```

## 7. Go

Call `demo()`.

```go
package main

type Editor struct {
    state int
}

func (editor *Editor) set(value int) {
    editor.state = value
}

func (editor Editor) read() int {
    return editor.state
}

func (editor Editor) save() Editor {
    return editor
}

func (editor *Editor) restore(snapshot Editor) {
    editor.state = snapshot.state
}

func demo() int {
    editor := Editor{}
    editor.set(5)
    first := editor.save()
    editor.set(9)
    second := editor.save()
    editor.set(13)
    editor.restore(first)
    low := editor.read()
    editor.restore(second)
    return low * 10 + editor.read()
}
```

## 8. Rust

Call `demo()`.

```rust
#[derive(Clone, Default)]
struct Editor {
    state: i32,
}

impl Editor {
    fn set(&mut self, value: i32) {
        self.state = value;
    }

    fn read(&self) -> i32 {
        self.state
    }

    fn save(&self) -> Self {
        self.clone()
    }

    fn restore(&mut self, snapshot: &Self) {
        self.state = snapshot.state;
    }
}

pub fn demo() -> i32 {
    let mut editor = Editor::default();
    editor.set(5);
    let first = editor.save();
    editor.set(9);
    let second = editor.save();
    editor.set(13);
    editor.restore(&first);
    let low = editor.read();
    editor.restore(&second);
    low * 10 + editor.read()
}
```

## What the example shows

The result is 59. The program chooses when to restore each snapshot, and the editor handles the contents of the snapshots.

## Source measurements

Compare the eight solutions to the same task. The last column divides each listing’s non-whitespace character count by the count for LMX. A ratio of 2 means the listing is twice as long. [Counting rules](COMPARISON_METHODOLOGY.en.md).

| Language | Non-whitespace characters | Total characters | Lines | Relative to LMX size |
|---|---:|---:|---:|---:|
| LMX | 338 | 567 | 26 | 1.00× |
| Python | 396 | 558 | 29 | 1.17× |
| Java | 460 | 786 | 36 | 1.36× |
| C++ | 381 | 562 | 32 | 1.13× |
| C# | 450 | 749 | 34 | 1.33× |
| TypeScript | 440 | 623 | 32 | 1.30× |
| Go | 450 | 591 | 34 | 1.33× |
| Rust | 456 | 649 | 35 | 1.35× |

The series-wide table is available in [Excel](LMX_Comparison_10-18.xlsx) and [PDF](LMX_Comparison_10-18.pdf).

## Sources

[Method calls](../LMX_semantics.en.md#structural-call) · [Binding and references](../LMX_semantics.en.md#binding-places) · [Block boundaries](../LMX_grammar.en.md#levels)

[Collecting fields into a single object](../LMX_semantics.en.md#merge-two-forms)

- [Refactoring.Guru — Memento](https://refactoring.guru/design-patterns/memento)
- [Refactoring.Guru — Memento in Python](https://refactoring.guru/design-patterns/memento/python/example)
