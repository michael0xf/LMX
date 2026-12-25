# LMX Commander

LMX Commander is a two-panel file manager with a command line. To copy a file, open the source directory in one panel and the destination directory in the other. Move the cursor to the filename in the source directory and press **F5**. Both paths are already available to Commander. Check the destination and confirm the copy.

The panel containing the list cursor is the *current panel*. **Tab** moves the cursor to the other panel. Pressing **F5** now copies in the opposite direction. **Ctrl+U** exchanges the panels, including their contents and navigation histories.

[Text API](#chat) · [Connecting an agent over MCP](#mcp) · [HTTP service example](#service)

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
## Connecting an agent

**LMX Commander is the first application written in LMX.** The application graph contains both data and the methods that act on it. The owner decides which parts of the graph an agent can inspect and which actions it can perform. One agent might have permission to read the keyboard reference. Another might also have permission to add articles.

<a id="chat"></a>
### Text API

Give the agent the address of the running application. The [keyboard reference example](commander-service.en.md#run) prints it on the third line. Copy the complete address into a client that can reach the application and give the agent a task.

> Read the description at this address. Tell me which article is selected. Find the article about viewing a file, move the cursor to it and check the selection.

The client's first `GET` retrieves the [interface description](../docs/com.mtk.map/lmx_commander/examples/endpoint.md). It lists the available actions, their arguments and results, and includes complete LMX messages. The client sends each message by `POST` to the same address.

For a text-only model, the chat client handles the connection. It gives the model the task and description, sends the model's LMX message to the application and passes the reply back to the model. This [exchange](LMX_semantics.en.md#edit-api-chat-cycle) continues until the task is complete or the application refuses a request.

**Connecting over a network.** Commander accepts HTTP requests itself. The default address `127.0.0.1` is suitable for a client on the same computer.

To connect from another computer, start Commander with a network address assigned to the host and a port, for example `LMX_AI_BIND=192.168.1.20` and `LMX_AI_PORT=8080`. If the client can reach that address and port, it connects directly to `http://192.168.1.20:8080/agent`. For network access or MCP, set `LMX_AI_TOKEN` and [configure the key in the client](https://github.com/michael0xf/LMX/blob/main/docs/runtime_server/native/README.md). Send the key only over a protected connection.

<a id="live"></a>
### Checking the result

Initially the cursor is on the second row, **F5**. The agent learns this by calling `current`. It finds the key `view` in the catalogue, passes it to `select` and calls `current` again. The reply now gives `view` and row 1. The panel graph provides an independent check. Its `focus` field changes from 1 to 0 because indices start at zero.

The SQLite catalogue records the articles at build time. Moving the cursor leaves it unchanged. To see the current text of an article, request it from the live document. A second database describes the program. For example, it can tell you which method reads an agent's message. The [`ai` package reference](operators/basic.en.md#agent-api) gives both database addresses and explains how to retrieve the graph.

<a id="mcp"></a>
### Connecting over MCP

MCP (Model Context Protocol) lets a client discover and call the tools an application offers. In your client, configure the MCP connection supplied by the application owner. The client negotiates a protocol version and requests the list of tools with `tools/list`. It passes a tool name and arguments to `tools/call`.

A text client can keep using the original address. Commander negotiates the session with its MCP provider and includes the available tools in the response to `GET`. An LMX message carries the method name and parameters in `invoke`. For example, it can list the tools and then call `catalogue` with the key `copy`. The [last two examples](../docs/com.mtk.map/lmx_commander/examples/endpoint.md) show the messages. The application owner determines which operations are available.

<a id="service"></a>
## A keyboard reference as an HTTP service

A person using the panel and a program making a network request may need the same article. The person moves the cursor to **F5**. The program requests `GET /help/copy`. Both read the same list item. The key `copy` remains valid if the rows change places.

An agent with access to editing and testing tools can take on the following task.

> Read the application description. Find out how to read the key list and which changes you can make. Turn the list into a keyboard reference. Display the selected article in the other panel and serve the same text at GET /help/key. Compare /help/copy with the F5 article. Check that an unknown key returns 404. If you lack write access, return a proposed handler.

The [sample program](commander-service.en.md) shows how to select an article by row and look it up by key. Adding an article about **F6** takes one more list item. The built-in [HTTP package](reading/http.en.md#reading-content) handles network requests. These same facilities let you turn Commander into another application, an HTTP server or an individual service.
