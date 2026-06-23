import tkinter as tk
from tkinter import ttk, messagebox
from googletrans import Translator
from gtts import gTTS
import pygame
import os
import threading
import tempfile

LANGUAGES = {
    "English":    "en",
    "Hindi":      "hi",
    "Spanish":    "es",
    "French":     "fr",
    "German":     "de",
    "Italian":    "it",
    "Portuguese": "pt",
    "Russian":    "ru",
    "Japanese":   "ja",
    "Chinese":    "zh-cn",
    "Arabic":     "ar",
    "Korean":     "ko",
    "Dutch":      "nl",
    "Turkish":    "tr",
    "Swedish":    "sv",
}

translator = Translator()

def translate_text(input_text, source_lang, target_lang):
    result = translator.translate(
        input_text,
        src=source_lang,
        dest=target_lang
    )
    return result.text

def speak_text(text, lang_code):
    try:
        tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
        tmp.close()

        tts = gTTS(text=text, lang=lang_code)
        tts.save(tmp.name)

        pygame.mixer.init()
        pygame.mixer.music.load(tmp.name)
        pygame.mixer.music.play()

        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)

        pygame.mixer.music.unload()
        os.remove(tmp.name)

    except Exception as e:
        messagebox.showerror("TTS Error", str(e))

def on_translate():

    input_text = input_box.get("1.0", tk.END).strip()

    if not input_text:
        messagebox.showwarning("Warning", "Enter some text")
        return

    source_language = from_lang_var.get()
    target_language = to_lang_var.get()

    source_code = LANGUAGES[source_language]
    target_code = LANGUAGES[target_language]

    try:
        translated = translate_text(
            input_text,
            source_code,
            target_code
        )

        output_box.config(state=tk.NORMAL)
        output_box.delete("1.0", tk.END)
        output_box.insert(tk.END, translated)
        output_box.config(state=tk.DISABLED)

        threading.Thread(
            target=speak_text,
            args=(translated, target_code),
            daemon=True
        ).start()

    except Exception as e:
        messagebox.showerror("Error", str(e))

# ---------------- GUI ----------------

app = tk.Tk()
app.title("AI Language Translator")
app.geometry("700x500")
app.configure(bg="#1e1e2e")

FONT = ("Segoe UI", 11)

# INPUT

tk.Label(
    app,
    text="Enter Text",
    bg="#1e1e2e",
    fg="white",
    font=FONT
).pack(pady=10)

input_box = tk.Text(app, height=6, width=70)
input_box.pack()

# LANGUAGE FRAME

lang_frame = tk.Frame(app, bg="#1e1e2e")
lang_frame.pack(pady=15)

# FROM LANGUAGE

tk.Label(
    lang_frame,
    text="From",
    bg="#1e1e2e",
    fg="white",
    font=FONT
).grid(row=0, column=0, padx=10)

from_lang_var = tk.StringVar(value="English")

from_dropdown = ttk.Combobox(
    lang_frame,
    textvariable=from_lang_var,
    values=list(LANGUAGES.keys()),
    state="readonly",
    width=15
)
from_dropdown.grid(row=0, column=1)

# TO LANGUAGE

tk.Label(
    lang_frame,
    text="To",
    bg="#1e1e2e",
    fg="white",
    font=FONT
).grid(row=0, column=2, padx=10)

to_lang_var = tk.StringVar(value="Hindi")

to_dropdown = ttk.Combobox(
    lang_frame,
    textvariable=to_lang_var,
    values=list(LANGUAGES.keys()),
    state="readonly",
    width=15
)
to_dropdown.grid(row=0, column=3)

# BUTTON

translate_btn = tk.Button(
    app,
    text="Translate & Speak",
    command=on_translate,
    bg="#7c6af7",
    fg="white",
    font=("Segoe UI", 11, "bold")
)
translate_btn.pack(pady=10)

# OUTPUT

tk.Label(
    app,
    text="Translated Text",
    bg="#1e1e2e",
    fg="white",
    font=FONT
).pack()

output_box = tk.Text(
    app,
    height=6,
    width=70,
    state=tk.DISABLED
)
output_box.pack(pady=10)

app.mainloop()