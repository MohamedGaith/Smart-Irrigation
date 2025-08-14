import streamlit as st
import numpy as np
import joblib
import pandas as pd

# Load model
model = joblib.load("Farm_Irrigation_System.pkl")

# Set page configuration
st.set_page_config(page_title="Smart Sprinkler System", layout="wide")

# --- Custom CSS Styling ---
st.markdown("""
    <style>
    .main {
        background-color: #f9fbfd;
        font-family: 'Segoe UI';
    }
    h1 {
        color: #1a73e8;
        text-align: center;
    }
    .footer {
        text-align: center;
        font-size: 14px;
        color: gray;
        margin-top: 30px;
    }
    </style>
""", unsafe_allow_html=True)

# --- Sidebar ---
st.sidebar.image("https://cdn-icons-png.flaticon.com/512/427/427735.png", width=100)
st.sidebar.title("💧 Smart Irrigation System")
st.sidebar.markdown("""
Welcome to the Smart Sprinkler Controller built by **Rithikka A**.  
Use the sliders to simulate sensor readings (scaled 0 to 1) and predict the sprinkler status for 20 parcels.

💡 **Features:**
- Real-time predictions  
- Sensor summary chart  
- Sprinkler ON/OFF count  
""")

# --- Title & Instructions ---
st.markdown("<h1>🌿 Smart Sprinkler Control Panel</h1>", unsafe_allow_html=True)
st.subheader("Enter scaled sensor values (0.0 - 1.0):")

# --- Sliders for 20 Sensor Inputs ---
sensor_values = []
cols = st.columns(4)

for i in range(20):
    with cols[i % 4]:
        val = st.slider(f"Sensor {i+1}", min_value=0.0, max_value=1.0, value=0.5, step=0.01)
        sensor_values.append(val)

# --- Predict Button ---
if st.button("🚀 Predict Sprinkler Status"):
    input_array = np.array(sensor_values).reshape(1, -1)
    prediction = model.predict(input_array)[0]

    # ON/OFF counts
    on_count = sum(prediction)
    off_count = len(prediction) - on_count

    st.markdown("## 🔍 Sprinkler Prediction Result")
    result_cols = st.columns(4)
    for i, status in enumerate(prediction):
        with result_cols[i % 4]:
            if status == 1:
                st.success(f"Sprinkler {i+1}: ON ✅")
            else:
                st.error(f"Sprinkler {i+1}: OFF ❌")

    # Count display
    st.info(f"✅ {on_count} Sprinkler(s) ON | ❌ {off_count} Sprinkler(s) OFF")

    # Sensor Summary Chart
    st.markdown("### 📊 Sensor Values Summary")
    df = pd.DataFrame({
        "Sensor": [f"S{i+1}" for i in range(20)],
        "Value": sensor_values
    })
    st.bar_chart(df.set_index("Sensor"))

# --- Reset Button ---
if st.button("🔄 Reset All Sliders"):
    st.rerun()

# --- Footer ---
st.markdown("<div class='footer'>© 2025 SmartAgroTech | Built with ❤️ by Rithikka A using Streamlit</div>", unsafe_allow_html=True)
