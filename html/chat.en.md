# Agent chat

Suppose you want the total size of the files you have marked. Their names and sizes are already on screen. Press **Alt+A**. A line for your question appears in the other panel of [LMX Commander](commander.en.md#tools). “How much space will they take up?” is enough.

[Opening chat](#open) · [Settings](#profile) · [Questions and answers](#question) · [Proposals](#proposals) · [An experiment with the player](#player)

<a id="open"></a>
## What are we talking about?

Choose **Agent** from the application menu or press **Alt+A**. The chat heading shows the subject of the conversation. Even if you swap the panels with **Ctrl+U**, your question still refers to the same document.

| Cursor position | A question to try |
| --- | --- |
| In the calculator | “Where did I miss a bracket?” |
| On a pixel in [Paint](paint.en.md#agent) | “Why is this pixel invisible?” Chat takes the place of the magnifier for a while. |
| In the [database navigator](db-navigator.en.md#agent) | “Do these two fields have the same type?” Mark one in each panel with **Compare**. |
| In the [SSH terminal](ssh.en.md#agent) | “Which file does this message refer to?” Give control back to Commander with **Ctrl+O** and attach the selected lines. |
| In [LMX IDE](ide.en.md#agent) | “Where did 0.75 come from in this call?” |
| On a plot in [LMX Math](math.en.md#agent) | “Why did the value drop here?” Chat is open already. You can show the agent the point before and after the change. |

Press **Esc** to restore the contents of the other panel. Press **Alt+A** again to resume the conversation. In chat itself, this shortcut takes you to the question line.

To open chat on its own, choose **Alt+Y → Applications → Chat**. Use **Link to document** to select the subject. The two panels can hold separate conversations with different agents.

<a id="profile"></a>
## Settings

Open **Settings**. Name the profile, enter the address of a local or remote service, choose the model and select a stored key if required. **Test connection** contacts the service without sending your working document.

The agent can use [MCP](agents.en.md#mcp), a protocol for calling tools in a program, to obtain information from the current application. Select the permitted tools in the profile. With **Read** access, the agent can find out the dimensions of an image. **Read and propose** also lets it suggest a change of size.

<a id="question"></a>
## What the agent sees

Before sending a question, choose **What the agent sees**. The application prepares a brief extract. You can remove the selected text or send the question on its own. Opening chat and moving the cursor send nothing.

Press **Enter** to send your question and **Shift+Enter** to start another line. You can read the first part of a reply while the agent is writing the last paragraph. **Stop** leaves the part already received on screen. Press **F3** to expand chat to the whole window. Press it again to restore both panels.

<a id="proposals"></a>
## Proposals

Suppose the agent proposes a larger canvas in Paint. Check where the new edges would fall. Choose **Apply** to accept the change or **Decline** to leave the picture as it is. If you have already changed the picture, the earlier proposal expires.

The conversation shows tool calls and their results. You can follow an operation from proposal to completion. Accept a proposal to copy a file, for example, and the usual [Commander prompt](commander.en.md#native) appears with both names filled in. You can still cancel the copy here.

<a id="player"></a>
## What happens forty seconds in?

Open the [MP3 player](read.html?doc=tools&lang=en#player) in the graphical window, play one of your recordings and press **Alt+A**. Playback continues. Mark the beginning and end of the passage you have in mind and ask a question.

> Where else in this directory can I find a rhythm like this? Let me hear the passage you find right after this one.

The player compares the rhythm of your selection with other recordings. Choose two passages, **A** and **B**, and ask to hear them alternately at matched volume. What seemed a clear advantage of one recording over the other sometimes disappears at this point.

> Can you show me why the second passage sounds faster?

Ask for the pulse and energy of both passages in [LMX Math](math.en.md). The pulse marks the beats. Energy shows how the strength of the sound changes over short intervals. Compare the spacing of the beats. The second recording may simply put more emphasis on the offbeats.

> My train leaves in 23 minutes. Start with this recording, play something quieter towards the end and give me two minutes to put my headphones away.

Review the proposed order and total running time. In this case you have 21 minutes for music. The player searches the available local recordings and analyses the sound on your computer. The agent needs only measurements and references to the passages. The new queue takes effect when you approve it.
