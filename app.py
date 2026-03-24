# Image processing ke liye library
from PIL import Image  
# Input/Output operations ke liye
import io  
# Google AI services ke liye
import google.generativeai as genai  
# Speech recognition ke liye
import speech_recognition as sr  
# Time delays ke liye
from time import sleep  
# Text-to-speech ke liye
import pyttsx3  
# Multi-threading ke liye
import threading  
# Regular expressions ke liye
import re  
# Queue operations ke liye
from queue import Queue  
# Web app ke liye
import streamlit as st  

# ===== PAGE CONFIG (MUST BE FIRST) =====
# Web page ka basic setup
st.set_page_config(
    page_title="Team Tutoring System",  # Page ka title
    page_icon="🧸",  # Page ka icon
    layout="centered",  # Content center mein
    initial_sidebar_state="expanded"  # Sidebar expanded dikhaye
)

# ===== SETUP CONFIG =====
# Google AI API key set karein
genai.configure(api_key="AIzaSyB6QlLjfcxkbNzg2a7wphkqOA2p-NNIKwI")

# ===== INITIALIZE MODELS =====
# Text ke liye AI model
text_model = genai.GenerativeModel('gemini-2.5-flash-preview-04-17')  
# Images ke liye AI model
vision_model = genai.GenerativeModel('gemini-2.5-flash-preview-04-17')  

# ===== SPEECH SYSTEM =====
# Awaz nikalne wala system
class SpeechSystem:
    def __init__(self):
        # Awaz ke messages ke liye queue
        self.speech_queue = Queue()  
        # Engine ready hone ka signal
        self.engine_ready = threading.Event()  
        # Shuru mein ready hai
        self.engine_ready.set()  
        # Worker shuru karein
        self.start_worker()  

    def start_worker(self):
        # Background worker function
        def worker():
            # Text-to-speech engine shuru karein
            engine = pyttsx3.init()  
            while True:
                # Queue se text nikalein
                text = self.speech_queue.get()  
                if text is None:
                    break
                try:
                    # Text ko bolein
                    engine.say(text)  
                    # Bolna complete hone tak wait karein
                    engine.runAndWait()  
                except RuntimeError:
                    # Agar error aaye to dobara shuru karein
                    engine.endLoop()  
                    engine = pyttsx3.init()  
                    engine.say(text)  
                    engine.runAndWait()  
                finally:
                    # Signal bhejein ke kaam ho gaya
                    self.engine_ready.set()  
                    # Queue ka kaam complete
                    self.speech_queue.task_done()  

        # Worker ko background thread mein chalao
        self.speech_thread = threading.Thread(target=worker, daemon=True)  
        self.speech_thread.start()  

    # Text ko clean karein emojis aur special characters hata kar
    def clean_text(self, text):
        # Emoji pattern
        emoji_pattern = re.compile("["
            u"\U0001F600-\U0001F64F"  # Smileys
            u"\U0001F300-\U0001F5FF"  # Symbols
            u"\U0001F680-\U0001F6FF"  # Transport
            u"\U0001F1E0-\U0001F1FF"  # Flags
            u"\U00002702-\U000027B0"  # Dingbats
            u"\U000024C2-\U0001F251"  # Enclosed chars
            "]+", flags=re.UNICODE)
        # Emojis hatao
        cleaned = emoji_pattern.sub(r'', text)  
        # Special characters hatao
        return re.sub(r'[^\w\s.,!?]', '', cleaned).strip()  

    # Text ko bolne ke liye queue mein daalo
    def speak(self, text):
        # Text clean karein
        cleaned = self.clean_text(text)  
        if cleaned:
            # Engine ke ready hone ka wait karein
            self.engine_ready.wait()  
            # Engine busy hai
            self.engine_ready.clear()  
            # Text ko queue mein daalo
            self.speech_queue.put(cleaned)  

# Speech system ka object banao
speech = SpeechSystem()  

# ===== UI CUSTOMIZATION =====
# Web page ki styling
st.markdown("""
    <style>
    /* Main container */
    .main {
        background-color: #f8fafc;  /* Background color */
        padding: 1rem;  /* Andar ki space */
    }
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #fbc531, #e84118, #00a8ff);  /* Gradient color */
        color: white;  /* Text color */
    }
    
    /* Chat message bubbles */
    .stChatMessage {
        border-radius: 12px;  /* Round corners */
        padding: 1rem;  /* Andar ki space */
        margin: 0.5rem 0;  /* Bahar ki space */
        box-shadow: 0 1px 2px rgba(0,0,0,0.1);  /* Shadow effect */
    }
    
    /* User messages */
    [data-testid="stChatMessage-user"] {
        background-color: #e0e7ff;  /* Background color */
        border-left: 4px solid #4f46e5;  /* Left border */
    }
    
    /* Assistant messages */
    [data-testid="stChatMessage-assistant"] {
        background-color: #ffffff;  /* White background */
        border-left: 4px solid #10b981;  /* Green border */
    }
    
    /* Input area */
    .stTextInput>div>div>input {
        border-radius: 12px;  /* Round corners */
        padding: 12px;  /* Andar ki space */
        border: 1px solid #d1d5db;  /* Border */
    }
    
    /* Buttons */
    .stButton>button {
        border-radius: 12px;  /* Round corners */
        background-color: #4f46e5;  /* Purple color */
        color: white;  /* White text */
        font-weight: 500;  /* Bold text */
        padding: 0.5rem 1rem;  /* Andar ki space */
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 0.5rem;  /* Tabs ke beech space */
    }
    
    .stTabs [data-baseweb="tab"] {
        border-radius: 8px 8px 0 0;  /* Round top corners */
        padding: 0.5rem 1rem;  /* Andar ki space */
        background-color: #f1f5f9;  /* Light background */
    }
    
    .stTabs [aria-selected="true"] {
        background-color: #4f46e5;  /* Selected tab color */
        color: white;  /* White text */
    }
    </style>
""", unsafe_allow_html=True)  # HTML allow karein

# ===== SESSION STATE =====
# Chat ko initialize karein
def initialize_chat():
    # Agar messages nahi hai to empty list banao
    if "messages" not in st.session_state:
        st.session_state.messages = []  
        st.session_state.current_image = None  
    # Agar voice setting nahi hai to False set karo
    if "voice_enabled" not in st.session_state:
        st.session_state.voice_enabled = False  
    # Default language English set karo
    if "lang" not in st.session_state:
        st.session_state.lang = "en"  
    # Default language code set karo
    if "lang_code" not in st.session_state:
        st.session_state.lang_code = "en-US"  

# ===== SIDEBAR =====
# Sidebar setup karein
def setup_sidebar():
    with st.sidebar:
        # Settings heading
        st.markdown("### ⚙️ Settings")  
        
        # Voice enable/disable checkbox
        st.session_state.voice_enabled = st.checkbox(
            "Enable Voice Output",  # Label
            value=st.session_state.voice_enabled  # Current value
        )  
        
        # Language selection
        lang_map = {
            "English": "en", "اردو": "ur", "سندھی (Sindhi)": "sd", "پنجابی (Punjabi)": "pa",
            "中文 (Chinese)": "zh", "العربية (Arabic)": "ar", "Français (French)": "fr",
            "Español (Spanish)": "es", "Deutsch (German)": "de", "فارسی (Persian)": "fa", 
            "Türkçe (Turkish)": "tr"
        }
        
        # Speech recognition ke liye language codes
        LANGUAGE_CODES = {
            "en": "en-US", "ur": "ur-PK", "sd": "sd", "pa": "pa-IN", "zh": "zh-CN", 
            "ar": "ar-SA", "fr": "fr-FR", "es": "es-ES", "de": "de-DE", "fa": "fa-IR", 
            "tr": "tr-TR"
        }
        
        # Language select dropdown
        lang_display = st.selectbox(
            "🌐 Select Language / زبان منتخب کریں:",  # Label
            list(lang_map.keys())  # Options
        )
        selected_lang = lang_map[lang_display]  # Selected language code
        st.session_state.lang = selected_lang  # Session mein save karo
        st.session_state.lang_code = LANGUAGE_CODES.get(selected_lang, "en-US")  # Speech code save karo
        
            # Horizontal line
        st.markdown("---")  
    # About section
        st.markdown("""
        ### ℹ️ About
        **Team Tutoring System** provides:
        - Child-friendly learning
        - Image understanding
        - Voice interaction
    """)  

        
# ========== LESSON SCRIPT GENERATOR ==========
st.markdown("### 📚 AI-Generated Lesson Script")

subject = st.text_input("Enter Subject", placeholder="e.g. Computer Networks")
topic = st.text_input("Enter Topic", placeholder="e.g. IP Addressing")

if st.button("Generate Lesson Script"):
    if subject and topic:
        with st.spinner("Generating lesson script from Gemini..."):
            try:
                prompt = f"""
Generate a simple, child-friendly lesson on the topic '{topic}' in the subject '{subject}'.
The lesson should include:
- A short intro
- 3 to 5 learning points
- A simple summary at the end
Use clear headings and easy language.
"""
                response = text_model.generate_content(prompt)
                script = response.text.strip()

                st.success(f"✅ Lesson on **{topic}** generated successfully!")
                st.text_area("📘 Lesson Script", value=script, height=500)

                # Optional: Speak aloud
                if st.session_state.voice_enabled:
                    speech.speak(script)

            except Exception as e:
                st.error(f"❌ Error: {e}")
    else:
        st.warning("⚠️ Please enter both subject and topic.")

# ===== CHAT HANDLER =====
# Chat messages display karein
def display_chat():
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):  # Message box banao
            if message["type"] == "text":  # Agar text hai to
                st.markdown(message["content"])  # Text dikhao
            elif message["type"] == "image":  # Agar image hai to
                st.image(message["content"], width=300)  # Image dikhao

# Text chat handle karein
def handle_text_chat():
    # Agar chat disabled nahi hai to False set karo
    if "chat_disabled" not in st.session_state:
        st.session_state.chat_disabled = False  

    # User input ke liye box
    prompt = st.chat_input("Ask me anything...", disabled=st.session_state.chat_disabled)  
    
    if prompt:  # Agar input mila to
        st.session_state.chat_disabled = True  # Input disable karo
        # Message ko history mein add karo
        st.session_state.messages.append({
            "role": "user",  # User ka message
            "type": "text",  # Type text
            "content": prompt  # Content
        })  

        # User message dikhao
        with st.chat_message("user"):
            st.markdown(prompt)  

        # Assistant ka reply
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):  # Loading spinner
                try:
                    # AI se response mangwao
                    response = text_model.generate_content(
                        f"Respond to a child in simple, friendly language. "
                        f"Use short sentences and examples. Question: {prompt}"
                    )
                    bot_response = response.text  

                    # Streaming effect ke liye
                    message_placeholder = st.empty()  # Empty placeholder
                    full_response = ""  # Complete response
                    # Har word ko alag alag dikhao
                    for chunk in bot_response.split():
                        full_response += chunk + " "  # Word add karo
                        sleep(0.05)  # Thoda wait karo
                        # Typing effect dikhao
                        message_placeholder.markdown(full_response + "▌")  
                    # Final message dikhao
                    message_placeholder.markdown(full_response)  

                    # Response ko history mein add karo
                    st.session_state.messages.append({
                        "role": "assistant",  # Assistant ka message
                        "type": "text",  # Type text
                        "content": full_response  # Content
                    })  

                    # Agar voice enabled hai to bolao
                    if st.session_state.voice_enabled:
                        speech.speak(full_response)  

                except Exception as e:  # Agar error aaya to
                    st.error(f"Oops! Something went wrong: {e}")  # Error dikhao
                finally:
                    st.session_state.chat_disabled = False  # Input enable karo

# ===== VOICE INPUT HANDLER =====
# Awaz se input handle karein
def handle_voice_input():
    # Section heading
    st.markdown("---")  
    st.markdown("🎤 **Or speak to the bot:**")  
    
    # Start speaking button
    if st.button("🗣️ Start Speaking"):  
        recognizer = sr.Recognizer()  # Speech recognizer
        with sr.Microphone() as source:  # Microphone use karo
            st.info("🎧 Listening...")  # Listening message
            try:
                # 5 seconds tak suno
                audio = recognizer.listen(source, timeout=5)  
                # Selected language mein recognize karo
                voice_input = recognizer.recognize_google(audio, language=st.session_state.lang_code)  
                st.success("✅ Audio recognized successfully!")  # Success message
                st.write(f"🗨️ You said: {voice_input}")  # User ka message dikhao

                # Message history mein add karo
                st.session_state.messages.append({
                    "role": "user",  # User ka message
                    "type": "text",  # Type text
                    "content": voice_input.strip()  # Content
                })  
                
                # Assistant ka reply
                with st.chat_message("assistant"):
                    with st.spinner("Thinking..."):  # Loading spinner
                        try:
                            # AI se response mangwao
                            response = text_model.generate_content(
                                f"Respond to a child in simple, friendly language. "
                                f"Use short sentences and examples. Question: {voice_input}"
                            )
                            bot_response = response.text  
                            
                            # Streaming effect
                            message_placeholder = st.empty()  
                            full_response = ""  
                            for chunk in bot_response.split():
                                full_response += chunk + " "  
                                sleep(0.05)  
                                message_placeholder.markdown(full_response + "▌")  
                            message_placeholder.markdown(full_response)  
                            
                            # Response history mein add karo
                            st.session_state.messages.append({
                                "role": "assistant",  
                                "type": "text",  
                                "content": full_response  
                            })  
                            
                            # Agar voice enabled hai to bolao
                            if st.session_state.voice_enabled:
                                speech.speak(full_response)  
                                # ni to band krdo
                            else: 
                                st.session_state.chat_disabled = False  # Input enable karo
                        except Exception as e:  # Agar error aaya to
                            st.error(f"Oops! Something went wrong: {e}")  # Error dikhao

            except sr.UnknownValueError:  # Awaz samajh na aaye to
                st.error("❌ Sorry, I could not understand the audio.")  
            except sr.RequestError as e:  # API error aaye to
                st.error(f"⚠️ Could not request results; {e}")  
            except Exception as e:  # Koi aur error
                st.error(f"⚠️ Error: {e}")  

# ===== IMAGE HANDLER =====
# Image analysis handle karein
def handle_image_analysis():
    # Image uploader
    uploaded_file = st.file_uploader(
        "Upload an image to discuss",  # Label
        type=["jpg", "jpeg", "png"],  # File types
        key="image_upload"  # Unique key
    )  
    
    if uploaded_file is not None:  # Agar image upload hui to
        image = Image.open(uploaded_file)  # Image open karo
        st.session_state.current_image = image  # Session mein save karo
        
        # Image dikhao
        with st.chat_message("user"):
            st.image(image, width=300)  # Image show karo
            # History mein add karo
            st.session_state.messages.append({
                "role": "user",  # User ka message
                "type": "image",  # Type image
                "content": image  # Image content
            })  
        
        # Image ke bare mein sawaal poocho
        image_question = st.chat_input("Ask about the image...")  
        
        if image_question:  # Agar sawaal mila to
            # History mein add karo
            st.session_state.messages.append({
                "role": "user",  # User ka message
                "type": "text",  # Type text
                "content": image_question  # Question
            })  
            
            # Question dikhao
            with st.chat_message("user"):
                st.markdown(image_question)  
            
            # Assistant ka reply
            with st.chat_message("assistant"):
                with st.spinner("Analyzing..."):  # Loading spinner
                    try:
                        # Image ko bytes mein convert karo
                        img_bytes = io.BytesIO()  
                        image.save(img_bytes, format='PNG')  
                        img_bytes = img_bytes.getvalue()  
                        
                        # AI se image analyze karwao
                        response = vision_model.generate_content([
                            "Explain this to a child in simple terms. Be friendly and engaging.",  # Instruction
                            {"mime_type": "image/png", "data": img_bytes},  # Image data
                            image_question  # Question
                        ])  
                        
                        bot_response = response.text  
                        
                        # Streaming effect
                        message_placeholder = st.empty()  
                        full_response = ""  
                        for chunk in bot_response.split():
                            full_response += chunk + " "  
                            sleep(0.05)  
                            message_placeholder.markdown(full_response + "▌")  
                        message_placeholder.markdown(full_response)  
                        
                        # Response history mein add karo
                        st.session_state.messages.append({
                            "role": "assistant",  
                            "type": "text",  
                            "content": full_response  
                        })  
                        
                        # Agar voice enabled hai to bolao
                        if st.session_state.voice_enabled:
                            speech.speak(full_response)  
                            
                    except Exception as e:  # Agar error aaya to
                        st.error(f"Error analyzing image: {e}")  # Error dikhao

# ===== MAIN APP FLOW =====
# Chat initialize karo
initialize_chat()  
# Sidebar setup karo
setup_sidebar()  

# Main heading
st.title("🐣 Peekaboo Learning!")  
# Subheading
st.caption("Wiggle, giggle, and learn lots! 💖")  
# Chat history dikhao
display_chat()  

# Mode select karein
tab = st.radio("Choose Mode", ["💬 Chat", "🖼️ Image"], horizontal=True)  

if tab == "💬 Chat":  # Agar chat mode select kiya to
    handle_text_chat()  # Text chat handle karo
    handle_voice_input()  # Voice input handle karo
elif tab == "🖼️ Image":  # Agar image mode select kiya to
    handle_image_analysis()  # Image analysis handle karo
    