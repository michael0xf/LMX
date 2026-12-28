# Документы проекта LMX

**Lingvamyxa (LMX)** — [формат хранения данных](read.html?doc=grammar&lang=ru#единая-запись-данных-и-разметки), [язык программирования](read.html?doc=language&lang=ru) и среда разработки и запуска приложений. Таблица, описание её столбцов и программа обработки таблицы записываются по одним и тем же правилам и могут входить в состав одного документа.

**Программа как частный случай данных.** Средствами самого языка программа на LMX может модифицировать в процессе выполнения как содержимое таблицы, так и собственный код (Live Programming). Одни и те же фрагменты кода могут исполняться интерпретатором или компилироваться в машинный код.

**Приложение как часть документа.** Рабочая область двухпанельного файлового менеджера [LMX Commander](read.html?doc=commander&lang=ru) сама представляет собой документ Mix. Поэтому в одной из панелей Commander можно открыть документ, между двумя абзацами которого помещается [ещё одна рабочая область Commander](read.html?doc=commander&lang=ru#document) с обеими панелями и собственным терминалом.

К примеру, в каталоге чертежей удобно видеть и цены деталей. Добавьте в LMX Commander столбец с ценами из вашей базы данных.

**Интеграция с ИИ.** С разрешения владельца [LLM-агенту](read.html?doc=agents&lang=ru) доступно всё работающее приложение, за исключением зашифрованных данных пользователя. По связям между элементами программы агент может найти интересующий его метод, изменить его и проверить результат на тех же данных.

**Распределённые приложения.** Обмен сообщениями между частями программы позволяет выделять их в самостоятельные [микросервисы](read.html?doc=microservice&lang=ru) со своими адресами и базами данных.

**World Wide Mix (WWM).** Документы Mix образуют общее дерево, отдельные ветви которого могут находиться на разных компьютерах. Над одной и той же ветвью могут одновременно работать люди и программы. История изменений у документа общая, а [«последняя правка»](read.html?doc=commander&lang=ru#wwm) у каждого соавтора своя. Её можно отменить, сохранив последующие правки остальных соавторов.

[WWM](operators/basic.ru.md#wwm-api) не зависит от транспорта. В принципе, сообщения можно передавать и на флешках, пересылаемых голубиной почтой.

<a id="project-documents"></a>**Разделы**

1. [Язык LMX](read.html?doc=language&lang=ru) — как записываются данные и как исполняется программа.
2. [LMX Commander](read.html?doc=commander&lang=ru) — двухпанельный файловый менеджер, рабочая область которого сама является документом LMX.
3. [API для агентов](read.html?doc=agents&lang=ru) — как подключить агента к приложению и поручить ему изменение.
4. [Создание микросервиса](read.html?doc=microservice&lang=ru) — от структуры заказа до работающего HTTP-сервиса с базой данных.
5. [LMX Tools](read.html?doc=tools&lang=ru) — как подправить рисунок под лупой, прослушать запись или заглянуть в архив.
6. [Навигатор по базам данных](read.html?doc=db-navigator&lang=ru) — как сопоставить, например, таблицу MySQL и коллекцию MongoDB.
7. [Терминал SSH](read.html?doc=ssh&lang=ru) — командная строка и полноэкранные программы другой машины.
8. [LMX Math](read.html?doc=math&lang=ru) — от параболы до аттрактора Лоренца. Меняйте параметры и сразу наблюдайте, как меняется рисунок.
9. [LMX IDE](read.html?doc=ide&lang=ru) (с версии 230) — текст программы и значения её переменных во время исполнения.
10. [Чат с агентом](read.html?doc=chat&lang=ru) — как задать вопрос о том, что сейчас на панели.
11. [Занимательное чтение](read.html?doc=html/reading/index.ru.md&lang=ru) — понятия и механизмы: от задачи к объяснениям, рисункам и источникам.
12. [Кукушка учит Мартышку программировать](read.html?doc=html/textbook/textbook.ru.md&lang=ru)
13. <a id="downloads"></a>**Скачать LMX Commander** · [Подписи и контрольные суммы](verify-downloads.ru.md)
    - Полная графическая версия — [Linux x86-64 · 229-r2 · ZIP 17,64 МБ](downloads/229-r2/LMX-Commander-Window-229-r2-linux-x86_64.zip) · после распаковки 54,33 МБ
    - Полная графическая версия — [Windows x64 · 229-r2 · ZIP 16,14 МБ](downloads/229-r2/LMX-Commander-Window-229-r2-windows-x64.zip) · после распаковки 48,90 МБ
    - [Файловый менеджер](read.html?doc=commander&lang=ru) · [Навигатор по базам данных](read.html?doc=db-navigator&lang=ru) · [Построитель микросервисов](read.html?doc=microservice&lang=ru) · [Блокнот](read.html?doc=tools&lang=ru#notes) · [Совместная правка](read.html?doc=commander&lang=ru#wwm)
    - [ИИ-чат](read.html?doc=chat&lang=ru) · [Локальный API](read.html?doc=agents&lang=ru) · [MCP-сервер по HTTP](read.html?doc=agents&lang=ru#mcp) · [Интерпретатор LMX](read.html?doc=language&lang=ru#interpreter)
    - [LMX Paint](read.html?doc=paint&lang=ru) · [Терминал SSH](read.html?doc=ssh&lang=ru) · [LMX Math](read.html?doc=math&lang=ru) · [MP3-плеер](read.html?doc=tools&lang=ru#player)
    - [Калькулятор](read.html?doc=tools&lang=ru#calculator) · [Архивы ZIP](read.html?doc=tools&lang=ru#archives) · [Процессы](read.html?doc=tools&lang=ru#processes) · [LMX Tools](read.html?doc=tools&lang=ru#applications)
14. [Страница автора](https://michael0xf.github.io/lastcontact/michael0xf.html)
