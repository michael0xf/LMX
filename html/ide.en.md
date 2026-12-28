# LMX IDE

You want to change a coefficient from 0.75 to 0.8. The cursor is already on the variable name. Where did 0.75 come from? A file? An earlier calculation? If all you want to know for the moment is what a different coefficient would do, the question can wait.

LMX IDE is a development environment where you can change data in a running [LMX program](language.en.md). Turn the mouse wheel over the value of the variable.

[Opening a program](#open) · [Stepping](#step) · [Variables](#values) · [Undo](#undo) · [Agent](#agent)

<a id="open"></a>
## Opening a program

Select a `.lmx` file in [Commander](commander.en.md#tools) and choose **Alt+Y → LMX IDE**. **F1** lists the source files in the directory. Choose the first entry to create a file. Press **Ctrl+T** to switch between open files or **Tab** to move to the other pane.

**F5** checks syntax without running the program. Press **Enter** on a diagnostic to move to the error. A call to an unknown method can be syntactically correct. You will see the reason for the failure when the program runs.

**F9** checks and runs the text in the editor, including unsaved changes. **F6** shows the output and exit code. **F7** brings back the syntax check result. Press **F4** to return to the source.

**F2** saves the file. The running program keeps its own copy. If you change the text, the title shows `modified since run`. Press **Ctrl+R** to read the version you ran and **F4** to return to your edits.

Closing the IDE leaves the program running. **F8** asks for confirmation before stopping it. Pressing **F9** again offers a choice between keeping the current instance and replacing it.

<a id="step"></a>
## Stepping through a program

**Ctrl+D** opens the calls and variables pane. Execution controls require a kernel with the debugger. Select the thread performing the calculation. A call to a compiled method counts as one interpreter step.

| Command | Action |
| --- | --- |
| Pause | Wait for the next point at which you can inspect the data. |
| Step | Advance to the [next such point](LMX_semantics.en.md#edit-api-step-result) and display the result. A step may cover an entire call. |
| Continue | Resume execution where it stopped. |

One function may call another, which in turn calls the first. The first function will appear twice on the call stack. Select one call and inspect its variables. Then select the other. The names are the same, but the numbers may be quite different.

<a id="values"></a>
## Changing a value

Back to the coefficient. Suppose the next operation multiplies 100 by that coefficient. Pause before the multiplication and point to the variable name. If the name could refer to several locations, choose the one you want in the variable list.

1. Set the increment to 0.05. The default is 1.
2. Turn the wheel up one notch over the number 0.75. Check the new value.
3. Choose **Step** to perform the multiplication. The result changes from 75 to 80.

The **+** and **−** keys work like the wheel. Press **Enter** to type an exact value. The [type of the variable](LMX_semantics.en.md#assign-known) stays the same. LMX assignment rules apply. If you enter 300 for a `char`, the IDE shows both the number you entered, 300, and the value stored, 44. Assigning a fraction to an `int` leaves the value unchanged and displays the reason for the refusal.

The first debugger lists simple values. Structure fields and individual array elements are outside its scope.

<a id="undo"></a>
## What Ctrl+Z undoes

In the variable list **Ctrl+Z** restores the previous coefficient if nothing has written to the variable in the meantime. The product you obtained is still 80. To get a new result, perform the multiplication again.

When a function returns, its local variable disappears. If you call the function again, undoing an earlier edit cannot affect a variable with the same name in the new call.

<a id="agent"></a>
## Where did the coefficient come from?

Now you can return to the original question. Select the calculation, press **Alt+A** and attach the values of both factors. Check in the [chat](chat.en.md) which lines and values will accompany your question. Ask the agent to trace the coefficient back to its last assignment before the multiplication in the selected call. You can add another extract from the program if the agent needs it.

You can compare a proposed edit with the original source and check a proposed number in the value editor. The program stays at the same step throughout.
