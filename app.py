import streamlit as st
import numpy as np
import pickle

# Page Configuration
st.set_page_config(
    page_title="Screen Time Analyzer",
    page_icon="📱",
    layout="centered"
)

# Load Model
model = pickle.load(open("model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))
encoder = pickle.load(open("encoder.pkl", "rb"))

# Title
st.title("📱 Screen Time Analyzer")

st.write("### Enter User Details")

# User Inputs

age = st.number_input("Age",18,100,25)

gender = st.selectbox(
    "Gender",
    ["Female","Male"]
)

device = st.selectbox(
    "Device",
    ["Android","iPhone"]
)

social = st.slider(
    "Social Media Hours",
    0.0,
    10.0,
    3.0
)

gaming = st.slider(
    "Gaming Hours",
    0.0,
    10.0,
    2.0
)

study = st.slider(
    "Study Hours",
    0.0,
    10.0,
    4.0
)

entertainment = st.slider(
    "Entertainment Hours",
    0.0,
    10.0,
    2.0
)

notifications = st.number_input(
    "Notifications",
    0,
    500,
    100
)

unlocks = st.number_input(
    "Unlocks",
    0,
    300,
    60
)

sleep = st.slider(
    "Sleep Hours",
    0.0,
    12.0,
    7.0
)

# Encoding

if gender=="Male":
    gender=1
else:
    gender=0

if device=="Android":
    device=0
else:
    device=1

# Prediction

if st.button("Predict"):

    data=np.array([[

        age,

        gender,

        device,

        social,

        gaming,

        study,

        entertainment,

        notifications,

        unlocks,

        sleep

    ]])

    data=scaler.transform(data)

    prediction=model.predict(data)

    result=encoder.inverse_transform(prediction)

    st.success("Predicted Screen Category")

    st.header(result[0])