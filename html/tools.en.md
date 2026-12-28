# LMX Tools

<a id="tools"></a>
Select a panel in [LMX Commander](read.html?doc=commander&lang=en#tools) and press **Alt+Y** or click **Tools** on the top row. Choose a program and press **Enter**. To open a second program alongside it, press **Tab** to switch panels and **Alt+Y** to open the menu again.

[Applications](#applications) · [Calculator](#calculator) · [MP3 player](#player) · [Klava](#keyboard) · [Notepad](#notes) · [ZIP archives](#archives) · [Processes](#processes)

<a id="applications"></a>
## Applications in the full edition

- [LMX Commander file manager](read.html?doc=commander&lang=en) — [select files across directories](read.html?doc=commander&lang=en#selection) as a group, [view and edit them](read.html?doc=commander&lang=en#view) or copy them to [another computer](read.html?doc=commander&lang=en#remote).
- [Database navigator](read.html?doc=db-navigator&lang=en) — [copy or move rows and individual cells](read.html?doc=db-navigator&lang=en#records) between SQLite, MySQL and PostgreSQL tables and MongoDB collections.
- [Microservice builder](read.html?doc=microservice&lang=en) — generate a service from a [`service.lmx` description](read.html?doc=microservice&lang=en#service).
- [Notepad](#notes) with [remote bulk editing](read.html?doc=commander&lang=en#shared-replace). Each contributor to a [shared Mix document](read.html?doc=commander&lang=en#wwm) has a separate cursor and draft. **Ctrl+Z** undoes your edits and preserves your colleagues’ changes.
- [Agent chat](read.html?doc=chat&lang=en) — ask about an open file or selected rows in a table.
- [Local API for agents](read.html?doc=agents&lang=en) — inspect the current document and selection.
- [MCP server over HTTP](read.html?doc=agents&lang=en#mcp) — connect an agent to a running application over the network.
- [LMX interpreter](read.html?doc=language&lang=en#interpreter) — run programs without an external compiler and save their state in the source text.
- [LMX Paint](read.html?doc=paint&lang=en). Resize the [image](read.html?doc=paint&lang=en#size) and [canvas](read.html?doc=paint&lang=en#canvas) independently. Edit pixels [under a magnifier](read.html?doc=paint&lang=en#lens) in one pane and see the result at actual size in the other. Press **F2** to [convert between formats](read.html?doc=paint&lang=en#save) or [put a JPEG into a PDF and extract it again](read.html?doc=paint&lang=en#pages) without recompression.
- [SSH terminal for Linux and macOS](read.html?doc=ssh&lang=en) — leave a program running on a remote computer and return to its terminal later.
- [LMX Math](read.html?doc=math&lang=en) — change the coefficients of an equation and watch the graph update.
- [Calculator](#calculator) keeps a history of calculations. Select an earlier expression to edit it or use its result in a new calculation.
- [MP3 player](#player) plays tracks from a directory in the background. Press **Esc** to free both panels. Choose the player again from the **Alt+Y** menu to see the current track and playback position.
- [Klava](#keyboard) splits the active panel in half. The document or terminal stays in one half and the keys appear in the other.
- [ZIP archives](#archives) — browse the contents of an archive without extracting it.
- [Processes and terminals](#processes) — run commands, review their history and return to a running program’s terminal.
- [LMX IDE from version 230](read.html?doc=ide&lang=en) — step through a program and edit its variables as it runs.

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

[Start Commander in a window](commander-download.en.md) with `./mix` on Linux or macOS, or `.\mix.exe` in Windows PowerShell. The player uses one of the panels in the Commander window.

Open a directory of recordings and choose **Alt+Y → MP3 player**. The list shows MP3 files from that directory, skipping subfolders. Leave the cursor on the first track or select another, then press **Enter** to start playback. The player continues in filename order.

The playback controls show the filename, elapsed time and total duration. In the illustration, the player is 12 seconds into a 30-second track.

[![MP3 playback on the right. A single line shows the filename, slider and time 0:12 / 0:30.](../docs/com.mtk.map/lmx_commander/lmx-commander-player.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-player.png)

Press **Space** to pause or resume. Click the timeline to jump to a position or press **←** or **→** to move one second at a time. Press **Tab** to switch to the other panel.

Press **Esc** to hide the player. Playback continues even if you change directories in both panels. Choose **Alt+Y → MP3 player** again to see the current track and elapsed time. If you paused playback, the player reopens at the same position and waits for you to press **Space**. Press **Ctrl+X** to stop playback.

Press **Alt+A** to open [agent chat](read.html?doc=chat&lang=en#player). Give the agent the track lengths and ask which tracks you have time to hear in full.

<a id="keyboard"></a>
## Klava

Klava is the on-screen keyboard in the graphical edition of [LMX Commander](read.html?doc=commander&lang=en#portrait). Open a file with **F4** and tap the yellow **⌨** in the editor’s title bar or press **Alt+K**. Klava takes half the editor panel. The cursor stays in the text and the other panel keeps its size.

To match the screenshot, turn the screen upright, expand the editor across both panels with **F3**, then open Klava. The keys appear below the text in a tall panel or to the right in a wide, shallow one. Tap **⇄** to swap the two halves. Tap **×** or press **Alt+K** again to give the editor its full area back. Klava works the same way in a [terminal](read.html?doc=commander&lang=en#terminal).

The keys are round and all the same size. A tap in a gap types nothing. Even if you miss a key after pressing **Shift**, the next letter will still be uppercase.

[![The editor above Klava, with the Russian keyboard layout selected.](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard.png)

**Typing São Paulo.** The top row always includes the US English **US** and Greek **EL** layouts. Klava picks up to two more from your system. Here they are Russian **RU** and Brazilian Portuguese **PT**.

Select **PT**. To type **ã**, tap the tilde **~** and then **a**. In the screenshot the tilde is already selected. To type the tilde itself, follow it with a space. To type the **ó** in *Florianópolis*, tap **´** and then **o**.

[![Brazilian Portuguese layout. The highlighted tilde to the right of ç is waiting for a letter.](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-pt.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-pt.png)

Tap **#+=** for symbols. The digits stay in place, with their usual shifted symbols directly below. Tap **…** to cycle through the symbol pages.

**Á** works like **AltGr** on a physical keyboard, revealing extra characters in the current layout. For example, on the Russian layout **Á** followed by **8** gives **₽**. Tap **⇧** for a single **Shift** or **⇪** for Caps Lock.

**Where are Home and End?** Tap **Fn**. The **←** and **→** keys become **Hom** and **End**, while **↑** and **↓** become **PgU** and **PgD** for paging. The arrows return after one keystroke. If your system assigns different navigation actions to these keys, Klava shows those instead.

[![The bottom row with Fn active. Hom and End are to the left of Space, PgU and PgD to the right of Fn.](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-fn.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-fn.png)

You can enter shortcuts with one finger. For **Ctrl+Home**, tap **Ctrl**, **Fn** and **Hom** in sequence.

**Typos.** Klava offers no suggestions or word completion. Correction is off by default. Once you have configured an agent, tap **AI** to enable correction and **AI+** to turn it off.

After a space, Klava sends a single word to the selected agent for checking. The agent may run on an external server. It receives no surrounding words, filename or chat history.

The agent checks words of 5–32 lowercase letters, either Latin or Cyrillic, with at least one vowel. Klava accepts only a swap of two adjacent letters inside a word (`freind` → `friend`) or the removal of an accidental duplicate (`keybooard` → `keyboard`). While you continue typing, **Ctrl+Z** undoes the last correction and keeps the text you entered afterwards.

Correction works in notes, chat drafts and local `.txt`, `.text` and `.md` files. It skips commands, search queries and source code in the IDE. To use a separate agent, set `LMX_KEYBOARD_URL` to the service address and `LMX_KEYBOARD_MODEL` to the model name. If neither is set, Klava uses the [chat settings](read.html?doc=chat&lang=en#profile).

These screenshots show the graphical edition of Commander [built from source](https://github.com/michael0xf/LMX/tree/main/docs/com.mtk.map/lmx_commander/native/gui). The **229-r2** downloads do not include Klava.

<a id="notes"></a>
## Notepad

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
