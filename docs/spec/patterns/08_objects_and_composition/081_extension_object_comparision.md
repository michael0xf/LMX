# 081. Extension Object

Когда объекту нужны дополнительные возможности, у него запрашивают расширение с нужным набором операций.

## Пример

К Host(value=7) прикрепить Report-расширение; запросить его и получить удвоенное значение 14.

**Результат** — 14; идентичность Host сохраняется.

Одна заранее предусмотренная extension point. Query до install возвращает null, и вызывающий обязан обработать отсутствие; open registry типов и ABI не показаны.

## LMX

```lmx
Host:
    int: value := 7
    @:
        extension := 0
        addon
    return: @
    install:
        node\@\extension := addon
        return: addon
    query:
        return: node\@\extension

Report:
    @: target := @Host
    return: int
    render:
        return: target\int\value * 2

Demo:
    return: int
    run:
        Host\install(addon := @Report)
        @: report := Host\query()
        return: report\render()
```

Вызов `Demo\run()`. Report хранит явную ссылку target; запись ссылки в Host не делает Host parent для Report\render.

[Отдельный листинг](examples/lmx/081_extension_object.lm3)

## Java

```java
class Example {
    static class Host {
        int value = 7; Report extension;
        void install(Report addon) { extension = addon; }
        Report query() { return extension; }
    }
    record Report(Host target) { int render() { return target.value * 2; } }
    static int demo() {
        Host host = new Host(); host.install(new Report(host));
        return host.query().render();
    }
}
```

Вызов `Example.demo()`.

[Отдельный листинг](examples/java/081_extension_object.java)

## Python

```python
class Host:
    def __init__(self):
        self.value, self.extension = 7, None
    def install(self, addon):
        self.extension = addon
    def query(self):
        return self.extension

class Report:
    def __init__(self, target):
        self.target = target
    def render(self):
        return self.target.value * 2

def demo():
    host = Host()
    host.install(Report(host))
    return host.query().render()
```

Вызов `demo()`.

[Отдельный листинг](examples/python/081_extension_object.py)

## Сопоставление

Выдаётся дополнительный интерфейс отдельного объекта. Это отличается от замены самого Host или присваивания методу нового lexical owner.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 271 | 22 |
| Java | 285 | 12 |
| Python | 308 | 16 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Java Design Patterns — Extension Objects](https://java-design-patterns.com/patterns/extension-objects/) — Реализация query дополнительного интерфейса и связи расширения с объектом.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
