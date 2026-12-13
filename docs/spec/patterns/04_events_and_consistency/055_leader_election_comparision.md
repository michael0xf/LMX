# 055. Leader Election

Из нескольких участников выбирают одного, которому на определённое время поручают общую работу.

## Пример

A получает lease/token=10, B временно не получает. После потери lease B получает 11. Задержавшаяся работа A с 10 пытается записать в ресурс.

**Результат** — текущий B может записать с 11; запись A с 10 отвергается ресурсом. acquire возвращает 0 при отсутствии лидерства, тогда работа не запускается.

Внутренняя election/lease библиотека не входит в метрику кода. acquire должен возвращать монотонный fencing token, release — освобождать только свой lease. Исключения write не отменяют требования TTL/renewal; менеджер lease обеспечивает их. Сниппет обслуживает одну рабочую попытку.

## LMX

```lmx
CandidateMessage:
    @: coordinator
    @: resource
    int: id
    return: int
    attempt:
        int: token := coordinator\acquire(id)
        if: token = 0
            return: 0
        int: result := resource\writeIfCurrent(token id)
        coordinator\release(id token)
        return: result
```

CandidateMessage — участник. coordinator.acquire(id) и resource.writeIfCurrent(token,id) — явные порты распределённой координации. Сервис атомарно проверяет актуальное владение и fencing при записи; один локальный Message или HTTP timeout не доказывает остановку прежнего лидера.

[Отдельный листинг](examples/lmx/055_leader_election.lm3)

## Java

```java
interface Coordinator {
    int acquire(int id);
    void release(int id,int token);
}
interface Resource { boolean writeIfCurrent(int token,int id); }
final class Candidate {
    static boolean attempt(Coordinator c,Resource r,int id) {
        int token=c.acquire(id);
        if (token==0) return false;
        boolean result=r.writeIfCurrent(token,id);
        c.release(id,token);
        return result;
    }
}
```

[Отдельный листинг](examples/java/055_leader_election.java)

## Go

```go
package patterns
type Coordinator interface { Acquire(int) int; Release(int,int) }
type Resource interface { WriteIfCurrent(int,int) bool }
func Attempt(c Coordinator,r Resource,id int) bool {
    token:=c.Acquire(id)
    if token==0 { return false }
    result:=r.WriteIfCurrent(token,id)
    c.Release(id,token)
    return result
}
```

[Отдельный листинг](examples/go/055_leader_election.go)

## Сопоставление

Листинги сравнивают клиентский протокол использования избранного лидера, а не реализации Raft/Paxos. Java и Go получают те же контракты. etcd Election/Lease — пример возможной инфраструктуры, не неявная зависимость LMX.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 197 | 12 |
| Java | 319 | 14 |
| Go | 278 | 10 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Microsoft Azure Architecture Center — Leader Election](https://learn.microsoft.com/en-us/azure/architecture/patterns/leader-election) — Определение, механизм и границы гарантий.
- [etcd Go concurrency package — Election and Session](https://pkg.go.dev/go.etcd.io/etcd/client/v3/concurrency) — Пример реального API координации; fencing ресурса остаётся явным требованием.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
