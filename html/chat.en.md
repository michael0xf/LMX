# Agent chat

**Built-in AI chat, a [local API](read.html?doc=commander&lang=en#agents) and an [MCP server over HTTP](read.html?doc=agents&lang=en#mcp).** Ask an agent to compare the two panes, locate a file and propose a copy. You confirm the operation.

Press **Alt+A** in a directory or editor in [LMX Commander](commander.en.md#tools). A line for your question appears in the other panel. The filename in the heading helps identify the conversation. You can check what the agent will receive before you send the question.

[Opening chat](#open) · [Settings](#profile) · [Questions and answers](#question) · [Proposals](#proposals) · [An example with the player](#player)

<a id="open"></a>
## Opening a conversation

Choose **Alt+Y → Chat** to open chat in the current panel. Each panel has its own conversations. Press **F2**, select a conversation by its first question and press **Enter** to resume it.

While viewing or editing a file, press **Alt+A** and choose **F2 → Link to document**. Pressing **Alt+A** from that document now returns you to the linked conversation. The link lasts until you close the document. The conversation and draft stay in memory until you quit Commander.

| Subject | Details to include in your question |
| --- | --- |
| A pixel in [Paint](paint.en.md#agent) | Give the coordinates and all four RGBA values. “The pixel at (15, 8) has colour 255 0 0 0. Why is it invisible?” |
| A message in the [SSH terminal](ssh.en.md#agent) | Return to Commander with **Ctrl+O**, press **Alt+A** and include the filename, line number and error message. |
| A drawing in [LMX Math](math.en.md#sunflower) | Give the old and new parameter values. “Why do the sunflower seeds form eight rays when I change the angle from 137.50776° to 135°?” |

<a id="profile"></a>
## Settings

Set the Chat Completions endpoint and model name before starting Commander. For example, if a local service is already running on port 8080 and provides a model named `local`, start Commander in a terminal.

```sh
export LMX_CHAT_URL=http://127.0.0.1:8080/v1/chat/completions
export LMX_CHAT_MODEL=local
export LMX_CHAT_2_URL="$LMX_CHAT_URL"
export LMX_CHAT_2_MODEL="$LMX_CHAT_MODEL"
./lmx_commander
```

The first pair of variables applies to the left panel and the second to the right. You can choose a different model for each. When you swap the panels with **Ctrl+U**, the profile moves with its panel. Remote services require HTTPS. The chat client works with services that do not require an access key.

<a id="question"></a>
## What the agent sees

Choose **F2 → What the agent sees** to preview the request. It contains the model name, the streaming option and your question. Commander leaves out filenames, document contents and the contents of the other panel unless you include them in the question. Press **Esc** to return to your draft.

For a follow-up, use **PgUp** and **PgDn** to select a previous question and answer, then press **F4**. For example, **+2** means the entire second exchange will accompany the new question. Press **F4** again to remove the attachment.

Press **Enter** to send the question. The answer appears as it arrives. Use **↑** and **↓** to scroll, or **F3** to switch between a full window and two panels. While a reply is coming in, **Esc** stops it and keeps the text received so far. Once the reply is complete and both panels are visible, **Esc** restores the previous contents of the panel.

<a id="proposals"></a>
## Proposals

Suppose you want an eight-pixel transparent margin around a 16 × 16 icon. The agent suggests expanding the canvas to 32 × 32 and anchoring the icon in the centre. Check the calculation and press **F6** in [Paint](paint.en.md#canvas) to resize the canvas. Use **Ctrl+Z** to undo the last change.

<a id="player"></a>
## How many tracks fit into 21 minutes?

Check the track durations in the [MP3 player](read.html?doc=tools&lang=en#player). Include those times in your question.

> My train leaves in 23 minutes. Leave me two minutes to pack. The tracks last 6:30, 8:15, 7:00 and 5:45. Which three can I listen to in full?

The first, second and fourth tracks take 20 minutes and 30 seconds. To ask for another option, attach this exchange with **F4** and specify which track you would like to hear first.
