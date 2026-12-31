# LMX Commander

LMX Commander is a two-panel file manager with a command line. To copy a file, open the source directory in one panel and the destination directory in the other. Move the cursor to the filename in the source directory and press **F5**. Both paths are already available to Commander. Check the destination and confirm the copy.

The panel containing the list cursor is the *current panel*. **Tab** moves the cursor to the other panel. Pressing **F5** now copies in the opposite direction. **Ctrl+U** exchanges the panels, including their contents and navigation histories.

[Download and start](commander-download.en.md) · [API for agents](agents.en.md) · [Using the terminal](#native) · [Root directories](#roots) · [Applications](read.html?doc=tools&lang=en) · [Shared Mix document](#wwm) · [Another computer](#remote) · [HTTP service example](#service)

In the `LMX` folder of the [full build](index.html?lang=en#downloads), run `./lmx` on Linux or `lmx.exe` on Windows. On first launch, the left panel opens the [applications directory](read.html?doc=tools&lang=en) and the right panel lists the [root directories](#roots).

[![First launch of Commander with application shortcuts on the left and available roots on the right.](../docs/com.mtk.map/lmx_commander/lmx-commander-start.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-start.png)

When you exit, Commander saves the session to [`data/lastState.lmx`](commander-download.en.md#data). On the next launch it restores both panels, the selected files, navigation histories, bookmarks, notes and calculator input.

To keep a separate workspace, copy the file under another name with the `.lmx` extension. Click the copy or select it and press **Enter**. Commander reads the document as data. It never runs commands from the file. If an editor or another application has unsaved work, finish that work and close the application first.

The `workspace: "LMX Commander"` line identifies a session document. Each `panel` entry has its own directory. You can keep a single panel and add your own fields. Setting `LMX_LEFT` or `LMX_RIGHT` at launch opens the specified directories and leaves the last saved session untouched.

<a id="native"></a>
## Using the Linux terminal

For a terminal-only installation, download [Linux Terminal x86-64](index.html?lang=en#downloads). Extract the archive and run `./lmx`. Click the search field above the files to search the panel. **Alt+K** opens and closes [Klava](read.html?doc=keyboard&lang=en).

Open a UTF-8 terminal in the `LMX` folder of the [full build](index.html?lang=en#downloads). Run `./lmx terminal` to open both panels in that terminal. To choose the starting directories, specify them at launch.

```sh
LMX_LEFT="$PWD" LMX_RIGHT="$HOME" ./lmx terminal
```

[![LMX Commander showing the Left and Right folders. The cursor is in the left panel.](../docs/com.mtk.map/lmx_commander/lmx-commander-first.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-first.png)

For this example, open `Left` in the left panel and `Right` in the right panel. The cursor is on `заказ.lmx`. Press **F5**. A prompt appears in the middle of the [screen](https://github.com/michael0xf/LMX/blob/main/docs/com.mtk.map/lmx_commander/native/tests/frames/copy.txt).

```text
Keyboard  COPY
/demo/Left/заказ.lmx
/demo/Right/заказ.lmx
Y Confirm   Esc Cancel
```

Check both names. Press **Y** to start copying or **Esc** to cancel. If a path is cut off, enlarge the terminal. On error, correct the cause and press **R** to retry or **S** to skip the current entry. Commander lists skipped entries when the operation ends.

When moving a directory across volumes, choose **C** and confirm the copy. Compare the two trees. To remove the original, select it, press **F8** and confirm deletion separately.

When a [connected agent](../docs/com.mtk.map/lmx_commander/native/API.md) proposes a copy, the first line reads `Agent` in place of `Keyboard`. An empty request returns the interface description. The agent can read the directory listings, select a panel and position the cursor. Confirmation requires a keystroke in the terminal.

The following sections show both the graphical window and excerpts from the terminal. The [Commander document](#document) defines the menus in both views.

<a id="screen"></a>
## Screen and menus

The top line contains the menu. The current terminal line appears immediately below it. The two panels occupy most of the screen. The bottom row lists the function keys. Clicking **5 Copy** has the same effect as pressing **F5**.

[![The MIX directory on the left and LMX on the right. The cursor is on layout.lmx.](../docs/com.mtk.map/lmx_commander/lmx-commander-files.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-files.png)

The current row is highlighted in turquoise. Each panel keeps its own cursor position. Press **Tab** to return to the file selected on the other side.

A panel narrower than 10 cm shows one column, a panel between 10 and 20 cm shows two, and one wider than 20 cm shows three. Wider panels can fit more columns. When physical dimensions are unavailable, Commander estimates the width from the display scale or the number of character cells. Larger text may reduce the column count.

Commander fills each column from top to bottom. When the next file or folder no longer fits in full, the list continues in the next column. Press **←** or **→** to move between columns. Long names wrap at the usual font size. The file size and modification date appear in smaller type below the name.

Select a panel with the mouse or **Tab**, then open **Panel**. Sort by name, extension, size (largest first) or modification date (newest first). Choose **Обратный порядок** to reverse the order. Folders stay ahead of files. Each panel keeps its own sort order.

Click a text file to read it in the same panel. **F3** opens the regular viewer and **F4** opens the editor.

To see actions for a file, folder or program, click **…** at the right of the first line of its name or select the row and press **Shift+Fα**.

The second-to-last row shows the file size or item type and the modification date. On Unix it also shows the owner and group when space permits. The bottom row gives the total size of the files in the current directory.

When both panels are visible, **Tab** and **Shift+Tab** switch between them. In the graphical window, **Ctrl+Tab** moves to the next control and **Ctrl+Shift+Tab** moves to the previous one. With one panel visible, **Tab** and **Shift+Tab** also move between controls. Press **Enter** to activate a control. Select an open menu again to close it.

To give a panel more room, drag the cyan **↔** handle between the panels. In a tall window, drag **↕** up or down. You can grab anywhere along the divider, even beside a menu, terminal or Klava. The two percentages show how space is shared. Press **Esc** to cancel the drag or double-click the divider to restore equal panels.

Inside an application, drag the same cyan bar between text and Klava, between the calculator editor and its keys, or between code, notes and the plot in Math. Press **Esc** to cancel a drag or double-click to restore equal halves. Each divider moves independently.

In a file panel with an empty command line, move the divider with **Ctrl+←** and **Ctrl+→** or, in a tall window, **Ctrl+↑** and **Ctrl+↓**. In the graphical window, you can also press **Ctrl+Tab** to focus the handle, move it with the arrow keys and press **Enter** to restore equal panels.

Select **[+]** to expand the application to the full window. Select **[−]** to restore both panels in their previous proportions. Commander saves the split in the session document. Each application has its own controls and hints.

In a file panel, **F9** opens the top menu and **F2** opens the user menu. Choose **Applications** or press **Alt+Y** to see [built-in programs and shortcuts for installed applications](#tools).

To resume an application, select [**Processes**](#bookmarks) beside **Applications**, choose the program and press **Enter**.

With the [database navigator](db-navigator.en.md#query) installed, **F9** runs a query in the standard editor. In the [IDE](ide.en.md) the same key runs the program.

| Key | Function | Key | Function |
| --- | --- | --- | --- |
| F1 | Help | F6 | Rename or move |
| F2 | User menu | F7 | Create a directory |
| F3 | View a file | F8 | Delete |
| F4 | Edit | F9 | File panel menu |
| F5 | Copy | Fα | Exit the current workspace |
| Alt+Y | Applications in the active panel | Alt+T | Processes · Open programs, terminals and bookmarks |

<a id="roots"></a>
## Drives and root directories

**Alt+F1** opens **Places · Roots** on the left and **Alt+F2** opens it on the right. The first entry, **Local /**, opens the root of the local file system. The list also includes drives, mount points, your home directory, standard user folders, [directory bookmarks](#bookmarks) and [available computers](#remote). On Linux, Commander also reads the paths in `user-dirs.dirs`.

Open Downloads from this list and press **Backspace**. You return to the list of roots. Now open Downloads from your home directory. The same key takes you home and leaves the cursor on Downloads.

You can also go up one level by choosing `..`. At the root of a drive, either method returns you to the list of roots. If the command line contains text, **Backspace** deletes the character to the left of the cursor.

The list refreshes when you open it and once a minute afterwards. Press **Ctrl+R** to refresh it immediately. Each panel has its own cursor. Connecting a drive leaves the cursor on the same entry.

<a id="selection"></a>
## Copying a group of files

Move the cursor to a filename and press **Insert** to mark it. Press **Insert** again to remove the mark. Each panel keeps its own selection as you change directories.

[![Three files in the MIX directory are marked with stars.](../docs/com.mtk.map/lmx_commander/lmx-commander-marked.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-marked.png)

Press **F3** while files are marked. Commander first lists the selection, here `layout.lmx`, `menus.lmx` and `playlist.lm2`. Choose **F5 Copy to the other panel** to copy these three files or **Continue F3** to view the file under the cursor and keep the marks. **Esc** cancels the transition.

[![The selection lists the three files and the commands that apply to the entire group.](../docs/com.mtk.map/lmx_commander/lmx-commander-selection.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-selection.png)

Suppose you need to copy the directory `src` and all its contents except `src/tmp`. Mark `src`, press **Enter** to open it and unmark `tmp`. If you still need `a.txt` from that subdirectory, open `tmp` and mark just that file.

Choose **Selections** from the panel menu. The list shows selected [paths](reading/files-paths.en.md#reading-content) and exclusions. You can change an individual mark, clear all marks or perform an operation on the entire group. **F5** copies the whole group regardless of the position of the cursor in this list. In this example the copy of `a.txt` will be at `src/tmp/a.txt` under the destination directory. The other files in `tmp` will be omitted.

In the terminal press **Alt+M** to open the [current selection](https://github.com/michael0xf/LMX/blob/main/docs/com.mtk.map/lmx_commander/native/tests/frames/collection.txt). A plus sign marks an included path and a minus sign marks an exception. Here `again` is the only file copied from `tree/a`. Use **↑** and **↓** in the [confirmation prompt](https://github.com/michael0xf/LMX/blob/main/docs/com.mtk.map/lmx_commander/native/tests/frames/group.txt) to inspect each path.

```text
tree > a > tree > Left > Выделения              /demo/Right
  1 +/demo/Left/tree                              1 /..
  2 +/demo/Left/tree/a/again                      2 *other
  3 +/demo/Left/single
  4 -/demo/Left/tree/a
```

<a id="view"></a>
## Viewing and searching

Click a text file such as `Keys.txt`. Its contents replace the file list in two columns, leaving the other panel available. Press **Esc** to return to the file list.

[![Keys.txt displayed in two columns inside a single Commander panel.](../docs/com.mtk.map/lmx_commander/lmx-commander-reader.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-reader.png)

Move the cursor to a filename and press **F3**. The file appears in the opposite panel. The cursor in the original list stays on the filename.

For example, select `reply.lmx` on the right. In the left panel, click the search box, type `revision` and press **Enter**. The cursor moves to the start of the word on line 9. Press **Enter** again for the next match.

[![The cursor is on revision on the left. The file cursor remains on reply.lmx on the right.](../docs/com.mtk.map/lmx_commander/lmx-commander-preview.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-preview.png)

Press **F3** in the viewer to expand the text across both panels. Press **Esc** to restore the previous size at the same position in the text. Press **Esc** again to close the viewer and return to the original list.

In the terminal, press **Ctrl+G**, type the text and press **Tab** to list matches in files viewed on either panel. Select a line and press **Enter**. Save any edits before switching to a different file. The graphical window uses the **all** button to search the history.

To find a filename, choose **Find names** in a panel menu. Press **Enter** to search the current directory or **Tab** to include both directories. Selecting a result moves the cursor to its name. Press **Enter** again to open it. You can also use **Ctrl+G** to find a menu entry by its caption.

The header of each panel records the [navigation history](https://github.com/michael0xf/LMX/blob/main/docs/com.mtk.map/lmx_commander/native/tests/frames/trail.txt), including menu choices. **Ctrl+B** goes back one step. When you go up a level with `..`, the branch you just left appears in a different colour in the header. When the command line is empty and the history has a next step, **Ctrl+F** moves forward. Otherwise **Ctrl+F** inserts the full path of the selected file into the command line. Opening another directory or document replaces the rest of the path.

| Keys in a file panel | Action |
|---|---|
| **Ctrl+Enter** or **Ctrl+J** | Insert the selected filename |
| **Ctrl+Shift+Enter** | Insert the filename from the other panel |
| **Ctrl+Shift+F** | Insert the full path from the other panel |
| **Ctrl+[** and **Ctrl+]** | Insert the directory path from the left or right panel |
| **Ctrl+PgUp** and **Ctrl+PgDn** | Go to the parent directory or open the selected item |
| **Ctrl+Insert** | Copy the filename to the clipboard when the command line is empty |
| **Ctrl+C** | Copy the selected text or the full file path |
| **Ctrl+V** or **Shift+Insert** | Paste text from the clipboard |

Drag with the left mouse button to select text. Hold **Shift** while dragging over clickable controls. In a terminal, use **Ctrl+Shift+C** to copy and **Ctrl+Shift+V** to paste.

Return to the [example with three marked files](#selection). Press **F3** to open the selection list, then **Esc** to return to the directory. The left panel header still shows **Выделения** (Selection) after `MIX`. Press **Ctrl+F** to reopen the list.

[![The left panel header shows Выделения (Selection) after the MIX directory name. Three files are still marked.](../docs/com.mtk.map/lmx_commander/lmx-commander-history.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-history.png)

### Editing in the terminal

Press **F3** to open the [order file](https://github.com/michael0xf/LMX/blob/main/docs/com.mtk.map/lmx_commander/native/tests/frames/view.txt). Press **F3** again to use the full width. Return to the file list and press **F4**. Type `# Тест` and press **Enter**. The asterisk in the [editor title](https://github.com/michael0xf/LMX/blob/main/docs/com.mtk.map/lmx_commander/native/tests/frames/edit.txt) marks unsaved changes.

```text
/demo/Left                                      Edit *  /demo/Left/order.lmx
  1 /..                                             1 # Тест
  2  order.lmx                                      2 order:
                                                    3     id: "A17"
                                                    4     city: "Киев"
```

**F2** asks for confirmation before writing. If another program has changed the file on disk, press **A** and enter a new name for your copy. Relative names start in the original file’s directory. **Esc** closes the editor. Commander asks before discarding unsaved changes.

<a id="wwm"></a>
## Two editors, an agent and one concert notice

The jazz concert has been moved from six to seven. You change the time on the notice while a colleague corrects the hall number. Your colleague saves first. Save your own copy now and the audience will arrive on time, in the wrong hall.

In Commander you can share a single notice. Open it in two windows. Everyone working on a shared Mix document has a separate cursor and draft. **Ctrl+Z** undoes your edits while preserving your colleagues’ changes. A Mix service keeps the shared text and its history. It uses [World Wide Mix (WWM)](operators/basic.en.md#wwm-api) to exchange changes.

### Opening a shared document

In the `LMX` folder of the [full build](index.html?lang=en#downloads), run `./lmx init` once. Start `./lmx documents: "127.0.0.1"` and leave the service running. In a second terminal, in the same directory, type `./lmx hostPanel: "127.0.0.1"`. For a graphical window use `hostWindow` in place of `hostPanel`. The next time you sit down to work, start with the service.

**Alt+N** opens the document tree. Press **F7** to create a notice, type a name and press **Enter**. **F4** opens the editor. Type the text and save it with **F2**.

If you already have the notice in a file, open its directory in a panel, press **Alt+N**, then **F3** and select the file. Use UTF-8 text. **F2** in the editor saves changes to Mix and leaves the original file untouched.

To work from another computer, [pair the machines](commander-download.en.md#pair). Start the service on the owner’s computer with `./lmx documents: "192.168.1.20"`, substituting its local network address.

In a regular Commander window press **Alt+N**. The owner keeps **Owner** selected. The guest presses **Tab** to choose **Guest**. Both enter the owner’s address and press **Enter**. To use a different port, append it to the address, for example `192.168.1.20:4482`.

To open a window with a connection already configured, the owner runs `./lmx hostWindow: "192.168.1.20"` and the guest runs `./lmx window: "192.168.1.20"`. For terminal mode use `hostPanel` and `panel` respectively.

Select the notice in the tree and press **F8**, then **1**. Choose **1** for reading, **2** for suggesting changes or **3** for editing. For this example choose **3**. Use **F9** later to change or revoke access.

Give your colleague the complete invitation code. In their tree they press **F8**, then **2**, enter the code and open the notice with **F4**. The code works once, within ten minutes.

### Who saves last?

Open the notice with **F4** and change `18:00` to `19:00`. While you type, your colleague changes `Зал 2` (Hall 2) to `Зал 3` and presses **F2**. Now press **F2** in your own window.

[![The draft shows the new time. The two lines below it show the change from Hall 2 to Hall 3.](../docs/com.mtk.map/lmx_commander/lmx-commander-mix-compare.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-mix-compare.png)

Your draft is still on the screen. The asterisk marks an unsaved change. Below the draft, `Before` shows the original hall number and `Owner` the number your colleague has saved. **F3** alternates between the two versions. **Esc** returns to your draft.

Press **F5**. Check that the notice says seven o’clock and Hall 3. **F2** saves the combined text. Had you both changed the time, Commander would have left the decision to you. If you see `Overlapping`, the edits could not be merged automatically. Your draft stays on the screen.

If the connection drops, keep typing. Leave the editor open. Commander retries the request when the connection returns. Wait for `Saved` before closing the editor.

### A third participant

Give an [agent](https://github.com/michael0xf/LMX/blob/main/docs/com.mtk.map/http/network/kit/START.md#подключить-агента-по-mcp) permission to suggest changes. Ask it to change the entrance from the garden side to the riverside. The notice will stay as it is until an editor accepts the suggestion.

[![The agent proposes replacing «сада» with «набережной». The positions of the other editor and the agent appear below.](../docs/com.mtk.map/lmx_commander/lmx-commander-mix-offer.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-mix-offer.png)

In `bob 3:6`, the numbers give the line and column of your colleague’s cursor. The agent’s position appears alongside. Both readings appear under `Proposal agent`. **F7** accepts the change, **F8** rejects it. If somebody has already edited that passage, the only option is to reject the outdated proposal.

Let your colleague accept the change. Now the theatre calls. The concert will start at six after all. Press **Ctrl+Z** in your own window.

[![Undo restored the time to 18:00. Hall 3 and the riverside entrance stayed in place.](../docs/com.mtk.map/lmx_commander/lmx-commander-mix-undo.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-mix-undo.png)

The time is back to six. The audience will still enter from the riverside and go to Hall 3. **Ctrl+Y** moves the concert back to seven.

**F6** opens the history. Select a line with the arrow keys and press **Enter**. You can read an earlier version while others carry on editing. To restore the entire text, press **F2** in the preview and confirm with **Y**. The restored text becomes a new revision.

<a id="shared-replace"></a>
### Find, replace and send to the printer

Save your draft. Press **Ctrl+F**, type `кассе` and press **Enter**. **Enter** again finds the next occurrence, **F3** the previous one. The search is case-sensitive.

Press **Tab** and type `фойе` to change the box office to the foyer. **F4** replaces the current match. **F7** replaces all matches in the current document. The others see the result immediately. Commander skips any matches a colleague has already edited. If `Skipped` appears, review these passages with **PgUp** and **PgDn**.

Press **Esc** to leave the search. Press **Ctrl+Z** once to undo all the replacements you just made with **F7**. Your colleagues’ edits elsewhere stay in place. If anyone has since edited even one of the replaced passages, Commander leaves the entire batch intact.

The print shop needs a file. Press **Esc** to leave the editor. Press **F5** in the tree and enter a filename. **Ctrl+U** clears the name field. If the file on disk has changed, **D** leaves both versions alone, **A** lets you choose another name and **M** overwrites the file with the shared text.

To include a [photograph](https://github.com/michael0xf/LMX/blob/main/docs/com.mtk.map/http/network/IMAGES.md), open the directory containing it in a local panel. In the shared editor, move to a blank line, press **F3**, type the filename and press **Enter**. Save with **F2**. Any reader with access to the document can now press **F3** on the marker line. The graphical window shows the picture, the terminal its name and size. Only the marker goes into a text export. Send the photograph along with the file.

<a id="remote"></a>
## Another computer in the other panel

The print shop has [shared a directory](https://github.com/michael0xf/LMX/blob/main/docs/com.mtk.map/http/network/kit/START.md#отдельный-режим-обмена-папками) with you. Which notice are they about to print? Press **Alt+F2**, select the shop’s machine in the [list of roots](#roots) and press **Enter**. Its directory opens on the right. Move to `afisha.txt` and press **F3**.

[![The directory on desk appears on the right. Its copy of the notice on the left says 18:00, Hall 3.](../docs/com.mtk.map/lmx_commander/lmx-commander-remote.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-remote.png)

All is well. The concert starts at six. Press **Esc** to return to your local directory on the left. To keep a copy, press **F5** in the right panel. To copy in the other direction, press **Tab** to move to the left panel first. The new copy needs an unused name.

Mark several files and directories with **Insert**. If the connection drops, reconnect and press **R** in the same window. Commander resumes the interrupted file. While waiting for a reply, you can select the next group in the local panel without changing the destination of the transfer in progress.

**Ctrl+R** refreshes the file list. **Esc** returns the panel to local files. At the root of a shared directory, **Backspace** returns you to **Places** with the cursor on the same computer.

If the owner permits you to [run programs](https://github.com/michael0xf/LMX/blob/main/docs/com.mtk.map/lmx_commander/native/MACHINES.md#терминал), **Alt+V** lists them. **Alt+D** brings back the file list and leaves the program running. To return to it, enter the same session name.

<a id="terminal"></a>
## Command line and terminals

**In graphical Commander**, select a panel and choose **Panel → Терминал**, or press **Ctrl+O** in the panel you want. The command log opens there. The other panel can keep showing files, an editor or another running program.

You can enter LMX commands on the Commander command line. For example, `application: "CALC"` opens the calculator, `menu: "FILES"` opens the file menu and `command: "F3"` shows the selected file. Use `run: "example.lmx"` to run an LMX program. Enter system commands such as `ls` or `dir` as usual.

Type `terminal: "cat -n"` and press **Enter**. Press **Tab** to switch panels and run `terminal: "cat"` there. Input goes to the terminal with the cursor. Press **F3** or **Alt+Enter** to expand it across both panels and again to restore it. **Ctrl+U** swaps the panels. **Alt+K** splits just the current panel between the terminal and [Klava](read.html?doc=keyboard&lang=en).

[![Two terminals. Klava occupies the lower half of the right panel while cat -n runs on the left.](../docs/com.mtk.map/lmx_commander/lmx-commander-terminal-panes.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-terminal-panes.png)

[![Terminal and Klava in portrait orientation](../docs/com.mtk.map/lmx_commander/lmx-commander-terminal-full.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-terminal-full.png)

In the Commander window, switch to the right panel, type `ls` and press **Enter**. When the command finishes, press **Ctrl+O** to return to the files. Type `echo LMX` and press **Ctrl+O** again without pressing **Enter**. The right panel shows the output of `ls` and the command you typed remains below the menu.

[![The echo LMX input line immediately below the menu.](../docs/com.mtk.map/lmx_commander/lmx-commander-command-line.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-command-line.png)

[![After Ctrl+O, the right panel shows the output of ls. The echo LMX input line remains below the menu.](../docs/com.mtk.map/lmx_commander/lmx-commander-terminal.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-terminal.png)

**In the text edition**, a single [terminal](reading/terminal.en.md#reading-content) line appears below the top menu. Press **Ctrl+O** to hide both panels. The line and cursor return to their position in the command log. Press **Ctrl+O** again to restore the panels.

In the file list or Roots, start typing on a physical keyboard or [Klava](read.html?doc=keyboard&lang=en). The command appears at the **>** prompt. The arrow keys, **Home** and **End** still move the selection in the list. To move the caret within the command, tap the **>** line or select it with **Ctrl+Tab**.

In command-line mode **Enter** submits the text from the beginning of the line to the cursor. You can continue editing the rest of the line. The first command starts a program. Subsequent lines go to its standard input while it runs. Output and error messages appear in the common log.

In the terminal, **Commands → Operation plans** lists the plans you confirmed. Each operation reports its outcome when it finishes. **Files → Share → Copy path to terminal** inserts the selected filename into an empty command line, quoting it for the shell.

A program that controls its own screen and cursor runs in a separate terminal. When you switch to another program, the first terminal continues to update its display. **Ctrl+O** hides the session and leaves the program running.

In the terminal type `terminal: "cat -n"` and press **Enter**. Type `A17` and press **Enter** again. The [process screen](https://github.com/michael0xf/LMX/blob/main/docs/com.mtk.map/lmx_commander/native/tests/frames/pty.txt) shows your input followed by the numbered response.

```text
cat -n
A17
     1  A17
```

Press **Ctrl+O**, then **Alt+T**. Select `cat -n` from the [sessions list](https://github.com/michael0xf/LMX/blob/main/docs/com.mtk.map/lmx_commander/native/tests/frames/sessions.txt). Press **Ctrl+D** at the beginning of a line to finish.

<a id="bookmarks"></a>
## Bookmarks and switching programs

**Alt+B** bookmarks the current directory or, while viewing a file, the file itself. Both panels share a bookmark list. To open the same directory on the right, bookmark it on the left, press **Tab**, then **Alt+T** and select the saved path. Directory bookmarks also appear in the [list of roots](#roots).

Choose **Applications** (**Alt+Y**) to open a program. To return to one you already opened, choose **Processes** beside it (**Alt+T**), select the program and press **Enter**. Commander keeps the previous application open when you switch. System processes appear at the end of the list.

You can also choose a terminal or bookmark in **Processes**. Selecting a bookmark opens the folder or file in the panel where you opened the list. **Delete** removes just the bookmark.

[![The cat terminal followed by the MIX and LMX bookmarks.](../docs/com.mtk.map/lmx_commander/lmx-commander-bookmarks.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-bookmarks.png)

To sort bookmarks by name, open **Processes**, click **…** next to a bookmark and choose **Сортировка закладок → По имени**. Choose **Исходный порядок** to restore the original sequence. The file order in both panels stays the same.

<a id="tools"></a>
[Applications](read.html?doc=tools&lang=en) (**Alt+Y**) — [Calculator](read.html?doc=calculator&lang=en) · [MP3 player](read.html?doc=player&lang=en) · [Notepad](read.html?doc=notes&lang=en) · [ZIP archives](read.html?doc=archives&lang=en) · [Processes](read.html?doc=processes&lang=en). [Applications in the full edition](read.html?doc=tools&lang=en#applications) — [LMX Paint](read.html?doc=paint&lang=en) · [Database navigator](read.html?doc=db-navigator&lang=en) · [Cross-platform, self-contained SSH terminal](read.html?doc=ssh&lang=en) · [LMX Math](read.html?doc=math&lang=en) · [LMX IDE](read.html?doc=ide&lang=en) · [Agent chat](read.html?doc=chat&lang=en) · [Klava](read.html?doc=keyboard&lang=en).

<a id="portrait"></a>
## Panels in portrait orientation

When the window is taller than it is wide, the left panel moves to the top and the right panel to the bottom. The **Panel** menu still applies to the selected panel. The keys retain their functions. For instance, viewing a file from the top directory displays its contents in the bottom panel.

[![The same MIX and LMX directories in portrait orientation, with two rows of five keys.](../docs/com.mtk.map/lmx_commander/lmx-commander-portrait.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-portrait.png)

The top row of buttons (**F1–F5**) is offset to the right. The bottom row (**F6–F9** and **Fα**) starts at the left edge.

<a id="agents"></a>
**LMX Commander is the first application written in [LMX](language.en.md).** Its graph holds the data and the methods that act on it. The owner decides which parts of the graph to expose and which operations to offer through the [API for agents](agents.en.md).

For instance, ask the agent to locate every version of the notice in both panels and suggest which one to send to the print shop. [Connect it to Commander over MCP](../docs/com.mtk.map/lmx_commander/native/API.md#mcp-по-http-в-работающем-commander). A read key lets it list files and discover the available actions. With a write key it can also move the cursor to the chosen file and propose a copy. The question stays on your screen until you press **Y** or **Esc**.

<a id="service"></a>
## A keyboard reference as an HTTP service

A person using the panel and a program making a network request may need the same article. The person moves the cursor to **F5**. The program requests `GET /help/copy`. Both read the same list item. The key `copy` remains valid if the rows change places.

[Connect an agent](agents.en.md#chat). If it has access to editing and testing tools, give it the following task.

> Read the application description. Find out how to read the key list and which changes you can make. Turn the list into a keyboard reference. Display the selected article in the other panel and serve the same text at GET /help/key. Compare /help/copy with the F5 article. Check that an unknown key returns 404. If you lack write access, return a proposed handler.

The [sample program](commander-service.en.md) shows how to select an article by row and look it up by key. Adding an article about **F6** takes one more list item. The built-in [HTTP package](reading/http.en.md#reading-content) handles network requests. These same facilities let you turn Commander into another application, an HTTP server or an individual service.

<a id="document"></a>
## Customising Commander

Directories, menus, dialog boxes and text share one format. The viewer displays a list of `item` entries. Each entry can carry data of any type. It holds file information in a directory, a command in a menu, an input field in a dialog box or a line of text up to the next newline. Wrapping a line on screen preserves its number.

In the [window description](../docs/com.mtk.map/lmx_commander/layout.lmx), the top menu and function keys are two button bars. Between them a `workspace` item groups the two panels and the terminal. You can insert the same item in any list, for instance between two paragraphs.

In the [Mix graphical demo](https://github.com/michael0xf/LMX/tree/main/docs/com.mtk.map/validation/temporary), the left pane shows a [document with four entries](../docs/com.mtk.map/lmx_commander/example.lmx). Rows 1 and 4 contain plain text. Row 2 holds buttons. Row 3 contains another Commander workspace, with its own command line and two panes, “Последние” (Recent) and “Черновик” (Draft). Each pane has its own search box and starts numbering at 1. The outer pane on the right shows `address.lm2` with `MixPath` highlighted.

[![Row 3 contains a command line and two inner panes between two paragraphs. The outer pane on the right displays source code.](../docs/com.mtk.map/lmx_commander/lmx-commander.png)](../docs/com.mtk.map/lmx_commander/lmx-commander.png)

The command line already contains `echo Микс`. The `echo` command prints the text that follows it, here the word `Микс` (Mix). The demo handles `echo` itself. Click that line and press **Ctrl+O**. Only the inner panes disappear. Press **Enter** to see the output, then **Ctrl+O** again to restore the panes.

**Try two independent copies in LMX Commander.** Choose **F2 → Вложенный документ** (Nested document) on the left. Press **Tab**, open the same example on the right and press **Tab** again to return to the left. Press **Enter** to focus the inner workspace, then **Ctrl+O** and **Enter**. Press **Esc** to return control to the outer workspace. The log on the left now contains the output. On the right the command is still waiting to run. In the full build the system shell runs `echo Микс` (`/bin/sh` on Linux or `cmd.exe` on Windows). You can also see [the same example in the terminal](https://github.com/michael0xf/LMX/blob/main/docs/com.mtk.map/lmx_commander/native/tests/frames/nested.txt).

[![Two copies of the document in LMX Commander. The left terminal has printed Микс. The right copy still shows the pending command and both inner panes.](../docs/com.mtk.map/lmx_commander/lmx-commander-nested.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-nested.png)

In portrait orientation both pairs of panes stack vertically. The search query and selections stay in place. The demo uses a line height of 20 pixels for the outer workspace, 16 for the inner workspace and 18 for its terminal.

[![In portrait orientation the Recent and Draft panes are stacked inside the upper document.](../docs/com.mtk.map/lmx_commander/lmx-commander-vertical.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-vertical.png)

[The LMX language](language.en.md) · [Building a microservice](microservice.en.md) · [All project documents](index.en.md#project-documents)
