# LMX IDE

**Starting with version 230**, LMX IDE lets you [step through a program](#step) and [edit variable values](#values) as it runs.

You want to change a coefficient from 0.75 to 0.8. The cursor is already on the variable name. Where did 0.75 come from? A file? An earlier calculation? If all you want to know for the moment is what a different coefficient would do, the question can wait.

LMX IDE is a development environment where you can change data in a running [LMX program](language.en.md). Turn the mouse wheel over the value of the variable.

[Opening a program](#open) · [Stepping](#step) · [Variables](#values) · [Undo](#undo) · [Agent](#agent)

<a id="open"></a>
## Opening a program

In [Commander](commander.en.md#tools) choose **Alt+Y → Applications → LMX IDE**. Start a new program, open the file under the cursor or attach to a running program. If you have started the same program several times, select the instance you want. Its name and state appear in the panel heading.

**Check** examines the text in the editor. Select a diagnostic message to go to the corresponding position. Once you have corrected the problem, press **F9** or choose **Run**. Press **F4** to return to the source from the messages or results.

Press **F2** to save the text. The running program keeps its own version. If the versions differ, the IDE indicates this and offers to show the passage currently being executed.

<a id="step"></a>
## Stepping through a program

Select the thread performing the calculation. Each thread has its own position in the program. While one waits for you, the others can continue.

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

The **+** and **−** keys work like the wheel. Press **Enter** to type an exact value. The [type of the variable](LMX_semantics.en.md#assign-known) stays the same. An out-of-range number leaves the previous value intact.

Expand a structure or array and select a field or an element. **Pin** keeps its value in sight as you move through the source. This is also how the numbers appear beside a plot in [LMX Math](math.en.md#program).

<a id="undo"></a>
## What Ctrl+Z undoes

In the variable list **Ctrl+Z** restores the previous coefficient if nothing has written to the variable in the meantime. The product you obtained is still 80. To get a new result, perform the multiplication again.

When a function returns, its local variable disappears. The corresponding entry in the pinned list becomes inactive. The next time you call the function you can pin the new variable bearing that name.

In the editor **Ctrl+Z** undoes a text edit. Closing the IDE leaves the program you attached to running.

<a id="agent"></a>
## Where did the coefficient come from?

Now you can return to the original question. Select the calculation, press **Alt+A** and attach the values of both factors. Check in the [chat](chat.en.md) which lines and values will accompany your question. Ask the agent to trace the coefficient back to its last assignment before the multiplication in the selected call. You can add another extract from the program if the agent needs it.

You can compare a proposed edit with the original source and check a proposed number in the value editor. The program stays at the same step throughout.
