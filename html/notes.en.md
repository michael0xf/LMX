# Notepad with remote bulk editing

Each contributor to a [shared Mix document](read.html?doc=commander&lang=en#wwm) has a separate cursor and draft. **Ctrl+Z** undoes your edits and preserves your colleagues’ changes.

A notice mentions the box office three times. You change “at the box office” to “in the foyer” while a colleague corrects the room number. Everyone sees both edits. If you change your mind, one press of **Ctrl+Z** restores all three mentions of the box office. The corrected room number stays.

Press **Alt+N**, select a [shared document](read.html?doc=commander&lang=en#wwm) and open it with **F4**. Save your draft. Press **Ctrl+F**, enter `at the box office`, press **Enter**, then **Tab** and type `in the foyer`. **F4** replaces one match and **F7** replaces [all matches in the document](read.html?doc=commander&lang=en#shared-replace).

Commander skips matches that a colleague has already edited. If you see `Skipped`, review them with **PgUp** and **PgDn**. Leave the search with **Esc**. If someone has since edited one of the replacements, **Ctrl+Z** leaves the entire group intact.

## Temporary notes

Choose **Alt+Y → Notepad** and press **Insert**. Type “Check filenames” and press **Enter**. Add a second line the same way. Press **Esc** to cancel an edit.

[![A checklist next to the project files](../docs/com.mtk.map/lmx_commander/lmx-commander-notes.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-notes.png)

Press **Ctrl+Tab** and open Notepad in the other panel. Both panels share the notes, but each keeps its own cursor position. Press **Enter** to edit the selected note.

Closing Commander discards these notes.

[LMX Tools](read.html?doc=tools&lang=en#applications) · [LMX Commander](read.html?doc=commander&lang=en)
