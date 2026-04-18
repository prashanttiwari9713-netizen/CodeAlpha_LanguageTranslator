from tkinter import *
from tkinter import ttk
from googletrans import Translator

# Initialize translator
translator = Translator()

# Language map for dropdown
LANGUAGES = {
    "Hindi": "hi",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Japanese": "ja",
    "Chinese (Simplified)": "zh-cn",
    "Arabic": "ar",
    "Portuguese": "pt",
    "Russian": "ru",
    "Korean": "ko",
    "Italian": "it",
    "Turkish": "tr",
}

# ── Translate ──────────────────────────────────────────────────────────────────
def translate_text():
    text = input_text.get("1.0", END).strip()
    custom = lang_entry.get().strip()

    # Determine target language code
    if custom:
        target_lang = custom.lower()
    else:
        selected_name = lang_var.get()
        target_lang = LANGUAGES.get(selected_name, "hi")

    if not text:
        set_output("Please enter some text to translate.")
        return

    try:
        translated = translator.translate(text, dest=target_lang)
        detected = translated.src.upper()
        set_output(translated.text)
        status_var.set(f"Detected language: {detected}  |  Translated to: {target_lang.upper()}")
    except Exception:
        set_output("Error: Invalid language code or connection issue. Please try again.")
        status_var.set("")

# ── Clear ──────────────────────────────────────────────────────────────────────
def clear_text():
    input_text.delete("1.0", END)
    output_text.delete("1.0", END)
    lang_entry.delete(0, END)
    lang_var.set("Hindi")
    status_var.set("")
    char_var.set("0 chars")

# ── Copy output ────────────────────────────────────────────────────────────────
def copy_text():
    content = output_text.get("1.0", END).strip()
    if content:
        root.clipboard_clear()
        root.clipboard_append(content)
        status_var.set("Output copied to clipboard!")

# ── Helpers ────────────────────────────────────────────────────────────────────
def set_output(text):
    output_text.delete("1.0", END)
    output_text.insert(END, text)

def update_char_count(event=None):
    count = len(input_text.get("1.0", END).strip())
    char_var.set(f"{count} chars")

# ── Window ─────────────────────────────────────────────────────────────────────
root = Tk()
root.title("Language Translator")
root.geometry("560x560")
root.resizable(False, False)
root.configure(bg="#F7F6F2")

FONT_TITLE = ("Arial", 16, "bold")
FONT_LABEL = ("Arial", 11, "bold")
FONT_TEXT  = ("Arial", 12)
FONT_SMALL = ("Arial", 9)
BG         = "#F7F6F2"
ACCENT     = "#534AB7"
BTN_FG     = "#FFFFFF"

# Title
Label(root, text="Language Translator", font=FONT_TITLE,
      bg=BG, fg=ACCENT).pack(pady=(16, 4))
Label(root, text="Powered by googletrans", font=FONT_SMALL,
      bg=BG, fg="#888").pack()

frame = Frame(root, bg=BG, padx=20, pady=10)
frame.pack(fill=BOTH, expand=True)

# Input section
Label(frame, text="Enter Text:", font=FONT_LABEL, bg=BG).grid(
    row=0, column=0, sticky=W, pady=(8, 2))
char_var = StringVar(value="0 chars")
Label(frame, textvariable=char_var, font=FONT_SMALL, bg=BG,
      fg="#999").grid(row=0, column=1, sticky=E)

input_text = Text(frame, height=6, width=58, font=FONT_TEXT,
                  relief=SOLID, bd=1, wrap=WORD,
                  highlightthickness=1, highlightcolor=ACCENT)
input_text.grid(row=1, column=0, columnspan=2, pady=(0, 10))
input_text.bind("<KeyRelease>", update_char_count)

# Language selector row
lang_frame = Frame(frame, bg=BG)
lang_frame.grid(row=2, column=0, columnspan=2, sticky=W+E, pady=(0, 8))

Label(lang_frame, text="Target Language:", font=FONT_LABEL, bg=BG).pack(side=LEFT)

lang_var = StringVar(value="Hindi")
dropdown = ttk.Combobox(lang_frame, textvariable=lang_var,
                        values=list(LANGUAGES.keys()),
                        state="readonly", width=22, font=FONT_TEXT)
dropdown.pack(side=LEFT, padx=(8, 16))

Label(lang_frame, text="or code:", font=FONT_SMALL, bg=BG,
      fg="#666").pack(side=LEFT)
lang_entry = Entry(lang_frame, width=8, font=FONT_TEXT,
                   relief=SOLID, bd=1)
lang_entry.pack(side=LEFT, padx=(4, 0))

# Buttons
btn_frame = Frame(frame, bg=BG)
btn_frame.grid(row=3, column=0, columnspan=2, pady=(4, 8))

Button(btn_frame, text="Translate", command=translate_text,
       bg=ACCENT, fg=BTN_FG, font=("Arial", 11, "bold"),
       relief=FLAT, padx=20, pady=6, cursor="hand2").pack(side=LEFT, padx=6)

Button(btn_frame, text="Clear", command=clear_text,
       bg="#D85A30", fg=BTN_FG, font=("Arial", 11),
       relief=FLAT, padx=20, pady=6, cursor="hand2").pack(side=LEFT, padx=6)

Button(btn_frame, text="Copy Output", command=copy_text,
       bg="#1D9E75", fg=BTN_FG, font=("Arial", 11),
       relief=FLAT, padx=20, pady=6, cursor="hand2").pack(side=LEFT, padx=6)

# Output section
Label(frame, text="Translated Text:", font=FONT_LABEL, bg=BG).grid(
    row=4, column=0, sticky=W, pady=(0, 2))

output_text = Text(frame, height=6, width=58, font=FONT_TEXT,
                   relief=SOLID, bd=1, wrap=WORD, state=NORMAL,
                   bg="#EEEDFE", highlightthickness=0)
output_text.grid(row=5, column=0, columnspan=2, pady=(0, 8))

# Status bar
status_var = StringVar(value="")
Label(frame, textvariable=status_var, font=FONT_SMALL, bg=BG,
      fg="#534AB7").grid(row=6, column=0, columnspan=2)

# Keyboard shortcut: Ctrl+Enter to translate
root.bind("<Control-Return>", lambda e: translate_text())

root.mainloop()
