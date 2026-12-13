# 041. Saga

Длинная операция состоит из локальных шагов. Если один из них завершается неудачей, уже выполненные действия по возможности компенсируют.

## Пример

Заказ посылает Reserve, получает Reserved(true), посылает Charge, получает Charged(false), посылает Release и получает Released(true). Повторить каждый ответ.

**Результат** — состояния 0→1→2→3→4; действия reserve,charge,release,failed выполняются по одному разу. Дубликаты уже обработанных фаз не порождают действия. Успешный Charge переводит в 5 и даёт done.

Показан детерминированный протокольный core без сбоев процесса. Для production состояние и outgoing action сохраняются атомарно, участники идемпотентны, таймауты/повторы/ошибка компенсации требуют политики. HTTP-профиль переносит те же Messages.

## LMX

```lmx
SagaMessage:
    int:
        phase := 0
        kind
        ok
    @: transport
    handle:
        int: action := 0
        if: kind = 0 && node\int\phase = 0
            action := 1
        if: kind = 1 && node\int\phase = 1
            if: ok
                action := 2
            else:
                action := 4
        ---
        if: kind = 2 && node\int\phase = 2
            if: ok
                action := 5
            else:
                action := 3
        ---
        if: kind = 3 && node\int\phase = 3 && ok
            action := 4
        if: action != 0
            node\int\phase := action
            node\@\transport\publish(action)
```

SagaMessage — отдельный владелец. kind=0 start,1 reserved,2 charged,3 released; ok=0/1. transport.publish(action) посылает обычный Message с saga-id и командой участнику. Номера действий описаны в общей фикстуре: 1 reserve,2 charge,3 release,4 failed,5 done.

[Отдельный листинг](examples/lmx/041_saga.lm3)

## Java

```java
import java.util.function.IntConsumer;
final class Saga {
    private int phase;
    private final IntConsumer publish;
    Saga(IntConsumer publish) { this.publish=publish; }
    void handle(int kind,boolean ok) {
        int action=0;
        if (kind==0 && phase==0) { phase=1; action=1; }
        if (kind==1 && phase==1) {
            if (ok) { phase=2; action=2; } else { phase=4; action=4; }
        }
        if (kind==2 && phase==2) {
            if (ok) { phase=5; action=5; } else { phase=3; action=3; }
        }
        if (kind==3 && phase==3 && ok) { phase=4; action=4; }
        if (action!=0) publish.accept(action);
    }
}
```

[Отдельный листинг](examples/java/041_saga.java)

## Go

```go
package patterns
type Saga struct { Phase int; Publish func(int) }
func (s *Saga) Handle(kind int,ok bool) {
    action:=0
    if kind==0 && s.Phase==0 { s.Phase=1; action=1 }
    if kind==1 && s.Phase==1 {
        if ok { s.Phase=2; action=2 } else { s.Phase=4; action=4 }
    }
    if kind==2 && s.Phase==2 {
        if ok { s.Phase=5; action=5 } else { s.Phase=3; action=3 }
    }
    if kind==3 && s.Phase==3 && ok { s.Phase=4; action=4 }
    if action!=0 { s.Publish(action) }
}
```

[Отдельный листинг](examples/go/041_saga.go)

## Сопоставление

Во всех трёх листингах одинаковый конечный автомат, работающий в последовательной полосе владельца. Компенсация — отдельное бизнес-действие, а не автоматический rollback графа или distributed transaction.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 319 | 27 |
| Java | 452 | 18 |
| Go | 359 | 14 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Chris Richardson — Saga](https://microservices.io/patterns/data/saga.html) — Определение, механизм и границы гарантий.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
