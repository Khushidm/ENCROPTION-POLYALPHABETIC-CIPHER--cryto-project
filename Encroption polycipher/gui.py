import tkinter as tk
from tkinter import messagebox
from cipher import encrypt_message, decrypt_message

# COLORS
BG = "#000000"
WHITE = "#ffffff"
RED = "#ff1a1a"
YELLOW = "#ffd000"

# FONTS
TITLE_FONT = ("Segoe UI", 22, "bold")
LABEL_FONT = ("Segoe UI", 11, "bold")
EMOJI_FONT = ("Segoe UI Emoji", 22)

def encrypt():
    text = text_input.get()
    key = key_input.get()
    if not text or not key:
        messagebox.showerror("Error", "Text and key required")
        return
    emoji_output.config(text=encrypt_message(text, key))

def decrypt():
    emoji = emoji_output.cget("text")
    key = key_input.get()
    if not emoji or not key:
        messagebox.showerror("Error", "Emoji and key required")
        return
    emoji_output.config(text=decrypt_message(emoji, key))

def copy_emoji():
    root.clipboard_clear()
    root.clipboard_append(emoji_output.cget("text"))
    messagebox.showinfo("Copied", "Emoji copied to clipboard")

def inspect_codepoints():
    text = emoji_output.cget("text")
    info = "\n".join(f"{c} → U+{ord(c):04X}" for c in text)
    messagebox.showinfo("Unicode Code Points", info)

# WINDOW
root = tk.Tk()
root.title("ENCROPTION")
root.geometry("520x540")
root.configure(bg=BG)

# TITLE
tk.Label(root, text="ENCROPTION", fg=RED, bg=BG,
         font=TITLE_FONT).pack(pady=12)

# INPUT
tk.Label(root, text="PLAIN TEXT", fg=WHITE, bg=BG,
         font=LABEL_FONT).pack()
text_input = tk.Entry(root, width=50, bg="#111",
                      fg=WHITE, insertbackground=WHITE,
                      font=LABEL_FONT)
text_input.pack(pady=6)

tk.Label(root, text="KEY (HIDDEN)", fg=WHITE, bg=BG,
         font=LABEL_FONT).pack()
key_input = tk.Entry(root, width=30, bg="#111",
                     fg=WHITE, insertbackground=WHITE,
                     show="*", font=LABEL_FONT)
key_input.pack(pady=6)

# BUTTONS
btn_frame = tk.Frame(root, bg=BG)
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="ENCRYPT → EMOJI",
          bg=RED, fg=WHITE, font=LABEL_FONT,
          width=18, command=encrypt).grid(row=0, column=0, padx=6)

tk.Button(btn_frame, text="DECRYPT → TEXT",
          bg=RED, fg=WHITE, font=LABEL_FONT,
          width=18, command=decrypt).grid(row=0, column=1, padx=6)

# OUTPUT (COLORED EMOJI)
tk.Label(root, text="OUTPUT", fg=WHITE, bg=BG,
         font=LABEL_FONT).pack()

emoji_output = tk.Label(
    root,
    text="",
    bg="#111",
    fg=WHITE,
    font=EMOJI_FONT,
    wraplength=480,
    justify="left"
)
emoji_output.pack(pady=15)

# EXTRA BUTTONS
extra = tk.Frame(root, bg=BG)
extra.pack()

tk.Button(extra, text="COPY EMOJI",
          bg=YELLOW, fg=BG, font=LABEL_FONT,
          width=18, command=copy_emoji).grid(row=0, column=0, padx=6)

tk.Button(extra, text="INSPECT CODE POINTS",
          bg=YELLOW, fg=BG, font=LABEL_FONT,
          width=18, command=inspect_codepoints).grid(row=0, column=1, padx=6)

# FOOTER
tk.Label(root,
         text="POLYALPHABETIC (VIGENÈRE) • EMOJI ENCODING",
         fg=WHITE, bg=BG,
         font=("Segoe UI", 9, "bold")).pack(pady=12)

root.mainloop()


