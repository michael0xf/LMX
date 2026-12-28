# LMX Tools

<a id="tools"></a>
Select a panel in [LMX Commander](read.html?doc=commander&lang=en#tools) and press **Alt+Y** or click **Tools** on the top row. Choose a program and press **Enter**. To open a second program alongside it, press **Tab** to switch panels and **Alt+Y** to open the menu again.

[Applications](#applications) · [Calculator](#calculator) · [MP3 player](#player) · [Notepad](#notes) · [ZIP archives](#archives) · [Processes](#processes)

<a id="applications"></a>
## Applications in the full edition

- [LMX Paint](read.html?doc=paint&lang=en) lets you [resize an image](read.html?doc=paint&lang=en#size), [resize the canvas](read.html?doc=paint&lang=en#canvas) and [edit individual pixels under a magnifier](read.html?doc=paint&lang=en#lens). The other panel shows each change at actual size. Press **F2** to [convert an image](read.html?doc=paint&lang=en#save), [save a PDF page as an image](read.html?doc=paint&lang=en#pages) or turn a drawing into a PDF.
- [Database navigator](read.html?doc=db-navigator&lang=en) opens two databases side by side. Compare an order in a MySQL table with a delivery note in a MongoDB collection.
- [SSH terminal](read.html?doc=ssh&lang=en) lets you run commands and use a full-screen editor on another computer.
- [LMX Math](read.html?doc=math&lang=en) draws graphs and pictures. Choose the sunflower from the demonstrations menu and watch the pattern change as you adjust the angle between successive seeds.
- [LMX IDE](read.html?doc=ide&lang=en) (from version 230) — work with source code and variable values while a program runs.
- [Agent chat](read.html?doc=chat&lang=en) opens beside the current panel when you press **Alt+A**. Mark some files and ask how much space a copy will take.

[![Tools is open on the left. The LMX directory remains visible on the right.](../docs/com.mtk.map/lmx_commander/lmx-commander-tools.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-tools.png)

Open **Tools → Applications**. Built-in programs come first, followed by application shortcuts from your computer. To find a program, type part of its name in the search box.

Press **Enter** on a built-in program to open it in the same panel. On a Linux shortcut, **Enter** displays the application details. In the [terminal list](https://github.com/michael0xf/LMX/blob/main/docs/com.mtk.map/lmx_commander/native/tests/frames/applications.txt), the icon name appears in brackets.

[![Internal commands and Linux applications with their icons.](../docs/com.mtk.map/lmx_commander/lmx-commander-apps.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-apps.png)

<a id="calculator"></a>
## Calculator

Enter `0.1+0.2` and press **Enter**. The [panel title](https://github.com/michael0xf/LMX/blob/main/docs/com.mtk.map/lmx_commander/native/tests/frames/calculator.txt) shows `0.3`. Select the first row, append `+2` and press **Enter** again to get `2.3`.

Leave the application list on the left. On the right choose **Tools → Calculator**. Suppose two items cost 120 and 80 and delivery adds 15 percent. Enter `(120+80)*1.15` and press **Enter**. The right panel shows the total including delivery.

Choose **Continue with result** to use the total in the next calculation. To correct a price, choose **Edit expression**. **New expression** clears the input line.

[![The result 230.00 and the original expression in the right panel.](../docs/com.mtk.map/lmx_commander/lmx-commander-calculator.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-calculator.png)

<a id="player"></a>
## MP3 player

To play audio, use the graphical edition of Commander. Press **Alt+Y** and choose **MP3 player → Open directory**. The player starts with the first MP3 file and continues in filename order, skipping subfolders. To start elsewhere, select a track and press **Enter**.

The playback controls show the filename, elapsed time and total duration. In the illustration, the player is 12 seconds into a 30-second track.

[![MP3 playback on the right. A single line shows the filename, slider and time 0:12 / 0:30.](../docs/com.mtk.map/lmx_commander/lmx-commander-player.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-player.png)

Press **Space** to pause or resume playback and **Ctrl+X** to stop. Drag the slider to a new position or press **←** or **→** to move one second at a time. Press **Tab** to work in the other panel while the track plays.

To find a similar passage in another recording, mark an excerpt on the timeline and press **Alt+A**. In [agent chat](read.html?doc=chat&lang=en#player), ask to hear the two excerpts back to back.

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
