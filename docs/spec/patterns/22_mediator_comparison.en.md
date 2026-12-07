# 22. Mediator: LMX and seven other languages

November 20, 2026. Updated November 21, 2026. Series continuation: patterns 19–23.

## Task

The Control switch stores enabled, and Fan stores running. Control.toggle changes its own flag and sends event 1. Fan.stop clears its own flag and sends event 2. On event 1, the mediator sets running to enabled; on event 2, it disables Control. Both flags are initially 0.

**External LMX invocation:** `Demo\run()`. **Expected result: 10.**

A synchronous example with two fixed components and two events. The event uniquely identifies its sender; a general subscriber registry is unnecessary. The mediator's direct writes generate no new events, so no notification cycle occurs. In Rust, the mediator's local closure and Cell provide the same connection without cyclic ownership. Copying an already connected C++ Room and moving components between mediators are outside the scenario.

## LMX architecture

In Python, Room passes its notify to two components as a callback. In LMX, control and fan are nested in Room and access the lexically visible notify. The components do not name each other. Their methods change their own stored flags through node\; node here denotes the component's lexical space. Only the mediator contains the rules for mutual field changes. `(merge(@Room, ()))` creates an independent set of components: `merge` maintains a shared copy map and redirects internal lexical relationships, while the explicit group collects one Structure for `room`. [Field streams and grouping][S]

The consistent rules are applied: a method's DATA is its actual parent; ordinary references retain the selected Structures; unmarked declarations use their own or lexical context; only a receiving `dynamic` permits a same-named caller source. Ordinary dependencies are passed as explicit arguments. `node\` selects a lexical relationship. A blank line closes a root block. [Binding](../LMX_semantics.en.md#binding-places) · [Import](../LMX_semantics.en.md#import-receiver) · [Block boundaries](../LMX_grammar.en.md#levels)

## Source measurements

The main metric is **non-whitespace characters**: `sum(not ch.isspace() for ch in code)`. The total size and number of physical lines are also shown. Normalization: LF, no leading or trailing blank lines, and one LF at the end.

The measurement includes the entire displayed source, imports, required language wrappers, and `demo`. External invocation, `main`, printing the result, the test harness, and standard-library/runtime implementation are excluded. Names are not normalized. Python is written without optional type annotations. The comparison covers specific implementations of one task; it does not assess performance or equivalent static guarantees.

| Language | Non-whitespace characters | Total characters | Lines | Relative to LMX size |
|---|---:|---:|---:|---:|
| LMX | 350 | 605 | 28 | 1.00× |
| Python | 538 | 787 | 35 | 1.54× |
| Java | 406 | 687 | 33 | 1.16× |
| C++ | 529 | 744 | 36 | 1.51× |
| C# | 610 | 909 | 41 | 1.74× |
| TypeScript | 425 | 661 | 30 | 1.21× |
| Go | 513 | 697 | 41 | 1.47× |
| Rust | 625 | 862 | 40 | 1.79× |

The combined table for these five patterns is available in [Excel](LMX_Comparison_19-23.xlsx) and [PDF](LMX_Comparison_19-23.pdf).

## 1. LMX

```lmx
Room:
    control:
        int: enabled 0
        toggle:
            node\enabled := 1 - node\enabled
            notify(event := 1)
    ---
    fan:
        int: running 0
        stop:
            node\running := 0
            notify(event := 2)
    ---
    int: event
    notify:
        if: event = 1
            fan\running := control\enabled
        if: event = 2
            control\enabled := 0

Demo:
    return: int
    run:
        @: room (merge(@Room, ()))
        room\control\toggle()
        int: first room\fan\running
        room\fan\stop()
        return: first * 10 + room\control\enabled
```
External invocation: `Demo\run()`. It is excluded from the measurement.

After toggle, both flags are 1, so first = 1. The stop call clears running, and the mediator clears enabled. The result is 1 × 10 + 0 = 10. The reverse reaction demonstrates two-way coordination through the mediator.

## 2. Python

```python
class Control:
    def __init__(self, notify):
        self.enabled = 0
        self.notify = notify

    def toggle(self):
        self.enabled = 1 - self.enabled
        self.notify(1)

class Fan:
    def __init__(self, notify):
        self.running = 0
        self.notify = notify

    def stop(self):
        self.running = 0
        self.notify(2)

class Room:
    def __init__(self):
        self.control = Control(self.notify)
        self.fan = Fan(self.notify)

    def notify(self, event):
        if event == 1:
            self.fan.running = self.control.enabled
        if event == 2:
            self.control.enabled = 0

def demo():
    room = Room()
    room.control.toggle()
    first = room.fan.running
    room.fan.stop()
    return first * 10 + room.control.enabled
```
External invocation: `demo()`. It is excluded from the measurement.

## 3. Java

```java
class Room {
    class Control {
        int enabled;
        void toggle() {
            enabled = 1 - enabled;
            changed(1);
        }
    }

    class Fan {
        int running;
        void stop() {
            running = 0;
            changed(2);
        }
    }

    Control control = new Control();
    Fan fan = new Fan();

    void changed(int event) {
        if (event == 1) fan.running = control.enabled;
        if (event == 2) control.enabled = 0;
    }

    static int demo() {
        Room room = new Room();
        room.control.toggle();
        int first = room.fan.running;
        room.fan.stop();
        return first * 10 + room.control.enabled;
    }
}
```
External invocation: `Room.demo()`. It is excluded from the measurement.

## 4. C++

```cpp
#include <functional>

struct Control {
    int enabled = 0;
    std::function<void(int)> notify;
    void toggle() {
        enabled = 1 - enabled;
        notify(1);
    }
};

struct Fan {
    int running = 0;
    std::function<void(int)> notify;
    void stop() {
        running = 0;
        notify(2);
    }
};

struct Room {
    Control control{0, [this](int event) { notify(event); }};
    Fan fan{0, [this](int event) { notify(event); }};
    void notify(int event) {
        if (event == 1) fan.running = control.enabled;
        if (event == 2) control.enabled = 0;
    }
};

int demo() {
    Room room;
    room.control.toggle();
    int first = room.fan.running;
    room.fan.stop();
    return first * 10 + room.control.enabled;
}
```
External invocation: `demo()`. It is excluded from the measurement.

## 5. C#

```csharp
using System;

class Control {
    public int Enabled;
    public Action<int> Notify;
    public Control(Action<int> notify) { Notify = notify; }
    public void Toggle() {
        Enabled = 1 - Enabled;
        Notify(1);
    }
}

class Fan {
    public int Running;
    public Action<int> Notify;
    public Fan(Action<int> notify) { Notify = notify; }
    public void Stop() {
        Running = 0;
        Notify(2);
    }
}

class Room {
    Control control;
    Fan fan;
    public Room() {
        control = new Control(Notify);
        fan = new Fan(Notify);
    }
    void Notify(int e) {
        if (e == 1) fan.Running = control.Enabled;
        if (e == 2) control.Enabled = 0;
    }
    public static int Demo() {
        var room = new Room();
        room.control.Toggle();
        int first = room.fan.Running;
        room.fan.Stop();
        return first * 10 + room.control.Enabled;
    }
}
```
External invocation: `Room.Demo()`. It is excluded from the measurement.

## 6. TypeScript

```typescript
class Room {
    control = {
        enabled: 0,
        toggle: () => {
            this.control.enabled = 1 - this.control.enabled;
            this.notify(1);
        }
    };

    fan = {
        running: 0,
        stop: () => {
            this.fan.running = 0;
            this.notify(2);
        }
    };

    notify(event: number): void {
        if (event === 1) this.fan.running = this.control.enabled;
        if (event === 2) this.control.enabled = 0;
    }
}

function demo(): number {
    const room = new Room();
    room.control.toggle();
    const first = room.fan.running;
    room.fan.stop();
    return first * 10 + room.control.enabled;
}
```
External invocation: `demo()`. It is excluded from the measurement.

## 7. Go

```go
package main

type Control struct {
    enabled int
    notify func(int)
}

func (c *Control) toggle() {
    c.enabled = 1 - c.enabled
    c.notify(1)
}

type Fan struct {
    running int
    notify func(int)
}

func (f *Fan) stop() {
    f.running = 0
    f.notify(2)
}

type Room struct {
    control Control
    fan Fan
}

func (r *Room) notify(event int) {
    if event == 1 { r.fan.running = r.control.enabled }
    if event == 2 { r.control.enabled = 0 }
}

func demo() int {
    room := &Room{}
    room.control.notify = room.notify
    room.fan.notify = room.notify
    room.control.toggle()
    first := room.fan.running
    room.fan.stop()
    return first * 10 + room.control.enabled
}
```
External invocation: `demo()`. It is excluded from the measurement.

## 8. Rust

```rust
use std::cell::Cell;

struct Control<'a> {
    enabled: &'a Cell<i32>,
    notify: &'a dyn Fn(i32),
}

impl Control<'_> {
    fn toggle(&self) {
        self.enabled.set(1 - self.enabled.get());
        (self.notify)(1);
    }
}

struct Fan<'a> {
    running: &'a Cell<i32>,
    notify: &'a dyn Fn(i32),
}

impl Fan<'_> {
    fn stop(&self) {
        self.running.set(0);
        (self.notify)(2);
    }
}

pub fn demo() -> i32 {
    let enabled = Cell::new(0);
    let running = Cell::new(0);
    let notify = |event| {
        if event == 1 { running.set(enabled.get()); }
        if event == 2 { enabled.set(0); }
    };
    let control = Control { enabled: &enabled, notify: &notify };
    let fan = Fan { running: &running, notify: &notify };
    control.toggle();
    let first = fan.running.get();
    fan.stop();
    first * 10 + control.enabled.get()
}
```
External invocation: `demo()`. It is excluded from the measurement.

## Verification

This revision checks the LMX listing's consistency with the documents in `docs`, explicit grouping of copy/composition results wherever a single object is required, and links to the language rules. The expected LMX result follows from the scenario shown; the core was not run.

The Python, Java, C++, C#, TypeScript, Go, and Rust listings are retained from the original comparison. The original revision's execution reports refer to that verification; this documentation update does not present them as new runs. Sizes are recalculated from the listings in the current file.

## Sources

Online examples were used to check the pattern's roles. The programs shown are independent adaptations of a shared scenario, rather than measurements of the source length on those pages.

- [Refactoring.Guru — Mediator in Python, conceptual example](https://refactoring.guru/design-patterns/mediator/python/example)


[S]: ../LMX_semantics.en.md#merge-two-forms
