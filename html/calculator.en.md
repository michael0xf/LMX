# Calculator

In the graphical version of Commander, choose **Alt+Y → Калькулятор** (Calculator). An IDE sheet opens. Tap **⌨** or press **Alt+K** to open [Klava](read.html?doc=keyboard&lang=en#engineering) in the **ƒx** engineering layout. Tap **√**, **9**, then **)**. The line reads `sqrt(9)`. After a brief pause the answer `# → 3.00` appears.

**Enter** or **↵** starts a new line. Tap **Ans** to insert the last answer. Enter one LMX expression per line. The calculator works through the sheet from top to bottom. Tap **Eval** to recalculate immediately.

The line `price := 120` sets the value of a variable. The calculator leaves simple assignments, standalone numbers and variable names unchanged. It adds answers to arithmetic expressions using `+`, `-`, `*`, `/`, `%` or `**` and to mathematical function calls such as `sqrt(9)`.

```lmx
price := 120
delivery := 80
(price + delivery) * 1.15 # → 230.00
```

Change the price and the total updates. The answers are part of the document. The calculator updates only its own comments marked with `# →`. You can write your notes before this marker. If an expression gives no number, a short explanation takes the place of the answer.

**R2** and **R20** display 2 or 20 decimal places. A later expression that refers to a variable uses its unrounded value. **Ans** inserts the number as displayed.

[![The calculation sheet and Klava’s ƒx engineering layout](../docs/com.mtk.map/lmx_commander/lmx-commander-calculator.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-calculator.png)

## Entering formulas and text

In the **ƒx** layout, **π** types `pi`. The calculator defines `pi`, the base of the natural logarithm `e` and the speed of light in a vacuum `c` (299,792,458 m/s). Tap **2nd** or **⇧** to reveal [additional functions](read.html?doc=keyboard&lang=en#engineering). For instance, **√** changes to **∛**.

Switch to **US**, Greek **αΩ** or a system layout to type variable names. Tap **ƒx** to return to the functions. Tap **⌨** or press **Alt+K** to give the editor the entire panel. Press **Alt+K** again to reopen Klava in the **ƒx** layout. Drag the cyan divider to resize the two areas. Double-click it to restore the initial split.

[![Typing variable names with Klava below the sheet](../docs/com.mtk.map/lmx_commander/lmx-commander-calculator-keyboard.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-calculator-keyboard.png)

## Variables and clearing the sheet

Tap **Vars** to see constants and variables. In this list, **F2 Save** writes the values to a new file and **F3 Load** reads them from a file. Enter a name such as `prices` and press **Enter**. The calculator adds the `.var` extension automatically. **Esc** returns to the sheet.

**AC** clears the entire sheet. **ClrV** clears user variables. If assignments remain on the sheet, the next calculation sets those variables again. Keys appear when their actions become available. For example, **Ans** appears after the first result.

[Applications](read.html?doc=tools&lang=en#applications) · [LMX Commander](read.html?doc=commander&lang=en)
