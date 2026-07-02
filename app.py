import streamlit as st
import pickle
import pandas as pd

# ---------------------------
# Page Configuration
# ---------------------------

st.set_page_config(
    page_title="Mobile Price Predictor",
    page_icon="📱",
    layout="centered"
)

# ---------------------------
# Load Model
# ---------------------------

with open("mobile_price_model.pkl", "rb") as file:
    model = pickle.load(file)

# ---------------------------
# CSS
# ---------------------------

st.markdown("""
<style>

.main{
background-color:#f5f7fa;
}

h1{
text-align:center;
color:#0B5ED7;
}

.stButton>button{
background-color:#0B5ED7;
color:white;
font-size:18px;
height:50px;
width:100%;
border-radius:10px;
}

.stButton>button:hover{
background-color:#084298;
}

</style>
""", unsafe_allow_html=True)

# ---------------------------
# Title
# ---------------------------

st.title("📱 Mobile Price Classification")

st.write("### Enter Mobile Specifications")

# ---------------------------
# Inputs
# ---------------------------

battery_power = st.slider("🔋 Battery Power (mAh)",500,2000,1000)

ram = st.slider("💾 RAM (MB)",256,4000,2000)

px_height = st.slider("🖥 Pixel Height",0,2000,500)

px_width = st.slider("🖥 Pixel Width",500,2000,1000)

int_memory = st.slider("📂 Internal Memory (GB)",2,64,32)

mobile_wt = st.slider("⚖ Weight (grams)",80,250,150)

clock_speed = st.slider("⚙ Clock Speed (GHz)",1.0,3.0,2.0)

n_cores = st.slider("🧠 Processor Cores",1,8,4)

# ---------------------------
# Prediction
# ---------------------------

if st.button("Predict Price Range"):

    sample = pd.DataFrame([[

        battery_power,
        ram,
        px_height,
        px_width,
        int_memory,
        mobile_wt,
        clock_speed,
        n_cores

    ]], columns=[

        "battery_power",
        "ram",
        "px_height",
        "px_width",
        "int_memory",
        "mobile_wt",
        "clock_speed",
        "n_cores"

    ])

    prediction = model.predict(sample)[0]

    st.divider()

    if prediction==0:
        st.success("💰 Low Cost Mobile")

    elif prediction==1:
        st.info("📱 Medium Cost Mobile")

    elif prediction==2:
        st.warning("⭐ High Cost Mobile")

    else:
        st.balloons()
        st.success("👑 Premium Mobile (Very High Cost)")