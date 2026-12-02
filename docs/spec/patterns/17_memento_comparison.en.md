# 17. Memento: LMX and seven other languages

November 20, 2026. Updated November 21, 2026. Series continuation: patterns 10–18.

## Task

Editor saves the values 5 and 9, then changes to 13. demo stores two snapshots without examining their contents and passes them to their owner for restoration. Reads after restoration produce 5 and 9; the result is 59.

**External LMX invocation:** `Editor\demo()`. **Expected result: 59.**

This is a minimal Memento with an API-use contract: the caretaker neither reads nor changes a snapshot's internals. No version claims protection against deliberate access, snapshot immutability, owner validation, or history limits. The state consists of one number; external resources are not copied.

## LMX architecture

Editor owns state and the set/read operations. The nested history group describes the snapshot input and Editor result. save returns an explicitly grouped copy of Editor's live graph — `(merge(@Editor; ()))`; restore writes the saved value to the original Editor's lexical node\state field. The snapshots are not references to one mutable state. Python uses the same save/restore scheme and an object copy. [Field streams and grouping][S]

The consistent rules are applied: a method's DATA is its actual parent; ordinary references retain the selected Structures; unmarked declarations use their own or lexical context; only a receiving `dynamic` permits a same-named caller source. Ordinary dependencies are passed as explicit arguments. `node\` selects a lexical relationship. A blank line closes a root block. [Binding](../LMX_semantics.en.md#binding-places) · [Import](../LMX_semantics.en.md#import-receiver) · [Block boundaries](../LMX_grammar.en.md#levels)

## Source measurements

The main metric is **non-whitespace characters**: `sum(not ch.isspace() for ch in code)`. The total size and number of physical lines are also shown. Normalization: LF, no leading or trailing blank lines, and one LF at the end.

The measurement includes the entire displayed source, imports, required language wrappers, and `demo`. External invocation, `main`, printing the result, the test harness, and standard-library/runtime implementation are excluded. Names are not normalized. Python is written without optional type annotations. The comparison covers specific implementations of one task; it does not assess performance or equivalent static guarantees.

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

## 1. LMX

```lmx
Editor:
    int: value
    int: state 0
    return: int
    set:
        node\state := value
    read:
        return: node\state
    history:
        @: snapshot
        return: Editor
        save:
            return: (merge(@Editor; ()))
        restore:
            node\state := snapshot\state
    ---
    demo:
        set(5)
        @: first history\save()
        set(9)
        @: second history\save()
        set(13)
        history\restore(snapshot := first)
        int: low read()
        history\restore(snapshot := second)
        return: low * 10 + read()
```
External invocation: `Editor\demo()`. It is excluded from the measurement.

The first save captures 5, and the second captures 9. set(13) changes only the current Editor. restore(first) restores 5, which is retained in low; restore(second) restores 9. The calculation is 5×10+9. The caretaker calls only save, restore, and the ordinary read of the current object. `read` explicitly accesses `node\state` because set/restore change the stored graph. Bare state could retain the previous prepared value in the shared active DATA; a graph write does not update it automatically.

## 2. Python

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
External invocation: `demo()`. It is excluded from the measurement.

## 3. Java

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
External invocation: `Example.demo()`. It is excluded from the measurement.

## 4. C++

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
External invocation: `demo()`. It is excluded from the measurement.

## 5. C#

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
External invocation: `Example.Demo()`. It is excluded from the measurement.

## 6. TypeScript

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
External invocation: `demo()`. It is excluded from the measurement.

## 7. Go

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
External invocation: `demo()`. It is excluded from the measurement.

## 8. Rust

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
External invocation: `demo()`. It is excluded from the measurement.

## Verification

This revision checks the LMX listing's consistency with the documents in `docs`, explicit grouping of copy/composition results wherever a single object is required, and links to the language rules. The expected LMX result follows from the scenario shown; the core was not run.

The Python, Java, C++, C#, TypeScript, Go, and Rust listings are retained from the original comparison. The original revision's execution reports refer to that verification; this documentation update does not present them as new runs. Sizes are recalculated from the listings in the current file.

## Sources

Online examples were used to check the pattern's roles. The programs shown are independent adaptations of a shared scenario, rather than measurements of the source length on those pages.

- [Refactoring.Guru — Memento](https://refactoring.guru/design-patterns/memento)
- [Refactoring.Guru — Memento in Python](https://refactoring.guru/design-patterns/memento/python/example)


[S]: ../LMX_semantics.en.md#merge-two-forms
