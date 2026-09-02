# Collaborative-Team-Tutoring-System

A child-friendly **AI-powered tutoring and learning assistant** built with **Google Gemini and Streamlit**. The system provides conversational learning, AI-generated lesson scripts, image understanding, voice input/output, and multilingual interaction in a simple and engaging interface designed for young children.

## Features

- **AI Chatbot** — Conversational AI tutor powered by Google Gemini
- **Child-Friendly Responses** — Simple language, short sentences, examples, and supportive responses
- **AI Lesson Generator** — Generate structured lessons from a subject and topic
- **Image Understanding** — Upload an image and ask questions about it using Gemini Vision
- **Voice Input** — Speak to the tutor using speech recognition
- **Voice Output** — Read AI responses aloud using text-to-speech
- **Multilingual Support** — Supports English, Urdu, Sindhi, Punjabi, Chinese, Arabic, French, Spanish, German, Persian, and Turkish
- **Conversation History** — Maintains chat messages during the Streamlit session
- **Interactive UI** — Streamlit-based interface with chat bubbles, tabs, sidebar settings, and custom styling
- **Emotional Support Responses** — Provides gentle and encouraging responses when children feel sad, scared, angry, lonely, or nervous

## AI Capabilities

### 💬 Conversational Tutoring

The AI tutor uses Google Gemini to answer children's questions in a friendly and age-appropriate way.

The system is instructed to:

- Use simple vocabulary
- Keep responses short and understandable
- Give examples when appropriate
- Encourage children
- Respond gently to emotions
- Suggest simple activities and learning ideas

### 📚 AI Lesson Script Generator

Users can provide:

- **Subject**
- **Topic**

The system generates a lesson containing:

1. Short introduction
2. 3–5 learning points
3. Simple explanations
4. Summary

Example:

```text
Subject: Computer Networks
Topic: IP Addressing
```

The generated lesson can also be converted into speech when voice output is enabled.

### 🖼️ Image Understanding

Children can upload:

- JPG
- JPEG
- PNG

The image is sent to the Gemini vision model along with the child's question.

Example:

```text
Upload an animal picture
↓
Ask: "What animal is this?"
↓
Gemini analyzes the image
↓
Child-friendly explanation
```

### 🎤 Voice Interaction

The application supports speech recognition through `SpeechRecognition`.

The user can select a language and speak directly to the tutor.

Supported speech languages include:

| Language | Code |
|---|---|
| English | en-US |
| Urdu | ur-PK |
| Sindhi | sd |
| Punjabi | pa-IN |
| Chinese | zh-CN |
| Arabic | ar-SA |
| French | fr-FR |
| Spanish | es-ES |
| German | de-DE |
| Persian | fa-IR |
| Turkish | tr-TR |

### 🔊 Text-to-Speech

When voice output is enabled, the AI response is converted into speech using `pyttsx3`.

A background worker and queue are used to manage speech generation without blocking the main application flow.

## Project Structure

```text
Team-Tutoring-System/
│
├── main.py
├── chat_ui.py
├── config.py
├── chatbot.py
├── requirements.txt
├── .env
│
└── README.md
```

### File Description

| File | Description |
|---|---|
| `main.py` | Main Streamlit application and application flow |
| `chat_ui.py` | Chat bubble and lesson-script UI formatting |
| `config.py` | Environment variables and Gemini configuration |
| `chatbot.py` | Gemini chatbot logic and child-friendly prompt |
| `requirements.txt` | Python project dependencies |
| `.env` | Stores API configuration securely |
| `README.md` | Project documentation |

## Architecture

```text
                    ┌─────────────────────┐
                    │     Streamlit UI    │
                    └──────────┬──────────┘
                               │
             ┌─────────────────┼─────────────────┐
             │                 │                 │
             ▼                 ▼                 ▼
        💬 Text Chat       📚 Lesson         🖼️ Image
             │              Generator          Analysis
             │                 │                 │
             └─────────────────┼─────────────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │     Google Gemini   │
                    │       AI Model      │
                    └──────────┬──────────┘
                               │
                ┌──────────────┴──────────────┐
                ▼                             ▼
         Text Response                 Vision Response
                │
                ▼
       ┌──────────────────┐
       │  Voice Output    │
       │    pyttsx3       │
       └──────────────────┘
```

## Technologies Used

### AI & Machine Learning

- Google Gemini
- Google Generative AI SDK

### Web Application

- Streamlit

### Speech

- SpeechRecognition
- PyAudio
- pyttsx3

### Image Processing

- Pillow

### Natural Language Processing

- Python `re`
- Google Gemini language understanding

### Configuration

- python-dotenv

## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd Team-Tutoring-System
```

### 2. Create a Virtual Environment

```bash
python -m venv env
```

### 3. Activate the Environment

**Windows:**

```bash
env\Scripts\activate
```

**Linux/macOS:**

```bash
source env/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root:

```env
API_KEY=your_google_gemini_api_key
MODEL_NAME=your_gemini_model_name
```

> **Important:** Never commit your real API key to GitHub. Add `.env` to `.gitignore`.

## Run the Application

Start the Streamlit application with:

```bash
streamlit run main.py
```

The application will open in your browser.

## Application Workflow

### Chat Mode

```text
User enters question
        ↓
Streamlit receives input
        ↓
Child-friendly prompt created
        ↓
Google Gemini generates response
        ↓
Response displayed in chat
        ↓
Optional text-to-speech
```

### Voice Mode

```text
User selects language
        ↓
User clicks "Start Speaking"
        ↓
Microphone captures audio
        ↓
SpeechRecognition converts speech → text
        ↓
Gemini processes the question
        ↓
AI response generated
        ↓
Optional voice output
```

### Image Mode

```text
User uploads image
        ↓
Pillow loads image
        ↓
User asks a question
        ↓
Image + question sent to Gemini Vision
        ↓
AI analyzes image
        ↓
Child-friendly explanation displayed
```

## Child-Friendly AI Behavior

The chatbot is specifically prompted to communicate with young children.

It can respond to situations such as:

- 😢 Feeling sad
- 😟 Feeling scared or nervous
- 😡 Feeling angry
- 🧸 Feeling lonely
- 😴 Feeling sleepy
- 🎶 Feeling bored
- ⭐ Feeling unable to complete something
- 💬 Simply wanting to talk

The chatbot encourages children using positive and supportive language.

## UI Features

The application includes:

- Custom Streamlit styling
- Sidebar settings
- Language selector
- Voice output toggle
- Chat interface
- Image upload interface
- Lesson generation interface
- Chat message bubbles
- Typing/streaming response effect
- Responsive learning interaction

## Security

API credentials should be stored in environment variables instead of hardcoding them.

Recommended `.gitignore`:

```text
.env
__pycache__/
*.pyc
env/
.venv/
```

Never upload API keys or other secrets to GitHub.

## Requirements

The project uses Python libraries including:

```text
streamlit
google-generativeai
Pillow
SpeechRecognition
PyAudio
pyttsx3
python-dotenv
```

All dependencies are listed in:

```text
requirements.txt
```

## Future Improvements

Possible future enhancements include:

- 👤 Student profiles
- 📊 Learning progress tracking
- 📝 Quizzes and assessments
- 🎮 Educational mini-games
- 🏆 Reward and achievement system
- 🗣️ Improved real-time voice conversation
- 👨‍👩‍👧 Parent dashboard
- 👩‍🏫 Teacher dashboard
- 📚 Personalized learning paths
- 💾 Persistent conversation database
- 🔐 User authentication
- 🌍 Additional regional languages

## Academic Relevance

This project demonstrates the practical application of:

- Generative AI
- Large Language Models
- Computer Vision
- Speech Recognition
- Text-to-Speech
- Natural Language Processing
- Prompt Engineering
- API Integration
- Interactive Web Applications

It can be used as an academic project demonstrating how modern AI technologies can be combined to create an interactive educational system.

## Author

**Jawaria Tariq**

AI Engineering Student

📧 mjawariatariq@gmail.com

---

⭐ If you find this project useful, consider giving it a star on GitHub.
