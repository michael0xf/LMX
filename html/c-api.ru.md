# API встраиваемой библиотеки

В своём приложении вы можете использовать все возможности LMX. Например, можно создать микросервис или хранить данные в формате LMX.

Рассмотрим, как использовать LMX для описания данных. Чтобы изменить настройку, достаточно найти поле по имени, присвоить ему новое значение и сохранить документ. В таблице можно выбрать строки по ключу и подсчитать сумму значений в столбце. В документе Mix можно поставить закладку и скопировать фрагмент вместе с пометками.

Программа должна помнить, сколько писем она напечатала. Для этого ей понадобилась одна переменная. На следующий день выяснилось, что письма надо считать по отделам. Переменной понадобилась таблица. А в пятницу бухгалтерия попросила эту таблицу прислать.

Можно заранее договориться с бухгалтерией, что́ она попросит в следующую пятницу. Можно с самого начала положить счётчик в документ LMX.

Для работы с документами из C и Python служит API встраиваемой библиотеки. Все его функции перечислены в [заголовочном файле для C](c-api/lmx.h). Для счётчика нам понадобятся пять.

[Поля](#fields) · [Таблицы и CSV](#tables) · [Документ Mix](#mix) · [Операции над документом](#recipes) · [Вызов метода](#methods) · [Сеть и загрузчик](#loader) · [Подключаемые функции](#optional) · [Каталог библиотек](#catalog) · [Python](#python)

<a id="fields"></a>
## Что можно сделать сразу

### Счётчик, который ещё ничего не насчитал

Документ LMX пока состоит из одной строки.

```lmx
count: 0
```

Прочитаем его из памяти, найдём поле по имени, получим число, прибавим единицу и запишем документ обратно в память. Исходная строка останется целой. Как назвать файл и где его хранить, решает приложение.

```c
doc = lmx_read(c, "count: 0\n", 9);
if (!doc) goto error;
field = lmx_get(doc, "count");
if (!field || lmx_as_long(field, &count) != LMX_OK)
    goto error;
if (count == LONG_MAX) goto overflow;
if (lmx_put_long(doc, "count", count + 1) != LMX_OK)
    goto error;
text = lmx_write(doc);
if (!text) goto error;
```

У нас получилось `count: 1`. В первом вызове девятка — число байтов, включая перевод строки. В [полном примере на C](c-api/example.c) за программиста их считает `sizeof`.

Любопытно, что у нас теперь есть ответ и на вопрос «А счётчик вообще был?». Если поля нет, `lmx_get` вернёт пустой указатель, а `lmx_status(c)` — `LMX_NOT_FOUND`. Нулевое значение, пустая строка и пустая структура `count:` дают три разных результата. Ни один из них не означает, что поля нет. [Как отличить отсутствие от нуля](operators/maybe.ru.md) · [Поиск по имени](reading/maps-hashes.ru.md#reading-content).

`c` — контекст, в нём библиотека хранит состояние данного приложения. Его создаёт `lmx_open(LMX_ABI_1)`. **ABI** задаёт, как уже скомпилированные программа и библиотека передают друг другу аргументы. Число 1 выбирает версию этого соглашения.

`doc`, `field` и `text` служат для обращения к значениям. Закончив работу с каждым, вызовите `lmx_release`, в конце — `lmx_close(c)`. Из `text` функция `lmx_view` выдаёт адрес и число байтов. Успейте их записать или скопировать до освобождения `text`. [Как долго живут данные](reading/memory.ru.md#reading-content) · [Перенос программы на C](reading/portable-c.ru.md#reading-content).

### Что делать, если полей с таким именем три

В письме могут быть три адресата. На этом основании почтальон ещё не получил права выбросить двух из них.

- `lmx_get(letter, "to")` ищет единственное поле. При повторе имени он сообщит о неоднозначности.
- `lmx_nth(letter, "to", 2, 1)` находит второго адресата. Здесь 2 — длина имени, 1 — номер вхождения. Нумерация начинается с нуля.
- `lmx_count`, `lmx_key` и `lmx_at` позволяют обойти все поля в исходном порядке. Это пригодится и для полей без имени.
- `lmx_put` заменяет единственное поле или создаёт новое, `lmx_append` добавляет ещё одно, `lmx_erase` удаляет по номеру. После изменения заново найдите нужное поле.

[Структуры и граф](operators/graph.ru.md#base-field-paths) · [Порядок элементов в списке](reading/arrays-lists.ru.md#reading-content).

<a id="tables"></a>
## А теперь по отделам

```lmx
mail:
    columns: id department sent
    rows:
        1 "Отдел снабжения"  12
        2 "Бухгалтерия"       7
        3 "Приёмная, этаж 2"  4
```

Это уже [таблица LMX](read.html?doc=semantics&lang=ru#registries). В `columns` три столбца, в `rows` девять ячеек, значит, три строки. Ключом служит первый столбец. Для ровного счёта нужно 23 конверта. Для четвёртого отдела нужно дописать три значения.

Прочитаем эту ведомость тем же `lmx_read` в новый `doc`. Для целой группы однотипных действий удобно иметь один вызов. У `lmx_do` четыре аргумента — контекст, имя операции, исходные данные и параметры. Результат снова можно передать любой подходящей функции.

```c
static const char sum_sent[] = "column: \"sent\"\n";
mail = lmx_get(doc, "mail");
if (!mail) goto error;
t = lmx_do(c, "table.open", mail, NULL);
if (!t) goto error;
opt = lmx_read(c, sum_sent, sizeof sum_sent - 1);
if (!opt) goto error;
sum = lmx_do(c, "table.sum", t, opt);
if (!sum || lmx_as_long(sum, &total) != LMX_OK)
    goto error;
```

`table.open` проверяет форму таблицы и запоминает расположение столбцов. Переписывать девять ячеек ему незачем. Параметры для `table.sum` мы тоже написали на LMX. Теперь в переменной `total` лежит 23.

- **Заглянуть в одну клетку.** Для `table.cell` укажите строку с номером 1 и столбец `sent`. Получите 7. А если бухгалтерию передвинули в конец списка? Тогда `table.find` по ключу 2 отыщет её на новом месте. Он выдаёт номера всех подходящих строк.
- **Отобрать должников.** Допустим, каждый отдел должен был разослать хотя бы пять писем. `table.where` с условием «`sent` меньше 5» выдаст номер 2. Это третья строка, ключ у неё 3. В приёмной уже приготовили пятое письмо. Оно к нам.
- **Составить отчёт.** `table.column` выдаёт один столбец. `table.order` возвращает номера строк в порядке сортировки. Передайте их и нужные имена столбцов в `table.select`. Можно получить две ведомости, по алфавиту и по числу писем, сохранив исходную в порядке поступления.
- **Вести справочник.** В ячейке LMX может лежать целая структура или ссылка на неё. Вместо названия отдела можно хранить его карточку с адресом и телефоном. Чтобы напечатать адреса, выберите из карточек нужные поля.

[Таблицы и провайдеры на примерах](read.html?doc=guide&lang=ru#tables-and-registries) · [Обращение к элементу](operators/seq.ru.md#base-array-access) · [Электронные таблицы](reading/spreadsheets.ru.md#reading-content).

### В каком виде послать ведомость

Бухгалтерия просила таблицу. Ни слова о том, что ей заодно хотелось бы получить и нашу программу. Запишем исходную ведомость в **CSV** — текстовый файл, в котором значения разделены запятыми.

```c
csv = lmx_do(c, "csv.write", t, NULL);
if (!csv) goto error;
```

```text
id,department,sent
1,Отдел снабжения,12
2,Бухгалтерия,7
3,"Приёмная, этаж 2",4
```

Обратите внимание на третью строку. В приёмной попросили ещё одну запятую. Если просто склеить значения через запятую, в приёмной появится и четвёртый столбец. Поэтому при записи поле взято в кавычки. А кавычка внутри такого поля записывается дважды.

Для табуляции достаточно заменить разделитель. Без описания типов `csv.read` оставит почтовый индекс `00120` строкой. С описанием можно сразу прочитать `sent` как число. Для карточки из предыдущего примера сначала придётся выбрать столбцы, которые поместятся в плоскую таблицу. [Работа с файлами](operators/fs.ru.md).

<a id="mix"></a>
## Документ Mix на письменном столе

У секретаря два карандаша. Красным он отмечает срочные письма, синим — что надо перепроверить. Одно и то же место можно подчеркнуть дважды. Попробуйте теперь стереть красную черту, не задев синей.

```lmx
{style: urgent}
recipient: "Снабжение"
{color: blue}
subject: "Куда делись 23 конверта?"
{end: urgent}
copies: 2
{end: blue}
```

Программа, которая печатает письмо, читает три поля. Редактору, кроме того, нужны [метки Mix](read.html?doc=grammar&lang=ru#mix). Каждая пара фигурных скобок заключает в себе маленький документ LMX. Над темой письма действуют обе метки. Перед числом экземпляров мы закрыли первую, и осталась вторая. В этом и состоит удобство [пересекающихся интервалов](read.html?doc=semantics&lang=ru#mix).

- **Открыть и осмотреть.** `mix.open` читает документ вместе с разметкой. `mix.at` перечисляет пометки в заданном месте, `mix.ranges` выдаёт таблицу интервалов с их границами и содержимым. Строки этой таблицы можно отобрать и отсортировать теми же функциями, что и ведомость.
- **Поставить закладку.** `mix.cursor` отмечает промежуток между ячейками. Вставим перед темой ещё одну строку с помощью `mix.splice`. Чтобы закладка осталась у темы, при вставке точно на её место выберем правую сторону. Если вставлять часто, арифметику пусть ведёт библиотека.
- **Выделить и скопировать.** `mix.mark` ставит пометку между двумя курсорами. Так можно снабдить замечанием одну строку ведомости. `mix.slice` копирует выделенный фрагмент вместе с попавшими в него частями пометок. `mix.write` записывает документ с разметкой.

Всё это можно проделать в памяти и сохранить в местном файле. Ячейка сама может содержать документ. Адрес `3.17.4` указывает его [место среди других ячеек](read.html?doc=semantics&lang=ru#worldwide), а путь к полю внутри документа выбирает значение. Даже [LMX Commander](read.html?doc=commander&lang=ru#document) можно открыть как документ.

[Поля и пути](operators/graph.ru.md#base-field-paths) · [Запись текста и подсчёт символов](reading/unicode-text.ru.md#reading-content).

<a id="recipes"></a>
## Маленькие услуги большого документа

У приложения уже есть разобранный документ, имена, связи и порядок полей. Посмотрим, сколько ещё программ удастся сэкономить, прежде чем придётся садиться за следующую.

- **Настройки.** `path.get` проходит по списку имён и номеров. Для поля с буквальным именем `printer.2` достаточно одного имени. `data.overlay` накладывает личные настройки на общие. `data.origin` показывает, из какого документа взялось конкретное значение. Так можно узнать, кто велел принтеру печатать по воскресеньям. [Как устроены настройки](reading/configuration.ru.md#reading-content).
- **Проверка бланка.** `schema.check` сопоставляет поля с описанием и выдаёт список пропусков и несовпадений типов вместе с путями. `data.pick` оставляет только разрешённые поля. Полезно, если у отдела кадров и у составителя телефонной книги один и тот же источник. [Операции с описаниями данных](operators/document-schema.ru.md).
- **Две редакции.** `data.diff` находит изменения, `data.patch` применяет их после сверки прежних значений. Если кто-то уже исправил ту же сумму, вы получите путь к месту расхождения. `data.invert` меняет местами прежнее и новое значения. Для такой отмены достаточно сохранить сами изменения.
- **Кто ещё этим пользуется?** `graph.walk` обходит документ, `graph.refs` собирает пути, ведущие к одному узлу. Если адрес покупателя виден в десяти накладных, можно выяснить, сколько в действительности хранится адресов. [Копирование и связи](operators/graph.ru.md#operator-copy).
- **Указатель к книге.** `text.lines` строит список смещений начала строк. `text.position` по смещению находит строку и столбец. `mix.at` выбирает все пометки, накрывающие это место. Один фрагмент может одновременно попасть в цитату и в предметный указатель. [Текстовые операции](operators/text.ru.md) · [Как считать символы](reading/unicode-text.ru.md#reading-content).
- **Картотека.** `table.index` один раз сопоставляет каждому ключу номера строк. `table.join` по такому указателю добавит к номерам отделов их названия. `table.group` соберёт строки по отделам, `table.transpose` поменяет строки и столбцы местами. [Массивы и списки](reading/arrays-lists.ru.md#reading-content).
- **Один и тот же отчёт каждый месяц.** `plan.make` запоминает цепочку операций с параметрами, `plan.run` применяет её к очередной ведомости. В плане остаются имена столбцов. Поэтому после перестановки граф на бланке в сумму по-прежнему попадёт число писем.

<a id="methods"></a>
## Поле, которое можно вызвать

Поле с числом можно прочитать. Полю с методом можно передать аргумент. В [учебном модуле toy](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/toy/toy.lm2) есть метод, который делит целое число пополам. Пусть `toy` уже подключён.

```c
half = lmx_bind(toy, "decimal\\half\\of");
if (!half) goto error;
ten = lmx_long(c, 10);
if (!ten) goto error;
five = lmx_invoke(half, 1, &ten, NULL);
if (!five) goto error;
```

Две обратные косые черты в строке C дают одну в имени LMX. `lmx_bind` находит метод в указанном модуле. `lmx_invoke` получает его, число позиционных аргументов, их массив и, если нужно, структуру именованных аргументов. Результат — целое число 5. При следующем вызове искать метод заново не придётся.

Простое чтение документа ничего не запускает. Для вызова программа сама выбирает, какому модулю доверить работу. [Методы и аргументы](operators/call.ru.md#base-call-forms) · [Передача сообщений](operators/message.ru.md#base-message-operations) · [События и ожидание](reading/events-async.ru.md#reading-content).

<a id="loader"></a>
## Что уже лежит в коробке

Встраиваемая библиотека содержит ядро языка и загрузчик. Чтобы получить первую библиотеку по сети, нужна библиотека для получения библиотек. Вот её-то и включили в поставку. Это [libcurl](operators/net.ru.md). Вместе с ней в поставку входят средства проверки и распаковки файлов.

- **Получить данные.** `http.get` возвращает код ответа, заголовки и тело. Запросить ведомость, получить ответ 404 и напечатать его бухгалтеру вместо ведомости довольно легко. Проверьте код ответа до вызова `csv.read`. Для большого файла `http.download` пишет данные в указанный файл с ограничением размера. [Как устроен HTTP](reading/http.ru.md#reading-content).
- **Осмотреться.** `module.list` выдаёт известные версии для вашей платформы. `module.plan` показывает, откуда взять нужную, куда её положат, сколько байтов предстоит получить и какие зависимости нужны. Можно сначала посмотреть местный список, даже если компьютер не подключён к сети.
- **Установить.** После подтверждения плана `module.apply` устанавливает выбранную версию. Загрузчик сверяет подписанный список, размер и контрольную сумму файла. Источником служит GitHub, зеркало GitLab или местная папка. [Архивы](operators/archive.ru.md) · [Зачем нужны контрольные суммы](reading/checksums.ru.md#reading-content).
- **Подключить.** `module.find` находит установленную версию, `module.attach` возвращает доступ к её методам, `module.detach` освобождает его. Исходный текст перед сборкой потребует компилятора. Установщик сам по себе программу не запускает.

В полной сборке LMX Commander модули LMX уже собраны вместе. Компилятор C и Python в обоих случаях устанавливаются отдельно. [Как работает загрузчик](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/install/README.md).

<a id="optional"></a>
## Подключаемые функции

Вы только что напечатали 23 конверта. Ради этого оставшиеся страницы справочника читать не обязательно.

### Сколько весит одна запятая

Сижу, чешу репу. Надо прочитать ведомость, выбрать отделы, разославшие меньше пяти писем, и напечатать им по наклейке со штрихкодом. Призвал на помощь агента. Агент подумал и предложил скачать гигабайт.

— А что в нём?

— Всё необходимое.

— А что из необходимого у нас уже есть?

Тут мы с агентом впервые заглянули в одну и ту же [книжку](#catalog). Оказалось, что ведомость мы прочитали ещё в начале главы, а приёмную уже нашли. Не хватало штрихкода.

Встраиваемый LMX вместе с графом ядра и загрузчиком занимает около **9 Мбайт**. Сколько придётся получить сверх того, зависит от того, что вы собрались делать.

Если решите скачать все библиотеки из каталога LMX, рассчитывайте на объём менее **50 Мбайт**. Сюда входят даже [расчёт орбит искусственных спутников](operators/orbit.ru.md) и [поддержка формата netCDF-5 (CDF-5)](operators/document-netcdf.ru.md). Компиляторы и Python устанавливаются отдельно.

Попробуем поручить агенту сперва составить смету. Для начала ему пригодится точно такой же поиск, каким воспользовались бы мы сами.

```c
query = lmx_text(c, "barcode", 7);
if (!query) goto error;
offers = lmx_do(c, "catalog.find", query, NULL);
if (!offers) goto error;
```

В `offers` опять таблица. В каждой строке — операция, библиотека, имя метода LMX и признак готовности. Через `catalog.describe` узнаём, какие аргументы передать, а через `catalog.available` проверяем выбранный вариант. Если он уже подключён, можно сразу получить метод. Если он установлен, достаточно `module.attach`. Если модуля ещё нет на машине, `module.plan` покажет состав и размер догрузки. Пока мы прикидываем расходы, загрузчик ничего не скачивает.

Хорошо, что в первый раз мы ограничились сметой. В приёмной как раз нашли рулон готовых наклеек.

### Из C в LMX и обратно в C

В [справочнике операторов](operators.html?lang=ru) программист на LMX ищет, как вызвать функцию библиотеки C. Мы вошли с противоположной стороны. Программа на C или Python получает через LMX уже подобранные имена, типы, порядок аргументов и способ принять результат. Можно выбрать другую библиотеку, не меняя способа вызова.

Допустим, на этот раз ведомость пришла в [формате JSON](reading/json.ru.md#reading-content). Выберите в каталоге [библиотеку для работы с JSON](operators/document-json.ru.md). После её подключения `json.read` превращает байты в данные, а `json.write` делает обратное преобразование для представимых значений. Дальше работают знакомые `lmx_get` и `lmx_at`. Если в документе есть цикл, перед записью в JSON придётся решить, чем заменить повторную ссылку.

**Зачем оставлять выбор?** Для квадратного корня можно подобрать реализацию по умолчанию или явно указать [Cephes](operators/math.ru.md) либо SDL. Приложение один раз получает метод через `lmx_bind` и дальше вызывает его так же, как метод из `toy`. Все подробности соглашения с конкретной библиотекой знает её [adapter](operators.ru.md#adapter-use) — метод LMX, который подготавливает аргументы и принимает результат.

### Второй карандаш у другого человека

Если секретарь и бухгалтер работают с одной копией письма, можно подключить [сервис WorldWideMix](operators/basic.ru.md#wwm-api). Через `wwm.open` каждый получает свой курсор. Вместе с правкой `wwm.edit` передаёт владельцу документа номер редакции. Если за это время текст успел измениться, стоит перечитать нужный участок перед повторной правкой. [Пример совместной работы в Commander](read.html?doc=commander&lang=ru#wwm) · [Обмен запросами по HTTP](reading/http.ru.md#reading-content).

### Что ещё можно поручить тем же воротам

- **Утреннюю почту.** `archive.list` выдаёт таблицу имён и размеров. Выберите одну строку и передайте её в `archive.read`. Если в архиве тысяча ведомостей, извлекать остальные 999 на диск незачем. [Сжатие](reading/compression.ru.md#reading-content).
- **Адресные наклейки.** `db.query` возвращает строки с параметрами заказа. `barcode.encode` делает из номера заказа штрихкод, `pdf.page` размещает его рядом с адресом. [Параметры SQL](reading/sql.ru.md#reading-content) · [Штрихкоды](reading/barcodes.ru.md#reading-content) · [Печать](reading/pdf-print.ru.md#reading-content).
- **Фотографии для пропусков.** `image.info` читает размеры, `image.resize` меняет их, `image.canvas` добавляет поля. [LMX Paint](read.html?doc=paint&lang=ru#canvas) поможет увидеть разницу. [Как хранятся пиксели](reading/pixels.ru.md#reading-content).
- **Проверку микрофона.** `audio.decode` выдаёт отсчёты, `signal.spectrum` раскладывает их по частотам. Тот самый гул, о котором в заявке написано «иногда гудит», теперь можно предъявить в герцах. [Преобразование Фурье](reading/fourier.ru.md#reading-content).
- **Дорогу домой.** `geo.distance` измерит расстояния между соседними точками маршрута. `table.sum` сложит их. Если шесть километров велосипед проехал за две секунды, начните с проверки времени в исходной таблице. [Координаты](reading/geodesy.ru.md#reading-content).
- **Дежурство у прибора.** `sensor.read` даёт показание, `series.window` оставляет десять последних, `mqtt.publish` отправляет сообщение при выходе среднего за пределы нормы. Само условие задаёт программа. [Обмен сообщениями с приборами](reading/mqtt.ru.md#reading-content).

<a id="catalog"></a>
### Справочник по занятиям

Выберите задачу, чтобы открыть нужную группу [операторов языка](operators.html?lang=ru). Щёлкните по имени библиотеки, чтобы посмотреть пример вызова. Последняя ссылка в строке ведёт в [«Занимательное чтение»](read.html?doc=html/reading/index.ru.md&lang=ru). Одна библиотека может пригодиться для нескольких задач. Для удобства здесь перечислены и встроенные библиотеки.

<a id="catalog-groups"></a>

<details>
<summary>Сеть, передача данных и защита соединения</summary>

- [Скачать файл, передать пакет, открыть соединение](operators/net.ru.md) — [libcurl](../docs/core_catalog/bindings/help/base_curl.ru.md#example), [Apache APR](../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example), [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example), [cute_net](../docs/core_catalog/bindings/help/bundles_extra_cute_net.ru.md#example), [Dyad](../docs/core_catalog/bindings/help/systems_dyad.ru.md#example), [ENet](../docs/core_catalog/bindings/help/systems_enet.ru.md#example), [lwIP](../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#example), [Mbed TLS](../docs/core_catalog/bindings/help/base_mbedtls.ru.md#example) · [Чем отличаются TCP и UDP](reading/sockets.ru.md#reading-content)
- [Разобрать запрос HTTP по частям](operators/net-http.ru.md) — [llhttp](../docs/core_catalog/bindings/help/http_parser_llhttp.ru.md#example) · [Запрос и ответ](reading/http.ru.md#reading-content)
- [Узнать адрес по имени компьютера](operators/net-dns.ru.md) — [c-ares](../docs/core_catalog/bindings/help/network_extra_cares.ru.md#example) · [Кто отвечает на вопросы DNS](reading/names-addresses.ru.md#reading-content)
- [Найти службы в местной сети](operators/net-discovery.ru.md) — [mdns](../docs/core_catalog/bindings/help/network_extra_mdns.ru.md#example) · [Как mDNS находит соседей](reading/names-addresses.ru.md#reading-content)
- [Дождаться данных сразу от нескольких соединений](operators/net-event.ru.md) — [Apache APR](../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example), [Libevent](../docs/core_catalog/bindings/help/network_extra_libevent.ru.md#example) · [Цикл событий](reading/events-async.ru.md#reading-content)
- [Открыть сеанс SSH](operators/net-ssh.ru.md) — [libssh2](../docs/core_catalog/bindings/help/systems_libssh2.ru.md#example) · [Как клиент узнаёт сервер](reading/ssh-files.ru.md#reading-content)
- [Установить защищённое соединение TLS](operators/net-tls.ru.md) — [Mbed TLS](../docs/core_catalog/bindings/help/base_mbedtls.ru.md#example) · [Зачем проверять имя узла](reading/ssh-files.ru.md#reading-content)
- [Прочитать и проверить сертификат](operators/crypto-certificate.ru.md) — [Mbed TLS](../docs/core_catalog/bindings/help/base_mbedtls.ru.md#example) · [Что подтверждает подпись](reading/public-key.ru.md#reading-content)
- [Зашифровать сообщение или проверить подпись](operators/crypto.ru.md) — [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example), [libsodium](../docs/core_catalog/bindings/help/base_libsodium.ru.md#example), [Mbed TLS](../docs/core_catalog/bindings/help/base_mbedtls.ru.md#example), [Monocypher](../docs/core_catalog/bindings/help/systems_monocypher.ru.md#example) · [Какие данные видны снаружи](reading/encryption.ru.md#reading-content)
- [Вычислить хеш блока данных](operators/hash.ru.md) — [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example), [gb](../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example), [xxHash](../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.ru.md#example) · [Как хеш ускоряет поиск](reading/maps-hashes.ru.md#reading-content)
- [Подписаться на сообщения по теме в MQTT](operators/net-mqtt.ru.md) — [coreMQTT](../docs/core_catalog/bindings/help/control_extra_coremqtt.ru.md#example) · [Кому достанется последнее сообщение](reading/mqtt.ru.md#reading-content)
- [Передать сообщение по шине CAN](operators/net-can.ru.md) — [libcanard](../docs/core_catalog/bindings/help/control_extra_libcanard.ru.md#example) · [Кто первым займёт шину](reading/fieldbus.ru.md#reading-content)
- [Прочитать регистр прибора по Modbus](operators/net-modbus.ru.md) — [nanoMODBUS](../docs/core_catalog/bindings/help/control_extra_nanomodbus.ru.md#example) · [О чём договорились приборы](reading/fieldbus.ru.md#reading-content)
- [Исправить ошибки при передаче данных](operators/code-channel.ru.md) — [libcorrect](../docs/core_catalog/bindings/help/channel_codes_libcorrect.ru.md#example) · [Как передать биты сквозь шум](reading/modems.ru.md#reading-content)

</details>

<details>
<summary>Файлы, архивы и базы данных</summary>

- [Прочитать каталог или открыть файл во флеш-памяти](operators/fs.ru.md) — [Apache APR](../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example), [FatFs](../docs/core_catalog/bindings/help/storage_extra_fatfs.ru.md#example), [gb](../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#example), [littlefs](../docs/core_catalog/bindings/help/storage_extra_littlefs.ru.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example), [SPIFFS](../docs/core_catalog/bindings/help/storage_extra_spiffs.ru.md#example) · [Куда попадают данные после записи](reading/files-paths.ru.md#reading-content)
- [Собрать путь из частей, найти каталог программы](operators/os-path.ru.md) — [cwalk](../docs/core_catalog/bindings/help/text_paths_cwalk.ru.md#example), [gb](../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#example), [tinydir](../docs/core_catalog/bindings/help/systems_tinydir.ru.md#example), [whereami](../docs/core_catalog/bindings/help/extras_whereami.ru.md#example) · [Где начинается расширение файла](reading/files-paths.ru.md#reading-content)
- [Сжать блок данных, упаковать или распаковать файлы](operators/archive.ru.md) — [heatshrink](../docs/core_catalog/bindings/help/storage_extra_heatshrink.ru.md#example), [LZ4](../docs/core_catalog/bindings/help/systems_lz4.ru.md#example), [LZMA SDK](../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#example), [microtar](../docs/core_catalog/bindings/help/systems_microtar.ru.md#example), [miniz](../docs/core_catalog/bindings/help/systems_miniz.ru.md#example), [MiniZip](../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#example), [zip](../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#example), [zlib](../docs/core_catalog/bindings/help/base_zlib.ru.md#example), [Zstandard](../docs/core_catalog/bindings/help/archives_zstd.ru.md#example) · [Что лежит в архиве](reading/archives.ru.md#reading-content)
- [Найти запись по ключу](operators/db.ru.md) — [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example) · [Когда два ключа равны](reading/maps-hashes.ru.md#reading-content)
- [Читать из трёх разных баз в одном цикле](operators/db-client.ru.md) — [MySQL](operators/db-mysql.ru.md#example), [PostgreSQL](operators/db-postgresql.ru.md#example), [MongoDB](operators/db-mongodb.ru.md#example) · [Как читать результат по строкам](reading/sql.ru.md#reading-content)
- [Выполнить запрос SQL](operators/db-sql.ru.md) — [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example), [libpq](../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.ru.md#example), [SQLite](../docs/core_catalog/bindings/help/base_sqlite3.ru.md#example) · [Зачем нужны транзакции](reading/sql.ru.md#reading-content)
- [Найти ближайшие векторы в SQLite](operators/db-sql-vector.ru.md) — [sqlite-vec](../docs/core_catalog/bindings/help/sqlite_vec_sqlite_vec.ru.md#example) · [Как измерить сходство](reading/embeddings.ru.md#reading-content)
- [Прочитать значение из Redis](operators/db-redis.ru.md) — [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example), [hiredis](../docs/core_catalog/bindings/help/databases_hiredis.ru.md#example) · [Два запроса до первого ответа](reading/key-value.ru.md#reading-content)
- [Выбрать документы из коллекции MongoDB](operators/db-document.ru.md) — [MongoDB C Driver](../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#example) · [Вложить запись или дать ссылку](reading/document-database.ru.md#reading-content)
- [Записать показания во флеш-память](operators/db-flash.ru.md) — [FlashDB](../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#example) · [Что стоит хранить вместе](reading/key-value.ru.md#reading-content)
- [Прочитать настройки из YAML, TOML или INI](operators/document-config.ru.md) — [gb](../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#example), [inih](../docs/core_catalog/bindings/help/text_hash_extra_inih.ru.md#example), [LibYAML](../docs/core_catalog/bindings/help/documents_libyaml.ru.md#example), [tomlc99](../docs/core_catalog/bindings/help/documents_tomlc99.ru.md#example) · [Как выбирается значение настройки](reading/configuration.ru.md#reading-content)
- [Разобрать документ JSON](operators/document-json.ru.md) — [cJSON](../docs/core_catalog/bindings/help/systems_cjson.ru.md#example), [Jansson](../docs/core_catalog/bindings/help/acoustic_jansson.ru.md#example), [jsmn](../docs/core_catalog/bindings/help/systems_jsmn.ru.md#example), [netCDF](../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#example) · [Чем ноль отличается от null](reading/json.ru.md#reading-content)
- [Прочитать поля двоичного документа BSON](operators/document-bson.ru.md) — [libbson](../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#example) · [Где записаны типы полей](reading/binary-messages.ru.md#reading-content)
- [Упаковать данные в MessagePack, CBOR или Protocol Buffers](operators/document-binary.ru.md) — [Apache APR](../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example), [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example), [CMP](../docs/core_catalog/bindings/help/archives_cmp.ru.md#example), [MPack](../docs/core_catalog/bindings/help/archives_mpack.ru.md#example), [Nanopb](../docs/core_catalog/bindings/help/archives_nanopb.ru.md#example), [QCBOR](../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example), [TinyCBOR](../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#example) · [Как передать запись в байтах](reading/binary-messages.ru.md#reading-content)

</details>

<details>
<summary>Текст, веб-страницы, таблицы и печать</summary>

- [Преобразовать число в строку, разобрать текст](operators/text.ru.md) — [Apache APR](../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example), [Embedded Artistry libc](../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#example), [gb](../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#example), [LibWapcaplet](../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.ru.md#example), [Ryū](../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example), [stb](../docs/core_catalog/bindings/help/base_stb.ru.md#example), [tiny-regex-c](../docs/core_catalog/bindings/help/extras_tiny_regex_c.ru.md#example), [utf8.h](../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#example) · [Пять байтов для четырёх букв](reading/unicode-text.ru.md#reading-content)
- [Найти границы слов и точки разрыва строки](operators/text-unicode.ru.md) — [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example), [Embedded Artistry libc](../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#example), [gb](../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#example), [LibParserUtils](../docs/core_catalog/bindings/help/netsurf_extra_libparserutils.ru.md#example), [libunibreak](../docs/core_catalog/bindings/help/text_hash_extra_libunibreak.ru.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) · [Что считать одним символом](reading/unicode-text.ru.md#reading-content)
- [Построить указатель для поиска в длинном тексте](operators/text-search.ru.md) — [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example), [libdivsufsort](../docs/core_catalog/bindings/help/text_hash_extra_libdivsufsort.ru.md#example) · [Две записи одной буквы](reading/unicode-text.ru.md#reading-content)
- [Найти совпадения по регулярному выражению](operators/text-regex.ru.md) — [PCRE2](../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#example) · [Как устроен образец для поиска](reading/patterns-parsing.ru.md#reading-content)
- [Получить очертания букв из файла шрифта](operators/text-font.ru.md) — [stb](../docs/core_catalog/bindings/help/base_stb.ru.md#example) · [Чем буква отличается от глифа](reading/fonts.ru.md#reading-content)
- [Разобрать разметку Markdown, HTML или XML](operators/document-markup.ru.md) — [Expat](../docs/core_catalog/bindings/help/xlsxio_expat.ru.md#example), [ezXML](../docs/core_catalog/bindings/help/documents_ezxml.ru.md#example), [Gumbo](../docs/core_catalog/bindings/help/documents_gumbo.ru.md#example), [MD4C](../docs/core_catalog/bindings/help/documents_md4c.ru.md#example), [yxml](../docs/core_catalog/bindings/help/documents_yxml.ru.md#example) · [Как Markdown обозначает структуру](reading/markdown.ru.md#reading-content)
- [Прочитать веб-страницу как документ HTML](operators/document-html.ru.md) — [Hubbub](../docs/core_catalog/bindings/help/netsurf_extra_libhubbub.ru.md#example), [libxml2](../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#example) · [Что сообщают теги](reading/html-dom.ru.md#reading-content)
- [Пройти по дереву элементов страницы](operators/document-dom.ru.md) — [LibDOM](../docs/core_catalog/bindings/help/netsurf_extra_libdom.ru.md#example) · [Где происходит событие](reading/html-dom.ru.md#reading-content)
- [Подобрать стили CSS для элемента](operators/document-css.ru.md) — [LibCSS](../docs/core_catalog/bindings/help/netsurf_extra_libcss.ru.md#example) · [От разметки к расположению на экране](reading/html-dom.ru.md#reading-content)
- [Прочитать или записать XML](operators/document-xml.ru.md) — [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example), [libxml2](../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#example) · [Дерево или поток событий](reading/xml.ru.md#reading-content)
- [Проверить документ по схеме](operators/document-schema.ru.md) — [libxml2](../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#example) · [Чего не проверяет синтаксис](reading/xml.ru.md#reading-content)
- [Выбрать узлы по выражению XPath](operators/document-xpath.ru.md) — [libxml2](../docs/core_catalog/bindings/help/scientific_formats_libxml2.ru.md#example) · [Как найти ветвь в дереве](reading/xml.ru.md#reading-content)
- [Прочитать строки листа XLS или XLSX](operators/document-sheet.ru.md) — [libxls](../docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md#example), [XLSX I/O](../docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md#example) · [От каких ячеек зависит формула](reading/spreadsheets.ru.md#reading-content)
- [Создать отчёт или прочитать объекты PDF](operators/document-pdf.ru.md) — [PDFGen](../docs/core_catalog/bindings/help/documents_pdfgen.ru.md#example), [PDFio](../docs/core_catalog/bindings/help/pdf_extra_pdfio.ru.md#example) · [Где на странице начинается текст](reading/pdf-print.ru.md#reading-content)

</details>

<details>
<summary>Числа, матрицы, обработка сигналов и нейронные сети</summary>

- [Посчитать факториал, который не помещается в машинное слово](operators/number-bigint.ru.md) — [imath](../docs/core_catalog/bindings/help/numeric_extra_imath.ru.md#example), [LibTomMath](../docs/core_catalog/bindings/help/base_libtommath.ru.md#example) · [Где хранятся лишние разряды](reading/big-integers.ru.md#reading-content)
- [Вести расчёты в десятичной системе](operators/number-decimal.ru.md) — [decNumber](../docs/core_catalog/bindings/help/base_decnumber.ru.md#example), [mpdecimal](../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#example) · [Сложение десятичных дробей](reading/floating-point.ru.md#reading-content)
- [Считать с фиксированной точкой](operators/number-fixed.ru.md) — [libfixmath](../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#example) · [Как выбрать шаг](reading/floating-point.ru.md#reading-content)
- [Преобразовать числа с плавающей точкой](operators/number-float.ru.md) — [Berkeley SoftFloat](../docs/core_catalog/bindings/help/numeric_extra_softfloat.ru.md#example), [FP16](../docs/core_catalog/bindings/help/numeric_extra_fp16.ru.md#example) · [Как записать 1,5 в binary16](reading/floating-point.ru.md#reading-content)
- [Выбрать точность вещественных вычислений](operators/number-real.ru.md) — [libbf](../docs/core_catalog/bindings/help/numeric_extra_libbf.ru.md#example), [LibTomFloat](../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.ru.md#example) · [Когда округление меняет результат](reading/floating-point.ru.md#reading-content)
- [Извлечь корень или вычислить синус](operators/math.ru.md) — [Cephes](../docs/core_catalog/bindings/help/base_cephes.ru.md#example), [Embedded Artistry libc](../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example), [stb](../docs/core_catalog/bindings/help/base_stb.ru.md#example) · [От угла к координатам](reading/elementary-functions.ru.md#reading-content)
- [Повернуть вектор, перемножить матрицы](operators/math-linear.ru.md) — [cglm](../docs/core_catalog/bindings/help/extras_cglm.ru.md#example), [libfixmatrix](../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#example), [linmath.h](../docs/core_catalog/bindings/help/base_linmath.ru.md#example) · [Как матрица меняет координаты](reading/vectors-transforms.ru.md#reading-content)
- [Подобрать кривую по измерениям](operators/math-fit.ru.md) — [CMinpack](../docs/core_catalog/bindings/help/numeric_extra_cminpack.ru.md#example), [CMPFIT](../docs/core_catalog/bindings/help/base_cmpfit.ru.md#example) · [Чем измерить ошибку](reading/optimization.ru.md#reading-content)
- [Провести плавную кривую по опорным точкам](operators/math-spline.ru.md) — [TinySpline](../docs/core_catalog/bindings/help/base_tinyspline.ru.md#example) · [Как состыковать части кривой](reading/splines.ru.md#reading-content)
- [Уточнить оценку по показаниям датчика](operators/math-filter.ru.md) — [libfixkalman](../docs/core_catalog/bindings/help/control_extra_fixkalman.ru.md#example) · [Как измерение поправляет прогноз](reading/sensor-fusion.ru.md#reading-content)
- [Найти площадь под кривой или интеграл по области](operators/math-integrate.ru.md) — [CQUADPACK](../docs/core_catalog/bindings/help/base_cquadpack.ru.md#example), [Sparse Grid HW](../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#example), [Stroud Rule](../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#example) · [Что даёт одна трапеция](reading/integration.ru.md#reading-content)
- [Решить систему дифференциальных уравнений](operators/math-ode.ru.md) — [liblsoda](../docs/core_catalog/bindings/help/science_extra_liblsoda.ru.md#example) · [Зачем менять величину шага](reading/differential-equations.ru.md#reading-content)
- [Найти минимум функции](operators/math-optimize.ru.md) — [libLBFGS](../docs/core_catalog/bindings/help/knowledge_extra_liblbfgs.ru.md#example) · [Почему поиск остановился](reading/optimization.ru.md#reading-content)
- [Разложить сигнал по частотам или по вейвлетам](operators/math-transform.ru.md) — [KISS FFT](../docs/core_catalog/bindings/help/base_kissfft.ru.md#example), [PFFFT](../docs/core_catalog/bindings/help/numeric_extra_pffft.ru.md#example), [wavelib](../docs/core_catalog/bindings/help/base_wavelib.ru.md#example) · [От номера к частоте](reading/fourier.ru.md#reading-content)
- [Получить случайные числа или последовательность Соболя](operators/random.ru.md) — [Apache APR](../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example), [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example), [Embedded Artistry libc](../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#example), [gb](../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#example), [libsodium](../docs/core_catalog/bindings/help/base_libsodium.ru.md#example), [Mbed TLS](../docs/core_catalog/bindings/help/base_mbedtls.ru.md#example), [PCG](../docs/core_catalog/bindings/help/numeric_extra_pcg_c.ru.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example), [Sobol](../docs/core_catalog/bindings/help/base_sobol.ru.md#example), [xoshiro / xoroshiro](../docs/core_catalog/bindings/help/base_xoshiro.ru.md#example) · [Откуда берётся следующее число](reading/random-sampling.ru.md#reading-content)
- [Выполнить операции над многомерными массивами](operators/tensor.ru.md) — [mint](../docs/core_catalog/bindings/help/tensors_mint.ru.md#example), [utensil](../docs/core_catalog/bindings/help/tensors_utensil.ru.md#example) · [Тензоры и слои](reading/neural-networks.ru.md#reading-content)
- [Обучить небольшую нейронную сеть или получить прогноз](operators/ml.ru.md) — [Genann](../docs/core_catalog/bindings/help/genann_genann.ru.md#example), [KANN](../docs/core_catalog/bindings/help/kann_kann.ru.md#example), [Neural Network (afan0918)](../docs/core_catalog/bindings/help/micro_mlp_afan_neural_network.ru.md#example), [NNoM](../docs/core_catalog/bindings/help/nnom_nnom.ru.md#example), [Tinn](../docs/core_catalog/bindings/help/micro_mlp_tinn.ru.md#example) · [Как сеть учится на ошибках](reading/neural-networks.ru.md#reading-content)
- [Представить слова векторами](operators/ml-embedding.ru.md) — [LMX Static Embeddings](../docs/core_catalog/bindings/help/embeddings_static_embeddings.ru.md#example) · [Как у слова появляются координаты](reading/embeddings.ru.md#reading-content)
- [Выполнить расчёт по готовой модели NNabla](operators/ml-nnabla.ru.md) — [NNabla C Runtime](../docs/core_catalog/bindings/help/nnabla_c_runtime_nnabla_c_runtime.ru.md#example) · [От входных данных к прогнозу](reading/neural-networks.ru.md#reading-content)

</details>

<details>
<summary>Карты, измерения, научные данные и орбиты</summary>

- [Вычислить расстояние на Земле или найти объект на карте](operators/geo.ru.md) — [GeographicLib C](../docs/core_catalog/bindings/help/geospatial_geodesic.ru.md#example), [H3](../docs/core_catalog/bindings/help/geospatial_h3.ru.md#example), [minmea](../docs/core_catalog/bindings/help/geospatial_minmea.ru.md#example), [rtree.c](../docs/core_catalog/bindings/help/geospatial_rtree.ru.md#example), [Shapelib](../docs/core_catalog/bindings/help/geospatial_shapelib.ru.md#example) · [Сколько километров в одном градусе](reading/geodesy.ru.md#reading-content)
- [Проверить, пересекаются ли две фигуры](operators/geo-collision.ru.md) — [cute_c2](../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#example), [libccd](../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#example) · [Как сузить круг поиска](reading/spatial-index.ru.md#reading-content)
- [Разбить многоугольник на треугольники](operators/geo-tessellation.ru.md) — [libtess2](../docs/core_catalog/bindings/help/text_hash_extra_libtess2.ru.md#example) · [Зачем делить контур на части](reading/collisions.ru.md#reading-content)
- [Прочитать карту из редактора Tiled](operators/document-map.ru.md) — [cute_tiled](../docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md#example) · [Как собрать мир из клеток](reading/tilemaps.ru.md#reading-content)
- [Объединить показания гироскопа и акселерометра](operators/sensor.ru.md) — [Fusion](../docs/core_catalog/bindings/help/control_extra_fusion.ru.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) · [Как согласовать разные измерения](reading/sensor-fusion.ru.md#reading-content)
- [Отрегулировать систему по отклонению от заданного значения](operators/control.ru.md) — [PID](../docs/core_catalog/bindings/help/control_extra_pid.ru.md#example) · [Зачем регулятору обратная связь](reading/feedback-control.ru.md#reading-content)
- [Прочитать матрицу из файла MAT](operators/document-matrix.ru.md) — [Matio](../docs/core_catalog/bindings/help/knowledge_extra_matio.ru.md#example) · [О чём говорят размеры массива](reading/scientific-arrays.ru.md#reading-content)
- [Открыть набор данных в иерархии HDF5](operators/document-hdf5.ru.md) — [HDF5](../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#example) · [Данные и их описание](reading/scientific-arrays.ru.md#reading-content)
- [Выбрать строки и столбцы таблицы HDF5](operators/document-table.ru.md) — [HDF5](../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#example) · [Зачем делить массив на блоки](reading/scientific-arrays.ru.md#reading-content)
- [Извлечь изображение и палитру из HDF5](operators/image-hdf5.ru.md) — [HDF5](../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#example) · [Как записать цвет пикселя](reading/pixels.ru.md#reading-content)
- [Прочитать срез многомерного массива из netCDF](operators/document-netcdf.ru.md) — [netCDF](../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#example), [PnetCDF](../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#example) · [Как найти нужный слой](reading/scientific-arrays.ru.md#reading-content)
- [Пересчитать время и координаты для места наблюдения](operators/astro.ru.md) — [ERFA](../docs/core_catalog/bindings/help/science_extra_erfa.ru.md#example) · [Одно мгновение на разных шкалах времени](reading/astronomy.ru.md#reading-content)
- [Рассчитать положение спутника на орбите](operators/orbit.ru.md) — [SGP4](../docs/core_catalog/bindings/help/orbits_sgp4.ru.md#example) · [Как модель описывает движение спутника](reading/astronomy.ru.md#reading-content)

</details>

<details>
<summary>Изображения, графика, звук и видео</summary>

- [Прочитать, нарисовать или сохранить изображение](operators/image.ru.md) — [cute_png](../docs/core_catalog/bindings/help/bundles_extra_cute_png.ru.md#example), [gifdec](../docs/core_catalog/bindings/help/graphics_gifdec.ru.md#example), [jo_gif](../docs/core_catalog/bindings/help/media_jo_gif.ru.md#example), [LibNSBMP](../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.ru.md#example), [LibNSGIF](../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#example), [libspng](../docs/core_catalog/bindings/help/graphics_libspng.ru.md#example), [libwebp](../docs/core_catalog/bindings/help/media_libwebp.ru.md#example), [LodePNG](../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#example), [msf_gif](../docs/core_catalog/bindings/help/graphics_msf_gif.ru.md#example), [NanoJPEG](../docs/core_catalog/bindings/help/graphics_nanojpeg.ru.md#example), [Olive.c](../docs/core_catalog/bindings/help/graphics_olive.ru.md#example), [QOI](../docs/core_catalog/bindings/help/graphics_qoi.ru.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example), [stb](../docs/core_catalog/bindings/help/base_stb.ru.md#example), [TJpgDec](../docs/core_catalog/bindings/help/graphics_tjpgdec.ru.md#example), [tPNG](../docs/core_catalog/bindings/help/graphics_tpng.ru.md#example) · [Сколько места занимает картинка](reading/pixels.ru.md#reading-content)
- [Создать QR-код и прочитать его с фотографии](operators/image-code.ru.md) — [QR Code Generator](../docs/core_catalog/bindings/help/extras_qrcodegen.ru.md#example), [quirc](../docs/core_catalog/bindings/help/extras_quirc.ru.md#example) · [Как выровнять повёрнутый код](reading/barcodes.ru.md#reading-content)
- [Прочитать метку Data Matrix](operators/image-barcode.ru.md) — [libdmtx](../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#example) · [Как клетки превращаются в сообщение](reading/barcodes.ru.md#reading-content)
- [Получить кадр с камеры](operators/image-capture.ru.md) — [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) · [Сколько длится кадр](reading/video-frames.ru.md#reading-content)
- [Разобрать контуры векторного рисунка SVG](operators/image-svg.ru.md) — [LibSVGTiny](../docs/core_catalog/bindings/help/netsurf_extra_libsvgtiny.ru.md#example) · [Какая часть пикселя закрашена](reading/raster-vector.ru.md#reading-content)
- [Открыть многостраничный файл TIFF](operators/image-tiff.ru.md) — [LibTIFF](../docs/core_catalog/bindings/help/knowledge_extra_libtiff.ru.md#example) · [Сжатие с потерями и без](reading/compression.ru.md#reading-content)
- [Загрузить спрайты и собрать их для отрисовки](operators/image-sprite.ru.md) — [cute_aseprite](../docs/core_catalog/bindings/help/bundles_extra_cute_aseprite.ru.md#example), [cute_spritebatch](../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.ru.md#example) · [Зачем нужен атлас текстур](reading/sprites.ru.md#reading-content)
- [Прочитать трёхмерную сцену glTF или модель OBJ](operators/image-scene.ru.md) — [cgltf](../docs/core_catalog/bindings/help/documents_cgltf.ru.md#example), [fast_obj](../docs/core_catalog/bindings/help/documents_fast_obj.ru.md#example) · [Как описать положение объекта](reading/vectors-transforms.ru.md#reading-content)
- [Передать команды рисования графическому процессору](operators/image-gpu.ru.md) — [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example), [Sokol](../docs/core_catalog/bindings/help/graphics_sokol.ru.md#example) · [Путь треугольника на экран](reading/graphics-pipeline.ru.md#reading-content)
- [Прочитать запись, синтезировать звук или включить воспроизведение](operators/audio.ru.md) — [cute_sound](../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#example), [dr_flac](../docs/core_catalog/bindings/help/media_dr_flac.ru.md#example), [dr_mp3](../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#example), [dr_wav](../docs/core_catalog/bindings/help/media_dr_wav.ru.md#example), [jo_mp1](../docs/core_catalog/bindings/help/media_jo_mp1.ru.md#example), [miniaudio](../docs/core_catalog/bindings/help/media_miniaudio.ru.md#example), [minimp3](../docs/core_catalog/bindings/help/media_minimp3.ru.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example), [TinySoundFont](../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#example) · [Кодеки и контейнеры](reading/audio-formats.ru.md#reading-content)
- [Отфильтровать сигнал или изменить частоту дискретизации](operators/audio-dsp.ru.md) — [liquid-dsp](../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#example) · [Откуда берутся новые отсчёты](reading/filters.ru.md#reading-content)
- [Передать данные через динамик и микрофон](operators/audio-modem.ru.md) — [Quiet](../docs/core_catalog/bindings/help/acoustic_quiet.ru.md#example) · [Как приёмник находит ритм](reading/modems.ru.md#reading-content)
- [Прочитать видеопоток или записать последовательность кадров](operators/video.ru.md) — [h264bsd](../docs/core_catalog/bindings/help/media_h264bsd.ru.md#example), [jo_mpeg](../docs/core_catalog/bindings/help/media_jo_mpeg.ru.md#example), [minih264](../docs/core_catalog/bindings/help/media_minih264.ru.md#example), [nestegg](../docs/core_catalog/bindings/help/media_nestegg.ru.md#example), [pl_mpeg](../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#example) · [Когда пора менять кадр](reading/video-frames.ru.md#reading-content)

</details>

<details>
<summary>Окна, устройства, память и инструменты программиста</summary>

- [Создать панель управления или открыть диалог выбора файла](operators/ui.ru.md) — [microui](../docs/core_catalog/bindings/help/graphics_microui.ru.md#example), [Nuklear](../docs/core_catalog/bindings/help/graphics_nuklear.ru.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example), [tinyfiledialogs](../docs/core_catalog/bindings/help/extras_tinyfiledialogs.ru.md#example) · [Как показать, что команда принята](reading/gui.ru.md#reading-content)
- [Создать окно и изменить его размер](operators/ui-window.ru.md) — [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) · [Как поделить окно между панелями](reading/gui.ru.md#reading-content)
- [Показать экран терминала или отредактировать команду](operators/ui-terminal.ru.md) — [Isocline](../docs/core_catalog/bindings/help/text_hash_extra_isocline.ru.md#example), [libvterm](../docs/core_catalog/bindings/help/systems_libvterm.ru.md#example) · [Что помнит экран](reading/terminal.ru.md#reading-content)
- [Прочитать поток данных или записать его в память](operators/io.ru.md) — [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) · [Что происходит при записи](reading/files-paths.ru.md#reading-content)
- [Прочитать сообщение от устройства HID](operators/io-device.ru.md) — [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) · [Устройства ввода и события](reading/gui.ru.md#reading-content)
- [Обработать нажатие клавиши или движение мыши](operators/io-input.ru.md) — [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) · [Как событие находит обработчик](reading/events-async.ru.md#reading-content)
- [Узнать параметры операционной системы](operators/os.ru.md) — [Apache APR](../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example), [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example), [gb](../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) · [Перенос программы на другую систему](reading/portable-c.ru.md#reading-content)
- [Измерить время выполнения программы](operators/os-time.ru.md) — [Apache APR](../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example), [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example), [gb](../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) · [Как ограничить время ожидания](reading/events-async.ru.md#reading-content)
- [Запустить поток и согласовать доступ к общим данным](operators/os-thread.ru.md) — [Apache APR](../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example), [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example), [cute_sync](../docs/core_catalog/bindings/help/bundles_extra_cute_sync.ru.md#example), [gb](../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example), [TinyCThread](../docs/core_catalog/bindings/help/systems_tinycthread.ru.md#example) · [Как теряется одно прибавление](reading/threads-locks.ru.md#reading-content)
- [Выделить память и вернуть её после работы](operators/os-memory.ru.md) — [Apache APR](../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example), [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example), [Embedded Artistry libc](../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#example), [gb](../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example), [TLSF](../docs/core_catalog/bindings/help/core_helpers_tlsf.ru.md#example) · [Почему свободного места не хватает](reading/memory.ru.md#reading-content)
- [Выбрать контейнер для последовательности данных](operators/seq.ru.md) — [Apache APR](../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example), [Apache APR-util](../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example), [Embedded Artistry libc](../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#example), [gb](../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#example), [klib](../docs/core_catalog/bindings/help/base_klib.ru.md#example), [netCDF](../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#example), [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example), [stb](../docs/core_catalog/bindings/help/base_stb.ru.md#example), [STC](../docs/core_catalog/bindings/help/base_stc.ru.md#example) · [Массив, список или очередь](reading/arrays-lists.ru.md#reading-content)
- [Собрать машинный код во время работы программы](operators/code-jit.ru.md) — [SLJIT](../docs/core_catalog/bindings/help/base_sljit.ru.md#example) · [Когда окупается компиляция](reading/jit-executables.ru.md#reading-content)
- [Сравнить результат с ожидаемым значением](operators/code-test.ru.md) — [SDL 3](../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) · [Почему совпадение начала строк обманчиво](reading/portable-c.ru.md#reading-content)

</details>

<a id="python"></a>
## Две стороны связи с Python

### Python вызывает библиотеку LMX

Пусть теперь письма считает программа на Python. Установите пакет `lmx` для своей платформы. Его задача — загрузить ту же динамическую библиотеку, которой пользовалась программа на C. Весь пример с прибавлением единицы в записи для этого пакета выглядит так.

```python
import lmx

with lmx.Context() as c:
    with c.read("count: 0\n") as doc:
        doc["count"] += 1
        print(doc.dumps())
```

Скалярное поле здесь читается как обычное число Python. [Вариант с ctypes](c-api/example.py) показывает, как стандартный модуль Python передаёт библиотеке адреса, числа и длины строк. В этом варианте всю работу обёртки можно увидеть на одной странице.

### Программа на C или LMX вызывает Python

Так бывает, когда формулу для отчёта уже написал сосед. Он написал её на Python, работает она превосходно, а переписывать её он предлагает вам.

1. Если у приложения ещё нет подходящего Python, выберите версию через загрузчик и передайте утверждённый план в `installPython` через `python.install`. Для явно выбранного внешнего интерпретатора этот шаг пропустите.
2. Операция `python.open` вызывает `openPython`. Сессия — это окружение, в котором Python будет искать имена и хранить созданные объекты.
3. В этой сессии обращение `py.abs(-7)` даёт 7. Если вы связали имя `math` с модулем Python, `py.math.factorial(6)` даёт 720. Можно так же вызвать определённую соседом функцию `py.score(21)`.
4. Скопируйте нужные данные, освободите ссылки на объекты и завершите сессию через `python.close` (`closePython`).

Вот середина той же операции со стороны C. В `session` уже открыта сессия. Для `abs` ничего импортировать не нужно.

```c
fn = lmx_bind(session, "py.abs");
if (!fn) goto error;
arg = lmx_long(c, -7);
if (!arg) goto error;
obj = lmx_invoke(fn, 1, &arg, NULL);
if (!obj) goto error;
seven = lmx_do(c, "python.value", obj, NULL);
if (!seven) goto error;
```

`obj` удерживает объект Python, а `seven` уже содержит самостоятельное число LMX. Число можно оставить себе после закрытия сессии. Соседу об этом можно и не говорить.

[Как разрешаются имена py.*](read.html?doc=semantics&lang=ru#python-gateway) · [Описание сессий Python](https://github.com/michael0xf/LMX/blob/main/include_languages/python/API.md) · [Язык LMX](read.html?doc=language&lang=ru)
