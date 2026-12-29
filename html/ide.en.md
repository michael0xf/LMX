# LMX IDE

The editor shows `18`, but the program returned `17`. Which version did you run? Press **Ctrl+R** to read an exact copy of the source at launch, even if you never saved that version to disk.

[Open a program](#open) · [Trial run](#values) · [Return to the source](#undo) · [Control execution](#step) · [Chat](#agent)

<a id="open"></a>
## Open a program

In the full build of [Commander](commander.en.md#tools), select a `.lmx` file and choose **Alt+Y → LMX IDE**. The full 229-r3 build already includes the IDE in both windowed and terminal editions. It requires the built-in [LMX interpreter](language.en.md#interpreter).

Press **F1** to list source files in the directory. Choose the first entry to create a file. **Ctrl+T** switches tabs and **Tab** moves to the other panel. **F2** saves the text after confirmation.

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

In the full **229-r3** build and the **230-r1** candidate, **Ctrl+D** opens a screen with disabled debugger controls. Stepping, inspecting the call stack and editing a running program’s variables are unavailable in these IDE versions. Press **F4** to return to the editor.

<a id="agent"></a>
## Ask about the program

In the editor, press **Alt+A** to open [chat](chat.en.md). Include the relevant lines and diagnostic in your question. For example, ask where exit code 17 came from. Choose **F2 → Что видит агент** (What the agent sees) to review the question before sending it. **Esc** returns to the source.
