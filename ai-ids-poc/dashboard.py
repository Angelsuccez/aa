import streamlit as st
import json
import os
import hashlib
from datetime import datetime

# ---------------- Utility Functions ----------------
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def load_json(filename, default_data):
    if os.path.exists(filename):
        with open(filename, "r") as f:
            return json.load(f)
    else:
        return default_data

def save_json(filename, data):
    with open(filename, "w") as f:
        json.dump(data, f, indent=4)

# ---------------- Data Storage ----------------
USERS_FILE = "users.json"
NEWS_FILE = "news.json"
WARNINGS_FILE = "warnings.json"

users = load_json(USERS_FILE, {})
news_list = load_json(NEWS_FILE, [])
warnings_list = load_json(WARNINGS_FILE, [])

# ---------------- Session State ----------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "username" not in st.session_state:
    st.session_state.username = None

# ---------------- Login Page ----------------
def login_page():
    st.title("Cybersecurity Threat Detection System 🔐")

    choice = st.radio("Select Option:", ["Login", "Create Account"])

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if choice == "Login":
        if st.button("Login"):
            if username in users and users[username] == hash_password(password):
                st.session_state.logged_in = True
                st.session_state.username = username
                st.success("✅ Login successful")
            else:
                st.error("❌ Invalid credentials")

    elif choice == "Create Account":
        if st.button("Create Account"):
            if username in users:
                st.error("⚠️ Username already exists")
            else:
                users[username] = hash_password(password)
                save_json(USERS_FILE, users)
                st.success("✅ Account created! Please login.")

# ---------------- Dashboard ----------------
def dashboard():
    st.markdown("<h1 style='text-align: center;'>Cybersecurity Threat Detection System</h1>", unsafe_allow_html=True)
    st.write(f"👋 Welcome, **{st.session_state.username}**")

    # ---------------- Threat News ----------------
    st.subheader("📰 Threat News")
    for item in news_list:
        st.info(f"🗓 {item['date']} - {item['news']} (by {item['author']})")

    new_news = st.text_area("Add latest threat news:")
    if st.button("Post News"):
        if new_news.strip():
            news_item = {"news": new_news, "author": st.session_state.username, "date": datetime.now().strftime("%Y-%m-%d %H:%M")}
            news_list.append(news_item)
            save_json(NEWS_FILE, news_list)
            st.success("✅ News posted successfully!")

    # ---------------- Warnings & Precautions ----------------
    st.subheader("⚠️ Warnings & Precautionary Measures")
    for item in warnings_list:
        st.warning(f"⚠️ {item['warning']} (added by {item['author']})")

    new_warning = st.text_area("Add a new warning/precaution:")
    if st.button("Add Warning"):
        if new_warning.strip():
            warning_item = {"warning": new_warning, "author": st.session_state.username}
            warnings_list.append(warning_item)
            save_json(WARNINGS_FILE, warnings_list)
            st.success("✅ Warning added successfully!")

    # ---------------- Threat Detection Placeholder ----------------
    st.subheader("🛡️ Threat Detection")
    st.write("Upload logs or view real-time threat detection results here. (Integrate ML models here).")

    # ---------------- Alerts ----------------
    st.subheader("🚨 Alerts & Notifications")
    st.write("Any critical alerts will be displayed here in real-time.")

    # ---------------- Footer ----------------
    st.markdown("<br><hr><p style='text-align:center;'>Developed by <b>Your Name</b></p>", unsafe_allow_html=True)

# ---------------- Main App ----------------
if not st.session_state.logged_in:
    login_page()
else:
    dashboard()
