"""Optional Tk surface. Geometry, hit testing, glyphs and colors come from the common renderer."""
import base64
import json
import queue
import sys
import threading
import tkinter as tk


def send(key, **values):
    print(json.dumps(dict(key=key, **values)), flush=True)


def main():
    root = tk.Tk()
    root.geometry("1000x616")
    root.minsize(480, 176)
    canvas = tk.Canvas(root, bg="#071a69", highlightthickness=0)
    canvas.pack(fill="both", expand=True)
    image = canvas.create_image(0, 0, anchor="nw")
    canvas.bind("<Configure>", lambda e: send(0, width=e.width, height=e.height))
    canvas.bind("<Button-1>", lambda e: send(15, x=e.x, y=e.y))
    canvas.bind("<Double-Button-1>", lambda e: send(16, x=e.x, y=e.y))
    canvas.bind("<Button-4>", lambda e: send(7, x=e.x, y=e.y))
    canvas.bind("<Button-5>", lambda e: send(8, x=e.x, y=e.y))
    canvas.bind("<MouseWheel>", lambda e: send(7 if e.delta > 0 else 8, x=e.x, y=e.y))
    root.bind("<Key>", lambda e: send(0, name=e.keysym.lower(), text=e.char, shift=bool(e.state & 1), ctrl=bool(e.state & 4)))
    root.protocol("WM_DELETE_WINDOW", lambda: send('stop'))
    canvas.focus_set()
    frames = queue.Queue()

    def reader():
        for line in sys.stdin.buffer:
            frames.put(json.loads(line))
        frames.put(None)

    def redraw():
        if not frames.empty():
            frame = frames.get_nowait()
            while not frames.empty():
                frame = frames.get_nowait()
            if frame is None:
                root.destroy()
                return
            root.title(frame["title"])
            pixels = base64.b64decode(frame["pixels"])
            header = 'P6\n{width} {height}\n255\n'.format(**frame).encode()
            rgb = bytearray(len(pixels) // 4 * 3)
            rgb[0::3], rgb[1::3], rgb[2::3] = pixels[2::4], pixels[1::4], pixels[0::4]
            canvas.photo = tk.PhotoImage(data=header + rgb, format="PPM")
            canvas.itemconfigure(image, image=canvas.photo)
        root.after(16, redraw)

    threading.Thread(target=reader, daemon=True).start()
    redraw()
    root.mainloop()


if __name__ == "__main__":
    main()
