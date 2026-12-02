# Место с требованием модели без значения: есть ли у него отсутствие

Дата: 2026-12-02. Задаёт исполнитель Opus. Статус: **открыт**.

## Что сказано в норме

Редакция 2 декабря (`docs/spec/REVISION_2026-12-02_ARRAYS.md` §2, `docs/spec/LMX_semantics.en.md#pointer-assignment`):
у Array нет отсутствия, объявление Array сразу создаёт экземпляр; «generic `uninit:T` statements in this specification
apply only to types admitting an absent value, including typed pointers». Про место, тип которого — модель
(Structure-требование), не сказано.

## Вопрос

Как исполняется объявление без значения, у которого TYPE — модель:

```lmx
Model:
    int: a 1
Holder:
    Model: x
```

- (а) `x` — отсутствие с TypeRef `Model` (как `@Model: p`), значение появляется присваиванием;
- (б) как у Array: объявление сразу создаёт экземпляр модели (поля модели с их значениями по умолчанию).

Сегодня ядро делает (а). Шаг 2 пункта 29.12 плана (`design/revision-20261202/STEP2-ARRAY-INSTANCE.md`) модели не
трогает до ответа.
