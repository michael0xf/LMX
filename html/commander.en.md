# LMX Commander

LMX Commander is a two-panel file manager with a command line. To copy a file, open the source directory in one panel and the destination directory in the other. Move the cursor to the filename in the source directory and press **F5**. Both paths are already available to Commander. Check the destination and confirm the copy.

The panel containing the list cursor is the *current panel*. **Tab** moves the cursor to the other panel. Pressing **F5** now copies in the opposite direction. **Ctrl+U** exchanges the panels, including their contents and navigation histories.

[API for agents](agents.en.md) · [Using the terminal](#native) · [HTTP service example](#service)

<a id="native"></a>
## Using the Linux terminal

Start `lmx_commander` in a UTF-8 terminal. The [build](../docs/com.mtk.map/lmx_commander/native/README.md) produces an executable and its program graph, `lmx_commander.lmx`. Keep the two files together. To select the initial directories, set both paths at launch.

```sh
LMX_LEFT="$PWD" LMX_RIGHT="$PWD/docs" ./lmx_commander
```

In this example the panels show `Left` and `Right`. The cursor is on `заказ.lmx`. Press **F5**. A prompt appears in the middle of the [screen](https://github.com/michael0xf/LMX/blob/main/docs/com.mtk.map/lmx_commander/native/tests/frames/copy.txt).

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

The current panel highlights the row under the cursor in turquoise. On the left, the cursor is on `layout.lmx`. The counter `7 / 19` at the bottom gives its position in the list. The right panel remembers the position of `reply.lmx`. Press **Tab** to return to it.

**Left** and **Right** open the menu for the corresponding panel. To find a file by name in the right directory, choose **Right**, then **Files** and **Find by name**. If you choose **Files** or **Commands** from the top row, Commander first asks which panel to use. **Options** and **F1** (Help) use the space of both panels.

**F9** opens the top menu and **F2** opens the user menu. Choose **Tools** for the [built-in applications](#tools). The menu takes the current panel and leaves the other panel available.

| Key | Function | Key | Function |
| --- | --- | --- | --- |
| F1 | Help | F6 | Rename or move |
| F2 | User menu | F7 | Create a directory |
| F3 | View a file | F8 | Delete |
| F4 | Edit | F9 | Open the top menu |
| F5 | Copy | F10 | Exit the current workspace |

<a id="selection"></a>
## Copying a group of files

Move the cursor to a filename and press **Insert** to mark it. Press **Insert** again to remove the mark. Each panel keeps its own selection as you change directories.

[![Three files in the MIX directory are marked with stars.](../docs/com.mtk.map/lmx_commander/lmx-commander-marked.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-marked.png)

Press **F3** while files are marked. Commander first lists the selection, here `layout.lmx`, `menus.lmx` and `playlist.lm2`. Choose **Copy to the other panel** to copy these three files or **Continue · View** to view the file under the cursor and keep the marks. **Esc** cancels the transition.

[![The selection lists the three files and the commands that apply to the entire group.](../docs/com.mtk.map/lmx_commander/lmx-commander-selection.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-selection.png)

Suppose you need to copy the directory `src` and all its contents except `src/tmp`. Mark `src`, press **Enter** to open it and unmark `tmp`. If you still need `a.txt` from that subdirectory, open `tmp` and mark just that file.

Choose **Selections** from the panel menu. The list shows selected [paths](reading/files-paths.en.md#reading-content) and exclusions. You can change an individual mark, clear all marks or perform an operation on the entire group. **F5** copies the whole group regardless of the position of the cursor in this list. In this example the copy of `a.txt` will be at `src/tmp/a.txt` under the destination directory. The other files in `tmp` will be omitted.

In the terminal press **Alt+M** to open the [current selection](https://github.com/michael0xf/LMX/blob/main/docs/com.mtk.map/lmx_commander/native/tests/frames/collection.txt). A plus sign marks an included path and a minus sign marks an exception. Here `again` is the only file copied from `tree/a`. Use **↑** and **↓** in the [confirmation prompt](https://github.com/michael0xf/LMX/blob/main/docs/com.mtk.map/lmx_commander/native/tests/frames/group.txt) to inspect each path.

```text
tree > a > tree > Left > Tools > Выделения      /demo/Right
  1 +/demo/Left/tree                              1 /..
  2 +/demo/Left/tree/a/again                      2 *other
  3 +/demo/Left/single
  4 -/demo/Left/tree/a
```

<a id="view"></a>
## Viewing and searching

Move the cursor to a filename and press **F3**. The file appears in the opposite panel. The cursor in the original list stays on the filename.

For example, select `reply.lmx` on the right. After opening the file, press **Ctrl+G** on the left, type `revision` and press **Enter**. The viewer highlights the match on line 9. Press **Enter** again for the next match.

[![The viewer highlights revision on the left. The file cursor remains on reply.lmx on the right.](../docs/com.mtk.map/lmx_commander/lmx-commander-preview.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-preview.png)

The **Expand** button in the viewer extends the text across both panels. Press **Esc** to restore the previous size at the same position in the text. Press **Esc** again to close the viewer and return to the original list.

In the terminal, press **Ctrl+G**, type the text and press **Tab** to list matches in files viewed on either panel. Select a line and press **Enter**. Save any edits before switching to a different file. The graphical window uses the **all** button to search the history.

To find a filename, choose **Find names** in a panel menu. Press **Enter** to search the current directory or **Tab** to include both directories. Selecting a result moves the cursor to its name. Press **Enter** again to open it. You can also use **Ctrl+G** to find a menu entry by its caption.

The header of each panel records the [navigation history](https://github.com/michael0xf/LMX/blob/main/docs/com.mtk.map/lmx_commander/native/tests/frames/trail.txt), including menu choices. **Ctrl+B** goes back one step and **Ctrl+F** goes forward. After a step back, the later entries remain available in a lighter colour. Opening a different document from that point replaces the rest of the path.

[![After returning to the directory, reply.lmx remains in the panel header.](../docs/com.mtk.map/lmx_commander/lmx-commander-history.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-history.png)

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

<a id="terminal"></a>
## Command line and terminals

When the panels are visible, the top menu is followed by a single [terminal](reading/terminal.en.md#reading-content) line containing the input cursor. Press **Ctrl+O** to hide both panels. The line and cursor return to their position in the terminal log. Press **Ctrl+O** again to restore the panels.

Type `echo LMX` and hide the panels before pressing **Enter**. Compare the position of the input line in the two views. The second shows the output of the preceding `ls` command above that line.

[![The echo LMX input line immediately below the menu.](../docs/com.mtk.map/lmx_commander/lmx-commander-command-line.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-command-line.png)

[![The same command after Ctrl+O, below the output of ls.](../docs/com.mtk.map/lmx_commander/lmx-commander-terminal.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-terminal.png)

In command-line mode **Enter** submits the text from the beginning of the line to the cursor. You can continue editing the rest of the line. The first command starts a program. Subsequent lines go to its standard input while it runs. Output and error messages appear in the common log.

A program that controls its own screen and cursor runs in a separate terminal. When you switch to another program, the first terminal continues to update its display. Press **Ctrl+O** to return to the panels.

To try a separate terminal, choose **Tools → Processes → Terminal · cat -n**. Type two lines, pressing **Enter** after each one. The terminal echoes the input and the program prints each line with its number.

[![The cat program numbers two lines in its own terminal.](../docs/com.mtk.map/lmx_commander/lmx-commander-child.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-child.png)

In the terminal type `pty cat -n` and press **Enter**. Type `A17` and press **Enter** again. The [process screen](https://github.com/michael0xf/LMX/blob/main/docs/com.mtk.map/lmx_commander/native/tests/frames/pty.txt) shows your input followed by the numbered response.

```text
cat -n
A17
     1  A17
```

Press **Ctrl+O**, then **Alt+T**. Select `cat -n` from the [sessions list](https://github.com/michael0xf/LMX/blob/main/docs/com.mtk.map/lmx_commander/native/tests/frames/sessions.txt). Press **Ctrl+D** at the beginning of a line to finish.

<a id="bookmarks"></a>
## Bookmarks and switching programs

**Alt+B** saves the path in the current panel. Both panels share a bookmark list. To open the same directory on the right, bookmark it on the left, press **Tab**, then **Alt+T** and select the saved path.

**Alt+T** and **Terminals** open the same list. The first two entries switch between panels. Running programs follow in launch order, then bookmarks in the order you added them. Selecting a program switches to its screen. Selecting a bookmark opens the directory or file in the panel from which you invoked the list. **Delete** removes the bookmark and leaves the file intact.

[![The cat terminal followed by the MIX and LMX bookmarks.](../docs/com.mtk.map/lmx_commander/lmx-commander-bookmarks.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-bookmarks.png)

Choose **Sort** from the panel menu to sort the list by name. The first two entries stay in place. **Original order** restores the previous sequence.

<a id="tools"></a>
## Tools menu

Select a panel and press **Alt+Y** or click **Tools** on the top row. Move the cursor to the program name and press **Enter**. To open a second program in the other panel, press **Tab** and choose **Tools** again.

[![Tools is open on the left. The LMX directory remains visible on the right.](../docs/com.mtk.map/lmx_commander/lmx-commander-tools.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-tools.png)

### Applications

In the [terminal list](https://github.com/michael0xf/LMX/blob/main/docs/com.mtk.map/lmx_commander/native/tests/frames/applications.txt), the name of a Linux launcher is followed by its icon name in brackets. **Enter** displays the launcher details without executing its `Exec` field.

Built-in applications come first, followed by shortcuts from the computer. Each entry has an icon and a name. Press **Enter** on a built-in program to open it in the same panel. On a system shortcut, **Enter** displays the application details.

The illustration shows Linux application icons below the built-in programs. To find an application in a long list, type part of its name in the search box.

[![Internal commands and Linux applications with their icons.](../docs/com.mtk.map/lmx_commander/lmx-commander-apps.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-apps.png)

### Calculator

Enter `0.1+0.2` and press **Enter**. The [panel title](https://github.com/michael0xf/LMX/blob/main/docs/com.mtk.map/lmx_commander/native/tests/frames/calculator.txt) shows `0.3`. Select the first row, append `+2` and press **Enter** again to get `2.3`.

Leave the application list on the left. On the right choose **Tools → Calculator**. Suppose two items cost 120 and 80 and delivery adds 15 percent. Enter `(120+80)*1.15` and press **Enter**. The right panel shows the total including delivery.

Choose **Continue with result** to use the total in the next calculation. To correct a price, choose **Edit expression**. **New expression** clears the input line.

[![The result 230.00 and the original expression in the right panel.](../docs/com.mtk.map/lmx_commander/lmx-commander-calculator.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-calculator.png)

### MP3 player

In the terminal, open the directory of recordings, press **Alt+Y** and choose **MP3-плеер**. Select a track and press **Enter**. The playback controls appear at the bottom of the [panel](https://github.com/michael0xf/LMX/blob/main/docs/com.mtk.map/lmx_commander/native/tests/frames/player.txt). Press **Space** to pause or **Ctrl+X** to stop.

```text
= 2.mp3                 [*----------] 0:00/0:06
```

In the graphical window, choose **Tools → MP3 player → Open directory**. The player starts with the first MP3 file and continues in filename order. It skips subdirectories. To start at a different track, move the cursor to it and press **Enter**.

One control line above the list shows the filename, position slider, elapsed time and total duration. In the illustration, 12 seconds of a 30-second track have elapsed.

[![MP3 playback on the right. A single line shows the filename, slider and time 0:12 / 0:30.](../docs/com.mtk.map/lmx_commander/lmx-commander-player.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-player.png)

**Space** pauses and resumes playback. Drag the slider to a position or use **←** and **→** to move one second at a time. The comma and period keys select the previous and next tracks. Press **Tab** to work in the other panel while playback continues.

### Notepad, archives and processes

In **Notepad**, press **Insert** and type a line. **Enter** stores it and **Esc** cancels the edit. Open Notepad on the other panel as well. Both panels share the notes and each keeps its own cursor position. The notes are discarded when you quit Commander.

To inspect an archive, place the cursor on a ZIP file and choose **Tools → ZIP archives**. The panel lists its contents without extracting the files.

In the terminal, **Commands → Operation plans** lists the plans you confirmed. Each operation reports its outcome when it finishes. **Share → Copy path to terminal** inserts the selected filename into an empty command line, quoting it for the shell.

Use **Processes** to enter a command, review the command history and terminal output, open a [separate terminal](#terminal) or return to a [running program](#bookmarks).

<a id="portrait"></a>
## Panels in portrait orientation

When the window is taller than it is wide, the left panel moves to the top and the right panel to the bottom. The menu labels change from **Left** and **Right** to **Top** and **Bottom**. The keys retain their functions. For instance, viewing a file from the top directory displays its contents in the bottom panel.

[![The same MIX and LMX directories in portrait orientation, with two rows of five keys.](../docs/com.mtk.map/lmx_commander/lmx-commander-portrait.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-portrait.png)

The buttons for **F1–F5** and **F6–F10** occupy two rows. The second row starts at the left edge. The first is offset to the right.

<a id="agents"></a>
**LMX Commander is the first application written in [LMX](language.en.md).** Its graph holds the data and the methods that act on it. The owner decides which parts of the graph to expose and which operations to offer through the [API for agents](agents.en.md).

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

Choose **F2 → Nested document**. In the [example](../docs/com.mtk.map/lmx_commander/example.lmx), the first and fourth entries are text. A button bar takes the place of row 2 and another workspace takes the place of row 3. The lists inside it each start at 1.

In the terminal, open the document [on both panels](https://github.com/michael0xf/LMX/blob/main/docs/com.mtk.map/lmx_commander/native/tests/frames/nested.txt). Press **Enter** on row 3 and then **Ctrl+O**. Run `echo Микс` in the nested terminal. Press **Esc** to return control to the outer window. The second instance has its own log without that command.

The graphical window shows the same document below.

[![A document containing a second workspace on the left. On the right, the search has highlighted MixPath in the source file.](../docs/com.mtk.map/lmx_commander/lmx-commander.png)](../docs/com.mtk.map/lmx_commander/lmx-commander.png)

The right panel shows a match for `MixPath` in `address.lm2`. Inside the nested terminal on the left, **Ctrl+O** hides only the inner panels. Press **F10** to return to the enclosing workspace.

The document specifies the font. The outer workspace uses a height of 20 pixels, the inner workspace 16 and its terminal 18. Rotating the display changes the arrangement of the panels and preserves their contents.

[![Top and bottom panels with a terminal line under the menu and two rows of five function keys at the bottom.](../docs/com.mtk.map/lmx_commander/lmx-commander-vertical.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-vertical.png)

[The LMX language](language.en.md) · [Building a microservice](microservice.en.md) · [All project documents](index.en.md#project-documents)
