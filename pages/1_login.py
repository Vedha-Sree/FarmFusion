import streamlit as st
import base64
import os
# Since utils.py is in root, we add it to the path for importing
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from utils import get_base64_of_bin_file

# 1. Page Config (Hiding sidebar for clean login)
st.set_page_config(
    page_title="Farm Fusion - Secure Login",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# 2. Apply Login Page Background (Background_Image.png design)
# Uses Background_Image.png as the login page background.
login_bg_filename = 'assets/Background_Image.png'

if os.path.exists(login_bg_filename):
    bin_str = get_base64_of_bin_file(login_bg_filename)
    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url("data:image/png;base64,{bin_str}");
            background-size: cover;
            background-position: center;
        }}
        /* Hiding standard Streamlit header/footer for clean design */
        header, footer {{
            visibility: hidden;
        }}
        
        /* Transparent text input styling for overlays */
        .transparent-input input {{
            background-color: transparent;
            border: none;
            color: #3E2723; /* Dark brown text */
            font-size: 1.1em;
            padding: 10px 15px;
        }}
        .transparent-input input:focus {{
            border: none;
            box-shadow: none;
        }}
        
        /* Dark Brown Button Styling (mapping to standard app color) */
        div.stButton > button:first-child {{
            background-color: #5D4037; /* Dark brown theme */
            color: white;
            border-radius: 5px;
            width: 100%;
            height: 3.2em;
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
    st.error(f"Critical Asset Missing: '{login_bg_filename}' (your login design) must be in the project root.")
    st.stop()


# 3. Widget Overlays (Mental Math Required)
# Aligning transparent input fields over precisely the white boxes in your login asset.

col1, col2, col3 = st.columns([1.1, 2, 0.9]) # Center column (2.0) is the overlay area

with col2:
    # 4. AddingPrecisely enough vertical space to push widgets down to align with boxes.
    st.markdown("<br><br><br><br><br><br><br><br><br><br><br><br><br>", unsafe_allow_html=True)
    
    # Empty labels, placeholders used for minimal aesthetic
    st.markdown('<div class="transparent-input">', unsafe_allow_html=True)
    user_id = st.text_input(" ", placeholder="e.g., FARMER_123", key="user_id_input", label_visibility="collapsed")
    st.markdown("<br>", unsafe_allow_html=True) # Space
    password = st.text_input(" ", type="password", placeholder="••••••••", key="pw_input", label_visibility="collapsed")
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("<br><br>", unsafe_allow_html=True) # Space before Login button
    if st.button("Login"):
        # YOUR LOGIN LOGIC
        if user_id == "FARMER_123" and password == "hackathon2024":
            st.success("Welcome, Farmer!")
            st.switch_page("pages/2_Weather_&_Calender.py")
        else:
            st.error("Invalid Credentials. Please try again.")
            
    # Logic for guest mode if needed, as specified in design
    st.markdown("<br><br><br><br><br><br><br><br><br>", unsafe_allow_html=True)
    if st.button("Continue as Guest", key="guest_btn"):
        st.session_state['mode'] = 'Guest' # Storing guest mode state
        st.switch_page("pages/2_Weather_&_Calender.py")
