import streamlit as st
import sys
from pathlib import Path

# -------------------------------
# Fix Python path
# -------------------------------
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

# -------------------------------
# PAGE CONFIG
# -------------------------------
st.set_page_config(
    page_title="Kisan AI Assistant",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ===============================
# CUSTOM CSS - Eye-Catching Design
# ===============================
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');
    
    /* Main Background */
    .stApp {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
        font-family: 'Poppins', sans-serif;
    }
    
    /* Title Styling */
    h1 {
        background: linear-gradient(90deg, #00d9ff, #00ff88, #00d9ff);
        background-size: 200% auto;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: shine 3s linear infinite;
        font-weight: 700 !important;
        text-align: center;
        font-size: 2.5rem !important;
        margin-bottom: 0.5rem !important;
    }
    
    @keyframes shine {
        to {
            background-position: 200% center;
        }
    }
    
    /* Subtitle */
    .subtitle {
        text-align: center;
        color: #a0a0a0;
        font-size: 1.1rem;
        margin-bottom: 2rem;
        letter-spacing: 2px;
    }
    
    /* Custom Cards */
    .custom-card {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        border-radius: 15px;
        padding: 20px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        margin-bottom: 1rem;
    }
    
    /* Input Labels */
    .stSelectbox label, .stRadio label, .stTextArea label, .stTextInput label {
        color: #00d9ff !important;
        font-weight: 500 !important;
    }
    
    /* Selectbox Styling */
    .stSelectbox > div > div {
        background: rgba(255, 255, 255, 0.1) !important;
        border-radius: 10px !important;
        border: 1px solid rgba(0, 217, 255, 0.3) !important;
    }
    
    /* Text Input */
    .stTextInput > div > div > div {
        background: rgba(255, 255, 255, 0.1) !important;
        border-radius: 10px !important;
        border: 1px solid rgba(0, 217, 255, 0.3) !important;
    }
    
    /* Text Area */
    .stTextArea > div > div > textarea {
        background: rgba(255, 255, 255, 0.1) !important;
        border-radius: 10px !important;
        border: 1px solid rgba(0, 217, 255, 0.3) !important;
        color: white !important;
    }
    
    /* Radio Buttons */
    .stRadio > div {
        background: rgba(255, 255, 255, 0.1);
        border-radius: 10px;
        padding: 10px;
    }
    
    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #00d9ff 0%, #00ff88 100%) !important;
        color: #1a1a2e !important;
        border: none !important;
        border-radius: 25px !important;
        padding: 12px 35px !important;
        font-weight: 600 !important;
        font-size: 1rem !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 15px rgba(0, 217, 255, 0.4) !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-3px) !important;
        box-shadow: 0 8px 25px rgba(0, 217, 255, 0.6) !important;
    }
    
    /* Checkbox */
    .stCheckbox > label {
        color: #00ff88 !important;
    }
    
    /* Sidebar */
    section[data-testid="stSidebar"] {
        background: rgba(0, 0, 0, 0.3) !important;
        backdrop-filter: blur(20px);
    }
    
    /* Sidebar Header */
    .sidebar-header {
        color: #00d9ff;
        font-size: 1.3rem;
        font-weight: 600;
        text-align: center;
        padding: 15px;
        border-bottom: 2px solid rgba(0, 217, 255, 0.3);
        margin-bottom: 20px;
    }
    
    /* Weather Card */
    .weather-card {
        background: linear-gradient(135deg, rgba(0, 217, 255, 0.2) 0%, rgba(0, 255, 136, 0.1) 100%);
        border-radius: 15px;
        padding: 20px;
        border: 1px solid rgba(0, 217, 255, 0.3);
    }
    
    /* Success/Info/Warning Messages */
    .stSuccess, .stWarning, .stInfo {
        border-radius: 10px !important;
        padding: 15px !important;
    }
    
    .stSuccess {
        background: rgba(0, 255, 136, 0.15) !important;
        border-left: 4px solid #00ff88 !important;
    }
    
    .stWarning {
        background: rgba(255, 165, 0, 0.15) !important;
        border-left: 4px solid #ffa500 !important;
    }
    
    .stInfo {
        background: rgba(0, 217, 255, 0.15) !important;
        border-left: 4px solid #00d9ff !important;
    }
    
    /* Subheaders */
    h2, h3 {
        color: #00d9ff !important;
        font-weight: 600 !important;
    }
    
    /* Divider */
    hr {
        border-color: rgba(0, 217, 255, 0.3) !important;
    }
    
    /* Animation for elements */
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .fade-in {
        animation: fadeInUp 0.6s ease-out;
    }
    
    /* Icon styling */
    .icon-large {
        font-size: 1.5rem;
        margin-right: 10px;
    }
    
    /* Loading animation */
    .loading-dots::after {
        content: '.';
        animation: dots 1.5s steps(5, end) infinite;
    }
    
    @keyframes dots {
        0%, 20% { content: '.'; }
        40% { content: '..'; }
        60%, 100% { content: '...'; }
    }
    
    /* Language badges */
    .lang-badge {
        display: inline-block;
        padding: 5px 15px;
        background: rgba(0, 217, 255, 0.2);
        border-radius: 20px;
        margin: 5px;
        font-size: 0.85rem;
        color: #00d9ff;
    }
    
    /* Feature cards */
    .feature-card {
        background: linear-gradient(135deg, rgba(255,255,255,0.1) 0%, rgba(255,255,255,0.05) 100%);
        border-radius: 15px;
        padding: 25px;
        text-align: center;
        border: 1px solid rgba(255,255,255,0.1);
        transition: all 0.3s ease;
    }
    
    .feature-card:hover {
        transform: translateY(-5px);
        border-color: rgba(0, 217, 255, 0.5);
        box-shadow: 0 10px 30px rgba(0, 217, 255, 0.2);
    }
    
    .feature-icon {
        font-size: 2.5rem;
        margin-bottom: 10px;
    }
    
    .feature-title {
        color: #00d9ff;
        font-weight: 600;
        margin-bottom: 5px;
    }
    
    .feature-desc {
        color: #a0a0a0;
        font-size: 0.9rem;
    }
    
    /* Results section */
    .result-section {
        background: rgba(255, 255, 255, 0.03);
        border-radius: 15px;
        padding: 20px;
        margin-top: 20px;
    }
    
    /* Speaker icon */
    .speaker-icon {
        font-size: 1.2rem;
    }
</style>
""", unsafe_allow_html=True)

# ===============================
# HERO SECTION
# ===============================
st.markdown("""
<div class="fade-in">
    <h1>🌾 Kisan Agricultural Assistant</h1>
    <p class="subtitle">🗣️ Multilingual &nbsp;•&nbsp; 🎙️ Voice Enabled &nbsp;•&nbsp; 🤖 AI Powered</p>
</div>
""", unsafe_allow_html=True)

# ===============================
# FEATURES SHOWCASE
# ===============================
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🌍</div>
        <div class="feature-title">Multilingual Support</div>
        <div class="feature-desc">7 Indian Languages</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🎙️</div>
        <div class="feature-title">Voice Input/Output</div>
        <div class="feature-desc">Speak & Listen</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🌤️</div>
        <div class="feature-title">Weather Updates</div>
        <div class="feature-desc">Real-time Info</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ===============================
# LANGUAGE + INPUT CONTROLS
# ===============================
st.markdown("### ⚙️ Configuration")

controls_col1, controls_col2 = st.columns([1, 1])

with controls_col1:
    language_map = {
        "English": "en",
        "Hindi": "hi",
        "Telugu": "te",
        "Tamil": "ta",
        "Kannada": "kn",
        "Marathi": "mr",
        "Bengali": "bn"
    }
    
    selected_language = st.selectbox(
        "🌐 Select Language",
        list(language_map.keys()),
        help="Choose your preferred language"
    )
    
    user_language = language_map[selected_language]

with controls_col2:
    input_mode = st.radio(
        "📝 Input Mode",
        ["Text", "Speech"],
        horizontal=True,
        help="Choose how to interact"
    )

# Voice toggle
enable_speech = st.checkbox("🔊 Enable Voice Response", help="Play audio response")

st.markdown("<hr>", unsafe_allow_html=True)

# ===============================
# WEATHER SIDEBAR
# ===============================
st.sidebar.markdown('<div class="sidebar-header">🌤 Weather Information</div>', unsafe_allow_html=True)

st.sidebar.markdown("""
<div class="weather-card">
    <p style="color: #a0a0a0; font-size: 0.9rem;">Get real-time weather updates for your region</p>
</div>
""", unsafe_allow_html=True)

city_input = st.sidebar.text_input("📍 Enter City", placeholder="e.g., Hyderabad")

if st.sidebar.button("🌡 Get Weather", use_container_width=True):

    from services.weather_service import get_weather
    from services.translation_service import translate_from_english
    from services.speech_service import text_to_speech

    if not city_input:
        st.sidebar.warning("⚠️ Please enter a city name.")
    else:
        weather_data = get_weather(city_input)

        if "error" in weather_data:
            st.sidebar.error(f"❌ {weather_data['error']}")
        else:

            labels = {
                "Temperature": "Temperature",
                "Condition": "Condition",
                "Humidity": "Humidity",
                "Wind Speed": "Wind Speed"
            }

            if user_language != "en":
                for key in labels:
                    labels[key] = translate_from_english(key, user_language)

            st.sidebar.markdown("---")
            st.sidebar.markdown(f"""
            <div class="weather-card">
                <h3 style="color: #00d9ff; text-align: center; margin-bottom: 15px;">📍 {weather_data['city']}</h3>
                <p style="font-size: 2rem; text-align: center; margin: 10px 0;">🌡 {weather_data['temperature']}°C</p>
                <p style="text-align: center; color: #a0a0a0;">{weather_data['description']}</p>
                <hr style="margin: 15px 0; opacity: 0.3;">
                <p>💧 {labels['Humidity']}: {weather_data['humidity']}%</p>
                <p>🌬 {labels['Wind Speed']}: {weather_data['wind_speed']} m/s</p>
            </div>
            """, unsafe_allow_html=True)

            if enable_speech:
                speech_block = f"""
                {weather_data['city']}.
                {labels['Temperature']} {weather_data['temperature']} degrees Celsius.
                {labels['Condition']} {weather_data['description']}.
                {labels['Humidity']} {weather_data['humidity']} percent.
                {labels['Wind Speed']} {weather_data['wind_speed']} meters per second.
                """

                audio_file = text_to_speech(speech_block, user_language)
                st.sidebar.audio(audio_file, format="audio/mp3")

# ===============================
# QUERY INPUT
# ===============================
st.markdown("### 💬 Ask Your Question")

user_query = None

if input_mode == "Text":
    user_query = st.text_area(
        "📝 Enter your agricultural query",
        height=150,
        placeholder="e.g., What are the best fertilizers for tomato farming?"
    )
else:
    st.info("🎙️ Click 'Ask AI' and speak your question - Voice recognition will activate")

# ===============================
# ASK AI BUTTON
# ===============================
st.markdown("<br>", unsafe_allow_html=True)

if st.button("🤖 Ask AI", use_container_width=True):

    with st.spinner("🔄 Processing your query... Please wait..."):

        from services.query_engine import process_query
        from services.speech_service import text_to_speech

        if input_mode == "Speech":
            result = process_query(
                input_mode="speech",
                user_language=user_language,
                speak_response=False
            )
        else:
            result = process_query(
                user_query=user_query,
                input_mode="text",
                user_language=user_language,
                speak_response=False
            )

    # Results
    st.markdown("---")
    st.markdown("### 📊 Results")
    
    results_col1, results_col2 = st.columns(2)
    
    with results_col1:
        st.markdown("#### 📚 Retrieved Knowledge")
        if result["offline"]:
            for item in result["offline"]:
                with st.container():
                    st.markdown(f"""
                    <div class="custom-card">
                        <p style="color: #00ff88; margin-bottom: 5px;"><strong>🌱 Crop:</strong> {item.get('crop', 'N/A')}</p>
                        <p style="color: #00d9ff; margin-bottom: 5px;"><strong>📍 State:</strong> {item.get('state', 'N/A')}</p>
                        <p style="color: #ffffff;">{item.get('answer', '')}</p>
                    </div>
                    """, unsafe_allow_html=True)
        else:
            st.warning("No relevant knowledge found in the database.")

    with results_col2:
        st.markdown("#### 🤖 AI Response")
        if result["online"]:
            st.success(result["online"])
            
            if enable_speech:
                audio_file = text_to_speech(result["online"], user_language)
                st.markdown("##### 🔊 Play Audio Response")
                st.audio(audio_file, format="audio/mp3")
        else:
            st.info("AI response not available.")

# ===============================
# FOOTER
# ===============================
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #a0a0a0; padding: 20px;">
    <p>🌾 Kisan Agricultural Assistant | Empowering Farmers with AI</p>
    <p style="font-size: 0.8rem;">Built with ❤️ using Streamlit & LLMs</p>
</div>
""", unsafe_allow_html=True)
