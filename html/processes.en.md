# Processes and terminals

Choose **Applications** (**Alt+Y**) to open a program. To return to one you already opened, choose **Processes** beside it (**Alt+T**), select the program and press **Enter**. Commander keeps the previous application open when you switch. System processes appear at the end of the list.

[![Open LMX applications and external processes](../docs/com.mtk.map/lmx_commander/lmx-commander-processes.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-processes.png)

To see actions for a file, folder or program, click **…** at the right of its row or select the row and press **Shift+Fα**.

[![Actions for the selected file](../docs/com.mtk.map/lmx_commander/lmx-commander-actions.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-actions.png)

The last rows show the PID and name of each process visible to your account. **F5** refreshes the list. Press **Enter** to switch to its window. For a process running in a Commander terminal, this opens its session. For other processes, Commander asks the desktop to activate a window by PID. On Linux this requires X11 or XWayland. A background service may have no window. Use **…** to see details or copy the PID. When the executable path is available, you can also open its folder or copy the path.

Use **Alt+Y → Processes** to enter a command, review the command history and terminal output, open a [separate terminal](read.html?doc=commander&lang=en#terminal) or return to a [running program](read.html?doc=commander&lang=en#bookmarks).

To try a separate terminal, choose **Alt+Y → Processes → Terminal · cat -n**. Type two lines, pressing **Enter** after each one. The terminal echoes the input and the program prints each line with its number.

[![The cat program numbers two lines in its own terminal.](../docs/com.mtk.map/lmx_commander/lmx-commander-child.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-child.png)

At the [command line](read.html?doc=commander&lang=en#terminal), type `terminal: "cat -n"` to open the same terminal. Press **Ctrl+O** to return to the panels and **Alt+T** to select a session.

Press **Alt+K** to type a command with the [on-screen keyboard](read.html?doc=keyboard&lang=en#terminal).

[LMX Tools](read.html?doc=tools&lang=en#applications) · [LMX Commander](read.html?doc=commander&lang=en)
