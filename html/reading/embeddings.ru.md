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

**К разделам занимательного чтения:** [Измерения, пространство и обучение / Машинное обучение](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-science-learning) · [Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru#reading-connection-embeddings) · [Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru#reading-connection-embeddings)

<a id="reading-content"></a>

# Как embeddings и vector search находят похожие слова и объекты

Embedding — числовой vector, представляющий объект для сравнения с другими. Слова, предложения или изображения получают координаты, в которых выбранная мера близости помогает искать похожее.

## Близость зависит от обучения

Модель учится отображать объекты в feature space — систему числовых координат, в которой сравниваются их представления. Какой смысл имеет близость, определяется данными и задачей обучения. Два текста могут оказаться рядом из-за темы, формулировки или других признаков. Координаты обычно нельзя читать по отдельности как готовые человеческие свойства. Двумерная картинка помогает объяснить идею, но сильно упрощает настоящее пространство.

<a id="reading-connection-neural-networks"></a>

[Neural networks](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru#reading-content) могут обучать embedding так, чтобы близость отражала выбранную задачу.

<a id="reading-connection-vectors-transforms"></a>

Координаты embedding образуют [vector](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru#reading-content), но смысл расстояния зависит от обучения и выбранной metric.

<a id="reading-figure-1"></a>

![Условное пространство похожести](images/embeddings-1.ru.svg)

Группы точек иллюстрируют близость; это учебная проекция, а не измеренные embeddings конкретной модели.

<a id="reading-quote-1"></a>

> Обычно это real-valued vector, кодирующий значение слова так, что близкие в vector space слова ожидаются близкими по смыслу. Word embeddings можно получать с помощью language modelling и feature learning: слова или фразы словаря отображаются в vectors of real numbers.

перевод [Обычно это real-valued vector, кодирующий значение слова так…](https://en.wikipedia.org/w/index.php?title=Word_embedding&oldid=1391467987#mw-content-text).


## Поиск начинается с совместимого представления

Запрос и документы нужно представлять совместимыми embeddings. Затем расстояние или similarity ранжирует кандидатов. Normalization приводит vectors к выбранному масштабу, часто к единичной длине. Она и выбор metric, правила вычисления расстояния, влияют на порядок результатов; одинаковая размерность разных моделей не делает их пространства взаимозаменяемыми. Vector database хранит такие представления и помогает искать соседей, а метаданные связывают найденный vector с исходным документом.

<a id="reading-figure-2"></a>

![От вопроса к документам](images/embeddings-2.ru.svg)

Результаты поиска возвращаются к исходным документам, которые можно прочитать и проверить.

<a id="reading-quote-2"></a>

> Методы построения такого отображения включают neural networks, dimensionality reduction для word co-occurrence matrix, probabilistic models, explainable knowledge base method и явное представление через context, в котором встречаются слова.

перевод [Методы построения такого отображения включают neural networks, dimensionality…](https://en.wikipedia.org/w/index.php?title=Word_embedding&oldid=1391467987#mw-content-text).


## Похожий документ ещё нужно прочитать

Nearest-neighbour search возвращает похожее по выбранной мере, а не автоматически достоверное или подходящее по всем условиям. Полезны фильтры по свойствам и дополнительная проверка найденного текста. При обновлении модели embeddings обычно пересчитывают согласованно. Для оценки поиска собирают реальные вопросы и ожидаемые полезные документы, а не судят только по красивым группам точек.

<a id="reading-figure-3"></a>

![Ближайший документ может не пройти условие](images/embeddings-3.ru.svg)

Условный Candidate A имеет больший similarity score, но относится к 2020 году и не проходит условие запроса. Candidate B проходит фильтр 2026 года, однако его исходный текст всё равно нужно прочитать и проверить.

<a id="reading-example-embeddings-lmx-1"></a>

### Усреднить и normalize два tokens

table содержит vectors (3,0),(0,3); ids=[0,1], dimension=2.

```lmx
out :[2]float
Standard\assert(ml\embedding\lmx_static_embeddings_encode_ids(@table @ids[0] 2 1 @out[0] 2) = StaticEmbeddingsNative\okay())
Standard\assert(math\fabsf(out[0] - 0.7071067811865475) < 1e-6)
Standard\assert(math\fabsf(out[1] - out[0]) < 1e-6)
Standard\assert(math\fabsf(out[0] * out[0] + out[1] * out[1] - 1) < 1e-6)
```

Output (1/√2,1/√2) имеет длину 1.

Пример и операции: [more\_science\_mean\_token\_vector.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_mean_token_vector.lm3&lang=ru#line-16) · [ml\\embedding\\lmx\_static\_embeddings\_encode\_ids](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-244) · [math\\fabsf](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-36891).

<a id="reading-figure-4"></a>

![Усреднить и normalize два tokens](images/embeddings-4.ru.svg)

Output (1/√2,1/√2) имеет длину 1.

## Mean pooling можно посчитать вручную

В примере token vectors (3, 0) и (0, 3) дают mean (1.5, 1.5). Normalization — приведение длины к 1 — превращает его в (1/√2, 1/√2). Такое mean pooling, усреднение нескольких vectors, не сохраняет порядок tokens: перестановка не изменит результат. Это конкретное ограничение выбранного encoder, а не свойство всех embeddings.

<a id="reading-quote-3"></a>

> Вычисляет cosine distance между vectors a и b.

перевод [Вычисляет cosine distance между vectors a и b…](https://alexgarcia.xyz/sqlite-vec/api-reference.html#vec-distance-cosine-a-b).


<a id="reading-example-embeddings-lmx-2"></a>

### Distance внутри SQLite

database и query объявлены; sqlite-vec extension подключается к этой database.

```lmx
Standard\assert(db\sql\open(":memory:", @database) = SqliteNative\SQLITE_OK())
Standard\assert(db\sql\vector\sqlite3_vec_init(database, 0, 0) = SqliteNative\SQLITE_OK())
Standard\assert(db\sql\prepare_v2(database, "SELECT vec_distance_L2('[1,2]', '[4,6]')", -1, @query, 0) = SqliteNative\SQLITE_OK())
Standard\assert(db\sql\step(query) = SqliteNative\SQLITE_ROW() && db\sql\column_double(query, 0) = 5.0)
Standard\assert(db\sql\step(query) = SqliteNative\SQLITE_DONE())
Standard\assert(db\sql\finalize(query) = SqliteNative\SQLITE_OK() && db\sql\close(database) = SqliteNative\SQLITE_OK())
```

L2 distance между (1,2) и (4,6) равен 5.

Пример и операции: [more\_data\_sqlite\_vec\_distance.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_sqlite_vec_distance.lm3&lang=ru#line-10) · [db\\sql\\open](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-24497) · [db\\sql\\vector\\sqlite3\_vec\_init](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-31117) · [db\\sql\\prepare\_v2](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-25593) · [db\\sql\\step](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28921) · [db\\sql\\column\_double](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-27460) · [db\\sql\\finalize](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-29011) · [db\\sql\\close](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-28372).

<a id="reading-figure-5"></a>

![Distance внутри SQLite](images/embeddings-5.ru.svg)

L2 distance между (1,2) и (4,6) равен 5.

## Distance и поиск требуют общей договорённости

L2 distance между (1, 2) и (4, 6) равен 5. Cosine distance сравнивает направления и иначе относится к длине vectors. В vector database, хранилище с поиском по vectors, query и documents должны использовать одну совместимую embedding model и dimension. Metadata filters, ограничения по обычным полям, дополняют близость: соседний по смыслу документ может иметь неподходящую дату, язык или источник.

<a id="reading-example-embeddings-lmx-3"></a>

### Length и direction отдельно

start=(1,2,3), target=(4,6,3); output vectors объявлены.

```lmx
math\linear\linmath\vec3_sub(difference target start)
distance :float math\linear\vec3_len(difference)
Standard\assert(distance > 0.0)
math\linear\linmath\vec3_norm(direction difference)
math\linear\linmath\vec3_scale(step direction 2.0)
```

Это geometric illustration normalization, без языковой embedding model.

Пример и операции: [linmath-unit-direction.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-unit-direction.lm3&lang=ru#line-13) · [math\\linear\\linmath\\vec3\_sub](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33557) · [math\\linear\\vec3\_len](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33735) · [math\\linear\\linmath\\vec3\_norm](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33504) · [math\\linear\\linmath\\vec3\_scale](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33517).

<a id="reading-figure-6"></a>

![Length и direction отдельно](images/embeddings-6.ru.svg)

Это geometric illustration normalization, без языковой embedding model.

<a id="reading-navigation-bottom"></a>

**К разделам занимательного чтения:** [Измерения, пространство и обучение / Машинное обучение](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-science-learning) · [Как tensors, layers и learning формируют neural-network predictions](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru#reading-connection-embeddings) · [Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru#reading-connection-embeddings)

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

1. Word embedding — перевод [Обычно это real-valued vector, кодирующий значение слова так…](https://en.wikipedia.org/w/index.php?title=Word_embedding&oldid=1391467987#mw-content-text).

<a id="reading-source-2"></a>

2. Word embedding — перевод [Методы построения такого отображения включают neural networks, dimensionality…](https://en.wikipedia.org/w/index.php?title=Word_embedding&oldid=1391467987#mw-content-text).

<a id="reading-source-3"></a>

3. sqlite-vec: cosine distance — перевод [Вычисляет cosine distance между vectors a и b…](https://alexgarcia.xyz/sqlite-vec/api-reference.html#vec-distance-cosine-a-b).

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

текст, переводы и рисунки этой страницы созданы для проекта LMX и доступны по [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). При распространении указывайте эту страницу, лицензию и собственные изменения.
