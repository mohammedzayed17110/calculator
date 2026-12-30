import tkinter as tk

BG, CARD, ACCENT, TEXT = "#10243a", "#1d3b5c", "#2fbf9f", "#f4f7fb"

window = tk.Tk()
window.title("My Calculator")
window.configure(bg=BG, padx=12, pady=12)

text = tk.StringVar()
tk.Label(window, textvariable=text, font=("Consolas", 28), anchor="w",
         width=14, bg=BG, fg=ACCENT, pady=18).grid(row=0, column=0, columnspan=4, sticky="ew")

def press(key):
    if text.get() == "Error":
        text.set("")
    if key == "C":
        text.set("")
    elif key == "⌫":
        text.set(text.get()[:-1])
    elif key == "=":
        try:
            text.set(f"{eval(text.get()):.10g}")
        except Exception:
            text.set("Error")
    else:
        text.set(text.get() + key)

rows = [["(", ")", "⌫", "C"],
        ["1", "2", "3", "+"],
        ["4", "5", "6", "-"],
        ["7", "8", "9", "*"],
        [".", "0", "=", "/"]]

def round_button(key, r, c):
    color = ACCENT if key in "+-*/=" else CARD
    b = tk.Canvas(window, width=72, height=72, bg=BG, highlightthickness=0)
    b.create_oval(4, 4, 68, 68, fill=color, outline="")
    b.create_text(36, 36, text=key, fill=TEXT, font=("Segoe UI", 18))
    b.bind("<Button-1>", lambda e: press(key))
    b.grid(row=r, column=c, padx=3, pady=3)

for r, row in enumerate(rows, start=1):
    for c, key in enumerate(row):
        round_button(key, r, c)

def keyboard(event):
    if event.keysym == "Return":
        press("=")
    elif event.keysym == "BackSpace":
        press("⌫")
    elif event.char and event.char in "0123456789.+-*/()":
        press(event.char)

window.bind("<Key>", keyboard)
window.mainloop()