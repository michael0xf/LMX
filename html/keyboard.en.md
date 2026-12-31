# Klava

Klava is the on-screen keyboard in [LMX Commander](read.html?doc=commander&lang=en). Select a text file such as `notes.txt` and press **F4**. Press **Alt+K** or tap the cyan **⌨** button at the right end of the search field. In a panel too shallow for a search bar, look for the button in the title bar. Klava takes half the editor panel and leaves the cursor in the text. Klava opens only when you ask for it.

In Linux and Windows terminals, press **Alt+K** or click **[Kbd]** next to the search field. Clicking keys requires a terminal that reports mouse coordinates. Klava uses the terminal font. In a narrow window long labels are shortened so the keys stay in place when you switch layouts. With `TERM=dumb`, use the physical keyboard.

At the right end of the top row, **⌫** (Backspace) removes the character before the cursor. The rightmost key, **Del**, removes the character under it.

[Size and position](#panel) · [Terminal input](#terminal) · [Layouts](#layouts) · [Engineering layout](#engineering) · [Symbols](#symbols) · [Shortcuts](#shortcuts) · [Typos](#typos)

<a id="panel"></a>
## Making room for text

Tap **F3 Expand** at the bottom of the editor to fill the window or **F3 Restore** to return to the previous panel size. Klava resizes with the panel. Tap **^G Find** to search the text.

In a portrait window, press **F3** to expand the editor, then open Klava. The document fills the upper half of the window and the keys fill the lower half.

[![Russian layout with the editor expanded](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard.png)

In a narrow panel, **F1** through **F9**, **Fα**, **Fβ**, **Fγ** and **⇪** (Caps Lock) sit above the numbers. In a wide panel, the function keys move to the right in four rows of three. The top row of this block runs from **F1** to **F3** in the top right corner. The second and fourth rows shift half a key spacing to the left. **⇪** sits in the fifth row, centred below the gap between **Fβ** and **Fγ**.

[![Keys below the document](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-wide.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-wide.png)

In both layouts, **Esc** is followed by **⇄**, **AI**, the layout keys and **Á**. **⌫** and **Del** end the top row of the main keyboard.

**Fα**, **Fβ** and **Fγ** are the 10th, 11th and 12th function keys on a physical keyboard. All Klava implementations should try to forward these key presses using the mapping **Fα → F10**, **Fβ → F11**, **Fγ → F12**.

Drag the cyan divider to adjust the height of Klava. When the regular gap between rows exceeds the gap between adjacent keys, the odd-numbered keys in each row move up slightly. Even-numbered keys move down. The larger the difference between the gaps, the more visible the shift. Double-click the divider to return to equal halves.

In a graphical window, tap **↻** next to the keyboard button to switch between portrait and landscape. Your text stays in place. On Android, you control the orientation manually.

**⇄** moves Klava and the input focus to the other panel. With both panels visible, that panel expands to fill the window with Klava. In full screen, **⇄** brings both panels back and puts Klava in the other one. Tap twice to return to the original layout.

The **>** prompt stays at the top even when you expand a file panel or close Klava. Type `echo LMX`. While the file list has focus, the arrow keys move the selection. Tap the prompt to move the cursor within the command instead.

[![After ⇄ the echo LMX command appears above the expanded file panel](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-wide-flip.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-wide-flip.png) [![After tapping ↻ the command stays at the top and Klava has more space between rows](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-side-flip.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-side-flip.png)

In an expanded **Ctrl+O** terminal, the keys go to the terminal itself. In the editor, spreadsheet and calculator, you type directly into the document. The separate command prompt is hidden in these views.

Tap **⌨** again or press **Alt+K** to close Klava. Switching panels with **Tab** also closes the keyboard. Use the same shortcut in the other panel to open it there.

<a id="terminal"></a>
## Typing commands while watching the output

On Linux, press **Ctrl+O** to open a [terminal](read.html?doc=commander&lang=en#terminal) in the current panel. Press **Alt+K**, select **US**, type `terminal: "cat -n"` and tap **↵**. Type a line and tap **↵** again. The program prints the line with a number.

Press **Tab** to move to the other panel. Run `terminal: "cat"` there and press **Alt+K**. Your input now goes to the second terminal. The numbered lines remain visible in the first.

Use **Ctrl+Tab** to move to the next control and **Ctrl+Shift+Tab** to move back. With just one panel visible, **Tab** and **Shift+Tab** do the same.

[![Numbered lines on the left and a new line of Russian text on the right](../docs/com.mtk.map/lmx_commander/lmx-commander-terminal-panes.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-terminal-panes.png)

Press **F3** or **Alt+Enter** to expand the active terminal across both panels. Use the same shortcut to see both sessions again.

[![Expanded terminal with Klava](../docs/com.mtk.map/lmx_commander/lmx-commander-terminal-full.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-terminal-full.png) [![Both sessions after leaving full screen](../docs/com.mtk.map/lmx_commander/lmx-commander-terminal-portrait.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-terminal-portrait.png)

For example, open Klava in the lower terminal and tap **⇄**. You are now typing in the upper terminal. You get the same result by expanding the upper terminal first and tapping **⌨**.

[![After ⇄ the upper terminal with numbered lines fills the window](../docs/com.mtk.map/lmx_commander/lmx-commander-terminal-flip.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-terminal-flip.png)

Drag the cyan **↕** handle up to make the top panel shallower. When the panel is wide and shallow, Klava moves to the right of the text. **Ctrl+U** swaps the panels along with their contents.

[![Keys to the right of the command log](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-side.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-side.png)

To finish the example, press **Ctrl+D** on an empty line in each terminal to stop `cat`.

<a id="layouts"></a>
## Typing α and São Paulo

Type `sin(` in the **US** layout. Tap **αΩ** to switch to Greek, type `α` and close the parenthesis. You now have `sin(α)`. The **US**, **αΩ**, **ƒx** and **#+=** keys are always available.

If the system provides additional layouts, one key between **αΩ** and **ƒx** cycles through up to two of them. For example, with Russian and Portuguese available, start in **US** and tap **RU** for Russian. Tap **RU** again for Portuguese. The same key now reads **PT**. Tap **PT** to return to Russian.

[![US English layout](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-us.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-us.png) [![Greek layout αΩ](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-el.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-el.png)

In the Brazilian Portuguese **PT** layout, tap **~** followed by **a** to type the **ã** in *São Paulo*. For the **ó** in *Florianópolis*, tap **´** followed by **o**. To enter a tilde on its own, follow it with a space.

[![Tilde selected before typing ã](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-pt.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-pt.png) [![Acute accent selected before typing ó](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-accent.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-accent.png)

<a id="engineering"></a>
## Engineering layout ƒx

Tap **ƒx** in an editor or terminal to enter LMX formulas. **√** inserts `sqrt(`, **π** types `pi` and **x²** appends `** 2`. To enter `sin(toRadians(30))`, tap **sin**, **rad**, **3**, **0** and **)** twice.

Math functions occupy the letter keys of the **US** layout. The letters **e**, **x**, **c** and **y** stay in place. The number row reads **1–9**, **0**, `-` and `=`. All ten digits remain available with **2nd**. In an editor or terminal, punctuation keys keep their **US** positions.

[![Entering sin(toRadians(30)) in the ƒx layout with digits above the functions](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-fx.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-fx.png)

Tap **2nd** or **⇧** to select an alternate function for your next entry.

| Keys | With **2nd** |
| --- | --- |
| **sin**, **cos**, **tan** | **asin**, **acos**, **atan** |
| **ln**, **lg**, **exp** | **sinh**, **cosh**, **tanh** |
| **rad**, **deg** | **ln1p** inserts `log1p(` and **eˣ-1** inserts `expm1(` |
| **√**, **x²**, **xʸ** | **∛**, **x³**, **1/x** |
| **abs**, **flr**, **ceil** | **sgn**, **rnd**, **rint** |
| **x**, **y**, **e**, **±**, **:=** | **z**, **t**, **E**, **E-**, **#** |
| `-`, `=`, `/` | `_`, `+`, `?` |

Tap **±** before the digits to type a negative number. Use **-** for subtraction. **E** and **E-** help you type numbers in scientific notation such as `1.5e-3`.

In the [calculator](read.html?doc=calculator&lang=en), tap **⌨** to open Klava in **ƒx**. Seven keys are reserved for sheet commands. **R2** and **R20** replace `[` and `]`, while **Vars** and **ClrV** replace `;` and `'`. **Ans** replaces the comma, **AC** the backslash and **Eval** the grave accent. Only available commands appear. Tap **⌨** or press **Alt+K** to give the entire panel to the editor.

<a id="symbols"></a>
## Symbols and numbers

Tap **#+=**. Symbols replace only the 26 Latin letters. Digits, `-`, `=`, square brackets and the other punctuation keys keep their **US** positions. For example, **⇧** followed by **[** still gives `{`.

The row directly below **1** through **0** always reads `!@#$%^&*()`. All ASCII punctuation is available on the first page without **⇧**. Tap **…** to change the 16 symbols in the two lower letter rows. They include signs from system layouts, even those without a dedicated language key.

[![Brackets and punctuation](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-symbols.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-symbols.png) [![The next page of symbols](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-symbols-more.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-symbols-more.png)

**Á** works like **AltGr**. In the Russian **RU** layout, tap **Á** and then the **8** key to type **₽**.

[![The rouble sign on the 8 key](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-altgr.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-altgr.png)

<a id="shortcuts"></a>
## Shortcuts with one finger

To jump to the start of the file, tap **Ctrl**, **Fn** and **Hom** in sequence. **Fn** replaces the arrow keys with **Hom**, **End**, **PgU** and **PgD** until you tap **Fn** again. Klava shows your own assignments if you have changed them in the system settings.

**Ctrl** and **Fn** can be active together. Each stays highlighted until you tap it again or close Klava. Switching layouts or tapping **⇄** keeps both settings. **Alt** applies to one shortcut and leaves the arrows unchanged.

In the graphical window, hold a letter, space, **⌫**, **Del** or a navigation key. The first press takes effect immediately. After 0.36 seconds the key starts repeating about 15 times a second. Lift your finger or slide off the key to stop.

[![Line and page navigation with Fn active](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-fn.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-keyboard-fn.png)

Tap **⇧** for one uppercase letter or **⇪** to lock uppercase. Tap **⇪** again to return to lowercase. If you tap between keys, **⇧** stays active until you press a key.

<a id="typos"></a>
## Typo correction

Correction is off by default. Once you have set up [agent chat](read.html?doc=chat&lang=en#profile), tap **AI** to enable correction or **AI+** to disable it. After a space, Klava sends the word you just typed to the agent. The agent may run on an external server. It receives no surrounding words, filename or chat history.

Klava accepts two kinds of corrections inside a word. It can swap adjacent letters (`freind` → `friend`) or remove an accidental duplicate (`keybooard` → `keyboard`). **Ctrl+Z** undoes the last correction and keeps the text you typed afterwards.

Eligible words contain 5–32 lowercase letters from one alphabet and at least one vowel. Klava recognises the Russian alphabet and Latin letters including `ã`, `ç` and `é`. While Klava is open, correction works in [Notepad](read.html?doc=notes&lang=en), chat drafts and local `.txt`, `.text` and `.md` files. It skips commands, paths, searches, SQL and source code in the IDE.

To use a separate agent, set both environment variables. Use `LMX_KEYBOARD_URL` for the service address and `LMX_KEYBOARD_MODEL` for the model name. If only one variable is set or either is empty, correction stays off. To use the chat settings again, unset both variables and restart Commander.

<a id="download"></a>
## Download and run

[Download the full LMX build](index.html?lang=en#downloads) and extract the entire `LMX` folder. In that folder, run `./lmx` on Linux or open `lmx.exe` on Windows. In the Commander window, press **Alt+K** to show Klava.

[How to start LMX](commander-download.en.md)

[Source code](https://github.com/michael0xf/LMX/blob/main/docs/com.mtk.map/lmx_commander/native/keyboard.lm2)

[LMX Tools](read.html?doc=tools&lang=en#applications) · [LMX Commander](read.html?doc=commander&lang=en)
