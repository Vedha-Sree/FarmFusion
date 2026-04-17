from deep_translator import GoogleTranslator

def translate_to_english(text, source_lang):
    return GoogleTranslator(source=source_lang, target="en").translate(text)

def translate_from_english(text, target_lang):
    return GoogleTranslator(source="en", target=target_lang).translate(text)