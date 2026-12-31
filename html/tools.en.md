# LMX Commander applications

<a id="tools"></a>
In [LMX Commander](read.html?doc=commander&lang=en#tools), click a panel or use **Tab** to select it. Press **Alt+Y** or click **Applications** on the top row. Choose a program and press **Enter**. For example, to open Notepad on the right, select the right panel and choose **Alt+Y → Блокнот**.

To resume a program, choose **Processes** beside **Applications** or press **Alt+T**. Select its row and press **Enter**.

In the [full LMX build](index.html?lang=en#downloads), select a file and press **Alt+Y** to format JSON, convert line endings, encode a URL or view a hex dump. Press **Ctrl+G** and type part of a name to search.

[Applications](#applications) · [File manager](#commander) · [Calculator](#calculator) · [MP3 player](#player) · [Notepad](#notes) · [ZIP archives](#archives) · [Processes and terminals](#processes) · [System information](#sysinfo)

[LMX Paint](#paint) · [SSH terminal](#ssh) · [LMX Math](#math) · [LMX IDE](#ide) · [Database navigator](#database) · [Permissions](#permissions) · [Agent chat](#chat) · [Klava](#keyboard)

[Microservice builder](#service) · [Local API](#agents) · [MCP server](#mcp) · [LMX interpreter](#interpreter)

[Tables](#tables) · [QR code](#qr) · [Batch rename](#rename) · [Assemble PDF](#pdf) · [Audio editor](#audio) · [GPS tracks](#gps)

[Duplicates](#duplicates) · [Markdown](#markdown) · [JSON navigator](#json) · [Batch photos](#photos) · [GIF in LMX Paint](#gif)

[Text statistics](#text-stats) · [XML navigator](#xml) · [Byte comparison](#bytes) · [Checksums](#checksums) · [JSON Lines](#json-lines) · [ZIP verification](#zip-check) · [Byte histogram](#histogram) · [Image information](#image-stats)

[Base64](#base64) · [JSON formatter](#json-format) · [Line endings](#line-endings) · [URL encoding](#url-codec) · [Hex dump](#hex-dump)

<a id="applications"></a>
## Applications

[![Applications list in the left Commander panel](../docs/com.mtk.map/lmx_commander/lmx-commander-tools.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-tools.png)

Press **Alt+Y** or choose **Applications** to open [`data/app`](commander-download.en.md#data) in the selected panel. It contains shortcuts for built-in applications. Shortcuts for installed applications are grouped in subfolders by source directory.

Shortcuts are regular `.link` files. Use **F5** to copy them and **F6** to move or rename them. Commander adds new programs and keeps your arrangement. Press **Esc** to return to the original directory.

The windowed edition displays an application icon beside the name when available. The list includes Windows Start menu shortcuts, Linux `.desktop` files in user and system directories, and macOS apps from `~/Applications`, `/Applications` and `/System/Applications`.

Press **Enter** on an installed application to see its name and path. If **Enter Запустить** (Launch) appears at the bottom, press **Enter** again to open the program in its own window. On Linux, launching requires the `gio` utility. Press **Esc** to go back without launching.

[![Internal commands and Linux applications with their icons.](../docs/com.mtk.map/lmx_commander/lmx-commander-apps.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-apps.png)

<a id="commander"></a>
### File manager

[LMX Commander file manager](read.html?doc=commander&lang=en) — [select files across directories](read.html?doc=commander&lang=en#selection) as a group, [view and edit them](read.html?doc=commander&lang=en#view) or copy them to [another computer](read.html?doc=commander&lang=en#remote).

<a id="calculator"></a>
### Calculator

The [calculator](read.html?doc=calculator&lang=en) opens an IDE sheet. Tap **⌨** or press **Alt+K** to open the **ƒx** engineering layout. Enter `sqrt(9)`. After a brief pause `# → 3.00` appears on the same line. **Enter** starts a new line, **Ans** inserts the last answer and **Eval** recalculates the sheet. Press **Alt+K** or tap **⌨** to give the editor more room.

<a id="player"></a>
### MP3 player

The [MP3 player](read.html?doc=player&lang=en) in the windowed edition plays tracks from the selected directory. **Esc** hides the player while the music continues. The terminal edition requires the separate `player` module.

<a id="notes"></a>
### Notepad

[Notepad](read.html?doc=notes&lang=en) with [remote bulk editing](read.html?doc=commander&lang=en#shared-replace). Each contributor to a [shared Mix document](read.html?doc=commander&lang=en#wwm) has a separate cursor and draft. **Ctrl+Z** undoes your edits and preserves your colleagues’ changes.

<a id="archives"></a>
### ZIP archives

Select a ZIP file and choose **Alt+Y → Архивы ZIP**. Compare the [archive listing](read.html?doc=archives&lang=en) with the other directory without extracting files. To check integrity, use [ZIP verification](#zip-check).

<a id="processes"></a>
### Processes and terminals

[Processes and terminals](read.html?doc=processes&lang=en) let you start a command and return to its session with **Alt+T**. In the windowed edition you can open a terminal beside a document.

<a id="sysinfo"></a>
### System information

Press **Ctrl+L** in a file panel or the roots list. Each accessible volume shows its size, used and available space, and the percentage used as in `df -h`. Memory and swap follow the disks.

Tap a heading or press **Enter** to collapse or expand a section. Scroll down for the processor, operating system, LMX process and device details. **F5** refreshes the readings. **Ctrl+L** returns to the panel. Android may limit which readings the app can access.

<a id="paint"></a>
### LMX Paint

[LMX Paint](read.html?doc=paint&lang=en) opens with **F4** on an image in the windowed edition. Resize the [image](read.html?doc=paint&lang=en#size) and [canvas](read.html?doc=paint&lang=en#canvas) independently. Edit pixels [under a magnifier](read.html?doc=paint&lang=en#lens) in one panel and see the result at actual size in the other. Press **F2** to [convert formats](read.html?doc=paint&lang=en#save) or [put a JPEG into a PDF and extract it again](read.html?doc=paint&lang=en#pages) without recompression.

<a id="ssh"></a>
### SSH terminal

The [built-in SSH terminal](read.html?doc=ssh&lang=en) is available in both editions. Choose **Alt+Y → SSH — Подключения** (SSH connections). **Ctrl+O** gives control back to Commander. Press **Enter** in the session panel to resume typing in the remote program.

<a id="math"></a>
### LMX Math

Open [LMX Math](read.html?doc=math&lang=en) in the windowed edition with **Alt+Y → LMX Math**. Choose an example with **Fβ** and expand the panel with **F3**. Edit formulas, colors or loop bounds in the IDE. The plot on the right updates automatically. **Fγ** restores the original example.

<a id="ide"></a>
### LMX IDE

[LMX IDE](read.html?doc=ide&lang=en) opens from **Alt+Y → LMX IDE**. Check syntax with **F5**, run the source including unsaved edits with **F9** and see the output with **F6**.

<a id="database"></a>
### Database navigator

[Database navigator](read.html?doc=db-navigator&lang=en) — [copy or move rows and individual cells](read.html?doc=db-navigator&lang=en#records) between SQLite, MySQL and PostgreSQL tables and MongoDB collections.

<a id="permissions"></a>
### Permissions

Select an entry and press **Enter** to inspect a user’s permissions on one object. Press **F7** to [assign a role](read.html?doc=db-navigator&lang=en#permissions) or **F8** to revoke the selected grant. Viewing the list requires no password. Commander asks for the local LMX profile’s root password when you save a change.

[![Roles and permissions for individual objects in Commander](../docs/com.mtk.map/lmx_commander/lmx-commander-roles.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-roles.png)

<a id="chat"></a>
### Agent chat

[Agent chat](read.html?doc=chat&lang=en) opens beside a directory or editor when you press **Alt+A**. Include the relevant lines in your question. Before sending it, press **F2 → Что видит агент** (What the agent sees).

<a id="keyboard"></a>
### Klava

In the windowed edition **Alt+K** opens [Klava](read.html?doc=keyboard&lang=en) in the active panel. The top row switches between **US**, Greek **αΩ**, system layouts, **ƒx** for engineering functions and **#+=** for symbols. System layouts share one key. Tap it again to switch to the next layout.

<a id="service"></a>
### Microservice builder

The full package includes the [microservice builder](read.html?doc=microservice&lang=en#service). Open a terminal in the directory containing your service description, `service.lmx`. If the `LMX` folder is next to this directory, run `../LMX/lmx service > generated.lm2`. The service source code goes into `generated.lm2` and the entry point into `program.lm2`.

<a id="agents"></a>
### Local API

[Local API for agents](read.html?doc=agents&lang=en) — inspect the current document and selection.

<a id="mcp"></a>
### MCP server

The [MCP server over HTTP](read.html?doc=agents&lang=en#mcp) in the full build lets an agent connect to a running application over the network.

<a id="interpreter"></a>
### LMX interpreter

The [LMX interpreter](read.html?doc=language&lang=en#interpreter) in the full build runs programs without an external compiler.

<a id="commander-230"></a>
## Working with two panels

When both panels are visible, **Tab** and **Shift+Tab** switch between them. In the graphical window, **Ctrl+Tab** moves to the next control and **Ctrl+Shift+Tab** moves to the previous one. With one panel visible, **Tab** and **Shift+Tab** also move between controls. Press **Enter** to activate a control. Select an open menu again to close it.

Select **[+]** to expand a panel and its application to the full window. Select **[−]** to restore both panels. Each application has its own controls and hints.

<a id="tables"></a>
### Tables

On a CSV, TSV or XLSX file, press **F3** to view it or **F4** to edit it. To create a sheet, choose **Alt+Y → Таблицы → Пустой лист** (Tables → Blank sheet). For CSV, check the delimiter and header in the preview. For XLSX, choose a sheet. Press **Enter**.

1. Press **F4** to edit a cell and **Enter** to accept. **Ctrl+F** finds text. **Ctrl+S** sorts rows by the current column. Press **F7** and enter `1..5` to keep numbers from 1 to 5. **Ctrl+L** clears the filter.
2. Choose **F9 → Этот лист напротив** to open a second view of this sheet with its own filter. To transfer data to another document, open it in the other panel and position the cursor at the destination. In the source sheet, select a rectangle with **Shift** and the arrow keys or mark rows with **Insert**. **F5** copies the selection, **F6** moves it and **Ctrl+Z** undoes the edit.
3. **F2** saves the sheet. To save just the current view, choose **F9 → Экспортировать вид…** (Export view). Use a new name for XLSX. The copy contains values from one sheet and omits formulas, styles and charts. For formula cells, Commander displays the last calculated results stored in the workbook.

<a id="qr"></a>
### QR code

Select an address in the regular text editor and press **Alt+Q**. Choose the selection, current line or entire text. The code in the other panel updates as you type. Press **F9** to change the source. On the code side, **F7** freezes a snapshot. Press it again to reconnect the code to the text.

**Save a code.** Press **Tab** to move to the code panel. Press **F2** and enter a name such as `address.png`. **F4** reads the saved PNG and compares the decoded bytes with the source. On the editor side, **F2** saves the text itself.

**Read a code.** Select a photo in a directory and choose **Alt+Y → QR-код** (QR code), or press **F6** in the code panel and enter the file name. If the photo contains several codes, choose one with the arrow keys and press **Enter**. **F2** saves the data to a file. **F5** inserts UTF-8 text into the editor or a new draft. Press **Ctrl+Z** to undo the insertion.

<a id="rename"></a>
### Batch rename

Mark files with **Insert**, then choose **Alt+Y → Переименование** (Rename). With no marks the plan contains the file under the cursor. Compare the original and proposed names. Press **Enter** to check the path.

1. **F4** edits one name. To number a set of photos, press **F6**. Enter the prefix `trip-`, starting number `1`, increment `1` and width `3`. Files with the extension `.jpg` will become `trip-001.jpg`, `trip-002.jpg` and so on. Use **F9** to replace text or change case.
2. **F8** skips a file. **Ctrl+Z** undoes a change to the plan. **F5** checks the entire plan, including rows hidden by the filter. Resolve any name conflicts before proceeding.
3. Press **F2**, check the file count and confirm with **Enter**. Immediately after the rename, press **F2** again to review the option to restore the original names.

<a id="pdf"></a>
### Assemble PDF

Mark PDF, JPEG, PNG or TIFF files in a directory and choose **Alt+Y → Собрать PDF** (Assemble PDF). For a multipage file, press **Enter** to take all pages or specify a sequence. For example, `3,1,5-7` adds pages 3, 1, 5, 6 and 7 in that order. Press **F5** to browse for more files.

Mark pages in the list with **Insert**. **←** and **→** move them up and down. **F4** rotates them, **F6** duplicates them, **F7** moves them before a given page and **F8** removes them from the list. **Ctrl+Z** undoes the last change. The other panel previews images and shows the page number and dimensions for PDF pages.

Press **F9** to select A4 and set margins. Press **F2**, enter a new PDF name and confirm. After saving, use **↑** and **↓** to check the page count and dimensions. **Esc** returns to the list.

<a id="audio"></a>
### Audio editor

Position the cursor in each panel on a WAV or MP3 file, then choose **Alt+Y → Редактор звука** (Audio editor). Each panel shows a track. If the second track is empty, you can copy a clip into it from the first.

1. Select a clip with **Shift+←** or **Shift+→**. For precise boundaries, press **F4** and enter `0.25s` for the start and `0.75s` for the end. This selects half a second. In the windowed edition, **Space** starts and stops playback.
2. **F7** shows the spectrum and **F8** adjusts gain in decibels. To copy a clip, position the cursor in the second track, press **Tab** to return to the first and press **F5**. **F6** moves the clip and **Delete** removes it. **Ctrl+Z** undoes a move on both tracks at once.
3. **F2** saves the active track as a new 16-bit PCM WAV file. To save just the clip, choose **F9 → Экспортировать выделенное** (Export selection). If the peak exceeds full scale, you can reduce the level on export.

<a id="gps"></a>
### GPS tracks

Select a GPX, CSV or TSV file and choose **Alt+Y → GPS-треки** (GPS tracks). If the GPX contains several tracks, enter their numbers or press **Enter** for all tracks. For CSV or TSV, check the latitude and longitude column numbers and set the time zone if needed. Press **Enter** to confirm the column mapping.

**Find a point.** Click the route to locate the corresponding row in the table. At a crossing, choose **F9 → Другое пересечение** to inspect another pass through that location. **F6** cycles through route, elevation and speed. On a graph, **T** switches the horizontal axis between distance and time. **+** and **−** zoom in and out. **0** fits the entire route.

**Edit and save.** Press **F4** to edit a coordinate, time or elevation. Mark points with **Insert** or drag across the graph. **F8** excludes points after confirmation. **Ctrl+Z** undoes the edit. **F5** copies data to a new sheet if the other panel is free.

Press **F2**. If points are marked, press **Enter** for the marked sections or **F2** again for the whole track. Give the file a `.gpx`, `.csv` or `.tsv` extension. Keep the original separately to preserve GPX names and extension data. **F9 → Сводка для чата** (Chat summary) puts only the distance, ascent, descent and gap count into a new draft.

<a id="duplicates"></a>
### Duplicates

Open two folders and choose **Alt+Y → Дубликаты**. Commander compares regular files in those folders without descending into subfolders. To restrict the search, first press **Insert** on the files of interest. If there are any marks, Commander uses only the marked files from both sides, including marks from other directories.

Equal files share a group number. Move the cursor to see the full paths of the copies and their size in bytes on the other side. Two names of one physical file count once. Files of equal size with matching xxHash values undergo a byte-for-byte comparison before they appear together. **F5** repeats the search. This view cannot delete files.

<a id="markdown"></a>
### Markdown

Select a UTF-8 file of up to 4 MiB and choose **Alt+Y → Markdown**. The preview shows headings, lists, tables and code blocks alongside the source. Long lines wrap to fit the preview panel. In the source, **←** and **→** scroll horizontally.

Find a chapter with **F7**, press **Tab** and scroll through the preview. The other panel follows the corresponding place in the source. **F6** goes back to the previous heading. Press **F5** to reload a file changed on disk. Link destinations appear as text. The viewer runs no embedded HTML and fetches no external resources.

<a id="json"></a>
### JSON navigator

Choose **Alt+Y → Навигатор JSON** to see the tree next to the source. Array indices start at zero. **←** folds a branch or goes to its parent. **→** expands it or selects the first child. **F2** and **Space** toggle a branch.

Select a number and press **Enter**. Focus moves to the source and the selected line starts with that value. The top bar displays the one-based line and byte position. A long identifier such as `9007199254740993` keeps all of its digits. Move the cursor in the source and press **Enter** to return to the matching node. For invalid JSON the navigator shows where parsing stopped. **F5** reloads the file. Limits are 4 MiB of UTF-8 and 512 levels of nesting.

<a id="photos"></a>
### Batch photos

Mark pictures with **Insert** and choose **Alt+Y → Пакетная обработка фото**. With no marks, Commander uses the file under the cursor. Press **Space** to skip a picture or put it back in the batch.

1. Press **F4**, type the maximum length of the longer side in pixels and press **Enter**. Zero keeps the original size. The aspect ratio stays the same and smaller pictures are never enlarged.
2. Press **F6** to cycle through PNG, JPEG and, in the window edition, WebP. JPEG flattens transparency onto white. JPEG and PNG input respects EXIF orientation. Copies omit metadata.
3. Try **F5** on the selected picture to check dimensions and byte count without writing a file.
4. Check the proposed names. Press **F2**, then **Enter** to create copies next to their originals. With a limit of 800 and JPEG selected, `lake.png` becomes `lake.png.lmx-800.jpg`. If a name is taken, Commander reports it and continues with the other pictures.

**Esc** stops the batch. Completed copies stay on disk.

<a id="gif"></a>
### GIF in LMX Paint

In the window edition press **F4** on an image, then **F3** to [work with frames](read.html?doc=paint&lang=en#gif). Reorder frames, adjust timing, draw under the magnifier and play the animation before saving.

## Text and binary files

<a id="text-stats"></a>
### Text statistics

Select a local UTF-8 file up to 4 MiB and choose **Alt+Y → Статистика текста**. One pane shows the totals and the 32 longest lines. The other shows the source. Use **↑** and **↓** to select a line and **Enter** to focus it in the source.

Press **F2** to see the 32 most frequent words, their first line and their case-sensitive counts. Ties follow the order of first occurrence. A run of letters and digits counts as one word. The file’s character count includes spaces and line endings. Individual line lengths exclude line endings. A final line ending adds no extra empty line.

**←** and **→** scroll the selected source line. **F5** reloads the file. **Esc** returns to the directories.

<a id="xml"></a>
### XML navigator

Select a file and choose **Alt+Y → Навигатор XML**. One pane shows the element tree and the other shows the source. A leading `@` marks an attribute and `#` marks text. Select the `id` attribute in `<item id="77">` and press **Enter** to jump to the first digit in the source. References such as `&amp;` keep their original spelling.

**Space** or **F2** toggles a branch. **←** folds the branch or moves to its parent. **→** expands the branch or moves to its first child. Press **Enter** in the source pane to return to the tree. **F5** reloads the file.

If parsing fails, Commander shows the reason, the line number and the byte position within that line. The navigator accepts UTF-8 XML up to 4 MiB and 512 levels deep. It rejects documents with a `DOCTYPE` declaration.

<a id="bytes"></a>
### Byte comparison

Select a file in each directory pane and choose **Alt+Y → Сравнение байтов**. Commander highlights the first difference. Press **F7** for the next difference or **F6** for the previous one. Both panes show bytes at matching offsets. A `--` marks a missing byte past the end of the shorter file.

Move by one byte with **←** and **→** or by one row with **↑** and **↓**. To jump to a zero-based offset, press **F4**, enter a value such as `16` or `0x10` and press **Enter**. **Esc** cancels the prompt or stops a search. If either file changes, Commander clears the comparison. Press **F5** to reload both files.

To inspect one file, leave the cursor in the other pane on a directory. That pane will show the selected byte in decimal, hexadecimal and binary.

<a id="checksums"></a>
### Checksums

Select a file and choose **Alt+Y → Контрольные суммы**. Commander displays the file size in bytes and its SHA-256, XXH64 and CRC32 values. If the other pane also has a file under the cursor, it shows that file’s checksums and the comparison result. Use [byte comparison](#bytes) to locate differences.

To verify a published value, select the algorithm with **↑** or **↓**. Press **F4**, type or paste the value without the filename and press **Enter**. Use 64 hexadecimal digits for SHA-256, 16 for XXH64 or 8 for CRC32. Letters can be uppercase or lowercase.

**F2** copies the selected value to the Commander clipboard. The graphical version also copies it to the system clipboard. **Tab** switches panes. **Esc** cancels input or stops a calculation. If a file changes, Commander automatically clears its checksums and the comparison result. Press **F5** to reload the files.

<a id="json-lines"></a>
### JSON Lines

Select a log and choose **Alt+Y → JSON Lines**. One pane lists the records and the other shows the selected value as a tree. Each line must contain exactly one JSON value. An exclamation mark beside the line number indicates an error. A broken record does not prevent you from reading the next one.

**F7** finds the next error and **F6** the previous one. The status line shows the line number and byte position within the line, both starting at one. **Tab** switches panes. In the tree, **Space** or **F2** toggles a branch. Press **Enter** to see the source line at the selected value or error. Press **Enter** again to return to the list.

**F5** reloads the log. The viewer accepts UTF-8 files up to 4 MiB. A blank line between records is an error. A final line ending adds no extra record. For a single document spanning multiple lines, use the [JSON navigator](#json).

<a id="zip-check"></a>
### ZIP verification

Select an archive and choose **Alt+Y → Проверка ZIP**. Commander reads each entry in blocks without extracting files to disk. Select a row to see the original and compressed sizes, the compression method and the expected CRC32. Entries with identical names have distinct numbers.

**OK** means the entry was read to the end and its size and CRC32 matched the central directory. The problem count includes damaged, encrypted and unsupported entries and those skipped because of size limits. Directories never count as problems, even after the checker reaches the 1 GiB limit.

**F7** finds the next problem and **F6** the previous one. **Esc** stops reading and keeps the results on screen. **F5** restarts verification. Replacing the archive invalidates the old results.

The checker supports stored and DEFLATE entries. It processes up to 256 MiB of uncompressed data per file and 1 GiB in total. The archive may contain up to 10,000 entries. The central directory is limited to 32 MiB of memory. Each name may use up to 1,024 bytes, with a combined limit of 1 MiB including null terminators.

<a id="histogram"></a>
### Byte histogram

Select a file and choose **Alt+Y → Гистограмма байтов**. Each row shows a hexadecimal byte value, its count and its percentage of the file. Bar lengths are relative to the most frequent byte in that pane.

Select a file in each pane to compare counts. **F4** hides values absent from both files. Press **F4** again to see all 256 rows. **F7** and **F6** move to the next and previous difference in counts. Files with matching counts may have bytes in a different order. Use [byte comparison](#bytes) to check the order.

**Esc** stops counting. **F5** reloads the files.

<a id="image-stats"></a>
### Image information

Select a picture and choose **Alt+Y → Сведения об изображении**. To compare two pictures, select a file in each panel first. For the first frame, each panel shows the width and height in pixels, the total pixel count and the counts of transparent, partially transparent and opaque pixels.

The mean color is shown as three RGB values, one each for red, green and blue on a scale from 0 to 255. Partially transparent and opaque pixels contribute equally. Each channel is rounded to the nearest integer. Fully transparent pixels are excluded. A fully transparent picture has no mean color.

**Tab** selects a panel, **Ctrl+U** swaps the panels and **F3** toggles the selected panel between full and split view. **Esc** cancels analysis and **F5** reloads the files. Commander leaves the originals unchanged and creates no copies. The limits are 64 MiB per file and 128 MiB per decoded frame.

<a id="base64"></a>
### Base64

Select a file up to 8 MiB and choose **Alt+Y → Base64**. The panels show the size and first bytes of the input and output. Binary data appears in hexadecimal. Press **F4** to switch between encoding and decoding. The decoder ignores spaces, tabs and line breaks. **F5** reloads the file.

**F2** saves a copy in the other panel’s directory. Commander appends `.b64` when encoding or `.bin` when decoding. It leaves existing files untouched. If the source changes, press **F5** and check the result before saving.

**Tab** selects a panel and **Ctrl+U** swaps the panels. **F3** expands the selected panel. **Esc** restores the split view or closes the preview without saving.

<a id="json-format"></a>
### JSON formatter

Select a JSON file and choose **Alt+Y → Форматирование JSON**. The first panel keeps the source text and the second shows a two-space indented result. Press **F4** for compact output and **F5** to reload the file.

**F2** saves a copy in the other panel’s directory with the `.pretty.json` or `.compact.json` suffix. Number lexemes and strings are preserved, the source is never changed, and an existing name is not replaced. Invalid JSON and files larger than 8 MiB are rejected. If indented output exceeds 16 MiB, press **F4** for compact output.

<a id="line-endings"></a>
### Line endings

Select a text file and choose **Alt+Y → Переносы строк**. Commander recognizes mixed line endings and shows a copy in the selected format. **F4** cycles through LF, CRLF and CR; **F5** reloads the source.

**F2** saves a copy in the other panel’s directory with the `.lf.txt`, `.crlf.txt` or `.cr.txt` suffix. All other bytes are preserved, the source is never changed, and an existing name is not replaced. The file-size limit is 8 MiB.

<a id="url-codec"></a>
### URL encoding

Select a file and choose **Alt+Y → URL-кодирование**. The first panel keeps the source and the second shows the percent-encoded result. Press **F4** to switch between encoding and decoding and **F5** to reload the file.

**F2** saves a copy in the other panel’s directory: `.url.txt` when encoding and `.decoded.txt` when decoding. Source bytes are never changed and an existing name is not replaced. The file-size limit is 8 MiB.

<a id="hex-dump"></a>
### Hex dump

Select a file and choose **Alt+Y → Hex-дамп**. Commander shows 16 bytes per row: an eight-digit offset, hexadecimal values and an ASCII representation. Non-printable bytes appear as dots.

Use **↑** and **↓** to scroll both panels by one row or **PgUp** and **PgDn** by one page. **Home** and **End** jump to the start and end of the file. In a narrow result panel, scroll horizontally with **←** and **→** or press **F4** to jump to the ASCII column and back. **F5** reloads the file.

**F2** saves the full dump in the other panel’s directory with the `.hex.txt` suffix. The source is never changed and an existing name is not replaced. The source limit is 8 MiB and the dump limit is 32 MiB.
