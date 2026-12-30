# LMX Embedded для Java и Kotlin

Подключите исходники из `src/lmx` и JNA (`net.java.dev.jna:jna:5.17.0`). Задайте `LMX_LIBRARY` как абсолютный путь к библиотеке Embedded той же архитектуры, что и JVM. Путь также можно передать конструктору `new Lmx(path)`.

~~~java
import lmx.Lmx;

class Counter {
    static String increment(String source) {
        try (Lmx ctx = new Lmx(); Lmx.Value doc = ctx.read(source)) {
            try (Lmx.Value old = doc.get("count")) {
                doc.putLong("count", old.asLong() + 1);
            }
            return doc.dumps();
        }
    }
}
~~~

Для повторных запросов сохраняйте один контекст. `ctx.messageText(request)` принимает документ LMX, копирует ответ в строку и освобождает временные значения. `ctx.message(request)` возвращает документ для доступа к отдельным полям. Закрывайте все `Lmx.Value`, включая результаты поиска, через `try` с ресурсами или `use` в Kotlin. Закрытие контекста освобождает оставшиеся значения.

Вызовы одного контекста выполняются по очереди. `view()` возвращает копию байтов. После изменения документа получите нужные поля заново. Прежнее поле может вызвать `Lmx.Failure` со статусом `Lmx.Status.STALE`. Для пропуска параметра в `operate` передайте `null`, для явного значения LMX null используйте `ctx.create(Lmx.Kind.NULL)`. `loaderCheck` и `loaderApply` возвращают код загрузчика.

## Запуск из этой директории

Потребуются JDK и для второго примера Kotlin/JVM. Примеры проверяют чтение, изменение, запись и ответ на `tools/list`.

~~~sh
export LMX_LIBRARY="$HOME/LMX-Embedded/liblmx.so"
export JNA_JAR="$HOME/lib/jna-5.17.0.jar"
mkdir -p out
javac -encoding UTF-8 -cp "$JNA_JAR" -d out src/lmx/*.java Example.java
java -cp "out:$JNA_JAR" Example 7200000
kotlinc Example.kt -cp "out:$JNA_JAR" -d out/kotlin
kotlin -cp "out:$JNA_JAR:out/kotlin" ExampleKt 7200000
~~~

Первый аргумент добавляет `limit: 7200000` в миллисекундах рядом с `id` внутри `message`. Ядро применяет только увеличение лимита актора. Без аргумента поле пропускается.

Для общей проверки на Linux задайте `JNA_JAR` и выполните `sh check.sh "$HOME/LMX-Embedded"`. Вторым аргументом можно передать абсолютный путь к тестовому модулю, собранному из `tests/module.c` проекта API. Пример на Java подключит этот модуль и проверит вызов `test.answer` и выгрузку.
