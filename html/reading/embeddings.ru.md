<details>
<summary>Связанные материалы (9)</summary>

- [Исходник C: sqlite-vec.c:10149 (sqlite\_vec: sqlite3\_vec\_numpy\_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=ru#line-10149)
- [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer)
- [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math)
- [Википедия: Vector database (англ.)](https://en.wikipedia.org/wiki/Vector_database)
- [Репозиторий: sqlite\_vec](https://github.com/asg017/sqlite-vec)
- [Репозиторий: sqlite\_vec: sqlite3\_vec\_numpy\_init](https://github.com/asg017/sqlite-vec/blob/e9f598abfa0c06b328d8fe5da9c3760cce74be10/sqlite-vec.c#L10149)
- [Репозиторий: static\_embeddings](https://github.com/michael0xf/LMX/tree/39f65b1c0ce8ab1a2abaa27292e1d296ae6ecd4d/third_party/lmx_c99_compact/extensions/embeddings)
- [Википедия: База данных](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85)
- [Википедия: Векторное представление слов](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%B4%D1%81%D1%82%D0%B0%D0%B2%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D0%BB%D0%BE%D0%B2)

</details>

<a id="reading-navigation-top"></a>

**К разделам занимательного чтения:** [Измерения, пространство и обучение / Машинное обучение](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-science-learning) · [Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru#reading-connection-embeddings) · [Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru#reading-connection-embeddings) · [Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru#reading-connection-embeddings) · [Как SQL queries, indexes и transactions организуют базу данных](../read.html?doc=html/reading/sql.ru.md&lang=ru#reading-connection-embeddings) · [Как spatial grids и R-trees находят близкие объекты](../read.html?doc=html/reading/spatial-index.ru.md&lang=ru#reading-connection-embeddings)

<a id="reading-content"></a>

# Как embeddings и vector search находят похожие слова и объекты

Embedding представляет объект vector — упорядоченным набором чисел. Слова, предложения или изображения становятся точками в одном пространстве, где выбранная мера близости помогает искать похожее. Чтобы результат имел смысл, нужно знать, откуда взялись координаты и что именно измеряет расстояние.

## Близость появляется из выбранной задачи

Feature space — пространство числовых признаков, в котором сравниваются представления. Модель может учиться сближать слова с похожим context, окружением в тексте, или объекты с общими свойствами. Language modelling предсказывает элементы текста; feature learning подбирает сами признаки по данным.

Поэтому близость может отражать тему, формулировку или другую закономерность обучения. Отдельная координата обычно не имеет готового человеческого названия. Двумерный рисунок показывает идею соседства и не раскрывает все свойства настоящего пространства.

<a id="reading-connection-neural-networks"></a>

[Neural network — сеть вычислений с настраиваемыми параметрами](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru#reading-content) может обучать это отображение. В таком случае смысл соседства определяется её данными и loss, оценкой ошибки.

<a id="reading-connection-vectors-transforms"></a>

Геометрия [vectors — упорядоченных координат](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru#reading-content) объясняет длину и направление embedding. А предметный смысл расстояния приходит из обучения, а не из одних чисел.

<a id="reading-figure-1"></a>

![Условное пространство похожести](images/embeddings-1.ru.svg)

Группы точек иллюстрируют близость; это учебная проекция, а не измеренные embeddings конкретной модели.

<a id="reading-quote-1"></a>

Какие слова модель считает более похожими при сравнении по расстоянию?

> слова, которые ближе друг к другу в векторном пространстве

перевод [слова, которые ближе друг к другу в векторном…](https://en.wikipedia.org/w/index.php?title=Word_embedding&oldid=1391467987#mw-content-text).

Пусть трём словам соответствуют точки A(1, 1), B(1, 3) и C(4, 1). При измерении [расстояния по прямой](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru#reading-content) от A до B получим 2, а от A до C получим 3. Из двух кандидатов ближе B.


## Из текста получить набор координат

Token — единица текста, например слово или его часть; словарь сопоставляет ей ID, целый идентификатор. Embedding table хранит vector для каждого такого ID. Dense vector записывает все компоненты подряд; dimension — их количество — одинаково для строк одной таблицы.

Encoder — способ получить представление целого объекта — может объединять несколько token vectors. Для поиска query и documents должны использовать согласованные encoders. Одинаковая dimension у двух независимо обученных моделей ещё не делает их координаты совместимыми.

<a id="reading-connection-unicode-text"></a>

Границы token выбирает encoder; они не обязаны совпадать с [Unicode graphemes, видимыми единицами текста](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru#reading-content), или bytes. Поэтому ID token нельзя понимать как позицию символа в строке.

<a id="reading-figure-2"></a>

![От вопроса к документам](images/embeddings-2.ru.svg)

Результаты поиска возвращаются к исходным документам, которые можно прочитать и проверить.

<a id="reading-quote-3"></a>

> Превращает неотрицательные целые индексы в dense vectors фиксированного размера.

перевод [Превращает…](https://keras.io/api/layers/core_layers/embedding/#embedding-class).


## Что теряется при усреднении векторов

Mean pooling усредняет vectors по каждой координате. Для (3, 0) и (0, 3) получается (1.5, 1.5). Normalization здесь приводит длину к 1, сохраняя направление: результат равен (1/√2, 1/√2). Для нулевого vector такая операция требует отдельного соглашения.

Перестановка двух tokens не меняет их среднее. Это ограничение данного encoder. Равным образом nearest-neighbour search — поиск ближайших представлений — не проверяет фактическую достоверность текста. Metadata filters отбирают по обычным свойствам, например дате, как на рисунке.

<a id="reading-connection-spatial-index"></a>

У [spatial index — поиска по областям](../read.html?doc=html/reading/spatial-index.ru.md&lang=ru#reading-content) есть похожее разделение работы: быстрый отбор кандидатов и последующая проверка. В поиске текста такая проверка включает чтение найденного документа.

<a id="reading-figure-3"></a>

![Ближайший документ может не пройти условие](images/embeddings-3.ru.svg)

Условный Candidate A имеет больший similarity score, но относится к 2020 году и не проходит условие запроса. Candidate B проходит фильтр 2026 года, однако его исходный текст всё равно нужно прочитать и проверить.

<a id="reading-example-embeddings-lmx-1"></a>

### Как усреднить векторы двух токенов и нормировать результат

table содержит два vectors (3, 0) и (0, 3), ids=[0, 1] выбирает оба. Dimension равна 2, включено усреднение с normalization.

```lmx
out :[2]float
Standard\assert(ml.embedding\lmx_static_embeddings_encode_ids(@table @ids[0] 2 1 @out[0] 2) = StaticEmbeddingsNative.okay())
Standard\assert(math.fabsf(out[0] - 0.7071067811865475) < 1e-6)
Standard\assert(math.fabsf(out[1] - out[0]) < 1e-6)
Standard\assert(math.fabsf(out[0] * out[0] + out[1] * out[1] - 1) < 1e-6)
```

Две координаты совпадают и близки к 1/√2; сумма их квадратов подтверждает единичную длину.

Полный пример: [more\_science\_mean\_token\_vector.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_mean_token_vector.lm3&lang=ru#line-16).

<a id="reading-figure-4"></a>

![Усреднить и normalize два tokens](images/embeddings-4.ru.svg)

Output (1/√2,1/√2) имеет длину 1.

## Выбрать, какую близость измерять

L2 distance — обычная геометрическая длина разности vectors. Между (1, 2) и (4, 6) получается √(3²+4²) = 5. Cosine similarity сравнивает направления через cosine угла; cosine distance часто определяется как 1 минус эта величина. Изменение длины ненулевого vector тогда не меняет его направление.

Vector database хранит представления и помогает искать соседей. SQLite с расширением sqlite-vec позволяет вычислить расстояние прямо в запросе. Выбранная мера и normalization входят в соглашение о поиске, а не подменяют смысл модели.

<a id="reading-connection-sql"></a>

В [SQL — языке запросов к таблицам](../read.html?doc=html/reading/sql.ru.md&lang=ru#reading-content) similarity можно сочетать с обычными условиями по дате или языку. Найденный vector остаётся связан с записью исходного документа.

<a id="reading-quote-2"></a>

> Вычисляет cosine distance между vectors a и b.

перевод [Вычисляет cosine distance между vectors a и b…](https://alexgarcia.xyz/sqlite-vec/api-reference.html#vec-distance-cosine-a-b).


<a id="reading-example-embeddings-lmx-2"></a>

### Как вычислить расстояние в SQLite

Создаётся SQLite database в памяти, к ней подключается sqlite-vec. Query запрашивает L2 distance для двух заданных vectors.

```lmx
Standard\assert(db.sql\open(":memory:", @database) = SqliteNative.SQLITE_OK())
Standard\assert(db.sql\vector\sqlite3_vec_init(database, 0, 0) = SqliteNative.SQLITE_OK())
Standard\assert(db.sql\prepare_v2(database, "SELECT vec_distance_L2('[1,2]', '[4,6]')", -1, @query, 0) = SqliteNative.SQLITE_OK())
Standard\assert(db.sql\step(query) = SqliteNative.SQLITE_ROW() && db.sql\column_double(query, 0) = 5.0)
Standard\assert(db.sql\step(query) = SqliteNative.SQLITE_DONE())
Standard\assert(db.sql\finalize(query) = SqliteNative.SQLITE_OK() && db.sql\close(database) = SqliteNative.SQLITE_OK())
```

Результат равен 5. После чтения строки проверяется завершение запроса и закрывается database.

Полный пример: [more\_data\_sqlite\_vec\_distance.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_sqlite_vec_distance.lm3&lang=ru#line-10).

<a id="reading-figure-5"></a>

![Distance внутри SQLite](images/embeddings-5.ru.svg)

L2 distance между (1,2) и (4,6) равен 5.

## Вернуться от чисел к найденному объекту

В последнем примере обычная геометрия отдельно показывает length и direction. Difference — разность координат — имеет длину 5; normalization делает её длину равной 1, а умножение на 2 задаёт шаг в том же направлении. Для этого не требуется языковая модель.

В поиске следующий шаг другой: открыть исходный документ, связанный с найденным vector, и проверить его пригодность. При смене модели представления пересчитывают согласованно. Качество оценивают по реальным вопросам и полезным документам, а не только по привлекательным группам на рисунке.

<a id="reading-example-embeddings-lmx-3"></a>

### Длина и направление вектора

start=(1, 2, 3), target=(4, 6, 3). difference, direction и step выделены для последовательных результатов.

```lmx
math.linear\linmath\vec3_sub(difference target start)
distance :float math.linear\vec3_len(difference)
Standard\assert(distance > 0.0)
math.linear\linmath\vec3_norm(direction difference)
math.linear\linmath\vec3_scale(step direction 2.0)
```

Вычитаем координаты и получаем `(3, 4, 0)`. Длина [вектора](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru#reading-content) равна 5. После деления на 5 и умножения на 2 шаг будет `(6/5, 8/5, 0)`. Проверьте его длину по квадратам координат. Их сумма равна `(36 + 64) / 25 = 4`, значит длина равна 2.

Если начало и цель совпадают, длина разности равна нулю. Именно здесь нужна проверка перед делением.

Полный пример: [linmath-unit-direction.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-unit-direction.lm3&lang=ru#line-13).

<a id="reading-figure-6"></a>

![Length и direction отдельно](images/embeddings-6.ru.svg)

Это geometric illustration normalization, без языковой embedding model.

<a id="reading-navigation-bottom"></a>

**К разделам занимательного чтения:** [Измерения, пространство и обучение / Машинное обучение](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-science-learning) · [Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru#reading-connection-embeddings) · [Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru#reading-connection-embeddings) · [Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru#reading-connection-embeddings) · [Как SQL queries, indexes и transactions организуют базу данных](../read.html?doc=html/reading/sql.ru.md&lang=ru#reading-connection-embeddings) · [Как spatial grids и R-trees находят близкие объекты](../read.html?doc=html/reading/spatial-index.ru.md&lang=ru#reading-connection-embeddings)

<details>
<summary>К разделам полной справки (8)</summary>

**embeddings:static\_embeddings — справка по методам**

- [lmx\_embedding\_status\_string](../read.html?doc=docs/core_catalog/bindings/help/embeddings_static_embeddings.ru.md&lang=ru#method-capi_2d81a5a9e0f0d3cc)
- [lmx\_static\_embeddings\_encode\_ids](../read.html?doc=docs/core_catalog/bindings/help/embeddings_static_embeddings.ru.md&lang=ru#method-capi_1366d11eaa6d7b12)

**sqlite\_vec:sqlite\_vec — справка по методам**

- [sqlite3\_vec\_init](../read.html?doc=docs/core_catalog/bindings/help/sqlite_vec_sqlite_vec.ru.md&lang=ru#method-capi_ed587c8c4b279f1f)
- [sqlite3\_vec\_numpy\_init](../read.html?doc=docs/core_catalog/bindings/help/sqlite_vec_sqlite_vec.ru.md&lang=ru#method-capi_5cbd69000ecd14bb)

**Векторный поиск в SQL**

- [sqlite3\_vec\_init](../read.html?doc=html/operators/db-sql-vector.ru.md&lang=ru#reading-method-capi_ed587c8c4b279f1f)
- [sqlite3\_vec\_numpy\_init](../read.html?doc=html/operators/db-sql-vector.ru.md&lang=ru#reading-method-capi_5cbd69000ecd14bb)

**Векторные представления**

- [lmx\_embedding\_status\_string](../read.html?doc=html/operators/ml-embedding.ru.md&lang=ru#reading-method-capi_2d81a5a9e0f0d3cc)
- [lmx\_static\_embeddings\_encode\_ids](../read.html?doc=html/operators/ml-embedding.ru.md&lang=ru#reading-method-capi_1366d11eaa6d7b12)

</details>

<a id="reading-sources"></a>

Источники, переводы и права

<a id="reading-source-1"></a>

1. Word embedding — перевод [слова, которые ближе друг к другу в векторном…](https://en.wikipedia.org/w/index.php?title=Word_embedding&oldid=1391467987#mw-content-text).

<a id="reading-source-2"></a>

2. sqlite-vec: cosine distance — перевод [Вычисляет cosine distance между vectors a и b…](https://alexgarcia.xyz/sqlite-vec/api-reference.html#vec-distance-cosine-a-b).

<a id="reading-source-3"></a>

3. Keras: Embedding layer — перевод [Превращает…](https://keras.io/api/layers/core_layers/embedding/#embedding-class).

<details>
<summary>Связанные материалы (9)</summary>

- [Исходник C: sqlite-vec.c:10149 (sqlite\_vec: sqlite3\_vec\_numpy\_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=ru#line-10149)
- [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer)
- [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math)
- [Википедия: Vector database (англ.)](https://en.wikipedia.org/wiki/Vector_database)
- [Репозиторий: sqlite\_vec](https://github.com/asg017/sqlite-vec)
- [Репозиторий: sqlite\_vec: sqlite3\_vec\_numpy\_init](https://github.com/asg017/sqlite-vec/blob/e9f598abfa0c06b328d8fe5da9c3760cce74be10/sqlite-vec.c#L10149)
- [Репозиторий: static\_embeddings](https://github.com/michael0xf/LMX/tree/39f65b1c0ce8ab1a2abaa27292e1d296ae6ecd4d/third_party/lmx_c99_compact/extensions/embeddings)
- [Википедия: База данных](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85)
- [Википедия: Векторное представление слов](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%B4%D1%81%D1%82%D0%B0%D0%B2%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D0%BB%D0%BE%D0%B2)

</details>


Wikipedia contributors: [Word embedding — авторы и история изменений](https://en.wikipedia.org/wiki/Word_embedding?action=history). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

Alex Garcia: [sqlite-vec: cosine distance](https://alexgarcia.xyz/sqlite-vec/api-reference.html). [Условия источника](https://alexgarcia.xyz/sqlite-vec/api-reference.html#vec-distance-cosine-a-b).

Keras contributors: [Keras: Embedding layer](https://keras.io/api/layers/core_layers/embedding/).

текст, переводы и рисунки этой страницы созданы для проекта LMX и доступны по [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). При распространении указывайте эту страницу, лицензию и собственные изменения.
