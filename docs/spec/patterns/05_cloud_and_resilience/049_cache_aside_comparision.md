# 049. Cache-Aside

Приложение сначала ищет ответ в кеше. Если ответа нет, оно читает хранилище и сохраняет найденное значение для следующих запросов.

## Пример

Для одного фиксированного ключа store содержит 7. Выполнить get,get,put(9),get.

**Результат** — чтения возвращают 7,7,9; store.read вызван дважды. put сначала меняет store, затем сбрасывает ready.

TTL, внешние писатели, cache stampede между разными владельцами и сбой между записью и invalidation требуют дополнительного протокола.

## LMX

```lmx
CacheMessage:
    @: store
    int:
        value
        ready := 0
        cached := 0
    return: int
    get:
        if: node\int\ready = 0
            node\int\cached := store\read()
            node\int\ready := 1
        return: node\int\cached
    put:
        store\write(value)
        node\int\ready := 0
        return: value
```

У каждого [обработчика сообщений](../MESSAGE_HTTP_PROFILE.md) свои данные. Он обрабатывает запросы по очереди. Метод `post` передаёт запрос адресату и связывает его с ответом.

store.read(): int / write(int): void — предоставленное хранилище одного ключа с завершёнными операциями. Все get/put данного кэша идут последовательно; отдельный ready отличает отсутствие от числового нуля.

[Отдельный листинг](examples/lmx/049_cache_aside.lm3)

## Go

```go
type Store interface { Read() int; Write(int) }
type Cache struct { store Store; ready bool; value int }
func (c *Cache) Get() int {
    if !c.ready { c.value = c.store.Read(); c.ready = true }
    return c.value
}
func (c *Cache) Put(v int) int { c.store.Write(v); c.ready = false; return v }
```

[Отдельный листинг](examples/go/049_cache_aside.go)

## C#

```csharp
interface IStore { int Read(); void Write(int value); }
sealed class Cache(IStore store) {
    bool ready; int value;
    public int Get() {
        if (!ready) { value = store.Read(); ready = true; }
        return value;
    }
    public int Put(int v) { store.Write(v); ready = false; return v; }
}
```

[Отдельный листинг](examples/csharp/049_cache_aside.cs)

## Сопоставление

LMX хранит кэш у Message-владельца, контролирующего get и put. Контрольные версии имеют то же confinement; это не многоклиентский распределённый согласованный кэш.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 198 | 16 |
| Go | 234 | 7 |
| C# | 222 | 9 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Microsoft Azure — Cache-Aside](https://learn.microsoft.com/en-us/azure/architecture/patterns/cache-aside) — Приложение загружает отсутствующее значение и явно инвалидирует кэш после записи в хранилище.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
