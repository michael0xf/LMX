<a id="reading-navigation-top"></a>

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

<a id="reading-content"></a>

# Как embeddings и vector search находят похожие слова и объекты

Embedding — числовой vector, представляющий объект для сравнения с другими. Слова, предложения или изображения получают координаты, в которых выбранная мера близости помогает искать похожее.

## Близость зависит от обучения

Модель учится отображать объекты в пространство признаков. Какой смысл имеет близость, определяется данными и задачей обучения. Два текста могут оказаться рядом из-за темы, формулировки или других признаков. Координаты обычно нельзя читать по отдельности как готовые человеческие свойства. Двумерная картинка помогает объяснить идею, но сильно упрощает настоящее пространство.

<a id="reading-connection-neural-networks"></a>

[Neural networks](../read.html?doc=html/reading/neural-networks.ru.md&lang=ru#reading-content) могут обучать embedding так, чтобы близость отражала выбранную задачу.

<a id="reading-connection-vectors-transforms"></a>

Координаты embedding образуют [vector](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru#reading-content), но смысл расстояния зависит от обучения и выбранной metric.

![Условное пространство похожести](images/embeddings-1.ru.svg)

Группы точек иллюстрируют близость; это учебная проекция, а не измеренные embeddings конкретной модели.

<a id="reading-quote-1"></a>

> Обычно это real-valued vector, кодирующий значение слова так, что близкие в vector space слова ожидаются близкими по смыслу. Word embeddings можно получать с помощью language modelling и feature learning: слова или фразы словаря отображаются в vectors of real numbers.

[Источник: Word embedding](https://en.wikipedia.org/w/index.php?title=Word_embedding&oldid=1391467987#mw-content-text).


## Поиск начинается с совместимого представления

Запрос и документы нужно представлять совместимыми embeddings. Затем расстояние или similarity ранжирует кандидатов. Нормализация и выбор metric влияют на порядок результатов; одинаковая размерность разных моделей не делает их пространства взаимозаменяемыми. Vector database хранит такие представления и помогает искать соседей, а метаданные связывают найденный vector с исходным документом.

![От вопроса к документам](images/embeddings-2.ru.svg)

Результаты поиска возвращаются к исходным документам, которые можно прочитать и проверить.

<a id="reading-quote-2"></a>

> Методы построения такого отображения включают neural networks, dimensionality reduction для word co-occurrence matrix, probabilistic models, explainable knowledge base method и явное представление через context, в котором встречаются слова.

[Источник: Word embedding](https://en.wikipedia.org/w/index.php?title=Word_embedding&oldid=1391467987#mw-content-text).


## Похожий документ ещё нужно прочитать

Nearest-neighbour search возвращает похожее по выбранной мере, а не автоматически достоверное или подходящее по всем условиям. Полезны фильтры по свойствам и дополнительная проверка найденного текста. При обновлении модели embeddings обычно пересчитывают согласованно. Для оценки поиска собирают реальные вопросы и ожидаемые полезные документы, а не судят только по красивым группам точек.

<a id="reading-sources"></a>

## Источники, переводы и права

<a id="reading-source-1"></a>

1. **Word embedding** — [выбранное место статьи](https://en.wikipedia.org/w/index.php?title=Word_embedding&oldid=1391467987#mw-content-text), [авторы и история изменений](https://en.wikipedia.org/wiki/Word_embedding?action=history). Wikipedia contributors; [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Выдержка переведена с английского для LMX; технические термины сохранены. Английский оригинал доступен по ссылке на выбранное место статьи.

<a id="reading-source-2"></a>

2. **Word embedding** — [выбранное место статьи](https://en.wikipedia.org/w/index.php?title=Word_embedding&oldid=1391467987#mw-content-text), [авторы и история изменений](https://en.wikipedia.org/wiki/Word_embedding?action=history). Wikipedia contributors; [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Выдержка переведена с английского для LMX; технические термины сохранены. Английский оригинал доступен по ссылке на выбранное место статьи.

Новые пояснения, переводы и SVG-рисунки этой страницы подготовлены для проекта LMX и доступны по [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). При распространении указывайте эту страницу, перечисленные источники, лицензию и собственные изменения. Все рисунки здесь созданы заново; изображения из чужих статей не копировались.

<details>
<summary>Все связанные материалы из справки (9)</summary>

Внешние руководства, DevDocs, исходники и репозитории сохраняют собственные лицензии. DevDocs объединяет документацию разных проектов: её условия следует смотреть у соответствующего upstream. Приведённые ниже ссылки не переносят чужую документацию или код под лицензию этой страницы.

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
