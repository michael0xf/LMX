# Cross-platform, self-contained SSH terminal

On a remote computer, change to the directory containing a program, fix a mistake in the editor and start the program. While it runs you can work on local files. When you return to the terminal, the result will be on its screen.

[Platform support](#platforms) · [Connecting](#connect) · [Command line](#shell) · [Keyboard](#keys) · [Sessions](#sessions) · [Agent](#agent)

<a id="platforms"></a>
## What comes with Commander

Commander opens the SSH connection and displays the remote screen using the bundled libssh2, mbedTLS and libvterm libraries. You can connect without installing or configuring a separate SSH client.

- **Linux** — Commander **does not launch** the system OpenSSH client (`/usr/bin/ssh`) or a local `/bin/sh` to connect.
- **macOS** — Commander **does not use** the system `/usr/bin/ssh`, Terminal.app or Keychain.
- **Windows** — Commander **does not use** `ssh.exe`, PuTTY, Plink or ConPTY. Connecting requires neither `cmd.exe` nor PowerShell.

On all three platforms, the remote host provides the shell and pseudoterminal. Commander does not contact `ssh-agent` or read `~/.ssh/config` or `~/.ssh/known_hosts`. When you first connect, enter the host address instead of an OpenSSH alias. Commander stores profiles and host key fingerprints in [`data/ssh.sqlite3`](commander-download.en.md#data).

The [full LMX build](index.html?lang=en#downloads) for Linux and Windows includes SSH in both window and terminal modes.

<a id="connect"></a>
## Connecting

In [LMX Commander](commander.en.md#tools), press **Alt+Y**, then open **SSH**. Saved connections appear in two columns. Select a profile and press **Enter** or open its **…** menu. To add a profile, choose **Create connection** on the toolbar or press **Insert**. Enter `anna@server:2222` to connect to `server` as `anna` on port 2222. The default port is 22. Enclose IPv6 addresses in square brackets, as in `anna@[2001:db8::7]`.

Press **Enter** to connect once. To save a profile, press **Tab**, enter a name and press **F2**. From the list, **Enter** starts a new session and **F4** edits the profile. Existing sessions keep their settings.

Leave **PEM key** empty for password login. For key authentication, enter the full path to a PEM private key (RSA or ECDSA). Keep the public key beside it with `.pub` appended to the filename. This mbedTLS backend does not support Ed25519. Commander asks for a password or passphrase after verifying the server and keeps it out of the profile.

On first connection, verify the address, key type and full SHA256 fingerprint with the host administrator. **Esc** cancels, **F2** trusts the host once and **F4** saves the key for this host and port. A changed key stops login and displays both fingerprints. Investigate the change before removing an entry. Press **F6** in the connections list to manage trusted hosts. **Del** followed by **F8** removes an entry.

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

The remote program receives **Tab**, **Esc**, **F3**, **Ctrl+C**, **Ctrl+Z** and **Alt+A**. Press **Ctrl+O** to give Commander control. The hint changes from **SSH input** to **SSH panel**.

Now **Tab** switches sides, **F3** toggles full screen, and **PgUp** and **PgDn** scroll through up to 1024 lines per session. **Enter** resumes remote input. To send Ctrl+O itself, open the **F9** menu and press **F2**.

In the graphical edition, select text with the mouse and press **Ctrl+Insert** to copy. Paste with **Shift+Insert**. If the text contains line breaks, review the preview, then press **F2** to send or **Esc** to cancel.

<a id="sessions"></a>
## Returning to a running program

In panel mode press **F4** to hide the terminal. The previous directory returns while the program continues running. Press [**Alt+T**](commander.en.md#bookmarks) and select the numbered SSH session to see its latest output.

To work on two machines at once, press **Ctrl+O**, then **Tab**, and open SSH in the other pane. Even two sessions using the same profile have independent working directories, variables and histories.

Type `exit` at the shell prompt or press **F8** twice in panel mode to disconnect. After shell exit or connection loss the final screen remains available until **Enter**. Press **F5** to reconnect. The new session starts with an empty input queue.

To browse a shared directory on another computer, use the [Places menu](commander.en.md#remote).

<a id="agent"></a>
## Understanding a message

Copy the relevant error message, press **Ctrl+O**, then **Alt+A** and paste it into a question for the [agent](chat.en.md). Remove secrets before sending. **Esc** restores the previous panes. **Enter** returns to remote input.

For an MCP agent, prepare one line with **F7** in panel mode. Review it and press **F2** to share. Clear it with **F7**, then **F8**. The terminal screen and scrollback stay private.

**F6** opens a proposed command. **F2** keeps it in a separate buffer. Reopen it with **F6**, edit it and press **F5** to insert the text into the terminal. Check the shell prompt before pressing **Enter** yourself.
