# SSH terminal

On a remote computer, change to the directory containing a program, fix a mistake in the editor and start the program. While it runs you can work on local files. When you return to the terminal, the result will be on its screen.

[Connecting](#connect) · [Command line](#shell) · [Keyboard](#keys) · [Sessions](#sessions) · [Agent](#agent)

<a id="connect"></a>
## Connecting

In [LMX Commander](commander.en.md#tools) press **Alt+Y** and choose **Applications → SSH → New connection**. SSH (Secure Shell) gives you a command shell on another computer over a secure connection. Enter the host address, username and port. The usual SSH port is 22.

On your first visit, Commander shows the server key fingerprint. Compare it with the fingerprint supplied by the administrator. You can accept the key for one session or save it. If the key changes on a subsequent visit, Commander stops the connection. Find out why it changed before replacing the saved key.

To sign in with a password, enter it when prompted. To use a key, specify the path to your private key file in the connection settings. If the key is protected, Commander asks for its passphrase separately. Save a frequently used connection under a short name.

<a id="shell"></a>
## One shell for the whole session

You can type commands as soon as you sign in. The shell on the remote computer keeps track of your working directory, recalls commands and completes filenames. A single pseudoterminal (PTY) serves the shell throughout the session. It also lets you use full-screen programs that position the cursor and respond to individual keystrokes.

On a computer running Bash, try these four commands in turn.

```sh
tty
cd /tmp
export ORDER=A17
echo "$$  $ORDER"
```

The first command prints the name of the terminal. The last prints the shell process ID and the order number. Now type `cat` and press **Enter**. Type a few lines. Press **Ctrl+Z** to suspend the program and enter `fg` to bring it back to the foreground. Press **Ctrl+C** to stop `cat`.

Run `pwd` and repeat `echo "$$  $ORDER"`. You are still in `/tmp`, in the same shell, and `ORDER` still holds its value.

<a id="keys"></a>
## Which program gets the key?

In a terminal editor **F3** might start a search. In Commander it expands the panel. The hint line shows which program has the keyboard.

| Keyboard owner | Available keys |
| --- | --- |
| Remote program | Use the program’s own keys, including **Tab**, **Esc** and **F3**. **Ctrl+O** gives control back to Commander. To send **Ctrl+O** itself, use the menu. |
| Commander | Press **Tab** to switch panels and **F3** to expand the terminal or restore its previous size. Press **Enter** in the terminal panel to return the keyboard to the remote program. |

When the panel changes size, the remote program receives its new dimensions in rows and columns.

<a id="sessions"></a>
## Returning to a running program

Choose **Hide** to return to the previous directory listing. To resume work, press [**Alt+T**](commander.en.md#bookmarks) and select the session by name and number. Opening the profile again from the SSH list starts another session. This gives you two terminals on the same machine, side by side.

**Disconnect** closes the connection. If the link drops, you can still read and copy the last screen. Reconnecting starts a new session. Before repeating your last command, check whether it took effect.

To browse a shared directory on another computer, use the [Places menu](commander.en.md#remote).

<a id="agent"></a>
## Understanding a message

Press **Ctrl+O** to give the keyboard back to Commander. Select the relevant lines and press **Alt+A**. In the [chat](chat.en.md), check which lines will accompany your question. The first line containing a filename and the two lines that follow often tell you why a build failed. Remove passwords and other secrets from the selection.

When you accept a suggested command it stays in a separate buffer. You can review it, edit it and transfer it to the command line. It runs when you press **Enter** in the terminal.
