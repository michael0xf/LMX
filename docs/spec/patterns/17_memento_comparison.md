# 17. Memento: LMX и семь других языков

Снимок сохраняет состояние объекта, чтобы сам объект мог восстановить его позднее.

## Как получается результат

Редактор сохраняет снимки при значениях 5 и 9, затем меняет значение на 13. Восстанавливаем сначала первый, потом второй снимок. Для наглядности заносим первое прочитанное число в десятки, второе в единицы.

Вызов `Editor\demo()` возвращает **59**.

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

Вызов `demo()`.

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

Вызов `Example.demo()`.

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

Вызов `demo()`.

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

Вызов `Example.Demo()`.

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

Вызов `demo()`.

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

Вызов `demo()`.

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

Вызов `demo()`.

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

## Что показывает пример

Получилось 59. Программа выбрала два момента для восстановления, а читать и записывать содержимое снимков умеет сам редактор.

## Подсчёт исходников

Сравним восемь решений одной задачи. В последнем столбце число непробельных символов поделено на длину примера LMX без пробелов и переносов строк. Значение 2 означает, что исходник вдвое длиннее. [Методика подсчёта](COMPARISON_METHODOLOGY.ru.md).

| Язык | Непробельных символов | Всего символов | Строк | К размеру LMX |
|---|---:|---:|---:|---:|
| LMX | 343 | 573 | 26 | 1.00× |
| Python | 396 | 558 | 29 | 1.15× |
| Java | 460 | 786 | 36 | 1.34× |
| C++ | 381 | 562 | 32 | 1.11× |
| C# | 450 | 749 | 34 | 1.31× |
| TypeScript | 440 | 623 | 32 | 1.28× |
| Go | 450 | 591 | 34 | 1.31× |
| Rust | 456 | 649 | 35 | 1.33× |

Общая таблица серии доступна в [Excel](LMX_Comparison_10-18.xlsx) и [PDF](LMX_Comparison_10-18.pdf).

## Источники

[Вызовы методов](../LMX_semantics.ru.md#structural-call) · [Связывание и ссылки](../LMX_semantics.ru.md#binding-places) · [Границы блоков](../LMX_grammar.ru.md#levels)

[Как собрать поля в один объект](../LMX_semantics.ru.md#merge-two-forms)

- [Refactoring.Guru — Memento](https://refactoring.guru/design-patterns/memento)
- [Refactoring.Guru — Memento in Python](https://refactoring.guru/design-patterns/memento/python/example)
