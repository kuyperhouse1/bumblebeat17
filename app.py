import streamlit as st
from fingerprint_utils import extract_fingerprint, compare_fingerprints

st.set_page_config(page_title="Bumblebeat Prototype", layout="centered")

if "baseline_fingerprint" not in st.session_state:
    st.session_state.baseline_fingerprint = None
if "habit_log" not in st.session_state:
    st.session_state.habit_log = []

st.title("🐝 Bumblebeat")
st.image("bumblebeat_render.png", caption="Bumblebeat Device Concept", use_column_width=True)
st.write("Track your heart's stability and improvements with positive feedback.")

menu = st.sidebar.radio("Navigation", ["Home", "Set Baseline", "Check Status", "Habit Log"])

if menu == "Home":
    st.subheader("Welcome to Bumblebeat Prototype")
    st.write("Upload your heart sound to set a baseline, then check your status over time.")
    st.write("Messaging is always positive: Stability Detected or Positive Change Detected.")

elif menu == "Set Baseline":
    st.subheader("Set Your Baseline")
    uploaded_file = st.file_uploader("Upload a heart sound file (WAV/MP3)", type=["wav", "mp3"])
    if uploaded_file is not None:
        st.session_state.baseline_fingerprint = extract_fingerprint(uploaded_file)
        st.success("Baseline set successfully!")

elif menu == "Check Status":
    st.subheader("Check Your Heart Status")
    if st.session_state.baseline_fingerprint is None:
        st.warning("Please set a baseline first.")
    else:
        uploaded_file = st.file_uploader("Upload a new heart sound file (WAV/MP3)", type=["wav", "mp3"])
        if uploaded_file is not None:
            new_fp = extract_fingerprint(uploaded_file)
            status, score = compare_fingerprints(st.session_state.baseline_fingerprint, new_fp)
            st.metric(label="Status", value=status)
            st.write(f"Similarity Score: {score:.2f}")
            if st.session_state.habit_log:
                st.write("Recent habits logged:")
                for entry in st.session_state.habit_log[-3:]:
                    st.write(f"- {entry}")

elif menu == "Habit Log":
    st.subheader("Log Your Heart-Healthy Habits")
    walk = st.checkbox("Walked 30+ minutes")
    diet = st.checkbox("Followed Ornish diet today")
    meditate = st.checkbox("Meditated / deep breathing 10+ min")
    sleep = st.checkbox("7+ hours of sleep")
    if st.button("Save Today's Habits"):
        habits_today = []
        if walk: habits_today.append("Walked 30+ minutes")
        if diet: habits_today.append("Followed Ornish diet")
        if meditate: habits_today.append("Meditated / breathing")
        if sleep: habits_today.append("7+ hours sleep")
        if habits_today:
            st.session_state.habit_log.append(", ".join(habits_today))
            st.success("Habits saved!")
        else:
            st.info("No habits selected.")
