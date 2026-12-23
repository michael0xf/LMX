# Какой формой программа создаёт свой Thread

Вопрос автору, 23 декабря 2026 года. Задаёт Opus по разбору fable_pc ([страница](../../../dev/k3-actors/fable/THREAD-OF-A-PROGRAM-20261223.md)).

## Почему спрашиваем

Дверь для агентов и любая программа с двумя своими потоками должны создать Thread. Ваша книга говорит, что это делает отдельная операция, но не называет её:

> «Receiving it does not start execution: a separate operation creates a new Thread.» — [html/LMX_semantics.en.md, 15.5](../../../html/LMX_semantics.en.md#messages)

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

