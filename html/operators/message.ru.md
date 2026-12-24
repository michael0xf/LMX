# Сообщения

[Все группы операторов](../operators.ru.md)

Группа: `message`.

Отправить запрос и получить ответ — два разных действия. В `post` запишите, кого вызвать, куда положить результат и что делать, если адресат недоступен или ответ задержался. Состояние обмена хранится в изолированном графе [Message](../LMX_semantics.ru.md#messages).

## Стандартные методы

| Метод | Форма | Действие |
| --- | --- | --- |
| `message.retryPost` | `retryPost(request, retryOn, attempts, delay, firstDelay, maxDelay, timeoutMs, complete)` | Повторять отправку по ограниченной политике с задержками, тайм-аутом и сохранением конечного исхода. |

[Полные контракты методов](../../docs/core_catalog/core/inventory.lmx)

<a id="base-message-operations"></a>
## Обмен сообщениями и владение

Message владеет изолированным графом; выполняемый Message называется Thread. Почтовые формы задают вызовы и обработку их исходов.

| Метод или часть обмена | Действие |
| --- | --- |
| `post` | Подготовить и опубликовать описание обмена сообщениями. |
| `ask` | Задать адресованный обычный вызов. |
| `answer` | Задать назначения результата этого вызова. |
| `timeout` | Установить время ожидания. |
| `undelivered` | Обработать невозможность доставить запрос до исполнения. |
| `unanswered` | Обработать истечение ожидания ответа. |
| `send` | Передать сообщение через общий почтовый механизм. |
| `receive` | Получить сообщения как данные, с выбранной фильтрацией. |
| `adopt: msg newParent` | Сменить надзирающего родителя Message после проверки владения используемыми ветвями. |
| `independent: msg newParent` | Подготовить перенос Message, копируя используемые ветви, чьи владельцы выпадут из новой цепочки предков. |

[Post и исходы обмена](../LMX_semantics.ru.md#thread-message-api) · [Владение и перенос](../LMX_semantics.ru.md#eternal)

<a id="operator-reply"></a>
### Два пути для одного запроса

Попросим другого исполнителя сложить [три числа](basic.ru.md#operator-loop). В одну сторону уйдут 3, 5 и 7. В обратную вернётся одно число — 15. Для такого обмена в Python заведём две [очереди](../reading/arrays-lists.ru.md#reading-content), по одной на каждое направление.

![Две очереди передают запрос с числами 3, 5, 7 и ответ 15.](../figures/message-reply.ru.svg)

```python
from queue import Queue
from threading import Thread

requests = Queue()
answers = Queue()

def worker():
    numbers = requests.get()
    answers.put(sum(numbers))

thread = Thread(target=worker)
thread.start()
requests.put((3, 5, 7))
print(answers.get())
thread.join()
```

В [описании `get`](https://docs.python.org/3/library/queue.html#queue.Queue.get) сказано “Remove and return an item from the queue.” Первый вызов забирает задание, второй — ответ. При пустой очереди каждый из них ждёт.

В LMX явные части [`ask` и `answer`](../LMX_semantics.ru.md#thread-message-api) описывают вызов и назначение результата. У ожидания может быть предел. Если доставка сорвалась до исполнения, запрос попадёт к `undelivered`. Если вышло время ожидания ответа, сработает `unanswered`. В последнем случае получатель уже мог выполнить работу.

Эти две очереди показывают только направление передачи. Отдельно проследите, [кому принадлежит граф](../LMX_semantics.ru.md#one-owner-one-active-turn) и как [цикл событий](../reading/events-async.ru.md#reading-content) возвращается к ожидающему коду.

[Все группы операторов](../operators.ru.md)
