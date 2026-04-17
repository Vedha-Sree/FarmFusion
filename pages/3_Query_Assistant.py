import streamlit as st
# Importing helpers from root utils.py
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from utils import apply_global_application_styles, add_application_logo_to_sidebar

# 1. Page Config
st.set_page_config(
    page_title="Krish Sahaay - AI Query Assistant",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Apply Global Styles (app background)
apply_global_application_styles()

# 3. Add Logo to Sidebar (uses Logo_Image.png)
add_application_logo_to_sidebar()


# 4. Main Container (Targeted CSS gives frosting look)
# Mimicking the large, semi-transparent white box from design.
with st.container(border=True):
    # Match title from design
    st.markdown("## 🔍 AGRI-QUERY ASSISTANT")
    st.markdown("<br>", unsafe_allow_html=True)
    
    # -------------------------------
    # USER CONTROLS (from app.py)
    # -------------------------------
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
        "Select Language",
        list(language_map.keys())
    )

    user_language = language_map[selected_language]

    input_mode = st.radio(
        "Input Mode",
        ["Text", "Speech"],
        horizontal=True
    )

    enable_speech = st.checkbox("🔊 Enable Voice Response")
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Matching the two-column structure from design: 'Enter Query' vs 'System Response'
    col1, col2 = st.columns([1.2, 1]) # Center weights for precision
    
    with col1:
        st.markdown("#### Enter Query")
        
        # Mapping to 'Describe Your Issue' text description from design
        st.write("**Describe Your Issue**")
        # Replicating the large text area
        user_query = None
        if input_mode == "Text":
            user_query = st.text_area(" ", placeholder="e.g., Pest infestation on wheat leaves", height=180, label_visibility="collapsed")
        else:
            st.info("🎤 Click 'Submit Query' to start voice input")
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Mapping to 'Upload Media' area
        st.markdown("#### Upload Media (Optional)")
        # Mapping to standard browser file uploader from design
        uploaded_file = st.file_uploader("Browse File", label_visibility="collapsed")
        
        # Space before Submit button
        st.markdown("<br><br>", unsafe_allow_html=True)
        
        # Submit Query Button - Styled Brown via overrides
        st.markdown("""
            <style>
            div.stButton > button#submit_query_btn {
                background-color: #5D4037; /* Dark brown theme color */
                color: white;
                border-radius: 5px;
                width: 100%;
                height: 3em;
                font-weight: bold;
            }
            div.stButton > button#submit_query_btn:hover {
                background-color: #4E342E;
            }
            </style>
        """, unsafe_allow_html=True)
        
        # This button uses custom CSS identified by key="submit_query_btn"
        if st.button("Submit Query", key="submit_query_btn"):
            if user_query or input_mode == "Speech":
                # Check mode (assume user vs guest state from login)
                mode = st.session_state.get('mode', 'User') # Default to user
                
                if mode == 'Guest':
                    st.warning("Query processing is limited in Guest Mode. Local AI analysis only.")
                
                with st.spinner("Processing query..."):
                    # Lazy import (CRITICAL)
                    from services.query_engine import process_query

                    if input_mode == "Speech":
                        result = process_query(
                            input_mode="speech",
                            user_language=user_language,
                            speak_response=enable_speech
                        )
                    else:
                        result = process_query(
                            user_query=user_query,
                            input_mode="text",
                            user_language=user_language,
                            speak_response=enable_speech
                        )
                
                # Store results in session state for display
                st.session_state['query_result'] = result
                st.session_state['last_query'] = user_query if user_query else "Voice Input"
                
            else:
                st.warning("Please describe your issue first.")

    with col2:
        st.markdown("#### System Response")
        st.markdown("<br>", unsafe_allow_html=True)
        
        # 6. Checking if a query has been submitted (waiting for session state)
        if 'query_result' in st.session_state:
            
            result = st.session_state['query_result']
            
            # Display Retrieved Knowledge
            st.markdown("**📚 Retrieved Knowledge**")
            if result.get("offline"):
                for item in result["offline"]:
                    st.markdown(f"**Crop:** {item.get('crop', 'N/A')}")
                    st.markdown(f"**State:** {item.get('state', 'N/A')}")
                    st.markdown(f"**Answer:** {item.get('answer', '')}")
                    st.divider()
            else:
                st.warning("No relevant knowledge found.")
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            # Display AI Response
            st.markdown("**🤖 AI Response**")
            st.success(result.get("online", "No response available"))
                
        else:
            # 7. Static Placeholder Boxes (Mimicking designed response boxes when empty)
            # Replicating the response boxes using HTML/CSS
            st.markdown("""
                <div style="background-color: rgba(255, 255, 255, 0.5); border: 1px solid #D7CCC8; border-radius: 5px; padding: 20px; text-align: center;">
                    <p style="font-weight: bold; color: #3E2723;">System Response Waiting</p>
                    <p style="color: #4E342E;">Responses from Krish Sahaay AI and IBM Granite will appear here after submission.</p>
                </div>
                """, unsafe_allow_html=True)
