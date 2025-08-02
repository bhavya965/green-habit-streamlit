import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Green Habit Tracker", layout="centered")

st.title("🌱 Green Habit Tracker")
st.markdown("This app embeds your GitHub-hosted habit tracker below:")

components.iframe("https://bhavya965.github.io/green-habit-tracker/", height=600)
