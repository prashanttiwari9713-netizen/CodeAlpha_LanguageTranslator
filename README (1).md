# Language Translation Tool

A simple desktop GUI application that translates text into multiple languages using Python, `googletrans`, and `tkinter`.

Built as part of the **CodeAlpha Internship** — Task: Language Translation Tool.

---

## Features

- Translate text into 12+ languages via a dropdown selector
- Enter any custom ISO language code (e.g. `it`, `nl`, `sw`)
- Auto-detects the source language
- Copy translated output to clipboard with one click
- Clear all fields instantly
- Keyboard shortcut: **Ctrl + Enter** to translate
- Clean, color-coded GUI with status messages

---

## Technologies Used

| Tool | Purpose |
|------|---------|
| Python 3.x | Core programming language |
| `googletrans 4.0.0-rc1` | Free Google Translate API wrapper |
| `tkinter` | Built-in Python GUI framework |

---

## Project Structure

```
CodeAlpha_LanguageTranslator/
├── app.py           # Full GUI application
├── translator.py    # Basic terminal-based translation script
└── README.md        # This file
```

---

## Setup & Installation

### Step 1 — Install Python
Download Python 3.x from [python.org](https://www.python.org/downloads/) if not already installed.

### Step 2 — Install the required library
```bash
pip install googletrans==4.0.0-rc1
```

> **Note:** Use exactly version `4.0.0-rc1`. Newer versions may have compatibility issues.

### Step 3 — Run the basic script (optional)
```bash
python translator.py
```

### Step 4 — Run the full GUI app
```bash
python app.py
```

---

## How to Use

1. Type or paste your text in the **Enter Text** box.
2. Select a target language from the **dropdown**, or type a language code manually (e.g. `fr`, `de`, `ja`).
3. Click **Translate** (or press **Ctrl + Enter**).
4. The translated text appears in the purple output box.
5. Use **Copy Output** to copy the result, or **Clear** to reset.

---

## Supported Language Codes

| Language | Code | Language | Code |
|----------|------|----------|------|
| Hindi | `hi` | Arabic | `ar` |
| French | `fr` | Portuguese | `pt` |
| Spanish | `es` | Russian | `ru` |
| German | `de` | Korean | `ko` |
| Japanese | `ja` | Italian | `it` |
| Chinese (Simplified) | `zh-cn` | Turkish | `tr` |

Any valid [Google Translate language code](https://cloud.google.com/translate/docs/languages) is accepted.

---

## Error Handling

| Scenario | Behaviour |
|----------|-----------|
| Empty input | Shows a prompt message |
| Invalid language code | Shows an error message |
| No internet connection | Shows a connection error message |

---

## Author

**Your Name**
CodeAlpha Internship — Python Programming Track

---

## License

This project is open-source and free to use for educational purposes.
