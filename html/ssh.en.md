# SSH terminal

On a remote computer, change to the directory containing a program, fix a mistake in the editor and start the program. While it runs you can work on local files. When you return to the terminal, the result will be on its screen.

[Connecting](#connect) · [Command line](#shell) · [Keyboard](#keys) · [Sessions](#sessions) · [Agent](#agent)

<a id="connect"></a>
## Connecting

On **Linux and macOS**, Commander runs the system OpenSSH client at `/usr/bin/ssh`. On **Windows**, the SSH connection command is unavailable. You can still use the [local terminal](read.html?doc=commander&lang=en#terminal) on Windows.

In [LMX Commander](commander.en.md#tools), press **Alt+Y** and choose **Applications → SSH — New connection**. SSH (Secure Shell) gives you access to a command shell on another computer.

Enter an address and press **Enter**. For example, `anna@server:2222` connects to the host `server` as `anna` on port `2222`. Enclose an IPv6 address in square brackets, as in `anna@[2001:db8::7]`. You can omit the username and port. The usual SSH port is 22.

If your [OpenSSH configuration](https://man.openbsd.org/ssh_config) in `~/.ssh/config` has a `Host work` entry with the machine name in `HostName`, enter just `work`. OpenSSH reads these settings itself. The optional `IdentityFile` setting specifies a key file. A port entered in Commander takes precedence over the configured port.

On your first connection, compare the server key fingerprint with the one supplied by the administrator. If they match, confirm that you want to save the key. If the key changes, the connection stops. Find out why before replacing the saved key. Enter your password or key passphrase when OpenSSH prompts you.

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

The remote program receives **Tab**, **Esc** and **F3**. For example, **F3** might start a search in an editor. **Ctrl+O** returns control to Commander.

In the graphical edition, press **Alt+Enter** to move the terminal into one pane or expand it to fill the window again. Press **Ctrl+Tab** to switch to the other pane. When the terminal changes size, the remote program receives its new dimensions in rows and columns.

<a id="sessions"></a>
## Returning to a running program

Press **Ctrl+O** to hide the terminal and return to the previous directory listing. To resume work, press [**Alt+T**](commander.en.md#bookmarks), select the session by name and number and press **Enter**. Choosing **SSH — New connection** again opens a second session.

To disconnect, type `exit` in the remote shell. When you sign out or the connection drops, the last screen and exit code remain visible until you press **Enter** or **Esc**. Reconnecting starts a new session. Before repeating the last command, check whether it took effect.

To browse a shared directory on another computer, use the [Places menu](commander.en.md#remote).

<a id="agent"></a>
## Understanding a message

If a build fails, note the filename, line number and first error message. Press **Ctrl+O**, then **Alt+A**, and include those details in your question to the [agent](chat.en.md). Leave out passwords and other secrets.

Review the suggested command. Press **Alt+T** to return to the right session and enter the command in the terminal.
