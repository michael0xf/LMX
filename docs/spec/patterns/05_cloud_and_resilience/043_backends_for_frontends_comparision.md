# 043. Backends for Frontends

Телефону и настольному приложению могут понадобиться разные наборы данных. У каждого клиента есть своя служба, которая готовит нужный ему ответ.

## Пример

Backend даёт цену 12 и доставку 3. Мобильный экран показывает цену; web checkout — итог с доставкой.

**Результат** — Mobile возвращает 12 с одним обращением; Web возвращает 15 с двумя.

Денежные единицы в примере — целые условные единицы. Кэш, независимые версии контрактов и частичные сбои двух backend-вызовов не показаны.

## LMX

```lmx
MobileBffMessage:
    @: backend
    return: int
    show:
        return: backend\price()

WebBffMessage:
    @: backend
    return: int
    checkout:
        return: backend\price() + backend\shipping()
```

У каждого [обработчика сообщений](../MESSAGE_HTTP_PROFILE.md) свои данные. Он обрабатывает запросы по очереди. Метод `post` передаёт запрос адресату и связывает его с ответом.

backend.price(): int и backend.shipping(): int — поставленный клиент общего сервиса; HTTP-профиль завершает семантический ответ перед возвратом. Хост публикует разные frontend routes и развёртывает два BFF Message; схема ответа здесь скалярная.

[Отдельный листинг](examples/lmx/043_backends_for_frontends.lm3)

## Go

```go
type Catalog interface { Price() int; Shipping() int }
func Mobile(c Catalog) int { return c.Price() }
func Web(c Catalog) int { return c.Price() + c.Shipping() }
```

[Отдельный листинг](examples/go/043_backends_for_frontends.go)

## C#

```csharp
interface ICatalog { int Price(); int Shipping(); }
static int Mobile(ICatalog c) => c.Price();
static int Web(ICatalog c) => c.Price() + c.Shipping();
```

[Отдельный листинг](examples/csharp/043_backends_for_frontends.cs)

## Сопоставление

Различие находится в frontend-specific агрегировании и независимых границах развёртывания. Ни Message, ни короткая функция сами по себе не создают полноценный BFF.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 146 | 10 |
| Go | 136 | 3 |
| C# | 130 | 3 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Microsoft Azure — Backends for Frontends](https://learn.microsoft.com/en-us/azure/architecture/patterns/backends-for-frontends) — Разные фронтенды получают отдельные операции агрегации поверх общего backend.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
