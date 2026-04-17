import streamlit as st
import base64
import os

# --- Helper Function: Image Encoding for CSS ---
def get_base64_of_bin_file(bin_file):
    """
    Safely encodes an image into a base64 string for CSS, checking for existence.
    """
    if not os.path.exists(bin_file):
        st.error(f"Critical Error: Asset '{bin_file}' is missing from your project root.")
        st.stop() # Stop app if key asset is missing
        
    with open(bin_file, 'rb') as f:
        data = f.read()
    return base64.b64encode(data).decode()


# --- Main Application Logo (Sidebar) ---
def add_application_logo_to_sidebar():
    """
    Adds your chosen logo (Logo_Image.png) to the Streamlit sidebar.
    Uses YOUR EXACT FILENAME in root.
    """
    # Using YOUR safely named logo file from assets folder
    logo_filename = 'assets/Logo_Image.png' 
    
    if os.path.exists(logo_filename):
        st.sidebar.image(logo_filename, width='stretch')
        st.sidebar.markdown("<br>", unsafe_allow_html=True) # Space
    else:
        st.sidebar.warning(f"Logo Missing: '{logo_filename}' not found.")


# --- Global Application Styling (Global Backdrop) ---
def apply_global_application_styles():
    """
    Applies global styles and the GLOBAL field backdrop (using *your* field backdrop).
    """
    # Assumes 'Background_Image.png' is the global field backdrop for Dashboard/Weather/Query.
    global_bg_filename = 'assets/Background_Image.png'
    
    if os.path.exists(global_bg_filename):
        bin_str = get_base64_of_bin_file(global_bg_filename)
        st.markdown(
            f"""
            <style>
            .stApp {{
                background-image: url("data:image/png;base64,{bin_str}");
                background-size: cover;
                background-position: center;
                background-attachment: fixed;
            }}
            
            /* --- Application Text Styles --- */
            h1, h2, h3, h4, .stWidgetLabel {{
                color: #3E2723; /* Dark brown for headers */
                font-family: sans-serif;
            }}
            p, .stChatMessage {{
                color: #4E342E; /* Lighter brown for body text */
            }}
            
            /* --- Sidebar Styling --- */
            [data-testid="stSidebar"] {{
                background-color: #EFEBE9; /* Light taupe */
                border-right: 1px solid #D7CCC8;
            }}
            [data-testid="stSidebarNav"] {{
                background-color: #EFEBE9;
            }}
            
            /* --- Container/Box Styling (image_12.png frosted glass feel) --- */
            /* This targets any st.container with border=True */
            div.stContainer.border {{
                background-color: rgba(255, 255, 255, 0.7); /* Semi-transparent white */
                border: 1px solid #D7CCC8;
                border-radius: 10px;
                padding: 20px;
                box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            }}
            
            /* --- General Widget Overrides --- */
            /* Text input and selectbox borders */
            .stTextInput input, .stSelectbox [data-baseweb="select"] {{
                border-color: #D7CCC8;
            }}
            </style>
            """,
            unsafe_allow_html=True
        )
    else:
        st.warning(f"Warning: Global background not found. Applying fallback color.")
        # Fallback background
        st.markdown("""<style>.stApp { background-color: #F7F5F4; }</style>""", unsafe_allow_html=True)