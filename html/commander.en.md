# LMX Commander

On the left is your manuscript. On the right is the book you’re putting together. Chapters and photographs travel back and forth all day, along with the one map you could have sworn was called “Final” yesterday.

**LMX Commander is a two-pane file manager.** Pick a file on one side. Use the other to see what’s in it or decide where it belongs. A command line is always within reach. If you’ve used Norton Commander, your fingers probably remember which key copies a file.

There’s one unusual thing about this familiar window. The window itself is an LMX document. You can open it in one of its own panes.

[![A document on the left contains another pair of panes and a command line. On the right a search has found MixPath in the source code.](../docs/com.mtk.map/lmx_commander/lmx-commander.png)](../docs/com.mtk.map/lmx_commander/lmx-commander.png)

## What happened to lines two and three?

Follow the numbers on the left. After the first line come three buttons for Help, Menu and Back. Below them is a small window with its own command line and two lists, Recent and Draft. Then the sentence picks up where it left off. It’s on line 4.

Open [the document in the picture](../docs/com.mtk.map/lmx_commander/example.lmx) and you’ll see where the other two lines went. A list item can carry any data. In a directory it holds information about a file. In a text it holds a paragraph, in a menu a command, in a dialog a field for your answer. Line 2 holds a whole row of buttons. Line 3 contains a Commander workspace.

One viewer handles all these lists. Open the source file on the right and you’ll recognise the line numbers, history and search controls from this very page. In the picture the search has stopped at `MixPath` on line 6. Select either picture to see it at full size.

## Keeping your place

Choose a chapter and press **F3**. The text opens opposite the table of contents, leaving the cursor on the chapter you chose. **Expand** gives the text both panes. Press **Esc** once to restore its size and again to go back to the table of contents.

Each pane keeps its own history, down to the menu entries you’ve visited. Take a few steps back. The rest of the path fades, but you can still follow it forward. Only when you take a different turn does the new branch replace the old one.

If you’ll need the map again, press **Alt+B**. Both panes share their bookmarks. **Alt+T** opens **Terminals**, where saved paths appear alongside running programs. Choose a bookmark to open it in the pane you called the list from. Choose a program to return to its terminal.

## What to take along

You need two chapters from one folder, three photographs from another and a map from a third. Mark them with **Insert** as you go. Climb a level, open the next folder and keep going. The pane remembers everything you’ve picked.

Open the selection list. You can drop a photograph, check which map you chose and press **F5** right there to copy the whole collection. Suppose you picked an entire folder, left out its Drafts subfolder and then put a single map back in. The map will arrive in its proper place inside Drafts. The other drafts will stay behind.

## Turn the screen

[![The document and its nested panes are at the top, the source code is below, and ten keys form two staggered rows at the bottom.](../docs/com.mtk.map/lmx_commander/lmx-commander-vertical.png)](../docs/com.mtk.map/lmx_commander/lmx-commander-vertical.png)

As soon as the screen is taller than it is wide, the left pane moves to the top and the right pane moves below it. Their names change to **Top** and **Bottom**. The smaller pair follows suit. The ten keys at the foot of the screen form two staggered rows of five. The word we found is still on line 6.

Just below the top menu is the current line of the terminal. Press **Ctrl+O** to hide both panes. The line and its cursor slip back into place among the earlier commands and replies. Press the same keys to bring the panes back. The document chooses the font throughout, even in the terminal inside line 3.

## When the book is ready

Open [the window’s own document](../docs/com.mtk.map/lmx_commander/layout.lmx). Here are the buttons, the two panes and the terminal. Replace Recent and Draft in the small window with the table of contents and the text of the selected chapter. Yesterday you used this line to put the book together. Today you can sit down and read it there.

What if your reader opens the book in a browser? An entry in the table of contents already knows where to find its chapter. Give it the address `/book/3` and the program can answer a request for chapter three with the text itself. The browser and the program speak HTTP, the protocol browsers use to request pages and servers use to send them back.

**LMX Commander is the first application written in LMX.** The kernel’s built-in tools let you change the data and methods of a running program. You can turn Commander into any application you like, from a family archive editor to a digital library, or even into an HTTP server or service. And if you miss those familiar twin panes, there’s always room for one more line.
