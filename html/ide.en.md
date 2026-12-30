# LMX IDE

The editor shows `18`, but the program returned `17`. Which version did you run? Press **Ctrl+R** to read an exact copy of the source at launch, even if you never saved that version to disk.

[Open a program](#open) · [Trial run](#values) · [Return to the source](#undo) · [Control execution](#step) · [Chat](#agent)

<a id="open"></a>
## Open a program

In [Commander](commander.en.md#tools), select a `.lmx` file and choose **Alt+Y → LMX IDE**. The [full LMX build](index.html?lang=en#downloads) runs the IDE in a window or terminal. It uses the built-in [LMX interpreter](language.en.md#interpreter).

[![Price.lmx open in the LMX IDE panel with its own buttons and hints.](../docs/com.mtk.map/lmx_commander/lmx-commander-ide.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-ide.png)

Press **F1** to list source files in the directory. Choose the first entry to create a file. **Ctrl+T** switches tabs and **Ctrl+Tab** moves to the other panel. **F2** saves the text after confirmation.

The [calculator](read.html?doc=calculator&lang=en) and [Math](read.html?doc=math&lang=en) use the same editor. **F2** asks for a new filename, **F5** checks syntax and **F9** runs the current text. After a run, press **F4** to return to the source.

<a id="values"></a>
## Run an unsaved draft

Press **F1**, create `trial.lmx` and type these two lines.

```lmx
c.puts("draft-only")
c.exit(17)
```

1. Press **F5**. The message `Syntax OK` means the syntax check passed. The program has yet to run. Errors in method names or types may surface at run time.
2. Press **F4** to return to the text, then **F9**. The IDE checks the current draft again and runs it in a separate process. The output shows `draft-only` and `[exit 17]`. The second line of the program sets exit code 17.
3. Press **F4**, change `17` to `18` and look at the title. The label `modified since run` means that the text differs from the version you ran. **F6** shows the output from the previous run.

<a id="undo"></a>
## Return to the source you ran

Press **Ctrl+R**. The snapshot still contains `c.exit(17)`. It opens read-only. Press **F4** to return to the draft containing `c.exit(18)`. Press **F9** to see the new result. To save the edited source to disk, press **F2** in the editor.

Try adding an extra closing parenthesis and pressing **F9**. The new draft will fail the syntax check. Press **Enter** on the diagnostic to move to the error. **F7** shows the diagnostic again and **F6** shows the output from the previous run.

<a id="step"></a>
## Control execution

If the program is still running when the **F9** check succeeds, the IDE asks `Stop and restart?`. Press **N** to leave the program running or **Y** to stop it and run the new draft. To stop the program without restarting it, press **F8** and confirm. Closing the IDE leaves the program running in Commander.

Press **Ctrl+D** to open the debugger. Press **F9** in this pane to run the editor buffer and pause before the first instruction. Unsaved changes are included. **F9** in the editor starts an ordinary run.

To try a different coefficient during a calculation, copy this example into a new file.

```lmx
Worker:
    calc:
        return: int
        main:
            rate :double 0.75
            return: (cast: (int) (rate * 100.0))
return: Worker\calc\main()
```

1. Press **Ctrl+D**, then **F9**. Step with **S** or **F5** until `rate :double  0.75` appears in the list below `Worker\calc\main`. The number before a method name identifies a particular call.
2. Select `rate` with **↑** and **↓**. Press **I**, type `0.05` and press **Enter**. Roll the wheel up one notch over the number or press **+**. The value becomes `0.8`. Each variable keeps its own increment.
3. Press **C** or **F3**. The output shows `[exit 80]`. Run the same text from the editor with **F9** and it returns `[exit 75]`. The edit affected only the paused call.

Press **Enter** to type a value or **Esc** to cancel input. **Ctrl+Z** restores the previous number at the same pause if the variable still holds the value you wrote. The IDE shows the previous value, your input and the value actually stored. For a `char` you might see `65 -> 300 -> 44`. If the kernel rejects a write, the reason appears below the list. Press **O** or **F7** to refresh the values.

**P** or **F2** requests a pause at the next interpreter observation point. Select a call to see its instruction. `Position` gives the location in the method graph. When the instruction matches one unique line in the running snapshot, the pane shows its line number and **Ctrl+R** opens the snapshot there. **F6** shows the output, **F4** returns to the editor and **Ctrl+D** reopens the same session.

<a id="agent"></a>
## Ask about the program

In the editor, press **Alt+A** to open [chat](chat.en.md). Include the relevant lines and diagnostic in your question. For example, ask where exit code 17 came from. Choose **F2 → Что видит агент** (What the agent sees) to review the question before sending it. **Esc** returns to the source.
