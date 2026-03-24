# chat_ui.py

import re
import streamlit as st

# ===== FORMAT BOT MESSAGE =====
def format_bot_message_html(msg):
    """
    Bot message ko HTML mein format karta hai:
    - **bold** → <b>bold</b>
    - *** → <br>
    - ### Heading → <b>Heading</b>
    - * Bullet → <ul><li>...</li></ul>
    """
    lines = msg.strip().split('\n')
    formatted = ""
    in_list = False

    for line in lines:
        line = line.strip()

        # Replace "***" with a line break
        if line == "***":
            if in_list:
                formatted += "</ul>"
                in_list = False
            formatted += "<br>"
            continue

        # Bold markdown **text**
        line = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', line)

        # Convert ### heading
        if line.startswith("###"):
            heading = line[3:].strip()
            if in_list:
                formatted += "</ul>"
                in_list = False
            formatted += f"<p><b>{heading}</b></p>"
            continue

        # Bullet points
        if line.startswith("* "):
            if not in_list:
                formatted += "<ul>"
                in_list = True
            item = line[2:].strip()
            formatted += f"<li>{item}</li>"
            continue

        # Normal paragraph
        if in_list:
            formatted += "</ul>"
            in_list = False
        if line:
            formatted += f"<p>{line}</p>"

    if in_list:
        formatted += "</ul>"

    return formatted

# ===== DISPLAY CONVERSATION BUBBLES =====
def display_conversation(conversation):
    """
    Yeh function conversation history ko screen par dikhata hai.
    User ke messages right side align hote hain,
    aur bot ke messages left side aligned hote hain styling ke sath.
    """
    for sender, msg in conversation:
        if sender == "user":
            st.markdown(
                f'<p style="text-align:right; background:#d0e7ff; padding:8px 12px; '
                f'border-radius:10px; max-width:75%; margin-left:auto; font-weight:bold;">You: {msg}</p>',
                unsafe_allow_html=True
            )
        else:
            formatted_msg = format_bot_message_html(msg)
            st.markdown(
                f'<div style="text-align:left; background:#d4edda; padding:8px 12px; '
                f'border-radius:10px; max-width:75%; margin-right:auto; font-weight:bold;">'
                f'<strong>Tutor Bot:</strong><br>{formatted_msg}</div>',
                unsafe_allow_html=True
            )

# ===== DISPLAY LESSON SCRIPT BLOCK =====
def display_lesson_script(script):
    """Yeh function lesson script ko screen par dikhata hai.
    Yeh HTML formatting ka istemal karta hai taake text ko achhe se dikhaya ja sake."""
    formatted_script = format_bot_message_html(script)
    st.markdown(formatted_script, unsafe_allow_html=True)
