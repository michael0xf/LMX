# 008. Onion Architecture

В центре приложения находятся данные и правила предметной области. Для обращения к внешним службам прикладной код задаёт только необходимые ему операции.

## Пример

Сохранить Order(quantity=3, price=10) через переданный репозиторий и получить доменный total.

**Результат** — 30; сохранён именно переданный объект заказа.

In-memory сохранение не обеспечивает долговечность. В fixture quantity положительно, price неотрицательно; SQL mapping и транзакция вне примера.

## LMX

```lmx
Order:
    int:
        quantity := 3
        price := 10
    return: int
    total:
        return: quantity * price

Repository:
    @:
        last := 0
        order
    save:
        node\@\last := order

Application:
    @: order save
    return: int
    submit:
        save(order := order)
        return: order\total()
    demo:
        return: submit(@Order, @Repository\save)
```

Вызов `Application\demo()`. Order не зависит от Repository; save(order:@) сохраняет ссылку в тестовом адаптере. Сокращение: The retained save callback receives the caller order by its declared same-name input.

[Отдельный листинг](examples/lmx/008_onion_architecture.lm3)

## Java

```java
class Example {
    record Order(int quantity, int price) { int total() { return quantity * price; } }
    interface Repository { void save(Order order); }
    static class Memory implements Repository {
        Order last;
        public void save(Order order) { last = order; }
    }
    static int submit(Order order, Repository repository) {
        repository.save(order);
        return order.total();
    }
    static int demo() { return submit(new Order(3, 10), new Memory()); }
}
```

[Отдельный листинг](examples/java/008_onion_architecture.java)

## Go

```go
package main
type Order struct { Quantity, Price int }
func (o *Order) Total() int { return o.Quantity * o.Price }
type Repository interface { Save(*Order) }
type Memory struct { Last *Order }
func (m *Memory) Save(o *Order) { m.Last = o }
func submit(o *Order, r Repository) int { r.Save(o); return o.Total() }
func demo() int { return submit(&Order{3, 10}, &Memory{}) }
```

[Отдельный листинг](examples/go/008_onion_architecture.go)

## Сопоставление

Сценарий подчёркивает entity-centric устройство Onion. Это близкий родственник Hexagonal/Clean, но отдельная исходная позиция сохранена.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 236 | 21 |
| Java | 363 | 13 |
| Go | 308 | 8 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Jeffrey Palermo — The Onion Architecture, part 1](https://jeffreypalermo.com/2008/07/the-onion-architecture-part-1/) — Авторское описание отделения инфраструктуры от домена.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
