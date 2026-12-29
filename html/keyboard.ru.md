# Клава

Клава — экранная клавиатура в графическом окне [LMX Commander](read.html?doc=commander&lang=ru). Выберите текстовый файл, например `notes.txt`, и откройте его по **F4**. Нажмите **Alt+K** или жёлтую кнопку **⌨** справа в поле поиска. Если панель слишком низкая для строки поиска, кнопка появится в заголовке. Клава займёт половину панели редактора. Курсор останется в тексте.

В верхнем ряду справа **⌫** (Backspace) удаляет символ слева от курсора. Крайняя справа **Del** удаляет символ под курсором.

[Размер и положение](#panel) · [Ввод в терминале](#terminal) · [Раскладки](#layouts) · [Символы](#symbols) · [Сочетания клавиш](#shortcuts) · [Опечатки](#typos)

<a id="panel"></a>
## Как оставить больше места для текста

Внизу редактора нажмите **F3 Expand**, чтобы развернуть панель, или **F3 Restore**, чтобы вернуть её к прежнему размеру. Клава изменит размер вместе с панелью. **^G Find** открывает поиск по тексту.

Если окно вытянуто по вертикали, разверните редактор клавишей **F3**, затем вызовите Клаву. Текст займёт верхнюю половину окна, клавиши — нижнюю.

[![Русская раскладка при развёрнутом редакторе](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard.png)

Цифры всегда остаются над буквами. В узкой панели над цифрами идёт ряд **F1**–**F10**, **Á** (AltGr) и **⇪** (Caps Lock). Когда справа хватает места, эти двенадцать клавиш переходят туда по три в ряд.

Если руки закрывают последнюю строку, нажмите **⇄**. Клавиши окажутся над текстом. Повторное нажатие вернёт их вниз.

[![Клавиши под текстом](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-wide.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-wide.png) [![Клавиши над текстом после нажатия ⇄](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-wide-flip.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-wide-flip.png)

Чтобы убрать Клаву, снова нажмите **⌨** или **Alt+K**. При переходе в другую панель клавиатура закрывается. В новой панели её можно вызвать той же комбинацией.

<a id="terminal"></a>
## Как вводить команды и видеть результат

В Linux нажмите **Ctrl+O**, чтобы открыть [терминал](read.html?doc=commander&lang=ru#terminal) в текущей панели. Нажмите **Alt+K**, выберите **US**, наберите `pty cat -n` и нажмите **↵**. Введите строку и снова нажмите **↵**. Программа выведет эту строку с номером.

Нажмите **Ctrl+Tab**, чтобы перейти в соседнюю панель. Запустите там `pty cat` и нажмите **Alt+K**. Теперь текст попадёт во второй терминал. В первом останутся видны пронумерованные строки.

[![Слева cat -n нумерует строки, справа вводится «Санкт-Петербург»](../docs/com.mtk.map/lmx_commander/lmx-commander-terminal-panes.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-terminal-panes.png)

**F3** или **Alt+Enter** разворачивает активный терминал на обе панели. Нажмите ту же комбинацию, чтобы снова видеть оба сеанса.

[![Развёрнутый терминал с Клавой](../docs/com.mtk.map/lmx_commander/lmx-commander-terminal-full.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-terminal-full.png) [![Два сеанса после возврата из полноэкранного режима](../docs/com.mtk.map/lmx_commander/lmx-commander-terminal-portrait.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-terminal-portrait.png)

Когда терминалы расположены один над другим, откройте Клаву в нижнем и нажмите **⇄**. Клавиатура переместится к середине окна, а строка ввода останется у нижнего края.

[![Клава между двумя сеансами терминала](../docs/com.mtk.map/lmx_commander/lmx-commander-terminal-flip.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-terminal-flip.png)

В широкой и низкой панели Клава открывается справа. Кнопка **⇄** переносит её влево. Размер соседней панели сохраняется. **Ctrl+U** меняет местами целые панели. При этом Клава переезжает вместе со своим терминалом.

[![Клавиши справа от журнала команд](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-side.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-side.png) [![Клавиши слева от журнала команд](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-side-flip.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-side-flip.png)

Для завершения `cat` нажмите **Ctrl+D** на пустой строке в каждом терминале.

<a id="layouts"></a>
## Как набрать α и São Paulo

Переключайтесь между английской **US** и греческой **EL**, чтобы ввести, например, `sin(α)`. Обе раскладки доступны всегда. Клава добавляет к ним до двух раскладок из настроек системы.

[![Английская раскладка US](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-us.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-us.png) [![Греческая раскладка EL](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-el.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-el.png)

В бразильской раскладке **PT** нажмите **~**, затем **a**. Получится **ã** для *São Paulo*. Для **ó** в слове *Florianópolis* нажмите **´**, затем **o**. Чтобы ввести саму тильду, нажмите после неё пробел.

[![Тильда перед вводом ã](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-pt.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-pt.png) [![Ударение перед вводом ó](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-accent.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-accent.png)

<a id="symbols"></a>
## Знаки и цифры

Нажмите **#+=**, чтобы ввести, например, `[0, 1]` без переключения регистра. Кнопка **…** перелистывает страницы знаков.

[![Скобки и знаки препинания](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-symbols.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-symbols.png) [![Следующая страница символов](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-symbols-more.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-symbols-more.png)

Кнопка **Á** работает как **AltGr**. В русской раскладке **RU** нажмите **Á**, затем клавишу **8**, чтобы получить **₽**.

[![Знак рубля на месте восьмёрки](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-altgr.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-altgr.png)

<a id="shortcuts"></a>
## Сочетания одним пальцем

Чтобы перейти в начало файла, нажмите по очереди **Ctrl**, **Fn** и **Hom**. Клавиша **Fn** заменяет стрелки на **Hom**, **End**, **PgU** и **PgD** до первого перехода. Если вы переназначили эти действия в системе, Клава покажет ваши варианты.

[![Клавиши перехода в начало и конец строки и перелистывания страниц](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-fn.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-fn.png)

Нажмите **⇧** для одной прописной буквы или **⇪**, чтобы закрепить верхний регистр. Нажмите **⇪** ещё раз для возврата к строчным. Если попасть в промежуток между клавишами, **⇧** останется включённой до следующего нажатия.

<a id="typos"></a>
## Исправление опечаток

По умолчанию корректор выключен. Если у вас настроен [чат с агентом](read.html?doc=chat&lang=ru#profile), нажмите **AI**, чтобы включить корректор, или **AI+**, чтобы выключить. После пробела Клава отправляет агенту только что набранное слово. Агент может работать на внешнем сервере. Соседние слова, имя файла и переписка ему не передаются.

Клава принимает два вида исправлений внутри слова. Можно переставить соседние буквы (`првиет` → `привет`) или убрать случайный повтор (`спасиибо` → `спасибо`). **Ctrl+Z** отменяет последнюю поправку и сохраняет то, что вы успели напечатать после неё.

Для проверки подходят слова из 5–32 строчных букв одного алфавита с хотя бы одной гласной. Поддерживаются русские буквы и латиница, в том числе `ã`, `ç`, `é`. При открытой Клаве исправления работают в [Блокноте](read.html?doc=notes&lang=ru), черновике чата и локальных файлах `.txt`, `.text` и `.md`. Команды, пути, поисковые запросы, SQL и исходный код в IDE корректор пропускает.

Чтобы подключить отдельного агента, задайте обе переменные окружения. В `LMX_KEYBOARD_URL` укажите адрес службы, в `LMX_KEYBOARD_MODEL` — имя модели. Если указана только одна переменная или одна из них пуста, корректор останется выключенным. Чтобы вернуться к настройкам чата, удалите обе переменные и перезапустите Commander.

<a id="download"></a>
## Скачать и запустить

**Commander 233-r1 с Клавой** · без подписи · [Linux x86-64 · glibc 2.38+](downloads/233-r1/LMX-Commander-233-r1-linux-x86_64.zip) · [Windows x64](downloads/233-r1/LMX-Commander-233-r1-windows-x64.zip) · [SHA-256](downloads/233-r1/SHA256SUMS)

Распакуйте папку целиком. В Linux запустите `./window/lmx_commander`, в Windows откройте `window\lmx_commander.exe`. Для работы в терминале выберите программу из папки `terminal`. В этих архивах есть SQLite. Для внешних клиентов баз данных и сетевого комплекта `mix` скачайте [полную версию](verify-downloads.ru.md#commander).

[Исходный код](https://github.com/michael0xf/LMX/blob/main/docs/com.mtk.map/lmx_commander/native/keyboard.lm2)

[LMX Tools](read.html?doc=tools&lang=ru#applications) · [LMX Commander](read.html?doc=commander&lang=ru)
