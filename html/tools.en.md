# LMX Tools

<a id="tools"></a>
Select a panel in [LMX Commander](read.html?doc=commander&lang=en#tools) and press **Alt+Y** or click **Tools** on the top row. Choose a program and press **Enter**. To open a second program alongside it, press **Tab** to switch panels and **Alt+Y** to open the menu again.

[Applications](#applications) · [Calculator](#calculator) · [MP3 player](#player) · [Notepad](#notes) · [ZIP archives](#archives) · [Processes](#processes)

<a id="applications"></a>
## Applications in the full edition

- [LMX Commander file manager](read.html?doc=commander&lang=en)
  - [Selecting a group of files](read.html?doc=commander&lang=en#selection)
  - [Viewing and editing files](read.html?doc=commander&lang=en#view)
  - [Another computer in the opposite panel](read.html?doc=commander&lang=en#remote)
- [Database navigator](read.html?doc=db-navigator&lang=en)
  - [Copying and moving rows and cells](read.html?doc=db-navigator&lang=en#records)
- [Microservice builder](read.html?doc=microservice&lang=en)
  - [Building a service from service.lmx](read.html?doc=microservice&lang=en#service)
- [Notepad](#notes)
  - [Shared Mix documents](read.html?doc=commander&lang=en#wwm)
  - [Remote bulk editing](read.html?doc=commander&lang=en#shared-replace)
- [Agent chat](read.html?doc=chat&lang=en)
- [Local API for agents](read.html?doc=agents&lang=en)
- [MCP server over HTTP](read.html?doc=agents&lang=en#mcp)
- [LMX interpreter](read.html?doc=language&lang=en#interpreter)
- [LMX Paint](read.html?doc=paint&lang=en)
  - [Resizing an image](read.html?doc=paint&lang=en#size)
  - [Resizing the canvas](read.html?doc=paint&lang=en#canvas)
  - [Editing under a magnifier](read.html?doc=paint&lang=en#lens)
  - [Converting image formats](read.html?doc=paint&lang=en#save)
  - [PDF and TIFF pages](read.html?doc=paint&lang=en#pages)
- [SSH terminal for Linux and macOS](read.html?doc=ssh&lang=en)
- [LMX Math](read.html?doc=math&lang=en)
- [Calculator](#calculator)
- [MP3 player](#player)
- [ZIP archives](#archives)
- [Processes and terminals](#processes)
- [LMX IDE from version 230](read.html?doc=ide&lang=en)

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

The built-in MP3 player plays the tracks in the selected directory in the background. Both Commander panels remain available for other work.

[Start Commander in a window](commander-download.en.md) with `./mix` on Linux or macOS, or `.\mix.exe` in Windows PowerShell. The player uses one of the panels in the Commander window.

Open a directory of recordings and choose **Alt+Y → MP3 player**. The list shows MP3 files from that directory, skipping subfolders. Leave the cursor on the first track or select another, then press **Enter** to start playback. The player continues in filename order.

The playback controls show the filename, elapsed time and total duration. In the illustration, the player is 12 seconds into a 30-second track.

[![MP3 playback on the right. A single line shows the filename, slider and time 0:12 / 0:30.](../docs/com.mtk.map/lmx_commander/lmx-commander-player.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-player.png)

Press **Space** to pause or resume. Click the timeline to jump to a position or press **←** or **→** to move one second at a time. Press **Tab** to switch to the other panel.

Press **Esc** to hide the player. Playback continues even if you change directories in both panels. Choose **Alt+Y → MP3 player** again to see the current track and elapsed time. If you paused playback, the player reopens at the same position and waits for you to press **Space**. Press **Ctrl+X** to stop playback.

Press **Alt+A** to open [agent chat](read.html?doc=chat&lang=en#player). Give the agent the track lengths and ask which tracks you have time to hear in full.

<a id="notes"></a>
## Notepad

**Notepad with [remote bulk editing](read.html?doc=commander&lang=en#shared-replace).** Each contributor to a [shared Mix document](read.html?doc=commander&lang=en#wwm) has a separate cursor and draft. **Ctrl+Z** undoes your edits and preserves your colleagues’ changes.

Press **Alt+N**, choose a shared document and press **F4** to edit it.

For temporary notes, choose **Alt+Y → Notepad**. Press **Insert** and type a line. **Enter** stores it and **Esc** cancels the edit. Open Notepad on the other panel as well. Both panels share the notes and each keeps its own cursor position. The notes are discarded when you quit Commander.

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
