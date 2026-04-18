from googletrans import Translator

translator = Translator()

text = input("Enter text: ")
dest_lang = input("Enter target language code (e.g. hi, fr, es): ").strip()

translated = translator.translate(text, dest=dest_lang)
print("Translated text:", translated.text)
