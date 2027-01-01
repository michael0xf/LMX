# Документы проекта LMX

**Lingvamyxa (LMX)** — [формат хранения данных](read.html?doc=grammar&lang=ru#graph-records-and-execution), [язык программирования](read.html?doc=language&lang=ru) и среда разработки и запуска приложений. Таблица, описание её столбцов и программа обработки таблицы записываются по одним и тем же правилам и могут входить в состав одного документа.

**Программа как частный случай данных.** Средствами самого языка программа на LMX может модифицировать в процессе выполнения как содержимое таблицы, так и собственный код (Live Programming). Одни и те же фрагменты кода могут исполняться интерпретатором или компилироваться в машинный код.

**Приложение как часть документа.** Рабочая область двухпанельного файлового менеджера [LMX Commander](read.html?doc=commander&lang=ru) сама представляет собой документ Mix. Поэтому в одной из панелей Commander можно открыть документ, между двумя абзацами которого помещается [ещё одна рабочая область Commander](read.html?doc=commander&lang=ru#document) с обеими панелями и собственным терминалом.

К примеру, в каталоге чертежей удобно видеть и цены деталей. Добавьте в LMX Commander столбец с ценами из вашей базы данных.

**Интеграция с ИИ.** С разрешения владельца [LLM-агенту](read.html?doc=agents&lang=ru) доступно всё работающее приложение, за исключением зашифрованных данных пользователя. По связям между элементами программы агент может найти интересующий его метод, изменить его и проверить результат на тех же данных.

**Распределённые приложения.** Обмен сообщениями между частями программы позволяет выделять их в самостоятельные [микросервисы](read.html?doc=microservice&lang=ru) со своими адресами и базами данных.

**World Wide Mix (WWM).** Документы Mix образуют общее дерево, отдельные ветви которого могут находиться на разных компьютерах. Над одной и той же ветвью могут одновременно работать люди и программы. История изменений у документа общая, а [«последняя правка»](read.html?doc=commander&lang=ru#wwm) у каждого соавтора своя. Её можно отменить, сохранив последующие правки остальных соавторов.

[WWM](operators/basic.ru.md#wwm-api) не зависит от транспорта. В принципе, сообщения можно передавать и на флешках, пересылаемых голубиной почтой.

<a id="project-documents"></a>**Разделы**

1. [Язык LMX](read.html?doc=language&lang=ru) — как записываются данные и как исполняется программа. Живой [интерпретатор LMX](read.html?doc=language&lang=ru#interpreter) запускает программы без внешнего компилятора. Программа может на ходу менять собственный код и сохранять текущее состояние прямо в исходном тексте.
2. [LMX Commander](read.html?doc=commander&lang=ru) — автономный двухпанельный файловый менеджер с [оригинальным способом группового выделения](read.html?doc=commander&lang=ru#selection) файлов из разных каталогов. Можно отметить весь проект, исключить папку со сборками, а из неё взять только журнал последней сборки. В окне и в терминале клавишей **F5** можно скопировать дерево каталогов на [другой компьютер](read.html?doc=commander&lang=ru#remote) или одну ячейку из MySQL в MongoDB.
3. [API для агентов](read.html?doc=agents&lang=ru) — [локальный API](read.html?doc=commander&lang=ru#agents) и [MCP-сервер по HTTP](read.html?doc=agents&lang=ru#mcp). Приложение само сообщает агенту, какие действия ему доступны, какие данные нужно передать и как проверить результат.
4. [Создание микросервиса](read.html?doc=microservice&lang=ru). По одному описанию в `service.lmx` [построитель микросервисов](read.html?doc=microservice&lang=ru#service) создаёт исходный код службы — от запросов к базе данных до обработчиков HTTP.
5. [LMX Tools](read.html?doc=tools&lang=ru) — встроенные приложения Commander. Здесь можно отредактировать рисунок под лупой, включить музыку, открыть общий документ или заглянуть в архив.
6. [Оригинальный двухпанельный навигатор по базам данных](read.html?doc=db-navigator&lang=ru). Одним нажатием **F6** вы [переносите выбранные ячейки или целые строки](read.html?doc=db-navigator&lang=ru#records) из одной базы в другую. В каждой панели можно работать с SQLite, MySQL, PostgreSQL или MongoDB. Порядок столбцов в таблицах может быть разным — Commander сопоставит их по именам.
7. [Кроссплатформенный независимый терминал SSH](read.html?doc=ssh&lang=ru) позволяет запустить программу на другом компьютере, вернуться к файлам и в любой момент переключиться обратно в [работающий сеанс](read.html?doc=ssh&lang=ru#sessions).
8. [LMX Math](read.html?doc=math&lang=ru) — меняйте параметры на ходу и сразу наблюдайте результат на графике. Задайте в [модели подсолнуха](read.html?doc=math&lang=ru#sunflower) угол поворота 135° — спирали превратятся в восемь лучей. [Идеи для своих программ](read.html?doc=math&lang=ru#experiments) — от спектра сигнала до орбиты спутника.
9. [LMX IDE](read.html?doc=ide&lang=ru) — проверьте исходник, [запустите черновик](read.html?doc=ide&lang=ru#values) и вернитесь к сохранённому снимку программы.
10. [Чат с агентом](read.html?doc=chat&lang=ru). Поручите ИИ сверить содержимое двух панелей, найти нужный файл и [предложить его скопировать](read.html?doc=chat&lang=ru#proposals). Подтверждаете операцию вы.
11. <a id="downloads"></a>**Скачать LMX · полные сборки** · [Как проверить архив](verify-downloads.ru.md#commander)
    - Full — полностью загруженный Compact. Вместе с графами ядра, библиотек и приложений поставляется двоичный код для выбранной платформы. Заголовки и примеры для других языков доступны в SDK и репозитории.
    - Размер после распаковки — сумма размеров файлов в ZIP или APK (1 МБ = 1 000 000 байт).
    - <a id="full-window"></a>**Графические сборки**
        - [233-r33 · Linux x86-64 · графика](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-233-r33-linux-x86_64.zip) (85,54 МБ для скачивания, 366,08 МБ после распаковки)
        - [233-r33 · Windows x64 · графика](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-233-r33-windows-x64.zip) (74,85 МБ для скачивания, 360,27 МБ после распаковки)
        - [233-r33 · macOS arm64 · графика](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-233-r33-macos-arm64.zip) (80,75 МБ для скачивания, 352,54 МБ после распаковки)
        - [233-r33 · macOS Intel · графика](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-233-r33-macos-x86_64.zip) (81,04 МБ для скачивания, 352,18 МБ после распаковки)
        - [233-r33 · Android 11+ arm64 · графика](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-233-r33-android.apk) (82,59 МБ для скачивания, 348,64 МБ после распаковки)
        - [233-r33 · Android 11+ x86-64 · графика](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-233-r33-android.apk) (82,59 МБ для скачивания, 348,64 МБ после распаковки)
        - [233-r33 · FreeDOS x86 · графика VGA/VESA](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-233-r33-freedos-x86.zip) (39,12 МБ для скачивания, 103,50 МБ после распаковки)
        - [233-r33 · Linux RISC-V 64 musl · графика](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Preview-233-r33-linux-riscv64-musl-graphics.zip) (74,49 МБ для скачивания, 331,50 МБ после распаковки) · musl и SDL3 в архиве
        - [233-r33 · Windows NT x86 · графика GDI · NT 4.0 SP6a · i686](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-233-r33-windows-nt4-x86.zip) (43,75 МБ для скачивания, 120,24 МБ после распаковки) · XP SP3 и Windows 7 SP1 в ВМ не проверены
        - [233-r33 · MIR · Linux x86-64 · графика](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Preview-233-r33-mir-linux-x86_64-graphics.zip) (76,95 МБ для скачивания, 330,14 МБ после распаковки) · musl и библиотеки в архиве
        - [233-r33 · WASM · WASI · Node.js · графика](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Preview-233-r33-wasm-wasi-node.zip) (21,25 МБ для скачивания, 166,36 МБ после распаковки) · панели Commander · общий ZIP
    - <a id="full-terminal"></a>**Терминальные сборки**
        - [233-r33 · Linux x86-64 · терминал](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Terminal-233-r33-linux-x86_64.zip) (68,95 МБ для скачивания, 320,52 МБ после распаковки)
        - [233-r33 · Windows x64 · терминал](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Terminal-233-r33-windows-x64.zip) (65,70 МБ для скачивания, 332,09 МБ после распаковки)
        - [233-r33 · macOS arm64 · терминал](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Terminal-233-r33-macos-arm64.zip) (69,60 МБ для скачивания, 316,42 МБ после распаковки)
        - [233-r33 · macOS Intel · терминал](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Terminal-233-r33-macos-x86_64.zip) (70,02 МБ для скачивания, 316,42 МБ после распаковки)
        - [233-r33 · Android 11+ arm64 · терминал](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Terminal-233-r33-android-arm64.zip) (118,53 МБ для скачивания, 536,68 МБ после распаковки) · нужна оболочка
        - [233-r33 · Android 11+ x86-64 · терминал](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Terminal-233-r33-android-x86_64.zip) (118,73 МБ для скачивания, 525,74 МБ после распаковки) · нужна оболочка
        - [233-r33 · FreeDOS x86 · терминал 80×25](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Terminal-233-r33-freedos-x86.zip) (39,11 МБ для скачивания, 103,49 МБ после распаковки)
        - [233-r33 · Linux RISC-V 64 musl · терминал](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Terminal-233-r33-linux-riscv64-musl.zip) (79,70 МБ для скачивания, 367,10 МБ после распаковки)
        - [233-r33 · Windows NT x86 · терминал Win32 Console · NT 4.0 SP6a · i686](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Terminal-233-r33-windows-nt4-x86.zip) (43,73 МБ для скачивания, 120,20 МБ после распаковки) · XP SP3 и Windows 7 SP1 в ВМ не проверены
        - [233-r33 · MIR · Linux x86-64 · терминал](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Preview-233-r33-mir-linux-x86_64-terminal.zip) (69,50 МБ для скачивания, 313,30 МБ после распаковки) · musl и библиотеки в архиве
        - [233-r33 · WASM · WASI · Node.js · терминал](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Preview-233-r33-wasm-wasi-node.zip) (21,25 МБ для скачивания, 166,36 МБ после распаковки) · панели Commander · общий ZIP
12. <a id="compact"></a>[Скачать LMX Compact для встраивания](read.html?doc=language&lang=ru#compact)
13. **Возможности Commander**
    - [Файловый менеджер](read.html?doc=commander&lang=ru) · [Навигатор по базам данных](read.html?doc=db-navigator&lang=ru) · [Построитель микросервисов](read.html?doc=microservice&lang=ru) · [Блокнот](read.html?doc=notes&lang=ru) · [Совместная правка](read.html?doc=commander&lang=ru#wwm)
    - [ИИ-чат](read.html?doc=chat&lang=ru) · [Локальный API](read.html?doc=agents&lang=ru) · [MCP-сервер по HTTP](read.html?doc=agents&lang=ru#mcp) · [Интерпретатор LMX](read.html?doc=language&lang=ru#interpreter)
    - [LMX Paint](read.html?doc=paint&lang=ru) · [Кроссплатформенный независимый терминал SSH](read.html?doc=ssh&lang=ru) · [LMX Math](read.html?doc=math&lang=ru) · [MP3-плеер](read.html?doc=player&lang=ru) · [Клава](read.html?doc=keyboard&lang=ru)
    - [Калькулятор](read.html?doc=calculator&lang=ru) · [Архивы ZIP](read.html?doc=archives&lang=ru) · [Процессы](read.html?doc=processes&lang=ru) · [LMX Tools](read.html?doc=tools&lang=ru#applications)
    - [Таблицы](read.html?doc=tools&lang=ru#tables) · [QR-код](read.html?doc=tools&lang=ru#qr) · [Переименование](read.html?doc=tools&lang=ru#rename) · [Собрать PDF](read.html?doc=tools&lang=ru#pdf) · [Редактор звука](read.html?doc=tools&lang=ru#audio) · [GPS-треки](read.html?doc=tools&lang=ru#gps)
    - [Дубликаты](read.html?doc=tools&lang=ru#duplicates) · [Markdown](read.html?doc=tools&lang=ru#markdown) · [Навигатор JSON](read.html?doc=tools&lang=ru#json) · [Обработка фото](read.html?doc=tools&lang=ru#photos) · [GIF в Paint](read.html?doc=tools&lang=ru#gif)
14. [Занимательное чтение](read.html?doc=html/reading/index.ru.md&lang=ru) — понятия и механизмы: от задачи к объяснениям, рисункам и источникам.
15. [Кукушка учит Мартышку программировать](read.html?doc=html/textbook/textbook.ru.md&lang=ru)
16. [Страница автора](https://michael0xf.github.io/lastcontact/michael0xf.html)
