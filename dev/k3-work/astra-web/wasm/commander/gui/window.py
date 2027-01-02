"""Transport a WASI SDL surface and native window events with tkinter."""
import base64
import json
import queue
import sys
import threading
import tkinter as tk


def write(**values):
    print(json.dumps(values), flush=True)


def event(*data):
    write(event=data)


def main():
    root = tk.Tk()
    root.withdraw()
    canvas = tk.Canvas(root, highlightthickness=0, bg="#071a69")
    canvas.pack(fill="both", expand=True)
    image = canvas.create_image(0, 0, anchor="nw")
    cursors = {-1: "none", 1: "xterm", 7: "sb_h_double_arrow", 8: "sb_v_double_arrow", 11: "hand2"}

    def key(e):
        # Tk supplies a layout-specific keysym and composed Unicode text.
        # Normalise alphabetic physical keys for shortcuts under a shifted layout.
        symbol = e.keysym_num
        if 65 <= symbol <= 90:
            symbol += 32
        ch = ord(e.char) if e.char and len(e.char) == 1 else 0
        event(1 if e.type == tk.EventType.KeyPress else 2, symbol, e.keycode, e.keysym_num, e.state, ch)

    def button(e):
        if e.num in (4, 5):
            if e.type == tk.EventType.ButtonPress:
                event(6, e.x, e.y, 1 if e.num == 4 else -1, e.state)
        else:
            event(4 if e.type == tk.EventType.ButtonPress else 5, e.x, e.y, e.num, e.state)

    canvas.bind("<Configure>", lambda e: event(7, e.width, e.height))
    canvas.bind("<FocusIn>", lambda e: event(8))
    canvas.bind("<FocusOut>", lambda e: event(9))
    canvas.bind("<Leave>", lambda e: event(10))
    canvas.bind("<Expose>", lambda e: event(11))
    canvas.bind("<Motion>", lambda e: event(3, e.x, e.y, 0, e.state))
    canvas.bind("<ButtonPress>", button)
    canvas.bind("<ButtonRelease>", button)
    canvas.bind("<MouseWheel>", lambda e: event(6, e.x, e.y, 1 if e.delta > 0 else -1, e.state))
    root.bind("<KeyPress>", key)
    root.bind("<KeyRelease>", key)
    root.protocol("WM_DELETE_WINDOW", lambda: event(12))

    requests = queue.Queue()

    def read():
        for line in sys.stdin:
            requests.put(json.loads(line))
        requests.put(None)

    def dispatch(method, args):
        if method == "screen":
            return dict(width=root.winfo_screenwidth(), height=root.winfo_screenheight(),
                        scale=max(1, root.winfo_fpixels("1i") / 96))
        if method == "legacy_x11":
            return tk.TkVersion < 9 and root.tk.call("tk", "windowingsystem") == "x11"
        if method == "open":
            title, width, height = args
            root.title(title)
            root.geometry(f"{width}x{height}")
            root.deiconify()
            canvas.focus_set()
        elif method == "resize":
            root.geometry("{}x{}".format(*args))
        elif method == "cursor":
            canvas.configure(cursor=cursors.get(args[0], "arrow"))
        elif method == "capture":
            if args[0]:
                canvas.grab_set()
            else:
                canvas.grab_release()
        elif method == "copy":
            png, encoded = args
            data = base64.b64decode(encoded)
            root.clipboard_clear()
            if png:
                root.clipboard_append(data, type="image/png", format="8")
            else:
                root.clipboard_append(data.decode("utf-8"))
        elif method == "paste":
            try:
                return root.clipboard_get()
            except tk.TclError:
                return None
        elif method == "present":
            encoded, width, height = args
            bgrx = base64.b64decode(encoded)
            rgb = bytearray(width * height * 3)
            rgb[0::3], rgb[1::3], rgb[2::3] = bgrx[2::4], bgrx[1::4], bgrx[0::4]
            ppm = f"P6\n{width} {height}\n255\n".encode() + rgb
            canvas.photo = tk.PhotoImage(data=ppm, format="PPM")
            canvas.itemconfigure(image, image=canvas.photo)
        elif method == "close":
            root.destroy()
        else:
            raise ValueError(method)
        return True

    def tick():
        while not requests.empty():
            item = requests.get()
            if item is None:
                root.destroy()
                return
            try:
                write(result=dispatch(item["method"], item["args"]))
            except (tk.TclError, ValueError) as e:
                write(error=str(e))
            if item["method"] == "close":
                return
        root.after(3, tick)

    threading.Thread(target=read, daemon=True).start()
    root.after(0, tick)
    root.mainloop()


if __name__ == "__main__":
    main()
