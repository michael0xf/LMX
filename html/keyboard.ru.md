# Клава

Клава — экранная клавиатура [LMX Commander](read.html?doc=commander&lang=ru). Откройте файл по **F4** и нажмите **⌨** в правом конце поля **Поиск** или **Alt+K**. Клава займёт половину панели редактора. Курсор останется в тексте, и можно сразу печатать.

[Размер и положение](#panel) · [Ввод в терминале](#terminal) · [Раскладки](#layouts) · [Символы](#symbols) · [Сочетания клавиш](#shortcuts) · [Опечатки](#typos)

<a id="panel"></a>
## Как оставить больше места для текста

Внизу редактора нажмите **F3 Expand**, чтобы развернуть панель, или **F3 Restore**, чтобы вернуть её к прежнему размеру. Клава изменит размер вместе с панелью. **^G Find** открывает поиск по тексту.

На телефоне поверните экран вертикально и разверните редактор на обе панели клавишей **F3**. Теперь вызовите Клаву. Текст и клавиши поделят весь экран поровну.

[![Русская раскладка при развёрнутом редакторе](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard.png)

Цифры всегда остаются над буквами. В узкой панели над цифрами идёт ряд **F1**–**F10**, **Á** (AltGr) и **⇪** (Caps Lock). Когда справа хватает места, эти двенадцать клавиш переходят туда по три в ряд.

Поверните экран горизонтально. Если руки закрывают последнюю строку, нажмите **⇄**, чтобы перенести клавиши наверх. Повторное нажатие вернёт их вниз.

[![Клавиши под текстом](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-wide.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-wide.png) [![Клавиши над текстом после нажатия ⇄](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-wide-flip.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-wide-flip.png)

Чтобы убрать Клаву, снова нажмите **⌨** в правом конце поля **Поиск** или **Alt+K**. Редактор снова займёт всю панель.

<a id="terminal"></a>
## Как вводить команды и видеть результат

В графическом Commander откройте [терминал](read.html?doc=commander&lang=ru#terminal) по **Ctrl+O**. Нажмите **Alt+K**, наберите `pty cat -n` и нажмите **↵**. Теперь каждая введённая строка вернётся с порядковым номером.

Чтобы поработать во втором терминале, перейдите в соседнюю панель по **Ctrl+Tab** и запустите там `pty cat`. Вызовите Клаву в этой панели. Первый терминал останется целиком на виду.

[![Слева cat -n нумерует строки, справа вводится «Санкт-Петербург»](../docs/com.mtk.map/lmx_commander/lmx-commander-terminal-panes.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-terminal-panes.png)

На вертикальном экране нажмите **F3**, чтобы развернуть активный терминал. Нажмите **F3** ещё раз, чтобы снова видеть оба сеанса.

[![Развёрнутый терминал с Клавой](../docs/com.mtk.map/lmx_commander/lmx-commander-terminal-full.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-terminal-full.png) [![Два сеанса после возврата из полноэкранного режима](../docs/com.mtk.map/lmx_commander/lmx-commander-terminal-portrait.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-terminal-portrait.png)

Если вы следите за выводом верхнего терминала, нажмите **⇄** в нижнем. Строка ввода переместится к нижнему краю экрана.

[![Клава между двумя сеансами терминала](../docs/com.mtk.map/lmx_commander/lmx-commander-terminal-flip.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-terminal-flip.png)

В широкой и низкой панели Клава открывается справа. Кнопка **⇄** переносит её влево. Размер соседней панели при этом сохраняется.

[![Клавиши справа от журнала команд](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-side.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-side.png) [![Клавиши слева от журнала команд](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-side-flip.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-side-flip.png)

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

Нажмите **⇧** для одной прописной буквы или **⇪**, чтобы закрепить верхний регистр. Если палец попал между клавишами, **⇧** останется включённой до следующего нажатия.

<a id="typos"></a>
## Исправление опечаток

По умолчанию корректор выключен. Если у вас настроен [чат с агентом](read.html?doc=chat&lang=ru#profile), нажмите **AI**, чтобы включить корректор, или **AI+**, чтобы выключить. После пробела Клава отправляет агенту только что набранное слово. Агент может работать на внешнем сервере. Соседние слова, имя файла и переписка ему не передаются.

Клава принимает два вида исправлений внутри слова. Можно переставить соседние буквы (`првиет` → `привет`) или убрать случайный повтор (`спасиибо` → `спасибо`). **Ctrl+Z** отменяет последнюю поправку и сохраняет то, что вы успели напечатать после неё.

Корректор проверяет слова из 5–32 строчных букв одного алфавита, латиницы или кириллицы, хотя бы с одной гласной. Он работает в [Блокноте](read.html?doc=notes&lang=ru), черновике чата и локальных файлах `.txt`, `.text` и `.md`. Команды, поисковые запросы и исходный код в IDE он пропускает.

Чтобы подключить отдельного агента, задайте адрес службы в `LMX_KEYBOARD_URL` и имя модели в `LMX_KEYBOARD_MODEL`. Если обе переменные отсутствуют, Клава берёт настройки чата.

Клава входит в [графический Commander для Linux и Windows](verify-downloads.ru.md#commander). [Исходный код](https://github.com/michael0xf/LMX/tree/main/docs/com.mtk.map/lmx_commander/native/gui).

[LMX Tools](read.html?doc=tools&lang=ru#applications) · [LMX Commander](read.html?doc=commander&lang=ru)
