"""Tk display for the same Node/WASI module as the terminal. JSON on stdio."""
import json
import queue
import sys
import threading
import tkinter as tk
from tkinter import font

KEYS = dict(Up=1, Down=2, Prior=3, Next=4, Home=5, End=6, Tab=9, Return=10,
            BackSpace=11, r=12, Left=13, Right=14, F2=17, q=18, F10=18,
            Escape="esc", F3=19, F5=20, y="yes", Y="yes")
BLUE, TEXT, CYAN, SILVER = "#071a69", "#f6f7ff", "#64e9ed", "#cdd8ef"


def send(key, **values):
    print(json.dumps(dict(key=key, **values)), flush=True)


class Window:
    def __init__(self, root):
        self.root = root
        self.font = font.nametofont("TkFixedFont").copy()
        self.font.configure(size=12)
        self.line = self.font.metrics("linespace") + 6
        self.screen = tk.Canvas(root, bg=BLUE, highlightthickness=0)
        self.screen.pack(fill="both", expand=True)
        root.geometry("1024x620")
        root.minsize(480, 8 * self.line)
        self.frame = None
        self.rows = 0
        self.screen.bind("<Configure>", self.resize)
        self.screen.bind("<Button-1>", lambda e: self.click(e, 15))
        self.screen.bind("<Double-Button-1>", lambda e: self.click(e, 16))
        self.screen.bind("<Button-4>", lambda e: self.click(e, 7))
        self.screen.bind("<Button-5>", lambda e: self.click(e, 8))
        self.screen.bind("<MouseWheel>", lambda e: self.click(e, 7 if e.delta > 0 else 8))
        root.bind("<Key>", self.key)
        root.protocol("WM_DELETE_WINDOW", lambda: send(18))
        self.screen.focus_set()

    def key(self, event):
        if event.keysym in KEYS:
            send(KEYS[event.keysym])
            return "break"

    def resize(self, event):
        self.width = event.width
        self.col = self.width // 4
        rows = min(200, max(1, event.height // self.line - 3))
        if self.rows != rows:
            self.rows = rows
            send(0, height=rows)
        if self.frame:
            self.draw(self.frame)

    def click(self, event, key):
        if not self.frame:
            return
        if self.frame.get("view"):
            if key in (7, 8):
                send(key)
            return
        col, row = min(3, event.x // self.col), event.y // self.line - 1
        side = col // 2
        page = self.frame["panels"][side]
        rows = self.frame["rows"]
        if key in (7, 8):
            send(key, side=side)
        elif 0 <= row < rows:
            index = page["top"] + row + (col % 2) * rows
            if index < page["count"]:
                send(key, side=side, index=index)

    def cell(self, col, row, span, text, bg=BLUE):
        x, y, width = col * self.col, row * self.line, span * self.col
        canvas = self.screen
        canvas.create_rectangle(x, y, x + width, y + self.line, fill=bg, outline="")
        chars = max(1, (width - 10) // self.font.measure("0"))
        text = text[:chars]
        while text and self.font.measure(text) > width - 8:
            text = text[:-1]
        canvas.create_text(x + 5, y + self.line // 2, text=text, anchor="w",
                           font=self.font, fill=TEXT if bg == BLUE else BLUE)

    def draw(self, frame):
        self.frame = frame
        if not self.rows:
            return
        self.screen.delete("all")
        rows = frame["rows"]
        view = frame.get("view")
        if view:
            self.root.title("LMX Commander | " + view["title"])
            self.cell(0, 0, 4, view["title"], CYAN)
            for i, line in enumerate(view["lines"]):
                self.cell(0, i + 1, 4, line)
            self.cell(0, rows + 1, 4, "Line " + str(view["top"] + 1), SILVER)
            self.cell(0, rows + 2, 4, "Esc Close", CYAN)
            return
        active = frame["active"]
        self.root.title("LMX Commander | " + frame["panels"][active]["dir"])
        for side, panel in enumerate(frame["panels"]):
            first = side * 2
            self.cell(first, 0, 2, panel["dir"], CYAN if active == side else SILVER)
            for i, name in enumerate(panel["visible"]):
                selected = active == side and i + panel["top"] == panel["focus"]
                self.cell(first + i // rows, 1 + i % rows, 1, name, CYAN if selected else BLUE)
            self.cell(first, rows + 1, 2, f'{panel["focus"] + 1} / {panel["count"]}', SILVER)
        for i in (1, 2, 3):
            x = i * self.col
            self.screen.create_line(x, self.line, x, (rows + 1) * self.line,
                                    fill=CYAN if i == 2 else SILVER, width=3 if i == 2 else 1)
        if frame["note"]:
            self.cell(0, rows + 1, 4, frame["note"], SILVER)
        self.cell(0, rows + 2, 4, "Tab Panel   Enter Open   F2 Root   F3 View   F5 Copy   R Refresh   Esc Quit", CYAN)


def main():
    root = tk.Tk()
    window = Window(root)
    frames = queue.Queue()

    def reader():
        for line in sys.stdin.buffer:
            frames.put(json.loads(line))
        frames.put(None)

    def redraw():
        while not frames.empty():
            frame = frames.get_nowait()
            if frame is None:
                root.destroy()
                return
            window.draw(frame)
        root.after(16, redraw)

    threading.Thread(target=reader, daemon=True).start()
    redraw()
    root.mainloop()


if __name__ == "__main__":
    main()
