# LMX Tools

<a id="tools"></a>
В одной из панелей [LMX Commander](read.html?doc=commander&lang=ru#tools) нажмите **Alt+Y** или откройте меню **Tools** в верхней строке. Выберите программу и нажмите **Enter**. Чтобы открыть вторую программу рядом, перейдите в соседнюю панель клавишей **Tab** и снова нажмите **Alt+Y**.

[Приложения](#applications) · [Калькулятор](#calculator) · [MP3-плеер](#player) · [Блокнот](#notes) · [Архивы ZIP](#archives) · [Процессы](#processes)

<a id="applications"></a>
## Приложения полной сборки

- [Файловый менеджер LMX Commander](read.html?doc=commander&lang=ru)
  - [Групповое выделение файлов](read.html?doc=commander&lang=ru#selection)
  - [Просмотр и редактирование файлов](read.html?doc=commander&lang=ru#view)
  - [Другой компьютер на соседней панели](read.html?doc=commander&lang=ru#remote)
- [Навигатор по базам данных](read.html?doc=db-navigator&lang=ru)
  - [Копирование и перенос строк и ячеек](read.html?doc=db-navigator&lang=ru#records)
- [Построитель микросервисов](read.html?doc=microservice&lang=ru)
  - [Сборка по описанию service.lmx](read.html?doc=microservice&lang=ru#service)
- [Блокнот](#notes)
  - [Общий документ Mix](read.html?doc=commander&lang=ru#wwm)
  - [Удалённая массовая правка](read.html?doc=commander&lang=ru#shared-replace)
- [Чат с агентом](read.html?doc=chat&lang=ru)
- [Локальный API для агентов](read.html?doc=agents&lang=ru)
- [MCP-сервер по HTTP](read.html?doc=agents&lang=ru#mcp)
- [Интерпретатор LMX](read.html?doc=language&lang=ru#interpreter)
- [LMX Paint](read.html?doc=paint&lang=ru)
  - [Размер изображения](read.html?doc=paint&lang=ru#size)
  - [Размер холста](read.html?doc=paint&lang=ru#canvas)
  - [Редактирование под лупой](read.html?doc=paint&lang=ru#lens)
  - [Преобразование форматов](read.html?doc=paint&lang=ru#save)
  - [Страницы PDF и TIFF](read.html?doc=paint&lang=ru#pages)
- [Терминал SSH для Linux и macOS](read.html?doc=ssh&lang=ru)
- [LMX Math](read.html?doc=math&lang=ru)
- [Калькулятор](#calculator)
- [MP3-плеер](#player)
- [Архивы ZIP](#archives)
- [Процессы и терминалы](#processes)
- [LMX IDE с версии 230](read.html?doc=ide&lang=ru)

[![Слева открыто меню Tools. Справа остался каталог LMX.](../docs/com.mtk.map/lmx_commander/lmx-commander-tools.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-tools.png)

Откройте **Tools → Приложения**. В начале списка находятся встроенные программы, за ними — ярлыки приложений компьютера. Чтобы найти программу, введите часть её имени в строку поиска.

Нажмите **Enter** на значке встроенной программы, чтобы открыть её в той же панели. Для ярлыка Linux откроется карточка с описанием программы. В [текстовом списке](https://github.com/michael0xf/LMX/blob/main/docs/com.mtk.map/lmx_commander/native/tests/frames/applications.txt) имя значка указано в квадратных скобках.

[![Встроенные программы и ярлыки Linux с их значками.](../docs/com.mtk.map/lmx_commander/lmx-commander-apps.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-apps.png)

<a id="calculator"></a>
## Калькулятор

Для проверки введите `0.1+0.2` и нажмите **Enter**. В [заголовке панели](https://github.com/michael0xf/LMX/blob/main/docs/com.mtk.map/lmx_commander/native/tests/frames/calculator.txt) появится `0.3`. Выберите первую строку, допишите `+2` и снова нажмите **Enter**. Получится `2.3`.

Оставьте слева список приложений. Справа выберите **Tools → Калькулятор**. Пусть стоимость двух товаров составляет 120 и 80 рублей, а доставка — 15 процентов от их стоимости. Введите `(120+80)*1.15` и нажмите **Enter**. Справа появится сумма с учётом доставки.

Выберите **Продолжить с результатом**, чтобы использовать полученную сумму в следующем действии. Если неверно указана цена, выберите **Изменить выражение** и поправьте её. Пункт **Новое выражение** очищает строку ввода.

[![Результат вычисления 230.00 и исходное выражение справа.](../docs/com.mtk.map/lmx_commander/lmx-commander-calculator.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-calculator.png)

<a id="player"></a>
## MP3-плеер

Встроенный MP3-плеер проигрывает записи из выбранного каталога в фоновом режиме. Обе панели Commander остаются в вашем распоряжении.

[Запустите Commander в окне](commander-download.ru.md) командой `./mix` в Linux или macOS либо `.\mix.exe` в Windows PowerShell. Плеер занимает одну из панелей Commander, отдельного окна у него нет.

Откройте каталог с записями и выберите **Alt+Y → MP3-плеер**. Плеер покажет MP3-файлы этого каталога. Записи из вложенных папок в список не входят. Оставьте курсор на первой записи или выберите другую и нажмите **Enter**. Дальше плеер переходит от записи к записи в порядке имён.

В строке управления видны имя файла, бегунок и время воспроизведения. На снимке с начала записи прошло 12 секунд из 30.

[![MP3-плеер справа. В одной строке видны имя 440 Гц.mp3, бегунок и время 0:12 / 0:30.](../docs/com.mtk.map/lmx_commander/lmx-commander-player.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-player.png)

**Пробел** приостанавливает и возобновляет воспроизведение. Щёлкните по шкале, чтобы перейти к нужному месту, или нажимайте **←** и **→** с шагом в одну секунду. Клавиша **Tab** переводит курсор в соседнюю панель.

Нажмите **Esc**, чтобы скрыть плеер. Музыка продолжит звучать, даже если вы смените каталоги в обеих панелях. Снова выберите **Alt+Y → MP3-плеер**. Курсор окажется на текущей записи, внизу будет видно, сколько времени прошло. Если вы поставили запись на паузу, плеер откроется на том же месте и дождётся нажатия **Пробела**. **Ctrl+X** останавливает воспроизведение.

В [чате с агентом](read.html?doc=chat&lang=ru#player) по **Alt+A** можно указать длительность записей и спросить, какие из них вы успеете прослушать целиком.

<a id="notes"></a>
## Блокнот

**Блокнот с [удалённой массовой правкой](read.html?doc=commander&lang=ru#shared-replace).** У каждого участника [общего документа Mix](read.html?doc=commander&lang=ru#wwm) свой курсор и свой черновик. **Ctrl+Z** отменяет ваши правки, сохраняя изменения коллег.

Чтобы открыть общий документ, нажмите **Alt+N**, выберите его в списке и нажмите **F4**.

Для заметок на время работы выберите **Alt+Y → Блокнот**. Нажмите **Insert** и введите строку. **Enter** запоминает её, **Esc** отменяет ввод. Откройте блокнот и на другой панели. Записи будут общими, а положение курсора у каждой панели своё. При выходе из Commander записи удаляются.

<a id="archives"></a>
## Архивы ZIP

Чтобы посмотреть содержимое архива, установите курсор на ZIP-файл и выберите **Tools → Архивы ZIP**. В панели появится список имён. Распаковывать архив для этого не требуется.

<a id="processes"></a>
## Процессы

В меню **Процессы** можно ввести команду, посмотреть историю команд и вывод терминала, открыть [отдельный терминал](read.html?doc=commander&lang=ru#terminal) или вернуться к [работающей программе](read.html?doc=commander&lang=ru#bookmarks).

Чтобы проверить работу в отдельном терминале, выберите **Tools → Процессы → Терминал · cat -n**. Введите две строки, завершая каждую клавишей **Enter**. Терминал показывает ввод, а программа выводит каждую полученную строку с её порядковым номером.

[![В отдельном терминале программа cat пронумеровала две строки.](../docs/com.mtk.map/lmx_commander/lmx-commander-child.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-child.png)

В [командной строке](read.html?doc=commander&lang=ru#terminal) тот же терминал открывается командой `pty cat -n`. Для возврата к панелям нажмите **Ctrl+O**, для выбора сеанса — **Alt+T**.

[LMX Commander](read.html?doc=commander&lang=ru) · [Содержание](index.ru.md#project-documents)
