import streamlit as st
import streamlit.components.v1 as components
from toc_index import FULL_TOC_INDEX
from presets import get_chapter_config
from studio_ui import build_studio_html

st.set_page_config(
    page_title="THE SOUND IS LIVE — Hzanalyst Video Studio",
    page_icon="🎛️",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    "<style>#MainMenu,footer{visibility:hidden;}.block-container{padding-top:1rem;padding-bottom:0.5rem;}</style>",
    unsafe_allow_html=True,
)

with st.sidebar:
    st.markdown("## 🎛️ THE SOUND IS LIVE")
    st.caption("Oluyomi Abayomi E. O. (**Hzanalyst**)")

    part = st.selectbox("📂 1. Select Part", list(FULL_TOC_INDEX.keys()), index=4)
    chapters = FULL_TOC_INDEX[part]
    default_idx = 6 if "4.7a Mixing Deep Male Voice (Pastor / Lead)" in chapters else 0
    chapter = st.selectbox("📖 2. Select Chapter", chapters, index=default_idx)

    voice_choice = st.selectbox(
        "🎙️ 3. Vocal Profile (EQ & Spectrum)",
        ["Deep Male Voice (Rich & Authoritative)", "Warm & Sweet Female Voice (Silky & Clear)"],
        index=0,
    )

    duration_sec = st.slider("⏱️ Video Length (Seconds)", min_value=40, max_value=120, value=60, step=10)

    cfg = get_chapter_config(chapter)

    st.markdown("---")
    st.markdown("### 📝 Adjustable Video Script")
    script = st.text_area("Script", value=cfg["script"], height=200, label_visibility="collapsed")
    show_script = st.toggle("Show Script on Video", value=True)

    st.markdown("---")
    st.markdown("**by hzanalyst**\n\nBooks available at:\nhttp://selar.com")

# Swap vocal EQ targets automatically when Female Voice is selected
stages = cfg["stages"]
if "Female" in voice_choice and "4.7a" in chapter:
    stages = [
        {
            "btn": "1. Raw Female Vocal",
            "title": "Stage 1: Raw Warm Female Vocal (Sub Rumble & 240Hz Boxiness)",
            "color": "#94a3b8", "glow": "rgba(148, 163, 184, 0.22)",
            "hpf": 20, "lpf": 20000,
            "b1": {"f": 210, "g": 0.0, "q": 1.5, "label": "Sweet Warmth (210 Hz)"},
            "b2": {"f": 420, "g": 0.0, "q": 2.6, "label": "Nasal / Box Cut (420 Hz)"},
            "b3": {"f": 3800, "g": 0.0, "q": 1.6, "label": "Silky Presence (3.8 kHz)"},
            "air": 0.0,
            "explanation": "RAW FEMALE VOCAL: Fundamental sits around 200Hz. Sub-100Hz stage rumble eats headroom while 420Hz buildup dulls natural sweetness."
        },
        {
            "btn": "2. 100Hz HPF & De-Box",
            "title": "Stage 2: 100 Hz High-Pass Filter & 420 Hz Clean Scoop",
            "color": "#f472b6", "glow": "rgba(244, 114, 182, 0.28)",
            "hpf": 100, "lpf": 20000,
            "b1": {"f": 210, "g": 0.0, "q": 1.5, "label": "Sweet Warmth (210 Hz)"},
            "b2": {"f": 420, "g": -4.5, "q": 2.8, "label": "Nasal / Box Cut (420 Hz)"},
            "b3": {"f": 3800, "g": 0.0, "q": 1.6, "label": "Silky Presence (3.8 kHz)"},
            "air": 0.0,
            "explanation": "CLEANING THE LOW END: A 100Hz HPF clears stage rumble cleanly without touching the 200Hz female fundamental, while -4.5dB at 420Hz removes honk."
        },
        {
            "btn": "3. Sweet & Silky Master",
            "title": "Stage 3: 210 Hz Warmth + 3.8 kHz Silk & 12 kHz Air Sheen",
            "color": "#10b981", "glow": "rgba(16, 185, 129, 0.32)",
            "hpf": 100, "lpf": 19000,
            "b1": {"f": 210, "g": 2.4, "q": 1.5, "label": "Sweet Warmth (210 Hz)"},
            "b2": {"f": 420, "g": -4.5, "q": 2.8, "label": "Nasal / Box Cut (420 Hz)"},
            "b3": {"f": 3800, "g": 3.0, "q": 1.5, "label": "Silky Presence (3.8 kHz)"},
            "air": 3.2,
            "explanation": "SWEET STUDIO FINISH: +2.4dB at 210Hz adds lush body, +3.0dB at 3.8kHz brings intimate lyric clarity, and +3.2dB at 12kHz adds effortless air."
        }
    ]

html_code = build_studio_html({
    "part": part,
    "chapter": chapter,
    "voiceType": "female" if "Female" in voice_choice else "male",
    "durationSec": duration_sec,
    "stages": stages,
    "script": script,
    "showScript": show_script,
})

components.html(html_code, height=740, scrolling=False)
