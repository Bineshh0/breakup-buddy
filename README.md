# 💔 BreakUp Buddy

> Paste a confusing text from your crush, ex, situationship, or boss.
> Get the **real meaning**, red/green flags, and **3 reply options** (chill / honest / spicy).

Built with Streamlit + Google Gemini.

## 🚀 Try it live
_(After you deploy on Streamlit Cloud, paste your live URL here)_

## 🧪 What it does
1. You paste a text message.
2. It tells you the **vibe**, what they probably **actually mean**, and any **red/green flags**.
3. It gives you **3 ready-to-send replies** in different tones.

## 🛠️ Run it on your own laptop
```bash
git clone https://github.com/Bineshh0/breakup-buddy.git
cd breakup-buddy
pip install -r requirements.txt
cp .env.example .env       # then paste your Gemini key inside .env
streamlit run app.py
```

Get a free Gemini API key at https://aistudio.google.com.

## ☁️ Deploy it for free
1. Push this repo to GitHub (already done!).
2. Go to https://share.streamlit.io and connect your GitHub.
3. Pick this repo, set the main file to `app.py`.
4. In **Advanced settings → Secrets**, add:
   ```
   GOOGLE_API_KEY = "your-key-here"
   ```
5. Click Deploy. You get a free public URL like `breakup-buddy.streamlit.app` 🎉

## ⚠️ Disclaimer
This is for fun. It's an AI guessing — trust your gut too 💖
