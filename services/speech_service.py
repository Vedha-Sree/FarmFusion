import speech_recognition as sr
from gtts import gTTS
import time
import os
import hashlib


# =========================================
# 🎤 Speech to Text
# =========================================
def speech_to_text(language_code="en-IN"):
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("\n🎤 Microphone ready...")
        time.sleep(1)

        recognizer.adjust_for_ambient_noise(source, duration=1)

        print("🔴 Recording started. Speak now...")
        print("⏳ (Stop speaking to end recording automatically)\n")

        try:
            audio = recognizer.listen(
                source,
                timeout=8,
                phrase_time_limit=15
            )
        except sr.WaitTimeoutError:
            print("⚠ No speech detected.")
            return None

        print("🟢 Recording stopped.")
        print("🔄 Processing speech...\n")

    try:
        text = recognizer.recognize_google(audio, language=language_code)
        print(f"✅ Recognized Text: {text}")
        return text

    except sr.UnknownValueError:
        print("❌ Could not understand the audio.")
        return None

    except sr.RequestError:
        print("❌ Speech recognition service error.")
        return None


# =========================================
# 🔊 Text to Speech (Stable + Chunked)
# =========================================

def split_text(text, max_length=400):
    """
    Split long text into safe chunks for gTTS.
    """
    words = text.split()
    chunks = []
    current = ""

    for word in words:
        if len(current) + len(word) < max_length:
            current += " " + word
        else:
            chunks.append(current.strip())
            current = word

    if current:
        chunks.append(current.strip())

    return chunks


def text_to_speech(text, language_code="en"):
    """
    Generate speech safely.
    Handles:
    - Long Telugu text
    - Empty file issue
    - Rate limits
    - Reuse of existing file
    """

    try:
        if not text.strip():
            return None

        # Create unique filename
        text_hash = hashlib.md5(text.encode("utf-8")).hexdigest()
        filename = f"tts_{text_hash}.mp3"

        # Reuse valid file
        if os.path.exists(filename) and os.path.getsize(filename) > 2000:
            return filename

        print("🔊 Generating speech response...")

        # Remove broken file if exists
        if os.path.exists(filename):
            os.remove(filename)

        chunks = split_text(text)

        for chunk in chunks:
            tts = gTTS(text=chunk, lang=language_code)

            temp_file = "temp_chunk.mp3"
            tts.save(temp_file)

            # Validate chunk
            if os.path.getsize(temp_file) < 1000:
                print("⚠ Empty chunk detected.")
                os.remove(temp_file)
                return None

            # Append to final file
            with open(filename, "ab") as final:
                with open(temp_file, "rb") as temp:
                    final.write(temp.read())

            os.remove(temp_file)
            time.sleep(0.5)  # avoid rate limit

        # Final validation
        if os.path.getsize(filename) < 2000:
            print("❌ Final TTS file invalid.")
            return None

        return filename

    except Exception as e:
        print("TTS Error:", e)
        return None