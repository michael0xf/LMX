ITEMS = [
("parser-and-semantic-completion", "Парсер не ждёт закрытия блоков: `return` на уровне `if` и `else` не закрывает `else`", "`end:` парсер хранит обычным Frame; замыкает Structure его семантика.", ["parser-and-semantic-completion-2"]),
]
GONE = [("until-like-end", "то, что `until` — обычный узел на написанном уровне, стоит в пункте fable_pc о `until` и `else`; правило «работает как `end`» заменено 26 декабря"), ("label-is-a-head-over-a-loop", "уже в пункте fable_pc за 26 декабря о метке"), ("label-is-a-head-over-a-loop-2", "уже в пункте fable_pc о `until` и `else`")]
RENAME = {"parser-and-semantic-completion": "parser-does-not-wait-for-block-ends"}
