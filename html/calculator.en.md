# Calculator

Enter one LMX expression per line in the IDE. After a brief pause the calculator reads the lines from top to bottom. Press **Eval** to recalculate immediately.

The line `price := 120` sets the value of a variable. The calculator leaves simple assignments, standalone numbers and variable names unchanged. It adds answers to arithmetic expressions using `+`, `-`, `*`, `/`, `%` or `**` and to mathematical function calls such as `sqrt(9)`.

```lmx
price := 120
delivery := 80
(price + delivery) * 1.15 # → 230.00
```

Change the price and the total updates. The answers are part of the document. The calculator updates only its own comments marked with `# →`. You can write your notes before this marker. If an expression gives no number, a short explanation takes the place of the answer.

Drag the cyan divider to resize the editor and keypad. Double-click the divider to restore the initial split.

[![The result 230.00 and the original expression in the right panel.](../docs/com.mtk.map/lmx_commander/lmx-commander-calculator.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-calculator.png)

Press **Alt+K** or click the keyboard icon in the panel title. The on-screen keyboard replaces the calculator keys. Expressions, results and the cursor stay in place. Press **Alt+K** again or tap **Скр** on the keyboard to bring the calculator keys back.

[![The same expression and result, 230.00, above the on-screen keyboard.](../docs/com.mtk.map/lmx_commander/lmx-commander-calculator-keyboard.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-calculator-keyboard.png)

[Applications](read.html?doc=tools&lang=en#applications) · [LMX Commander](read.html?doc=commander&lang=en)
