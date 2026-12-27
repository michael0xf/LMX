# LMX Tools

<a id="tools"></a>
Select a panel in [LMX Commander](read.html?doc=commander&lang=en#tools) and press **Alt+Y** or click **Tools** on the top row. Move the cursor to the program name and press **Enter**. To open a second program in the other panel, press **Tab** and choose **Tools** again.

| Tools → Applications | Example |
| --- | --- |
| [LMX Paint](read.html?doc=paint&lang=en) | Change a single pixel under the magnifying glass. The other panel shows the icon at its actual size. |
| [Database navigator](read.html?doc=db-navigator&lang=en) | Compare an order in a MySQL table with a delivery note in a MongoDB collection. |
| [SSH terminal](read.html?doc=ssh&lang=en) | Run a full-screen editor on another computer. |
| [LMX IDE](read.html?doc=ide&lang=en) | Turn the mouse wheel over the value of a variable to change it while the program is running. |
| [LMX Math](read.html?doc=math&lang=en) | Choose the sunflower from the demonstrations menu and change the angle between successive seeds. |
| [Agent chat](read.html?doc=chat&lang=en) | Mark several files, press **Alt+A** and ask how much space the copy will take. |

[Applications](#applications) · [Calculator](#calculator) · [MP3 player](#player) · [Notepad](#notes) · [ZIP archives](#archives) · [Processes](#processes)

[![Tools is open on the left. The LMX directory remains visible on the right.](../docs/com.mtk.map/lmx_commander/lmx-commander-tools.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-tools.png)

<a id="applications"></a>
## Applications

In the [terminal list](https://github.com/michael0xf/LMX/blob/main/docs/com.mtk.map/lmx_commander/native/tests/frames/applications.txt), the name of a Linux launcher is followed by its icon name in brackets. **Enter** displays the launcher details without executing its `Exec` field.

Built-in applications come first, followed by shortcuts from the computer. Each entry has an icon and a name. Press **Enter** on a built-in program to open it in the same panel. On a system shortcut, **Enter** displays the application details.

The illustration shows Linux application icons below the built-in programs. To find an application in a long list, type part of its name in the search box.

[![Internal commands and Linux applications with their icons.](../docs/com.mtk.map/lmx_commander/lmx-commander-apps.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-apps.png)

<a id="calculator"></a>
## Calculator

Enter `0.1+0.2` and press **Enter**. The [panel title](https://github.com/michael0xf/LMX/blob/main/docs/com.mtk.map/lmx_commander/native/tests/frames/calculator.txt) shows `0.3`. Select the first row, append `+2` and press **Enter** again to get `2.3`.

Leave the application list on the left. On the right choose **Tools → Calculator**. Suppose two items cost 120 and 80 and delivery adds 15 percent. Enter `(120+80)*1.15` and press **Enter**. The right panel shows the total including delivery.

Choose **Continue with result** to use the total in the next calculation. To correct a price, choose **Edit expression**. **New expression** clears the input line.

[![The result 230.00 and the original expression in the right panel.](../docs/com.mtk.map/lmx_commander/lmx-commander-calculator.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-calculator.png)

<a id="player"></a>
## MP3 player

In the terminal, open the directory of recordings, press **Alt+Y** and choose **MP3-плеер**. Select a track and press **Enter**. The playback controls appear at the bottom of the [panel](https://github.com/michael0xf/LMX/blob/main/docs/com.mtk.map/lmx_commander/native/tests/frames/player.txt). Press **Space** to pause or **Ctrl+X** to stop.

```text
= 2.mp3                 [*----------] 0:00/0:06
```

In the graphical window, choose **Tools → MP3 player → Open directory**. The player starts with the first MP3 file and continues in filename order. It skips subdirectories. To start at a different track, move the cursor to it and press **Enter**.

One control line above the list shows the filename, position slider, elapsed time and total duration. In the illustration, 12 seconds of a 30-second track have elapsed.

[![MP3 playback on the right. A single line shows the filename, slider and time 0:12 / 0:30.](../docs/com.mtk.map/lmx_commander/lmx-commander-player.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-player.png)

**Space** pauses and resumes playback. Drag the slider to a position or use **←** and **→** to move one second at a time. The comma and period keys select the previous and next tracks. Press **Tab** to work in the other panel while playback continues.

<a id="notes"></a>
## Notepad

In **Notepad**, press **Insert** and type a line. **Enter** stores it and **Esc** cancels the edit. Open Notepad on the other panel as well. Both panels share the notes and each keeps its own cursor position. The notes are discarded when you quit Commander.

<a id="archives"></a>
## ZIP archives

To inspect an archive, place the cursor on a ZIP file and choose **Tools → ZIP archives**. The panel lists its contents without extracting the files.

<a id="processes"></a>
## Processes

Use **Processes** to enter a command, review the command history and terminal output, open a [separate terminal](read.html?doc=commander&lang=en#terminal) or return to a [running program](read.html?doc=commander&lang=en#bookmarks).

To try a separate terminal, choose **Tools → Processes → Terminal · cat -n**. Type two lines, pressing **Enter** after each one. The terminal echoes the input and the program prints each line with its number.

[![The cat program numbers two lines in its own terminal.](../docs/com.mtk.map/lmx_commander/lmx-commander-child.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-child.png)

At the [command line](read.html?doc=commander&lang=en#terminal), type `pty cat -n` to open the same terminal. Press **Ctrl+O** to return to the panels and **Alt+T** to select a session.

[LMX Commander](read.html?doc=commander&lang=en) · [Contents](index.en.md#project-documents)
