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

    cfg = get_chapter_config(chapter)

    st.markdown("---")
    st.markdown("### 📝 Adjustable Video Script")
    script = st.text_area("Script", value=cfg["script"], height=220, label_visibility="collapsed")

    c1, c2 = st.columns(2)
    show_script = c1.toggle("Show Script", value=True)
    auto_play = c2.toggle("Auto-Play (8s)", value=False)

    st.markdown("---")
    st.markdown("**by hzanalyst**\n\nBooks available at:\nhttp://selar.com")

html_code = build_studio_html({
    "part": part,
    "chapter": chapter,
    "stages": cfg["stages"],
    "script": script,
    "showScript": show_script,
    "autoAdvance": auto_play,
})

components.html(html_code, height=720, scrolling=False)
