from vector_store.search import search_top_k
from models.granite_llm import call_granite
from services.weather_service import get_weather


def process_query(
    user_query=None,
    input_mode="text",
    user_language="en",
    speak_response=False
):
    """
    Multilingual + Voice + Weather + RAG pipeline
    """

    # =========================
    # STEP 1: Get User Input
    # =========================
    if input_mode == "speech":
        from services.speech_service import speech_to_text
        user_query = speech_to_text(language_code=f"{user_language}-IN")

        if not user_query:
            return {
                "offline": [],
                "online": "Could not recognize speech."
            }

    if not user_query:
        return {
            "offline": [],
            "online": "No query provided."
        }

    # =========================
    # BASIC SAFETY FILTER
    # =========================
    blocked_keywords = ["kill", "hurt", "beat", "harm"]
    if any(word in user_query.lower() for word in blocked_keywords):
        return {
            "offline": [],
            "online": "This assistant is designed for agricultural guidance only."
        }

    # =========================
    # STEP 2: Translate to English
    # =========================
    if user_language != "en":
        from services.translation_service import translate_to_english
        english_query = translate_to_english(user_query, user_language)
    else:
        english_query = user_query

    english_query_lower = english_query.lower()

    # =========================
    # WEATHER INTENT DETECTION
    # =========================
    weather_keywords = [
        "weather", "temperature", "rain",
        "humidity", "forecast", "climate"
    ]

    if any(word in english_query_lower for word in weather_keywords):

        # Extract city after translation
        city = None
        words = english_query.split()

        for i, word in enumerate(words):
            if word.lower() in ["in", "at"]:
                if i + 1 < len(words):
                    city = words[i + 1]
                    break

        # Default fallback
        if not city:
            city = "Hyderabad"

        weather_data = get_weather(city)

        if "error" in weather_data:
            return {
                "offline": [],
                "online": weather_data["error"]
            }

        # Build response in English
        weather_response_en = (
            f"Current weather in {weather_data['city']}:\n\n"
            f"Temperature: {weather_data['temperature']}°C\n"
            f"Condition: {weather_data['description']}\n"
            f"Humidity: {weather_data['humidity']}%\n"
            f"Wind Speed: {weather_data['wind_speed']} m/s"
        )

        # Translate back to user language
        if user_language != "en":
            from services.translation_service import translate_from_english
            final_weather_response = translate_from_english(
                weather_response_en,
                user_language
            )
        else:
            final_weather_response = weather_response_en

        # Optional speech
        if speak_response:
            try:
                from services.speech_service import text_to_speech
                text_to_speech(final_weather_response, user_language)
            except Exception:
                pass

        return {
            "offline": [],
            "online": final_weather_response
        }

    # =========================
    # STEP 3: Retrieve from FAISS
    # =========================
    retrieved_results = search_top_k(english_query)

    if not retrieved_results:
        no_result_msg = "No relevant high-confidence answers found."

        if user_language != "en":
            from services.translation_service import translate_from_english
            no_result_msg = translate_from_english(
                no_result_msg,
                user_language
            )

        return {
            "offline": [],
            "online": no_result_msg
        }

    # =========================
    # STEP 4: Prepare Context
    # =========================
    context_list = []

    for item in retrieved_results:
        crop = item.get("crop", "Unknown")
        state = item.get("state", "Unknown")
        answer = item.get("answer", "")

        context_list.append(
            f"Crop: {crop}\nState: {state}\nAnswer: {answer}"
        )

    # =========================
    # STEP 5: Call LLM
    # =========================
    try:
        llm_response_en = call_granite(english_query, context_list)
    except Exception:
        return {
            "offline": retrieved_results,
            "online": "LLM service temporarily unavailable."
        }

    # =========================
    # STEP 6: Translate Back
    # =========================
    if user_language != "en":
        from services.translation_service import translate_from_english
        final_response = translate_from_english(
            llm_response_en,
            user_language
        )
    else:
        final_response = llm_response_en

    # =========================
    # STEP 7: Optional Speech
    # =========================
    if speak_response:
        try:
            from services.speech_service import text_to_speech
            text_to_speech(final_response, user_language)
        except Exception:
            pass

    return {
        "offline": retrieved_results,
        "online": final_response
    }