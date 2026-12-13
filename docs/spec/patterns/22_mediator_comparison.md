# 22. Mediator: LMX и семь других языков

Посредник координирует несколько объектов, которые сообщают ему о своих действиях.

## Как получается результат

Переключатель включает питание и передаёт событие 1. Метод `notify` включает вентилятор. Когда вентилятор останавливается, событие 2 переводит переключатель в выключенное состояние.

Вызов `Demo\run()` возвращает **10**.

## 1. LMX

```lmx
Room:
    control:
        int: enabled := 0
        toggle:
            node\int\enabled := 1 - node\int\enabled
            notify(event := 1)
    ---
    fan:
        int: running := 0
        stop:
            node\int\running := 0
            notify(event := 2)
    ---
    int: event
    notify:
        if: event = 1
            fan\int\running := control\int\enabled
        if: event = 2
            control\int\enabled := 0

Demo:
    return: int
    run:
        @: room := (merge(@Room, ()))
        room\control\toggle()
        int: first := room\fan\int\running
        room\fan\stop()
        return: first * 10 + room\control\int\enabled
```

## 2. Python

Вызов `demo()`.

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

## 3. Java

Вызов `Room.demo()`.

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

## 4. C++

Вызов `demo()`.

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

## 5. C#

Вызов `Room.Demo()`.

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

## 6. TypeScript

Вызов `demo()`.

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

## 7. Go

Вызов `demo()`.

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

## 8. Rust

Вызов `demo()`.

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

## Что показывает пример

Первая цифра результата показывает работу вентилятора, вторая — положение переключателя после остановки. Связь между этими событиями задана в одном месте, в `notify`.

## Подсчёт исходников

Сравним восемь решений одной задачи. В последнем столбце число непробельных символов поделено на длину примера LMX без пробелов и переносов строк. Значение 2 означает, что исходник вдвое длиннее. [Методика подсчёта](COMPARISON_METHODOLOGY.ru.md).

| Язык | Непробельных символов | Всего символов | Строк | К размеру LMX |
|---|---:|---:|---:|---:|
| LMX | 395 | 655 | 28 | 1.00× |
| Python | 538 | 787 | 35 | 1.36× |
| Java | 406 | 687 | 33 | 1.03× |
| C++ | 529 | 744 | 36 | 1.34× |
| C# | 610 | 909 | 41 | 1.54× |
| TypeScript | 425 | 661 | 30 | 1.08× |
| Go | 513 | 697 | 41 | 1.30× |
| Rust | 625 | 862 | 40 | 1.58× |

Общая таблица этой пятёрки доступна в [Excel](LMX_Comparison_19-23.xlsx) и [PDF](LMX_Comparison_19-23.pdf).

## Источники

[Вызовы методов](../LMX_semantics.ru.md#structural-call) · [Связывание и ссылки](../LMX_semantics.ru.md#binding-places) · [Границы блоков](../LMX_grammar.ru.md#levels)

- [Refactoring.Guru — Mediator in Python, conceptual example](https://refactoring.guru/design-patterns/mediator/python/example)
