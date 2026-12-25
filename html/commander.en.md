# LMX Commander

LMX Commander is a two-panel file manager with a command line. To copy a file, open the source directory in one panel and the destination directory in the other. Move the cursor to the filename in the source directory and press **F5**. Both paths are already available to Commander. Check the destination and confirm the copy.

The panel containing the list cursor is the *current panel*. **Tab** moves the cursor to the other panel. Pressing **F5** now copies in the opposite direction. **Ctrl+U** exchanges the panels, including their contents and navigation histories.

[API for agents](agents.en.md) · [HTTP service example](#service)

<a id="screen"></a>
## Screen and menus

The top line contains the menu. The current terminal line appears immediately below it. The two panels occupy most of the screen. The bottom row lists the function keys. Clicking **5 Copy** has the same effect as pressing **F5**.

[![A document containing a second workspace on the left. On the right, the search has highlighted MixPath in the source file.](../docs/com.mtk.map/lmx_commander/lmx-commander.png)](../docs/com.mtk.map/lmx_commander/lmx-commander.png)

The right panel shows `address.lm2`. The numbers `6 / 69` at the bottom indicate that the cursor is on line 6 of 69. The left panel has four items. The section on the [workspace document](#document) explains why the next visible number after 1 is 4.

**Left** and **Right** open the menu for the corresponding panel. To find a file by name in the right directory, choose **Right**, then **Files** and **Find by name**. If you choose **Files** or **Commands** from the top row, Commander first asks which panel to use. **Options** and **F1** (Help) use the space of both panels.

**F2** opens the user menu in the current panel. From here you can open the calculator, text editor, music player or application list. The other panel remains available.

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

Suppose you need to copy the directory `src` and all its contents except `src/tmp`. Mark `src`, press **Enter** to open it and unmark `tmp`. If you still need `a.txt` from that subdirectory, open `tmp` and mark just that file.

Choose **Selections** from the panel menu. The list shows selected [paths](reading/files-paths.en.md#reading-content) and exclusions. You can change an individual mark, clear all marks or perform an operation on the entire group. **F5** copies the whole group regardless of the position of the cursor in this list. In this example the copy of `a.txt` will be at `src/tmp/a.txt` under the destination directory. The other files in `tmp` will be omitted.

If you open the calculator while files are still marked, Commander first displays the selection list. Choose **Continue** to keep the marks and open the calculator. Press **Esc** to cancel the transition.

<a id="view"></a>
## Viewing and searching

Move the cursor to a filename and press **F3**. The file appears in the opposite panel. The cursor in the original list stays on the filename.

The **Expand** button in the viewer extends the text across both panels. Press **Esc** to restore the previous size at the same position in the text. Press **Esc** again to close the viewer and return to the original list.

To search the text, press **Ctrl+G**, enter a search string and press **Enter**. Keep pressing **Enter** to visit subsequent matches. The right panel in the illustration shows a match for `MixPath`. The **all** button extends the search to documents in the histories of both panels. Select a result to open the document at the matching text.

The header of each panel records the navigation history, including menu choices. **Ctrl+B** goes back one step and **Ctrl+F** goes forward. After a step back, the later entries remain available in a lighter colour. Opening a different document from that point replaces the rest of the path.

<a id="terminal"></a>
## Command line and terminals

When the panels are visible, the top menu is followed by a single [terminal](reading/terminal.en.md#reading-content) line containing the input cursor. Press **Ctrl+O** to hide both panels. The line and cursor return to their position in the terminal log. Press **Ctrl+O** again to restore the panels.

In command-line mode **Enter** submits the text from the beginning of the line to the cursor. You can continue editing the rest of the line. The first command starts a program. Subsequent lines go to its standard input while it runs. Output and error messages appear in the common log.

A program that controls its own screen and cursor runs in a separate terminal. When you switch to another program, the first terminal continues to update its display. Press **Ctrl+O** to return to the panels.

<a id="bookmarks"></a>
## Bookmarks and switching programs

**Alt+B** saves the path in the current panel. Both panels share a bookmark list. To open the same directory on the right, bookmark it on the left, press **Tab**, then **Alt+T** and select the saved path.

**Alt+T** and **Terminals** open the same list. The first two entries switch between panels. Running programs follow in launch order, then bookmarks in the order you added them. Selecting a program switches to its screen. Selecting a bookmark opens the directory or file in the panel from which you invoked the list. **Delete** removes the bookmark and leaves the file intact.

Choose **Sort** from the panel menu to sort the list by name. The first two entries stay in place. **Original order** restores the previous sequence.

<a id="portrait"></a>
## Panels in portrait orientation

When the window is taller than it is wide, the left panel moves to the top and the right panel to the bottom. The menu labels change from **Left** and **Right** to **Top** and **Bottom**. The keys retain their functions. For instance, viewing a file from the top directory displays its contents in the bottom panel.

[![Top and bottom panels with a terminal line under the menu and two rows of five function keys at the bottom.](../docs/com.mtk.map/lmx_commander/lmx-commander-vertical.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-vertical.png)

The buttons for **F1–F5** and **F6–F10** occupy two rows. The second row starts at the left edge. The first is offset to the right.

<a id="document"></a>
## The workspace document

Directories, menus, dialog boxes and text share one format. The viewer displays a list of `item` entries. Each entry can carry data of any type. It holds file information in a directory, a command in a menu, an input field in a dialog box or a line of text up to the next newline. Wrapping a line on screen preserves its number.

In the [document in the left panel](../docs/com.mtk.map/lmx_commander/example.lmx), the first and fourth entries are text. The second is a button bar. The third is a workspace with two panels and a terminal. Each list inside that workspace starts at 1. **Ctrl+O** in the inner terminal hides only the inner panels. **F10** returns control to the enclosing workspace.

The [Commander window](../docs/com.mtk.map/lmx_commander/layout.lmx) is itself a document of this kind. The document also specifies the font. A nested workspace inherits the font settings unless it supplies its own. The figure uses a font height of 20 pixels in the outer document, 16 in the nested workspace and 18 in its terminal.

<a id="agents"></a>
**LMX Commander is the first application written in [LMX](language.en.md).** Its graph holds the data and the methods that act on it. The owner decides which parts of the graph to expose and which operations to offer through the [API for agents](agents.en.md).

<a id="service"></a>
## A keyboard reference as an HTTP service

A person using the panel and a program making a network request may need the same article. The person moves the cursor to **F5**. The program requests `GET /help/copy`. Both read the same list item. The key `copy` remains valid if the rows change places.

[Connect an agent](agents.en.md#chat). If it has access to editing and testing tools, give it the following task.

> Read the application description. Find out how to read the key list and which changes you can make. Turn the list into a keyboard reference. Display the selected article in the other panel and serve the same text at GET /help/key. Compare /help/copy with the F5 article. Check that an unknown key returns 404. If you lack write access, return a proposed handler.

The [sample program](commander-service.en.md) shows how to select an article by row and look it up by key. Adding an article about **F6** takes one more list item. The built-in [HTTP package](reading/http.en.md#reading-content) handles network requests. These same facilities let you turn Commander into another application, an HTTP server or an individual service.

[The LMX language](language.en.md) · [Building a microservice](microservice.en.md) · [All project documents](index.en.md#project-documents)
