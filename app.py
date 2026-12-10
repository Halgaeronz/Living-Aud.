import asyncio
import base64
import io
import streamlit as st
import streamlit.components.v1 as components
import edge_tts
from gtts import gTTS
from toc_index import FULL_TOC_INDEX
from presets import get_chapter_config
from studio_ui import build_studio_html

st.set_page_config(page_title="THE SOUND IS LIVE — Hzanalyst", page_icon="🎛️", layout="wide")
st.markdown("<style>.block-container{padding-top:3.2rem;padding-bottom:1rem;}</style>", unsafe_allow_html=True)

async def make_neural_voice(text: str, is_female: bool) -> bytes:
    voice = "en-NG-EzinneNeural" if is_female else "en-NG-AbeoNeural"
    rate = "+0%" if is_female else "-6%"
    pitch = "+2Hz" if is_female else "-8Hz"
    comm = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch)
    out = io.BytesIO()
    async for chunk in comm.stream():
        if chunk["type"] == "audio":
            out.write(chunk["data"])
    return out.getvalue()

def generate_voice_bytes(text: str, is_female: bool) -> bytes:
    clean = text.replace("http://", "").replace("https://", "").replace("https://selar.com", "selar dot com slash m slash oluyomi abayomi")
    try:
        return asyncio.run(make_neural_voice(clean, is_female))
    except Exception:
        buf = io.BytesIO()
        gTTS(text=clean, lang="en", tld="co.uk" if is_female else "com.ng").write_to_fp(buf)
        return buf.getvalue()

with st.sidebar:
    st.markdown("## 🎛️ THE SOUND IS LIVE")
    st.caption("Oluyomi Abayomi E. O. (**Hzanalyst**)")

    part = st.selectbox("📂 1. Select Part", list(FULL_TOC_INDEX.keys()), index=4)
    chapters = FULL_TOC_INDEX[part]
    default_idx = 6 if "4.7a Mixing Deep Male Voice (Pastor / Lead)" in chapters else 0
    chapter = st.selectbox("📖 2. Select Chapter", chapters, index=default_idx)

    voice_choice = st.selectbox(
        "🎙️ 3. Neural Voiceover & EQ Profile",
        ["Deep Male Voice (Abeo Neural)", "Warm & Sweet Female Voice (Ezinne Neural)"],
        index=0,
    )
    duration_sec = st.slider("⏱️ Video Length (Seconds)", 40, 120, 60, 10)
    cfg = get_chapter_config(chapter)

    st.markdown("---")
    st.markdown("### 📝 Adjustable Video Script")
    script = st.text_area("Script", value=cfg["script"], height=180, label_visibility="collapsed")
    show_script = st.toggle("Show Script on Video", value=True)
    enable_voice = st.toggle("Enable Voiceover Audio", value=True)

    is_female = "Female" in voice_choice
    audio_bytes = b""
    if enable_voice and script.strip():
        with st.spinner("Generating neural voiceover..."):
            try:
                audio_bytes = generate_voice_bytes(script, is_female)
            except Exception as e:
                st.warning(f"Voice fallback active: {e}")

    if audio_bytes:
        st.audio(audio_bytes, format="audio/mp3")

    st.markdown("---")
    st.markdown("**by hzanalyst**\n\nBooks available at:\nhttp://selar.com")

stages = cfg["stages"]
if is_female and "4.7a" in chapter:
    stages = [
        {"btn": "1. Raw Female Vocal", "title": "Stage 1: Raw Warm Female Vocal (Sub Rumble & 420Hz Boxiness)", "color": "#94a3b8", "glow": "rgba(148,163,184,0.22)", "hpf": 20, "lpf": 20000, "b1": {"f": 210, "g": 0.0, "q": 1.5, "label": "Sweet Warmth (210 Hz)"}, "b2": {"f": 420, "g": 0.0, "q": 2.6, "label": "Nasal / Box Cut (420 Hz)"}, "b3": {"f": 3800, "g": 0.0, "q": 1.6, "label": "Silky Presence (3.8 kHz)"}, "air": 0.0, "explanation": "RAW FEMALE VOCAL: Fundamental sits around 200Hz. Sub-100Hz rumble eats headroom while 420Hz buildup dulls natural sweetness."},
        {"btn": "2. 100Hz HPF & De-Box", "title": "Stage 2: 100 Hz High-Pass Filter & 420 Hz Clean Scoop", "color": "#f472b6", "glow": "rgba(244,114,182,0.28)", "hpf": 100, "lpf": 20000, "b1": {"f": 210, "g": 0.0, "q": 1.5, "label": "Sweet Warmth (210 Hz)"}, "b2": {"f": 420, "g": -4.5, "q": 2.8, "label": "Nasal / Box Cut (420 Hz)"}, "b3": {"f": 3800, "g": 0.0, "q": 1.6, "label": "Silky Presence (3.8 kHz)"}, "air": 0.0, "explanation": "CLEANING LOW END: 100Hz HPF clears stage rumble cleanly without touching the 200Hz female fundamental, while -4.5dB at 420Hz removes honk."},
        {"btn": "3. Sweet & Silky Master", "title": "Stage 3: 210 Hz Warmth + 3.8 kHz Silk & 12 kHz Air Sheen", "color": "#10b981", "glow": "rgba(16,185,129,0.32)", "hpf": 100, "lpf": 19000, "b1": {"f": 210, "g": 2.4, "q": 1.5, "label": "Sweet Warmth (210 Hz)"}, "b2": {"f": 420, "g": -4.5, "q": 2.8, "label": "Nasal / Box Cut (420 Hz)"}, "b3": {"f": 3800, "g": 3.0, "q": 1.5, "label": "Silky Presence (3.8 kHz)"}, "air": 3.2, "explanation": "SWEET STUDIO FINISH: +2.4dB at 210Hz adds lush body, +3.0dB at 3.8kHz brings intimate lyric clarity, and +3.2dB at 12kHz adds effortless air."}
    ]

html_code = build_studio_html({
    "part": part,
    "chapter": chapter,
    "voiceType": "female" if is_female else "male",
    "durationSec": duration_sec,
    "stages": stages,
    "script": script,
    "showScript": show_script,
    "audioB64": base64.b64encode(audio_bytes).decode("utf-8") if audio_bytes else "",
})

components.html(html_code, height=960, scrolling=True)
