# 050. Materialized View

Результат часто повторяемого запроса можно хранить в готовом виде. Тогда важно обновлять его вслед за исходными данными.

## Пример

ProjectionMessage получает события (seq=1,delta=10),(2,5),дубль (2,5), затем ошибочный пропуск (4,9). Прочитать total.

**Результат** — total=15,last=2. Дубль игнорируется. Пропуск последовательности выдаёт Gap до изменения состояния.

Это memory-only проекция, которую можно восстановить replay. Для сохранения между авариями total и checkpoint записываются атомарно; для нескольких потоков нужен checkpoint на каждый, а не общий last.

## LMX

```lmx
ProjectionMessage:
    int:
        total := 0
        last := 0
        seq
        delta
    return: int
    apply:
        throws: Gap
        if: seq <= node\int\last
            return: query()
        if: seq != node\int\last + 1
            throw: Gap()
        node\int\total += delta
        node\int\last := seq
        return: query()
    query:
        return: node\int\total
```

Один Message владеет total/last. Параметры seq/delta приходят по Message или HTTP intake, apply изменяет только собственный граф. Возврат query не сканирует исходный журнал.

[Отдельный листинг](examples/lmx/050_materialized_view.lm3)

## Java

```java
final class Projection {
    private int total,last;
    int apply(int seq,int delta) {
        if (seq<=last) return total;
        if (seq!=last+1) throw new IllegalStateException("gap");
        total+=delta;
        last=seq;
        return total;
    }
    int query() { return total; }
}
```

[Отдельный листинг](examples/java/050_materialized_view.java)

## Go

```go
package patterns
import "fmt"
type Projection struct { Total,Last int }
func (p *Projection) Apply(seq,delta int) (int,error) {
    if seq<=p.Last { return p.Total,nil }
    if seq!=p.Last+1 { return 0,fmt.Errorf("gap") }
    p.Total+=delta
    p.Last=seq
    return p.Total,nil
}
func (p *Projection) Query() int { return p.Total }
```

[Отдельный листинг](examples/go/050_materialized_view.go)

## Сопоставление

Все три варианта хранят сумму и checkpoint отдельно от источника событий. Дедупликация здесь корректна для одного упорядоченного непрерывного потока.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 220 | 18 |
| Java | 205 | 11 |
| Go | 269 | 11 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Microsoft Azure Architecture Center — Materialized View](https://learn.microsoft.com/en-us/azure/architecture/patterns/materialized-view) — Определение, механизм и границы гарантий.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
