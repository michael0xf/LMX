# INSTANCE-OWNS-20261229 (finder, для fable_pc; срочно, часть 1 — книги семантики и DECISIONS)

Вопрос: `Model: detail: n :int 7`; `xs :[2]Model` — чем владеет `xs[0]`: своими записями `detail` или общими с образцом `Model`? То же для `m :Model` и для кадра вызова с вложенной структурой в DATA.

## Главные фразы (дословно, файл:строка, дата)

- **html/LMX_semantics.ru.md:487** (дата в книге не указана): «Здесь `Holder\model` — переменная-указатель с требованием `Model`. Обычная вложенная структура `Model:` остаётся структурой; наличие её головы не объявляет переменную типа Model. Для переменных со структурными значениями используются типизированные указатели и `lmx`.»
- **html/LMX_semantics.en.md:434** (то же место книги): «Ordinary `Struct:` declares a user Structure in DATA and does not turn unknown atoms into variables of type Struct. Variables holding structured values use `lmx` or typed pointers.»
- **html/LMX_semantics.ru.md:2007** / **en:2007**: «Объявление указателя создаёт лишь его место и необходимые описания типа, не целевой экземпляр массива.»
- **html/LMX_semantics.en.md:3643**: «The Structure still has its own fields, internal tree and CODE namespace.» (о Structure без родителя; дата —).
- **html/LMX_semantics.ru.md:1602** / **en:1602**: «Формал-Array получает копию элементов, формал-указатель сохраняет общую цель — alias. `copy` копирует адреса; `merge` делает глубокую копию графа с сохранением внутренних связей.»
- **html/LMX_semantics.ru.md:2441** (copy/merge): «`copy` сохраняет адреса целевых записей: новые поля продолжают ссылаться на существующие объекты. `merge` создаёт глубокую копию и ведёт общую карту «исходный объект → его копия».»
- **html/LMX_semantics.ru.md:2605** (merge): «Одна общая карта охватывает все источники и поля: одна исходная цель получает одну копию, а циклы сохраняются.»
- **docs/DECISIONS.md:1078** (дата: 23 декабря 2026; что копируется, уточнено 28 декабря): «Новый Thread получает глубокую копию структуры в своей арене, как у `merge`: саму структуру, цели её ссылок и то, что называет её код у своих владельцев, какими они были при создании. Кадр создателя не копируется.»
- **docs/DECISIONS.md:384** (24 и 26 декабря 2026): «Объявление локального массива стоит в графе вместе со своим типом и элементами, где бы ни лежал экземпляр вызова.»
- **docs/DECISIONS.md:490** (28 декабря 2026; слова автора, абзац `prototype` в путеводителе): «Граф там используется как прототип класса и как статический объект практически. Без него язык не будет правильно работать.» (это слова про граф, не про `xs[0]`).
- **html/LMX_semantics.en.md:113**: «An Array stores elements of its declared type directly» (элементы массива хранятся непосредственно, без отдельной структуры на каждый элемент — это про Array примитивов; для Array структур в книге прямой фразы нет).

## Что не найдено (часть 1)

- **Прямой фразы «`xs[0]` владеет своими записями вложенной структуры `detail`» или «элемент массива структур — собственный экземпляр» в книгах семантики и DECISIONS не найдено.** Ближе всего — ru:487 (вложенная структура не объявляет переменную типа) и DECISIONS:1078 (глубокая копия только при Thread; кадр создателя не копируется).
- Для `m :Model` (переменная-структура без `@`) прямой фразы о владении нет; ru:487 говорит, что переменных со структурными значениями без указателя/`lmx` не объявляют.
- Для кадра вызова с вложенной структурой в DATA — ближайшее: ru:1018 / en:1018 («Модель кадра различает собственное место объявленного входа и место внешней лексической переменной») и en:3717–3720 («An **own place** belongs to this call. It corresponds to a DATA input or CODE local.»). Прямо про вложенную структуру в кадре не сказано.
- Книги семантики и DECISIONS не говорят «deep vs shallow» для экземпляра при создании (`:[2]Model`); глубокая/поверхностная копия упомянута только для copy/merge и для Thread.

Часть 2 (вложенная структура при создании экземпляра/кадра, слова про прототип в guide, ARRAY_STORAGE, kernel-implementation, L2_spec, LMX_blog, provenance) — будет вторым коммитом.

## Часть 2 — остальное (guide, ARRAY_STORAGE, kernel-implementation, L2_spec, LMX_blog, provenance)

- **html/LMX_semantics_guide.en.md:673** (о вызове и экземплярах): «A reader who knows classes will recognise the work with instances here: every call gets places of its own, as an instance gets fields of its own. The difference is that LMX has no separate class. The description is itself an object in the graph, a `prototype`, the object that others are made after: the written Structure `Shared` exists and keeps its `x :int 1`. A call makes a temporary frame after it, and the prototype itself changes only through an explicit path into the graph…» (ru: html/LMX_semantics_guide.ru.md:673 — то же по смыслу).
- **html/LMX_semantics_guide.en.md:1590** (пример `Demo\run`): «Demo\run returns 30: first reads its own 10, and second its own 20. The later source write of 99 changes neither result. A shallow copy would retain the shared source records.» — здесь прямо названо «поверхностная копия» (shallow copy) для копируемых записей DATA.
- **html/LMX_semantics_guide.en.md:1592**: «In each result, the copied read uses its own copied DATA owner, whose payload is 10 or 20. The outer result group only holds references in its own cells. It neither repeats the deep copy nor becomes those…»
- **docs/spec/ARRAY_STORAGE.ru.md:5** (спецификация хранения, дата в файле не указана): «При создании значения массива создаётся **дескриптор** — запись с параметрами этого экземпляра. Даже у явно пустого массива есть дескриптор.»
- **docs/spec/ARRAY_STORAGE.ru.md:215**: «Несколько допустимых указателей могут адресовать один экземпляр.»
- **LMX_blog/2026-12-25-write-into-the-graph-leading-backslash.md:29** (25 декабря 2026): «Это похоже на работу с экземплярами класса, только у нас "класс" это статический объект-прототип.»
- **docs/spec/kernel-implementation** и **L2_spec_{ru,en}** — по словам «экземпляр/вложенная/глубокая/поверхностная/прототип» отдельных фраз о владении элементами массива структур не найдено (проверены совпадения с «экземпляр» — только дескрипторы массивов и заголовки).
- **provenance/semantics-sources/l1.txt** — «prototype» в значении прототипа записи (слово `prototype`) встречается как термин L1-прототипа, не как образец структуры для экземпляров массива; не брал как ответ.

## Что не найдено (часть 2)

- Прямой фразы о том, что элемент `[]Model` (массив структур) владеет своими записями `detail` собственно, или что у каждого элемента — собственная копия `detail` при создании экземпляра `:[2]Model`, в книгах, спецификации, журнале и provenance не найдено.
- «Глубокая или поверхностная» копия при создании экземпляра (не при copy/merge и не при Thread) — не найдено.
- Для кадра вызова с вложенной структурой в DATA прямой фразы о владении вложенными записями нет; есть общее правило «каждый вызов получает собственные места» (guide:673).
