import streamlit as st
from PIL import Image
import random

# Page config
st.set_page_config(page_title="Brain Tumor Detection", layout="centered")

# Title and instructions
st.title("🧠 Brain Tumor Detection Web App")
st.markdown("""
Upload an MRI image of the brain, and this app will predict whether a brain tumor is present.
> ⚠️ *Note: This is a demo app with simulated predictions.*
""")

# Upload image
uploaded_file = st.file_uploader("📤 Upload MRI Scan", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    # Display image
    image = Image.open(uploaded_file)
    st.image(image, caption="🖼 Uploaded MRI Image", use_column_width=True)
    
    st.markdown("### 🔍 Detecting...")
    
    # Simulated prediction (replace with real model later)
    prediction = random.choice(["Tumor Detected", "No Tumor Detected"])
    
    # Show result
    if prediction == "Tumor Detected":
        st.error("⚠️ Prediction: Brain Tumor Detected")
    else:
        st.success("✅ Prediction: No Tumor Detected")
