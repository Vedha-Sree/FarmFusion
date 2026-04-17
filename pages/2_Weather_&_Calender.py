import streamlit as st
import pandas as pd
# Importing helpers from root utils.py
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from utils import apply_global_application_styles, add_application_logo_to_sidebar

# 1. Page Config
st.set_page_config(
    page_title="Krish Sahaay - Weather & Calendar",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Apply Global Styles (global backdrop, app text colors)
apply_global_application_styles()

# 3. Add Logo to Sidebar (uses Logo_Image.png)
add_application_logo_to_sidebar()


# 4. Main Container (Targeted CSS from utils.py gives frosting look)
# This mimics the large, semi-transparent white box from the design.
with st.container(border=True):
    # Match title from design
    st.markdown("## 📅 SEASONAL CALENDAR & WEATHER INSIGHTS")
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Tabs for clean layout, mapping to design
    tab1, tab2 = st.tabs(["🌤️ Weather Intelligence", "🌱 Crop Calendar"])
    
    with tab1:
        st.markdown("### Today's Weather Intelligence")
        
        # Modeling st.metric widgets after the designed metrics
        col1, col2, col3 = st.columns(3)
        
        # --- PLACEHOLDER DATA: REPLACE THIS WITH YOUR API LOGIC ---
        # Put your linked API data here.
        current_temp = "28°C"
        wind_speed = "12 km/h NW"
        humidity = "65%"
        weather_description = "Partly cloudy, perfect for light field work."
        # --- END PLACEHOLDER ---

        col1.metric(label="Current Temp", value=current_temp, delta="Sunny")
        col2.metric(label="Wind Speed", value=wind_speed)
        col3.metric(label="Humidity", value=humidity)
        
        st.info(weather_description)
        
        # Match button from design
        if st.button("Refresh Weather"):
            # Put YOUR API REFRESH LOGIC HERE
            st.rerun() # Refresh app data

    with tab2:
        col_c1, col_c2 = st.columns([3, 1])
        with col_c1:
            st.markdown("### Crop Calendar")
        with col_c2:
            st.selectbox("Select Season", ["Rabi (Winter)", "Kharif (Monsoon)", "Zaid (Summer)"], label_visibility="collapsed")
            
        st.markdown("#### **Current Season: RABI (Winter)**")
        
        # Structure data to match the designed table
        calendar_data = {
            "Crop Type": ["🌾 Wheat", "🌻 Mustard", "🌻 Mustard", "🌾 Wheat", "🌻 Mustard"],
            "Soil Match": ["Alluvial", "Black Soil", "Black Soil", "Black Soil", "Black Soil"],
            "Planting Window": ["Nov-Dec", "Nov-Dec", "Nov-Dec", "Nov-Dec", "Nov-Dec"],
            "Status": ["Optimal", "Action Needed", "Action Needed", "Optimal", "Optimal"]
        }
        df = pd.DataFrame(calendar_data)
        
        # Displaying dataframe with modern UI
        st.dataframe(df, width='stretch', hide_index=True)
        
        # Match button from design
        st.button("View Full Report")
