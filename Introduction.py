import streamlit as st
import base64
import os
import time
# Importing helpers from utils.py (in the same root folder)
from utils import apply_global_application_styles, add_application_logo_to_sidebar, get_base64_of_bin_file

# 1. Page Config
st.set_page_config(
    page_title="Farm Fusion - Krish Sahaay",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Check if this is first load (for splash screen)
if 'splash_shown' not in st.session_state:
    st.session_state['splash_shown'] = False

# --- SPLASH SCREEN: Show logo for 3 seconds then redirect ---
if not st.session_state['splash_shown']:
    logo_filename = 'assets/Logo_Image.png'
    
    if os.path.exists(logo_filename):
        # Read and display logo
        with open(logo_filename, 'rb') as f:
            logo_data = f.read()
        logo_base64 = base64.b64encode(logo_data).decode()
        
        # Display centered logo
        st.markdown(
            f"""
            <style>
            .stApp {{
                background-color: #F5F5F5;
            }}
            .splash-logo {{
                display: flex;
                justify-content: center;
                align-items: center;
                height: 100vh;
            }}
            .splash-logo img {{
                width: 300px;
                animation: pulse 1s infinite;
            }}
            @keyframes pulse {{
                0% {{ transform: scale(1); }}
                50% {{ transform: scale(1.05); }}
                100% {{ transform: scale(1); }}
            }}
            </style>
            <div class="splash-logo">
                <img src="data:image/png;base64,{logo_base64}" />
            </div>
            <script>
                setTimeout(function() {{
                    window.location.href = "?page=pages/1_Login.py";
                }}, 3000);
            </script>
            """,
            unsafe_allow_html=True
        )
        
        # Mark splash as shown and rerun after 3 seconds
        st.session_state['splash_shown'] = True
        time.sleep(3)
        st.rerun()
    else:
        # If logo not found, proceed to main content
        st.session_state['splash_shown'] = True

# --- MAIN CONTENT: Show after splash screen ---
# 2. Add Logo to Sidebar (uses Logo_Image.png as defined in utils)
add_application_logo_to_sidebar()


# --- UNIQUE STYLING FOR THE AESTHETIC WELCOME (PAGE 1) ---
# For this high-impact landing page, we use YOUR safely named logo (Logo_Image.png) as backdrop.
page1_bg_filename = 'assets/Logo_Image.png'

if os.path.exists(page1_bg_filename):
    bin_str = get_base64_of_bin_file(page1_bg_filename)
    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url("data:image/png;base64,{bin_str}");
            background-size: cover;
            background-position: center;
        }}
        
        /* General App Styles (copied from global to ensure consistency on this unique page) */
        h1, h2, h3, h4, .stWidgetLabel {{
            color: #3E2723; /* Dark brown */
            font-family: sans-serif;
        }}
        p, .stChatMessage {{
            color: #4E342E; /* Lighter brown */
        }}
        
        /* Center Column Card-like Layout for Welcome Message */
        .welcome-card {{
            background-color: rgba(255, 255, 255, 0.8); /* Semi-transparent white */
            border: 1px solid #D7CCC8;
            border-radius: 15px;
            padding: 40px;
            box-shadow: 0 10px 15px rgba(0,0,0,0.1);
            text-align: center;
            margin-top: 10em; /* Pushing card down to align with design elements */
        }}
        
        /* Standard Brown Button Styling */
        div.stButton > button:first-child {{
            background-color: #5D4037; /* Dark brown theme */
            color: white;
            border-radius: 5px;
            width: 100%;
            height: 3.2em;
            font-size: 1.1em;
            font-weight: bold;
        }}
        div.stButton > button:first-child:hover {{
            background-color: #4E342E;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )
else:
    st.error(f"Critical Error: Asset '{page1_bg_filename}' is missing from your project root. app.py cannot continue.")
    st.stop()
    

# 3. Main Page Content (Professional Hackathon Message)
# Placing the welcome message in a centered card overlay.
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    with st.container():
        st.markdown('<div class="welcome-card">', unsafe_allow_html=True)
        # Using headers that match the sans-serif styling in utils
        st.subheader("Your AI-Driven Farming Companion")
        st.write("""
        Welcome to **Krish Sahaay**, an initiative under the **Farm Fusion** hackathon theme. 
        We are dedicated to providing farmers with a professional, data-driven platform 
        to optimize their practices and make informed decisions.
        
        Our solution combines advanced analytics with intuitive design, offering tools 
        for seasonal planning, real-time weather intelligence, and an intelligent AI 
        Query Assistant.
        """)
        
        st.markdown("<br>", unsafe_allow_html=True)
        # Streamlit button, which will receive our custom styling
        if st.button("Explore the Fields", width='stretch'):
            # Triggers navigation to Page 2
            st.switch_page("pages/1_Login.py")
            
        st.markdown('</div>', unsafe_allow_html=True)
