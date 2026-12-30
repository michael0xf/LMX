# Процессы и терминалы

Чтобы открыть программу, выберите **Applications** (**Alt+Y**). Чтобы вернуться к уже открытой, выберите рядом **Processes** (**Alt+T**), найдите её в списке и нажмите **Enter**. При переключении Commander сохраняет открытое приложение. Системные процессы находятся в конце списка.

[![Список открытых приложений LMX и внешних процессов](../docs/com.mtk.map/lmx_commander/lmx-commander-processes.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-processes.png)

Для действий с файлом, папкой или программой нажмите **…** справа в строке или выделите строку и нажмите **Shift+Fα**.

[![Действия с выбранным файлом](../docs/com.mtk.map/lmx_commander/lmx-commander-actions.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-actions.png)

В конце списка видны PID и названия процессов, доступных текущему пользователю. **F5** обновляет список. Нажмите **Enter**, чтобы перейти к окну. Если процесс запущен в терминале Commander, откроется его сеанс. Для остальных Commander просит оконную систему показать окно по PID. В Linux для этого нужен X11 или XWayland. У фоновой службы может не быть окна. Через **…** можно посмотреть сведения и скопировать PID, а если системе известен путь к программе, открыть её папку или скопировать путь.

В меню **Alt+Y → Процессы** можно ввести команду, посмотреть историю команд и вывод терминала, открыть [отдельный терминал](read.html?doc=commander&lang=ru#terminal) или вернуться к [работающей программе](read.html?doc=commander&lang=ru#bookmarks).

Чтобы проверить работу в отдельном терминале, выберите **Alt+Y → Процессы → Терминал · cat -n**. Введите две строки, завершая каждую клавишей **Enter**. Терминал показывает ввод, а программа выводит каждую полученную строку с её порядковым номером.

[![В отдельном терминале программа cat пронумеровала две строки.](../docs/com.mtk.map/lmx_commander/lmx-commander-child.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-child.png)

В [командной строке](read.html?doc=commander&lang=ru#terminal) тот же терминал открывается командой `terminal: "cat -n"`. Для возврата к панелям нажмите **Ctrl+O**, для выбора сеанса — **Alt+T**.

Нажмите **Alt+K**, чтобы ввести команду с [экранной клавиатуры](read.html?doc=keyboard&lang=ru#terminal).

[LMX Tools](read.html?doc=tools&lang=ru#applications) · [LMX Commander](read.html?doc=commander&lang=ru)
