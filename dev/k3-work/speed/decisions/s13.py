ITEMS = [
("fromlmx-and-compile", "`sys.fromLmx` строит чистый граф из текста LMX; компилирует отдельный `sys.compile`", "Грамматика для файлов, текста в Message и вывода `toLmx` одна.", ["from-lmx"]),
("data-and-assignment-7", "Значения всех типов печатает и восстанавливает общий код: число байтов даёт описание типа", "", []),
("runtime-graph-api", "Интерфейс агента позволяет смотреть разрешённое состояние, вставлять исходник, копировать готовую часть и двигать конкретное исполнение", "", []),
("operators-in-sys", "Новые операторы кладутся в `sys\\` и не становятся словами языка", "", []),
]
GONE = []
RENAME = {"fromlmx-and-compile": "fromlmx-builds-compile-is-separate", "data-and-assignment-7": "values-printed-by-type-description", "runtime-graph-api": "agent-interface-to-a-running-graph", "operators-in-sys": "new-operators-live-in-sys"}
