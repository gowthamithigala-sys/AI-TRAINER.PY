import streamlit as st
import datetime
import webbrowser
import speech_recognition as sr
import pyttsx3
import threading

# ---------------- CONFIG ----------------
st.set_page_config(page_title="AI Assistant", layout="wide")

# ---------------- INIT ----------------
engine = pyttsx3.init()
recognizer = sr.Recognizer()

if "chats" not in st.session_state:
    st.session_state.chats = {}

if "current_chat" not in st.session_state:
    chat_id = str(datetime.datetime.now())
    st.session_state.current_chat = chat_id
    st.session_state.chats[chat_id] = []

# ---------------- SPEAK ----------------
def speak(text):
    def run():
        try:
            engine.stop()
        except:
            pass
        engine.say(text)
        engine.runAndWait()
    threading.Thread(target=run).start()

# ---------------- VOICE ----------------
def get_voice():
    try:
        with sr.Microphone() as source:
            st.info("🎤 Listening...")
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
            return recognizer.recognize_google(audio)
    except:
        return ""

# ---------------- CHATBOT ----------------
def bot_reply(text):
    text = text.lower()

    if "hello" in text:
        return "Hello 👋"

    elif "time" in text:
        return datetime.datetime.now().strftime("%H:%M:%S")

    elif "open google" in text:
        webbrowser.open("https://google.com")
        return "Opening Google 🌐"

    elif "open youtube" in text:
        webbrowser.open("https://youtube.com")
        return "Opening YouTube ▶️"

    elif "open whatsapp" in text:
        webbrowser.open("https://web.whatsapp.com")
        return "Opening WhatsApp 💬"

    elif "spotify" in text or "play song" in text:
        webbrowser.open("https://open.spotify.com")
        return "Opening Spotify 🎧"

    elif "camera" in text:
        st.camera_input("📷 Camera")
        return "Camera opened"

    elif "bye" in text:
        return "Goodbye 👋"

    else:
        return "Try: google, youtube, whatsapp, spotify 😊"

# ---------------- SIDEBAR ----------------
st.sidebar.title("💬 Chats")

# ➕ New Chat
if st.sidebar.button("➕ New Chat"):
    chat_id = str(datetime.datetime.now())
    st.session_state.current_chat = chat_id
    st.session_state.chats[chat_id] = []

# 🧹 CLEAR ALL CHAT HISTORY
if st.sidebar.button("🧹 Clear All Chats"):
    st.session_state.chats = {}
    chat_id = str(datetime.datetime.now())
    st.session_state.current_chat = chat_id
    st.session_state.chats[chat_id] = []
    st.rerun()

# Chat list
for chat_id in st.session_state.chats.keys():
    if st.sidebar.button(chat_id[:19]):
        st.session_state.current_chat = chat_id

# ---------------- MAIN ----------------
st.title("🤖 AI Assistant")

chat = st.session_state.chats[st.session_state.current_chat]

# Display chat
for sender, msg in chat:
    if sender == "user":
        with st.chat_message("user"):
            st.markdown(msg)
    else:
        with st.chat_message("assistant"):
            st.markdown(msg)

# ---------------- INPUT ----------------
col1, col2 = st.columns([8,1])

with col1:
    user_input = st.chat_input("Type your message...")

with col2:
    if st.button("🎤"):
        user_input = get_voice()

# ---------------- PROCESS ----------------
if user_input:
    chat.append(("user", user_input))

    response = bot_reply(user_input)
    chat.append(("assistant", response))

    speak(response)

    st.rerun()