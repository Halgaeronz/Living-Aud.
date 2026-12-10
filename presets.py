CUSTOM_PRESETS = {
    "4.7a Mixing Deep Male Voice (Pastor / Lead)": {
        "mode": "eq",
        "voice_profile": "male_deep",
        "stages": [
            {
                "btn": "1. Raw Deep Voice",
                "title": "Stage 1: Raw Deep Male Vocal Input (Rumble & Chest Boom)",
                "color": "#94a3b8",
                "glow": "rgba(148, 163, 184, 0.22)",
                "hpf": 20, "lpf": 20000,
                "b1": {"f": 110, "g": 0.0, "q": 1.4, "label": "Chest Warmth (110 Hz)"},
                "b2": {"f": 320, "g": 0.0, "q": 2.8, "label": "Boxiness Cut (320 Hz)"},
                "b3": {"f": 4500, "g": 0.0, "q": 1.5, "label": "Articulation (4.5 kHz)"},
                "air": 0.0,
                "explanation": "RAW MALE VOCAL: Heavy fundamental energy around 105Hz, proximity boom at 150–250Hz, and boxy room resonance at 320Hz clouding speech clarity."
            },
            {
                "btn": "2. HPF + De-Mud",
                "title": "Stage 2: 80 Hz High-Pass Filter & 320 Hz Boxiness Cut",
                "color": "#38bdf8",
                "glow": "rgba(56, 189, 248, 0.30)",
                "hpf": 80, "lpf": 20000,
                "b1": {"f": 110, "g": 0.0, "q": 1.4, "label": "Chest Warmth (110 Hz)"},
                "b2": {"f": 320, "g": -5.2, "q": 3.0, "label": "Boxiness Cut (320 Hz)"},
                "b3": {"f": 4500, "g": 0.0, "q": 1.5, "label": "Articulation (4.5 kHz)"},
                "air": 0.0,
                "explanation": "CLEANING LOW MIDS: 80Hz HPF (24dB/oct) removes mic rumble without thinning the voice. Cutting -5.2dB at 320Hz removes nasal/cardboard mud."
            },
            {
                "btn": "3. Broadcast Authority",
                "title": "Stage 3: Controlled Chest + 4.5 kHz Presence & 10 kHz Air",
                "color": "#10b981",
                "glow": "rgba(16, 185, 129, 0.32)",
                "hpf": 80, "lpf": 18000,
                "b1": {"f": 110, "g": 2.6, "q": 1.4, "label": "Chest Warmth (110 Hz)"},
                "b2": {"f": 320, "g": -5.2, "q": 3.0, "label": "Boxiness Cut (320 Hz)"},
                "b3": {"f": 4500, "g": 3.4, "q": 1.5, "label": "Articulation (4.5 kHz)"},
                "air": 2.5,
                "explanation": "AUTHORITATIVE MIX: +2.6dB at 110Hz locks in chest authority, +3.4dB at 4.5kHz cuts over keys/pads, and +2.5dB shelf at 10kHz adds studio air."
            }
        ],
        "script": (
            "A deep male voice already has natural bass—your job is to clean the mud so authority shines through.\n\n"
            "First, roll off sub-80 Hertz rumble and scoop out 320 Hertz boxiness.\n\n"
            "Then lift 110 Hertz for warmth and 4.5 kilohertz so every word lands clearly in the back row.\n\n"
            "by hzanalyst, books available at http://selar.com"
        )
    },
    "4.7b Mixing Talking Drum (Gangan)": {
        "mode": "eq",
        "voice_profile": "talking_drum",
        "stages": [
            {
                "btn": "1. Raw Talking Drum",
                "title": "Stage 1: Raw Talking Drum Mic (Bleed & Boxy Ring)",
                "color": "#94a3b8",
                "glow": "rgba(148, 163, 184, 0.22)",
                "hpf": 20, "lpf": 20000,
                "b1": {"f": 160, "g": 0.0, "q": 1.8, "label": "Pitch Body (160 Hz)"},
                "b2": {"f": 450, "g": 0.0, "q": 2.5, "label": "Shell Ring (450 Hz)"},
                "b3": {"f": 3200, "g": 0.0, "q": 1.8, "label": "Stick Attack (3.2 kHz)"},
                "air": 0.0,
                "explanation": "RAW GANGAN SIGNAL: Sub-100Hz kick/bass bleed muddies pitch glides, while hollow shell resonance around 450Hz masks the melodic talking tone."
            },
            {
                "btn": "2. Sub-Bleed & Shell Cut",
                "title": "Stage 2: 95 Hz High-Pass & 450 Hz Shell Attenuation",
                "color": "#38bdf8",
                "glow": "rgba(56, 189, 248, 0.30)",
                "hpf": 95, "lpf": 14000,
                "b1": {"f": 160, "g": 0.0, "q": 1.8, "label": "Pitch Body (160 Hz)"},
                "b2": {"f": 450, "g": -4.5, "q": 2.6, "label": "Shell Ring (450 Hz)"},
                "b3": {"f": 3200, "g": 0.0, "q": 1.8, "label": "Stick Attack (3.2 kHz)"},
                "air": 0.0,
                "explanation": "ISOLATING THE DRUM: 95Hz HPF blocks kick/bass bleed. Cutting -4.5dB at 450Hz removes woody shell resonance so pitch bends speak clearly."
            },
            {
                "btn": "3. Melodic Punch & Snap",
                "title": "Stage 3: 160 Hz Pitch Fundamental + 3.2 kHz Stick Snap",
                "color": "#10b981",
                "glow": "rgba(16, 185, 129, 0.32)",
                "hpf": 95, "lpf": 14000,
                "b1": {"f": 160, "g": 3.5, "q": 1.8, "label": "Pitch Body (160 Hz)"},
                "b2": {"f": 450, "g": -4.5, "q": 2.6, "label": "Shell Ring (450 Hz)"},
                "b3": {"f": 3200, "g": 4.0, "q": 1.8, "label": "Stick Attack (3.2 kHz)"},
                "air": 0.0,
                "explanation": "LIVE MIX TRANSLATION: +3.5dB at 160Hz gives weight to squeezed notes, while +4.0dB at 3.2kHz brings out crisp curved-stick attack."
            }
        ],
        "script": (
            "The talking drum is a melodic percussion instrument—it must speak like a voice in the mix.\n\n"
            "High-pass at 95 Hertz, dip 450 Hertz shell ring, and boost 160 Hertz and 3.2 kilohertz for pitch and stick snap.\n\n"
            "by hzanalyst, books available at http://selar.com"
        )
    },
    "1.7 Echo, Reverb & Feedback Science": {
        "mode": "eq",
        "voice_profile": "feedback_ring",
        "stages": [
            {
                "btn": "1. Room Ringing",
                "title": "Stage 1: Acoustic Coupling & Feedback Spikes",
                "color": "#f43f5e",
                "glow": "rgba(244, 63, 94, 0.28)",
                "hpf": 80, "lpf": 18000,
                "b1": {"f": 250, "g": 0.0, "q": 8.0, "label": "Room Mode (250 Hz)"},
                "b2": {"f": 2400, "g": 0.0, "q": 10.0, "label": "Horn Ring (2.4 kHz)"},
                "b3": {"f": 6300, "g": 0.0, "q": 8.0, "label": "High Ring (6.3 kHz)"},
                "air": 0.0,
                "explanation": "FEEDBACK LOOP: Speaker energy re-entering an open mic locks room modes at 250Hz and 2.4kHz into continuous oscillation."
            },
            {
                "btn": "2. Surgical Notch",
                "title": "Stage 2: High-Q Parametric Notch Cuts",
                "color": "#f59e0b",
                "glow": "rgba(245, 158, 11, 0.28)",
                "hpf": 100, "lpf": 16000,
                "b1": {"f": 250, "g": -7.5, "q": 8.5, "label": "Room Mode (250 Hz)"},
                "b2": {"f": 2400, "g": -9.0, "q": 10.0, "label": "Horn Ring (2.4 kHz)"},
                "b3": {"f": 6300, "g": -5.5, "q": 8.5, "label": "High Ring (6.3 kHz)"},
                "air": 0.0,
                "explanation": "SURGICAL CONTROL: Narrow high-Q notch cuts (-7.5dB to -9dB) break oscillation without hollowing out the vocal."
            },
            {
                "btn": "3. Stable Headroom",
                "title": "Stage 3: Controlled Decay & Clean Headroom",
                "color": "#10b981",
                "glow": "rgba(16, 185, 129, 0.30)",
                "hpf": 110, "lpf": 15000,
                "b1": {"f": 250, "g": -7.5, "q": 8.5, "label": "Room Mode (250 Hz)"},
                "b2": {"f": 2400, "g": -9.0, "q": 10.0, "label": "Horn Ring (2.4 kHz)"},
                "b3": {"f": 6300, "g": -5.5, "q": 8.5, "label": "High Ring (6.3 kHz)"},
                "air": -1.0,
                "explanation": "GAIN BEFORE FEEDBACK: With room modes notched and bandwidth bounded, you gain +6dB of clean vocal headroom."
            }
        ],
        "script": (
            "Feedback happens when speaker sound loops back into a mic faster than the room absorbs it.\n\n"
            "Identify the exact ringing frequency and apply a narrow surgical notch instead of pulling down master volume.\n\n"
            "by hzanalyst, books available at http://selar.com"
        )
    }
}

def get_chapter_config(chapter_name: str) -> dict:
    if chapter_name in CUSTOM_PRESETS:
        return CUSTOM_PRESETS[chapter_name]
    return {
        "mode": "eq",
        "voice_profile": "male_deep",
        "stages": [
            {
                "btn": "1. Raw Input",
                "title": f"Stage 1: Unprocessed Signal ({chapter_name})",
                "color": "#94a3b8",
                "glow": "rgba(148, 163, 184, 0.22)",
                "hpf": 20, "lpf": 20000,
                "b1": {"f": 110, "g": 0.0, "q": 1.4, "label": "Low Band (110 Hz)"},
                "b2": {"f": 350, "g": 0.0, "q": 2.4, "label": "Low-Mid Band (350 Hz)"},
                "b3": {"f": 4000, "g": 0.0, "q": 1.5, "label": "Presence Band (4 kHz)"},
                "air": 0.0,
                "explanation": f"BASELINE SIGNAL: Observing raw frequency balance and room interaction for {chapter_name} prior to filtering."
            },
            {
                "btn": "2. Filter & De-Mud",
                "title": f"Stage 2: High-Pass Filter & Mud Attenuation ({chapter_name})",
                "color": "#38bdf8",
                "glow": "rgba(56, 189, 248, 0.30)",
                "hpf": 80, "lpf": 18000,
                "b1": {"f": 110, "g": 0.0, "q": 1.4, "label": "Low Band (110 Hz)"},
                "b2": {"f": 350, "g": -4.5, "q": 2.5, "label": "Low-Mid Cut (350 Hz)"},
                "b3": {"f": 4000, "g": 0.0, "q": 1.5, "label": "Presence Band (4 kHz)"},
                "air": 0.0,
                "explanation": "SUBTRACTIVE CLEANUP: 80Hz High-Pass Filter removes sub-rumble while a -4.5dB bell cut at 350Hz eliminates low-mid mud."
            },
            {
                "btn": "3. Live Master",
