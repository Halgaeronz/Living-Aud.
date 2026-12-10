---

### File 4 of 5: `studio_ui.py`
*(Short, clean HTML5 60fps canvas template with live explanations and your exact footer.)*

```python
import json

def build_studio_html(payload: dict) -> str:
    data_json = json.dumps(payload)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<style>
  :root {{ --bg:#090c10; --panel:#111620; --border:#1e293b; --text:#f8fafc; --muted:#94a3b8; --accent:#38bdf8; }}
  * {{ box-sizing:border-box; margin:0; padding:0; font-family:'Inter',sans-serif; }}
  body {{ background:var(--bg); color:var(--text); padding:12px; }}
  .topbar {{ display:flex; justify-content:space-between; align-items:center; gap:12px; background:var(--panel); border:1px solid var(--border); border-radius:12px; padding:14px 18px; margin-bottom:12px; }}
  .badge {{ font-size:10.5px; font-weight:700; color:#38bdf8; text-transform:uppercase; }}
  .topbar h1 {{ font-size:17px; font-weight:700; margin-top:2px; }}
  .topbar p {{ font-size:12px; color:var(--muted); margin-top:2px; }}
  .stage-controls {{ display:flex; gap:8px; flex-wrap:wrap; }}
  .stage-btn {{ background:#1a2232; color:#cbd5e1; border:1px solid var(--border); padding:9px 14px; border-radius:8px; font-size:12.5px; font-weight:600; cursor:pointer; transition:all 0.25s; }}
  .stage-btn.active {{ color:#050d17; font-weight:700; }}
  .workspace {{ display:grid; grid-template-columns:2.8fr 1.2fr; gap:12px; }}
  .card {{ background:var(--panel); border:1px solid var(--border); border-radius:12px; padding:14px; }}
  canvas {{ width:100%; height:330px; display:block; border-radius:8px; }}
  .explain-panel {{ margin-top:12px; padding:12px 15px; border-radius:8px; background:#0d131d; border-left:4px solid var(--accent); font-size:13px; line-height:1.55; color:#e2e8f0; }}
  .metrics-col {{ display:flex; flex-direction:column; gap:8px; }}
  .metric-box {{ background:#0d131d; border:1px solid var(--border); border-radius:8px; padding:10px 12px; }}
  .m-top {{ display:flex; justify-content:space-between; font-size:11px; color:var(--muted); font-weight:600; }}
  .m-val {{ font-size:14.5px; font-weight:700; margin-top:4px; color:#fff; }}
  .script-box {{ margin-top:12px; background:#0d131d; border:1px solid var(--border); border-radius:10px; padding:12px 16px; }}
  .script-title {{ font-size:11px; font-weight:700; color:#38bdf8; text-transform:uppercase; margin-bottom:5px; }}
  .script-body {{ font-size:13.5px; line-height:1.55; color:#cbd5e1; white-space:pre-wrap; }}
  .outro-bar {{ margin-top:12px; padding:11px 18px; border-radius:10px; background:linear-gradient(90deg,#0f172a,#1e293b); border:1px solid #334155; display:flex; justify-content:space-between; font-size:13.5px; font-weight:700; }}
  .outro-bar span {{ color:#38bdf8; }}
</style>
</head>
<body>
<div class="topbar">
  <div><div class="badge" id="part-badge"></div><h1 id="chapter-heading"></h1><p id="stage-heading"></p></div>
  <div class="stage-controls" id="stage-btns"></div>
</div>
<div class="workspace">
  <div class="card"><canvas id="studioCanvas"></canvas><div class="explain-panel" id="explain-box"></div></div>
  <div class="card"><div class="metrics-col" id="metrics-panel"></div></div>
</div>
<div class="script-box" id="script-container"><div class="script-title">🎙️ Adjustable Video Script</div><div class="script-body" id="script-text"></div></div>
<div class="outro-bar"><div>by <span>hzanalyst</span></div><div>books available at <span>http://selar.com</span></div></div>
<script>
const CFG = {data_json};
document.getElementById('part-badge').innerText = CFG.part;
document.getElementById('chapter-heading').innerText = CFG.chapter;
document.getElementById('script-text').innerText = CFG.script;
if (!CFG.showScript) document.getElementById('script-container').style.display = 'none';

const btnWrap = document.getElementById('stage-btns');
CFG.stages.forEach((st, idx) => {{
  const b = document.createElement('button'); b.className = 'stage-btn'; b.innerText = st.btn;
  b.onclick = () => activateStage(idx); btnWrap.appendChild(b);
}});

let stageIdx = 0, target = CFG.stages[0];
let s = {{ hpf:20, lpf:20000, b1f:110, b1g:0, b1q:1.4, b2f:320, b2g:0, b2q:2.8, b3f:4500, b3g:0, b3q:1.5, air:0 }};
const fmtDb = v => (v > 0 ? '+' : '') + v.toFixed(1) + ' dB';

function activateStage(idx) {{
  stageIdx = idx; target = CFG.stages[idx];
  document.querySelectorAll('.stage-btn').forEach((btn, i) => {{
    btn.classList.toggle('active', i === idx);
    btn.style.background = i === idx ? target.color : '#1a2232';
    btn.style.borderColor = i === idx ? target.color : '#1e293b';
  }});
  document.getElementById('stage-heading').innerText = target.title;
  const ex = document.getElementById('explain-box'); ex.innerText = target.explanation; ex.style.borderLeftColor = target.color;
  document.getElementById('metrics-panel').innerHTML = `
    <div class="metric-box"><div class="m-top"><span>HIGH-PASS FILTER</span><span>24 dB/oct</span></div><div class="m-val">${{target.hpf <= 22 ? 'Bypassed (20 Hz)' : target.hpf + ' Hz Active'}}</div></div>
    <div class="metric-box"><div class="m-top"><span>${{target.b1.label}}</span><span>Q: ${{target.b1.q}}</span></div><div class="m-val">${{fmtDb(target.b1.g)}}</div></div>
    <div class="metric-box"><div class="m-top"><span>${{target.b2.label}}</span><span>Q: ${{target.b2.q}}</span></div><div class="m-val">${{fmtDb(target.b2.g)}}</div></div>
    <div class="metric-box"><div class="m-top"><span>${{target.b3.label}}</span><span>Q: ${{target.b3.q}}</span></div><div class="m-val">${{fmtDb(target.b3.g)}}</div></div>
    <div class="metric-box"><div class="m-top"><span>AIR SHELF / LPF</span><span>Top End</span></div><div class="m-val">${{fmtDb(target.air)}} / ${{(target.lpf/1000).toFixed(1)}}kHz</div></div>`;
}}

if (CFG.autoAdvance) setInterval(() => activateStage((stageIdx + 1) % CFG.stages.length), 8000);

const canvas = document.getElementById('studioCanvas'), ctx = canvas.getContext('2d');
function resize() {{ const dpr = window.devicePixelRatio || 1, r = canvas.getBoundingClientRect(); canvas.width = r.width * dpr; canvas.height = r.height * dpr; ctx.scale(dpr, dpr); }}
window.addEventListener('resize', resize); resize();

const minF = Math.log10(20), maxF = Math.log10(20000);
const freqToX = (f, w) => ((Math.log10(f) - minF) / (maxF - minF)) * w;
const xToFreq = (x, w) => Math.pow(10, minF + (x / w) * (maxF - minF));
const dbToY = (db, h) => (h / 2) - (db / 15) * (h * 0.42);
const bell = (f, fc, g, q) => g * Math.exp(-Math.pow(Math.log2(f / fc), 2) / (1.1 / Math.max(0.5, q)));

function getEqGain(f) {{
  let db = 0;
  if (s.hpf > 22 && f < s.hpf * 1.5) db -= 24 * Math.log2(1 / Math.max(f / s.hpf, 0.12)) * 0.65;
  if (s.lpf < 19500 && f > s.lpf * 0.7) db -= 18 * Math.log2(Math.max(f / s.lpf, 1)) * 0.85;
  db += bell(f, s.b1f, s.b1g, s.b1q) + bell(f, s.b2f, s.b2g, s.b2q) + bell(f, s.b3f, s.b3g, s.b3q);
  if (f > 5500) db += s.air * Math.min(1, Math.log2(f / 5500) / 1.3);
  return Math.max(-24, Math.min(14, db));
}}

let t = 0;
function drawLoop() {{
  const w = canvas.getBoundingClientRect().width, h = canvas.getBoundingClientRect().height, k = 0.08; t += 0.055;
  s.hpf += (target.hpf - s.hpf)*k; s.lpf += (target.lpf - s.lpf)*k;
  s.b1f += (target.b1.f - s.b1f)*k; s.b1g += (target.b1.g - s.b1g)*k; s.b1q += (target.b1.q - s.b1q)*k;
  s.b2f += (target.b2.f - s.b2f)*k; s.b2g += (target.b2.g - s.b2g)*k; s.b2q += (target.b2.q - s.b2q)*k;
  s.b3f += (target.b3.f - s.b3f)*k; s.b3g += (target.b3.g - s.b3g)*k; s.b3q += (target.b3.q - s.b3q)*k;
  s.air += (target.air - s.air)*k;
  ctx.clearRect(0, 0, w, h);

  [30,60,110,200,320,600,1000,2400,4500,10000,16000].forEach(f => {{
    const x = freqToX(f, w); ctx.strokeStyle = '#1b2434'; ctx.beginPath(); ctx.moveTo(x, 10); ctx.lineTo(x, h - 22); ctx.stroke();
    ctx.fillStyle = '#64748b'; ctx.font = '10.5px sans-serif'; ctx.fillText(f >= 1000 ? (f/1000)+'k' : f+'Hz', x - 11, h - 7);
  }});
  [-12,-6,0,6,12].forEach(db => {{
    const y = dbToY(db, h); ctx.strokeStyle = db === 0 ? '#334155' : '#1b2434'; ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(w, y); ctx.stroke();
    ctx.fillStyle = '#64748b'; ctx.fillText((db>0?'+':'')+db+'dB', 6, y - 4);
  }});

  ctx.beginPath(); ctx.moveTo(0, h - 22);
  for (let x = 0; x <= w; x += 4) {{
    const f = xToFreq(x, w);
    let raw = -13 + Math.exp(-Math.pow(Math.log2(f / 105), 2) / 0.24) * 11.5 + Math.exp(-Math.pow(Math.log2(f / 320), 2) / 0.22) * 7.8 + Math.exp(-Math.pow(Math.log2(f / 3200), 2) / 0.65) * 4.5;
    if (f < 75) raw += (75 - f) * 0.12;
    const motion = Math.sin(t + f * 0.015) * 1.4 + Math.cos(t * 1.6 + x * 0.04) * 1.0;
    ctx.lineTo(x, Math.min(h - 22, Math.max(14, dbToY(raw + motion + getEqGain(f), h))));
  }}
  ctx.lineTo(w, h - 22); ctx.closePath(); ctx.fillStyle = target.glow; ctx.fill();

  ctx.beginPath();
  for (let x = 0; x <= w; x += 2) {{ const y = dbToY(getEqGain(xToFreq(x, w)), h); x === 0 ? ctx.moveTo(x, y) : ctx.lineTo(x, y); }}
  ctx.strokeStyle = target.color; ctx.lineWidth = 3.2; ctx.shadowColor = target.color; ctx.shadowBlur = 10; ctx.stroke(); ctx.shadowBlur = 0;
  requestAnimationFrame(drawLoop);
}}
activateStage(0); drawLoop();
</script>
</body>
</html>"""
