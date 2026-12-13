# 075. Object Pool

Дорогой в создании объект можно использовать повторно. Пул выдаёт свободный экземпляр и принимает его обратно после работы.

## Пример

Пул ёмкости 1: взять ресурс, получить отказ на второй take, вернуть первый и получить ту же ссылку.

**Результат** — 1 означает first=again и busy=null.

Один доверенный клиент, один корректный return. Валидация чужого/двойного return, reset ресурса, таймаут и гарантированное освобождение при исключении здесь не реализованы.

## LMX

```lmx
Resource:
    int: id := 7

Pool:
    @: free := @Resource
    @: item
    return: @
    take:
        @: result := node\@\free
        node\@\free := 0
        return: result
    give:
        node\@\free := item
        return: item

Demo:
    return: int
    run:
        Pool\@\free := @Resource
        @: first := Pool\take()
        @: busy := Pool\take()
        Pool\give(item := first)
        @: again := Pool\take()
        return: first = again && busy = 0
```

Вызов `Demo\run()`. Pool принадлежит одному Message и обслуживает последовательные запросы. Для конкурентных клиентов take/give вызываются почтовым протоколом владельца, а не чужими прямыми записями в free.

[Отдельный листинг](examples/lmx/075_object_pool.lm3)

## Java

```java
class Example {
    static class Resource { final int id = 7; }
    static class Pool {
        Resource free = new Resource();
        Resource take() { Resource result = free; free = null; return result; }
        void give(Resource item) { free = item; }
    }
    static int demo() {
        Pool pool = new Pool(); Resource first = pool.take();
        Resource busy = pool.take(); pool.give(first);
        Resource again = pool.take();
        return first == again && busy == null ? 1 : 0;
    }
}
```

Вызов `Example.demo()`.

[Отдельный листинг](examples/java/075_object_pool.java)

## Python

```python
class Resource:
    id = 7

class Pool:
    def __init__(self):
        self.free = Resource()
    def take(self):
        result, self.free = self.free, None
        return result
    def give(self, item):
        self.free = item

def demo():
    pool = Pool()
    first, busy = pool.take(), pool.take()
    pool.give(first)
    again = pool.take()
    return int(first is again and busy is None)
```

Вызов `demo()`.

[Отдельный листинг](examples/python/075_object_pool.py)

## Сопоставление

Все варианты показывают reuse identity, состояние занятости и возврат. Автоматическая очистка арены LMX не заменяет release внешнего ресурса.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 268 | 22 |
| Java | 350 | 14 |
| Python | 280 | 16 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Apache Commons Pool — lifecycle and pooling interfaces](https://commons.apache.org/proper/commons-pool/) — Жизненный цикл acquire/reuse/return ресурса.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
