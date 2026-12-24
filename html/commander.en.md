# LMX Commander

LMX Commander is a two-panel file manager with a command line. To copy a file, open the source directory in one panel and the destination directory in the other. Move the cursor to the filename in the source directory and press **F5**. Both paths are already available to Commander. Check the destination and confirm the copy.

The panel containing the list cursor is the *current panel*. **Tab** moves the cursor to the other panel. Pressing **F5** now copies in the opposite direction. **Ctrl+U** exchanges the panels, including their contents and navigation histories.

[Editing a menu in chat](#chat) · [Connecting an agent over MCP](#mcp) · [HTTP service example](#service)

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
## Using an AI assistant to change Commander

**LMX Commander is the first application written in LMX.** Some changes require editing only a document. For example, you can change a menu caption while keeping the shortcut and the action assigned to it.

Suppose you want to rename «Калькулятор» (Calculator) to «Расчёт» (Calculation) in the **F2** menu. There are four occurrences of the key `CALC` in the [menu file](../docs/com.mtk.map/lmx_commander/menus.lmx). Identify the parent menu as well as the key in your instructions.

<a id="chat"></a>
### A text-only conversation

Attach `menus.lmx`. If the chat accepts only text, copy the entire `item` whose key is `F2` and which contains a `payload` branch. Preserve indentation so the assistant can tell which entries belong to the menu.

> In the F2 user menu, find the item with key CALC inside payload. Change its caption from «Калькулятор» to «Расчёт». Preserve the key, the position of the item and all other lines. Return the complete F2 item with the original indentation.

Compare the reply with the original. A single line should change to `caption: "Расчёт"`. Replace the item in your copy of the file and reload the menu document. Press **F2**. The fourth line should now read «Расчёт». Press **Enter** to open the calculator.

<a id="mcp"></a>
### An agent with file access and MCP

The Model Context Protocol (MCP) allows the application hosting the agent to call external tools. This example uses an editor and an LMX checking server. Open the repository root in the editor. Start the server from the same working copy so it checks the file saved by the editor.

In the MCP client settings, choose a local process with standard input and output (`stdio`). Use `python3` version 3.11 or later with the arguments `-E -s -S -B -X utf8 /path/to/LMX/tools/astra_mcp/entry.py`. Replace `/path/to/LMX` with the absolute path to the project. On Windows, specify the path to `python.exe`. The syntax checker needs Node.js. [Configuration for clients that use mcpServers](https://github.com/michael0xf/LMX/blob/main/tools/astra_mcp/README.md#запуск).

Once connected, request the tool list (`tools/list`). Look for `get_spec_rule` to read a rule and `check_file` to check a file. Give the agent the following task.

> Open docs/com.mtk.map/lmx_commander/menus.lmx. Run check_file with phase="syntax". Use the editor to change only the caption of CALC in the F2 user menu from «Калькулятор» to «Расчёт». Save the file and repeat the check. Show the diff and both results. If you can open the menu, press F2 and Enter on the renamed item and report which application opens.

The client supplies the tool name and arguments as the parameters of `tools/call`. The same parameters apply to both checks.

```json
{
  "name": "check_file",
  "arguments": {
    "file": "docs/com.mtk.map/lmx_commander/menus.lmx",
    "phase": "syntax"
  }
}
```

The result `accepted` means the syntax check succeeded. For `rejected`, inspect the line number and the diagnostic. The result `indeterminate` indicates a construct outside the parser’s coverage. To verify the action assigned to an item, select it in the menu.

<a id="live"></a>
### Access to a running program

A file on disk may differ from the [current program graph](LMX_semantics_guide.en.md#guide-live-program). To discuss the current state, the owner can send a text representation of the selected structure `S` to the chat using `sys.toLmx(@S)`. Calling [`sys.fromLmx(text)`](LMX_semantics.en.md#from-lmx-contract) on the reply builds a separate graph for comparison.

To read the rules for graph access, ask the agent to call `get_spec_rule` with `{"topic":"runtime.agent_api","max_chars":8000}`.

The [runtime interface](LMX_semantics.en.md#edit-api-runtime-server) lets the owner determine which data and operations the agent can access. If the server advertises a tool named `lmx`, the client passes a complete command in its `document` argument. Begin by asking the agent to inspect the supplied field and report its value. The [inspection example](https://github.com/michael0xf/LMX/blob/main/docs/runtime_server/examples/04_remote_documents.lmx) assumes the owner has supplied `runtime`, `scope` and `Work`. After a write, inspect the same field again. The source checker configured above has no access to fields of the running Commander.

<a id="service"></a>
## A keyboard reference as an HTTP service

Replace the directory listing with a list of keys. A row shows **F5**. Selecting it opens an article on copying files. Another application can obtain the same text from an [HTTP service](reading/http.en.md#reading-content).

Give the agent the [two-entry document](../docs/com.mtk.map/lmx_commander/examples/keys.lmx). In the repository, point it to `docs/com.mtk.map/lmx_commander/examples/` and give it the following instructions.

> Build a keyboard reference for Commander. Use the list from ../list.lm2 and the document reader from ../document.lm2. Pick the article by the current row in the panel and by the key after /help/ in the http package. In both cases read the text from the selected item’s payload. Keep a single copy of the articles in the document. Compare the F5 text with the response to GET /help/copy. Check for a 404 response to an unknown key.

To check the examples in this manual, ask the agent to call `check_doc_examples` with `{"files":["html/commander-service.en.md"]}`. This checks two listings, the document and the handler. Follow the [build and test instructions](commander-service.en.md#run) to verify the actual responses.

In the [sample application](commander-service.en.md), `GET /help/copy` returns «F5 — Копирование в каталог другой панели.» (Copy to the directory in the other panel). To add help for **F6**, append an entry with the key `move` to the document. The next request to `GET /help/move` will read the new article. The Commander document supplies the data for both a local application and an HTTP server.
