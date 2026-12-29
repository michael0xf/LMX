# LMX Commander in a terminal or window

Open two folders side by side, copy a file or invite someone to work on a document with you. Commander runs LMX files without an external compiler, Python, Node.js or a browser. You can install a C compiler or Python separately for your own projects.

## Download and start

1. Choose a ZIP for your platform from the [download list](https://michael0xf.github.io/LMX/?lang=en#downloads). The windowed edition also supports terminal mode.
2. Extract the **entire** `LMX-Commander` folder to the location where you keep applications. Keep all files and subfolders together.
3. In a terminal, change to the extracted folder. Run the check first, then start Commander.

Use **F9 → Options → О программе / About** or the command `mix about` for the full MIT license, author, email and website.

| System | Filename ending | Check | Start |
| --- | --- | --- | --- |
| Linux, 64-bit Intel or AMD | `linux-x86_64.zip` | `./mix check` | `./mix` |
| Linux ARM64 | `linux-arm64.zip` | `./mix check` | `./mix` |
| Windows x64, PowerShell | `windows-x64.zip` | `.\mix.exe check` | `.\mix.exe` |
| Mac with Apple silicon | `macos-arm64.zip` | `./mix check` | `./mix` |
| Mac with an Intel processor | `macos-x86_64.zip` | `./mix check` | `./mix` |

**The terminal edition** works without a desktop, window fonts or a sound card. On a basic terminal (`TERM=dumb`), Commander prints panels line by line. On Intel or AMD Linux systems, `linux-x86_64.zip` requires glibc 2.35 or later. The terminal archives `linux-musl-x86_64.zip` and `linux-arm64.zip` include their own C runtime.

**The window edition** comes in an archive named `LMX-Commander-Window-…`. It includes the terminal edition as well. Run `./mix` to open a window or `./mix terminal` to use the same panels in a terminal. On Windows, use `.\mix.exe` or `.\mix.exe terminal`. The self-check loads the graphical libraries without opening a window. To check the display, open the window on your desktop.

**On a Mac** you need macOS 11.0 or later. The programs in the kit have no Apple Developer ID signature. If macOS cannot verify the developer on first launch, check the program name and the archive checksum against the release page. If you trust the source, go to System Settings → Privacy & Security and click [Open Anyway](https://support.apple.com/guide/mac-help/mh40616/mac) for that program. In [macOS 11 and 12](https://support.apple.com/guide/mac-help/mh40616/11.0/mac/11.0), look under System Preferences → Security & Privacy → General. Run `./mix check` again.

If the check reports a missing or damaged file, extract the complete archive again into an empty folder. The check works offline and uses two temporary profiles on your computer. It leaves your own documents alone.

## Ten keyboard shortcuts

Open the destination folder in one panel. Select a file in the other, press **F5**, review both paths and press **Y** to copy. To run a command in the current folder, type it and press **Enter**.

| Key | Action |
| --- | --- |
| Tab | Switch panels |
| Enter | Open a folder or run the command you typed |
| F3 | View a file |
| F4 | Open the editor |
| F2 | Save in the editor |
| F5 | Copy to the other panel |
| Alt+N | Open shared Mix documents |
| Ctrl+O | Switch between the terminal and the panels |
| Esc | Cancel or leave the viewer |
| F10 | Exit Commander |

**LMX Paint in window mode.** Open an image with **F4**, press **F2** and choose a format with **Tab** or type the extension. For a multipage PDF or TIFF, first press **F3**, select a page with **PgUp** and **PgDn**, then press **F4**. Paint extracts a single embedded image from a PDF page or SVG at its original resolution. You can place a JPEG photo in a PDF and extract it again without recompression. No additional libraries are required.

<a id="applications"></a>
## Commander applications

Press **Alt+Y** in a directory. Choose a tool directly or open **Приложения** (Applications) to see the full list. The menu labels below are the ones displayed in Commander.

| Menu entry | First steps |
| --- | --- |
| Таблицы (Tables) | Press **F4** on a CSV, TSV or XLSX file. Choose **Alt+Y → Таблицы** for a second view. Saving as XLSX creates a copy of the selected sheet. |
| QR-код (QR code) | Open a text file or photo. In the editor, select text and press **Alt+Y**. Press **F2** on the code side to save a PNG. |
| Переименование (Batch rename) | Mark files with **Insert**. Use **F4** for one name, **F6** to number a group, **F5** to check the plan and **F2** to review it before confirming. |
| Собрать PDF (Assemble PDF) | Mark PDFs and images. Enter a page order such as `3,1,2`. **F2** saves the document. You can preview images and inspect PDF page properties. |
| Редактор звука (Audio editor) | Open a WAV or MP3 file. Set boundaries with **F4**, view the spectrum with **F7** and save a WAV file with **F2**. Playback requires the windowed edition. |
| GPS-треки (GPS tracks) | Open GPX, CSV or TSV. **F6** switches between route, elevation and speed. **F5** transfers points to a new sheet. **F2** exports the track. |
| Дубликаты (Duplicates) | Mark files on one or both sides. With no marks, Commander scans both directories. Matches are verified byte by byte. |
| Markdown | Select a file to see the source and formatted text together. **F6** and **F7** move between headings. **F5** reloads the file. |
| Навигатор JSON (JSON navigator) | Select a node. **F2** folds a branch. **Enter** jumps to its value in the source. |
| Пакетная обработка фото (Batch photos) | Mark pictures. **F4** sets the size, **F6** cycles formats, **F5** tries a conversion, **F2** creates copies. |
| GIF in LMX Paint | In the window edition press **F4** on a picture, then **F3**. **Insert** duplicates a frame, **↑ ↓** move it, **F4** sets the delay in hundredths of a second. **Space** plays the animation. |

Paint, Math, the on-screen keyboard and MP3 playback are available in the windowed edition. **LMX IDE** checks syntax and runs drafts. The step debugger is not yet available.

<a id="pair"></a>
## Work with someone on another computer

Replace `192.168.1.20` with the owner's address on your local network. On Windows, use `.\mix.exe` wherever you see `./mix`.

1. The **owner** runs `./mix init` once, then `./mix offer 192.168.1.20`. On the second computer, the **guest** runs `./mix join 192.168.1.20`.
2. The owner reads the 12 characters to the guest over the phone. The guest types them and tells the owner when `Code matches` appears. The guest types `YES` first, then the owner does the same. Wait for `Both machines pinned`. This pairs the computers. The owner still chooses who may use each document.
3. The owner starts `./mix documents 192.168.1.20` and leaves it running. Start Commander with `./mix` and press **Alt+N**. The owner keeps **Owner** selected. The guest presses **Tab** to select **Guest**. Both enter `192.168.1.20` and press **Enter**. Pairing uses TCP port 4480 and shared documents use TCP port 4481.
4. The owner presses **Alt+N**, then **F7**, types a name and presses **Enter**. Press **F4** to edit, **F2** to save and **Esc** to return.
5. Select the document, press **F8**, then **1**, and choose a permission. Use **1** for reading, **2** for suggesting changes or **3** for editing. Give the guest the complete single-use code, including the digits before the hyphen. It expires in ten minutes. The guest presses **Alt+N**, **F8**, **2**, types the code and presses **Enter**. To remove access, the owner presses **F9**, selects the guest and presses **Enter**, then **0**.

To connect at startup, the owner runs `./mix host-window 192.168.1.20` and the guest runs `./mix window 192.168.1.20`. For a terminal use `host-panel` and `panel` respectively.

**Bulk editing.** Open a shared document with **F4** and save your draft. Press **Ctrl+F**, type the search text and press **Enter**. Press **Tab** and type the replacement. **F4** replaces one match and **F7** replaces all matches, skipping text another editor has already changed. Press **Esc** to close the search and **Ctrl+Z** to undo the entire replacement.

Next time, repeat only step 3. To work alone, run `./mix init` once and use the owner's commands in step 3 with `127.0.0.1`.

## Keys and updates

Your profile lives in `$HOME/.lmx-machines` on Linux and Mac or `%LOCALAPPDATA%\LMX-Machines` on Windows. If you set `LMX_KIT_HOME`, that folder takes precedence. Keep it outside the application folder. **Never send anyone your profile, private keys or journal keys.** Use an invitation code to share a document.

Save your work, close the panels and stop the document service with **Ctrl+C**. Keep a private backup of your entire profile, including the journal. Extract the new archive over the application folder and replace the old files. Run `./mix check` and restart the service as before. You can skip initialization and pairing. If the journal is busy, stop the previous service.
