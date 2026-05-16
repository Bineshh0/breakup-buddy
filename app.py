import os
import json
import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv

# ------------------------------------------------------------------
# Setup
# ------------------------------------------------------------------
load_dotenv()

st.set_page_config(
    page_title="BreakUp Buddy 💔",
    page_icon="💔",
    layout="centered",
)

# Try to get the API key from .env (local) OR from Streamlit Cloud secrets (deployed)
API_KEY = os.getenv("GOOGLE_API_KEY")
if not API_KEY:
    try:
        API_KEY = st.secrets["GOOGLE_API_KEY"]
    except Exception:
        API_KEY = None

if API_KEY:
    genai.configure(api_key=API_KEY)

# ------------------------------------------------------------------
# The brain — asks Gemini to decode the message
# ------------------------------------------------------------------
DECODE_PROMPT = """You are BreakUp Buddy, a witty but emotionally intelligent friend
who helps people decode confusing text messages from crushes, exes, situationships,
bosses, or family.

The user received this message:
---
{message}
---

Context from the user (may be empty): {context}
Who sent it: {sender}

Return ONLY valid JSON in exactly this shape (no markdown, no extra text):
{{
  "vibe": "one short phrase describing the vibe (e.g. 'mixed signals with breadcrumbs')",
  "meaning": "2-3 sentence honest decode of what they likely actually mean",
  "red_flags": ["flag 1", "flag 2"],
  "green_flags": ["flag 1", "flag 2"],
  "replies": {{
    "chill": "a low-key, casual reply that keeps things light",
    "honest": "a mature, direct reply that addresses what's actually going on",
    "spicy": "a confident, slightly bold reply with personality (not mean, just spicy)"
  }}
}}

Keep replies short, natural, and texting-style (not formal). No emojis unless they fit.
"""


def decode_message(message: str, context: str, sender: str) -> dict:
    model = genai.GenerativeModel("gemini-1.5-flash")
    prompt = DECODE_PROMPT.format(message=message, context=context or "none", sender=sender)
    response = model.generate_content(prompt)
    text = response.text.strip()

    # Sometimes Gemini wraps JSON in ```json ... ``` — strip that
    if text.startswith("```"):
        text = text.strip("`")
        if text.lower().startswith("json"):
            text = text[4:]
        text = text.strip()

    return json.loads(text)


# ------------------------------------------------------------------
# UI
# ------------------------------------------------------------------
st.title("💔 BreakUp Buddy")
st.caption("Paste a confusing text. Get the real meaning + 3 reply options. No judgement.")

if not API_KEY:
    st.error(
        "No Gemini API key found. Add `GOOGLE_API_KEY` to a `.env` file (locally) "
        "or to your Streamlit Cloud secrets (when deployed). "
        "Get a free key at https://aistudio.google.com"
    )
    st.stop()

with st.form("decode_form"):
    message = st.text_area(
        "📩 The text they sent you:",
        placeholder="e.g. 'hey, been thinking about you... we should catch up sometime maybe'",
        height=120,
    )
    col1, col2 = st.columns(2)
    with col1:
        sender = st.selectbox(
            "Who sent it?",
            ["Crush", "Ex", "Situationship", "Friend", "Boss", "Family", "Other"],
        )
    with col2:
        context = st.text_input(
            "Any context? (optional)",
            placeholder="e.g. we haven't talked in 3 months",
        )
    submitted = st.form_submit_button("🔍 Decode it", use_container_width=True, type="primary")

if submitted:
    if not message.strip():
        st.warning("Paste the text first 👀")
        st.stop()

    with st.spinner("Reading between the lines..."):
        try:
            result = decode_message(message, context, sender)
        except Exception as e:
            st.error(f"Something went wrong: {e}")
            st.stop()

    st.divider()

    # Vibe
    st.subheader("🌡️ The vibe")
    st.info(result.get("vibe", "—"))

    # Meaning
    st.subheader("🧠 What they actually mean")
    st.write(result.get("meaning", "—"))

    # Flags
    c1, c2 = st.columns(2)
    with c1:
        st.subheader("🚩 Red flags")
        for f in result.get("red_flags", []) or ["None spotted"]:
            st.write(f"- {f}")
    with c2:
        st.subheader("💚 Green flags")
        for f in result.get("green_flags", []) or ["None spotted"]:
            st.write(f"- {f}")

    # Replies
    st.subheader("💬 3 ways you could reply")
    replies = result.get("replies", {})

    tab_chill, tab_honest, tab_spicy = st.tabs(["😎 Chill", "💯 Honest", "🌶️ Spicy"])
    with tab_chill:
        st.write(replies.get("chill", "—"))
    with tab_honest:
        st.write(replies.get("honest", "—"))
    with tab_spicy:
        st.write(replies.get("spicy", "—"))

    st.divider()
    st.caption("⚠️ BreakUp Buddy is just an AI guessing — trust your gut too 💖")
