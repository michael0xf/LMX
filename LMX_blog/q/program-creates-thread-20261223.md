# Какой формой программа создаёт свой Thread

Вопрос автору, 23 декабря 2026 года. Задаёт Opus по разбору fable_pc ([страница](../../dev/k3-actors/fable/THREAD-OF-A-PROGRAM-20261223.md)).

## Почему спрашиваем

Дверь для агентов и любая программа с двумя своими потоками должны создать Thread. Ваша книга говорит, что это делает отдельная операция, но не называет её:

> «Receiving it does not start execution: a separate operation creates a new Thread.» — [html/LMX_semantics.en.md, 15.5](../../html/LMX_semantics.en.md#messages)

> «…are supplied explicitly when creating `lmx_message` or `lmx_thread`.» — там же

Примера программы со вторым Thread в книге нет. В прежней спецификации тоже сказано только «explicit launch», без формы. Почта (`post`, `send`, `receive`), ход и `sys.endturn()` в книге описаны, о них не спрашиваем.

## Вопрос

Какой формой программа создаёт Thread из своей Structure?

## Предложение (наше, не решено)

Операция в `sys`, по вашему правилу «новые операторы идут в sys». Имя условное:

```lmx
Counter:
    count :int 0
    return: int
    run:
        count := count + 1
        sys.endturn()

worker :@Thread sys.thread(@Counter)
```

- она берёт Structure, которая станет графом потока, и копирует её в новую арену;
- всё остальное, что нужно потоку, передаётся ей явно;
- новый поток попадает в `Thread.children` того, кто его создал;
- ответ — ссылка, по которой потоку пишут письма.

Нужны от вас имя операции и её входы, либо другая форма.

## Ответ

Автор, 23 декабря 2026 года, в чате mac-opus (передал mac-opus, слова без изменений):

```text
opus предлагает worker :@Thread sys.thread(@Counter) -- ok, только там еще почтовый менеджер передавался но можно считать что дефолтный
```

Принято: программа создаёт Thread формой `worker :@Thread sys.thread(@Counter)`. У операции есть ещё вход для почтового менеджера; если он не задан, берётся менеджер по умолчанию. Как этот вход называется и пишется, автор не сказал.

## Поправка к нашему примеру

Пример в разделе «Предложение» написан нами с ошибкой; ответ автора относится к форме создания Thread и от неё не зависит. Строка `count := count + 1` меняет рабочее место одного вызова: «A bare assignment changes that working place» ([html/LMX_semantics.en.md, 17.3.4](../../html/LMX_semantics.en.md#binding-fallback)). После `sys.endturn()` следующий ход начинается с обычного входа: «The call does not return to its site and stores no continuation to resume there» ([17.7](../../html/LMX_semantics.en.md#endturn-receiver)), и `count` снова читается из графа, где стоит 0. Счётчик, который сохраняется между ходами, пишется в граф явно: `\count := \count + 1`. Заметил mac-opus.
