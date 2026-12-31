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
11. [Занимательное чтение](read.html?doc=html/reading/index.ru.md&lang=ru) — понятия и механизмы: от задачи к объяснениям, рисункам и источникам.
12. [Кукушка учит Мартышку программировать](read.html?doc=html/textbook/textbook.ru.md&lang=ru)
13. <a id="downloads"></a>**Скачать LMX · полные сборки** · [Как проверить архив](verify-downloads.ru.md#commander)
    - [233-r17 · Linux x86-64 · графика](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-233-r17-linux-x86_64.zip)
    - [233-r17 · Linux x86-64 · терминал](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Terminal-233-r17-linux-x86_64.zip)
    - [233-r17 · Windows x64 · графика](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-233-r17-windows-x64.zip)
    - [233-r17 · Windows x64 · терминал](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Terminal-233-r17-windows-x64.zip)
    - [233-r17 · macOS arm64 · графика](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-233-r17-macos-arm64.zip)
    - [233-r17 · macOS arm64 · терминал](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Terminal-233-r17-macos-arm64.zip)
    - [233-r17 · macOS Intel · графика](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-233-r17-macos-x86_64.zip)
    - [233-r17 · macOS Intel · терминал](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Terminal-233-r17-macos-x86_64.zip)
    - [233-r17 · Android 11+ arm64 · графика](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-233-r17-android.apk)
    - [233-r17 · Android 11+ arm64 · терминал](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Terminal-233-r17-android-arm64.zip) · эксперимент
    - [233-r17 · Android 11+ x86-64 · графика](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-233-r17-android.apk)
    - [233-r17 · Android 11+ x86-64 · терминал](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Terminal-233-r17-android-x86_64.zip) · эксперимент
    - [233-r17 · FreeDOS x86 · графика VGA/VESA](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-233-r17-freedos-x86.zip)
    - [233-r17 · FreeDOS x86 · терминал 80×25](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Terminal-233-r17-freedos-x86.zip)
    - Linux RISC-V 64 musl · графика — нет сборки
    - [233-r17 · Linux RISC-V 64 musl · терминал](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Terminal-233-r17-linux-riscv64-musl.zip) · эксперимент
    - Windows NT 4.0 x86 · графика — панели GDI проверены в SP6a · i686
    - Windows NT 4.0 x86 · терминал — панели Win32 Console проверены в SP6a · i686
    - MIR · c2m · Linux x86-64 · терминал — работает ядро, Commander пока нет
    - WASM · WASI · Node.js · терминал — работает ядро, Commander пока нет
14. <a id="compact"></a>**Компактные сборки** · [19 языков и результаты проверок](read.html?doc=language&lang=ru#embedded) · [SHA-256](verify-downloads.ru.md#abi1)
    В Embedded уже есть Compact и исходники адаптеров. В Linux x86-64, Windows x64 и macOS один загрузчик устанавливает и графику, и терминал. У FreeDOS два отдельных загрузчика.
    - [233-abi1-r5 · Linux x86-64 · графика](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r5-linux-x86_64.zip) · Compact 233-r5
    - [233-abi1-r5 · Linux x86-64 · терминал](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r5-linux-x86_64.zip) · Compact 233-r5
    - [233-abi1-r5 · Windows x64 · графика](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r5-windows-x64.zip) · Compact 233-r5
    - [233-abi1-r5 · Windows x64 · терминал](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r5-windows-x64.zip) · Compact 233-r5
    - [233-abi1-r5 · macOS arm64 · графика](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r5-macos-arm64.zip) · Compact 233-r5
    - [233-abi1-r5 · macOS arm64 · терминал](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r5-macos-arm64.zip) · Compact 233-r5
    - [233-abi1-r5 · macOS Intel · графика](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r5-macos-x86_64.zip) · Compact 233-r5
    - [233-abi1-r5 · macOS Intel · терминал](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r5-macos-x86_64.zip) · Compact 233-r5
    - [233-abi1-r5 · Android 11+ arm64 · графика](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r5-android.zip) · Compact APK 233-r17
    - [233-abi1-r5 · Android 11+ arm64 · терминал](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r5-android.zip) · общий SDK, Terminal отдельно в Full
    - [233-abi1-r5 · Android 11+ x86-64 · графика](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r5-android.zip) · Compact APK 233-r17
    - [233-abi1-r5 · Android 11+ x86-64 · терминал](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r5-android.zip) · общий SDK, Terminal отдельно в Full
    - [233-r17 · FreeDOS x86 · графика VGA/VESA](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-233-r17-freedos-x86.zip) · нет Embedded
    - [233-r17 · FreeDOS x86 · терминал 80×25](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Compact-Terminal-233-r17-freedos-x86.zip) · нет Embedded
    - Linux RISC-V 64 musl · графика — нет оконного модуля
    - [233-abi1-r5 · Linux RISC-V 64 musl · терминал](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-Embedded-233-abi1-r5-linux-riscv64-musl.zip) · Compact 233-r5 · эксперимент
    - Windows NT 4.0 x86 · графика — нет сборки · нет Embedded
    - Windows NT 4.0 x86 · терминал — нет сборки · нет Embedded
    - MIR · c2m · Linux x86-64 · терминал — прототип Compact с нативными библиотеками · нет Embedded
    - WASM · WASI · Node.js · терминал — нет сборки · нет Embedded
15. **Возможности Commander**
    - [Файловый менеджер](read.html?doc=commander&lang=ru) · [Навигатор по базам данных](read.html?doc=db-navigator&lang=ru) · [Построитель микросервисов](read.html?doc=microservice&lang=ru) · [Блокнот](read.html?doc=notes&lang=ru) · [Совместная правка](read.html?doc=commander&lang=ru#wwm)
    - [ИИ-чат](read.html?doc=chat&lang=ru) · [Локальный API](read.html?doc=agents&lang=ru) · [MCP-сервер по HTTP](read.html?doc=agents&lang=ru#mcp) · [Интерпретатор LMX](read.html?doc=language&lang=ru#interpreter)
    - [LMX Paint](read.html?doc=paint&lang=ru) · [Кроссплатформенный независимый терминал SSH](read.html?doc=ssh&lang=ru) · [LMX Math](read.html?doc=math&lang=ru) · [MP3-плеер](read.html?doc=player&lang=ru) · [Клава](read.html?doc=keyboard&lang=ru)
    - [Калькулятор](read.html?doc=calculator&lang=ru) · [Архивы ZIP](read.html?doc=archives&lang=ru) · [Процессы](read.html?doc=processes&lang=ru) · [LMX Tools](read.html?doc=tools&lang=ru#applications)
    - [Таблицы](read.html?doc=tools&lang=ru#tables) · [QR-код](read.html?doc=tools&lang=ru#qr) · [Переименование](read.html?doc=tools&lang=ru#rename) · [Собрать PDF](read.html?doc=tools&lang=ru#pdf) · [Редактор звука](read.html?doc=tools&lang=ru#audio) · [GPS-треки](read.html?doc=tools&lang=ru#gps)
    - [Дубликаты](read.html?doc=tools&lang=ru#duplicates) · [Markdown](read.html?doc=tools&lang=ru#markdown) · [Навигатор JSON](read.html?doc=tools&lang=ru#json) · [Обработка фото](read.html?doc=tools&lang=ru#photos) · [GIF в Paint](read.html?doc=tools&lang=ru#gif)
16. [Страница автора](https://michael0xf.github.io/lastcontact/michael0xf.html)
