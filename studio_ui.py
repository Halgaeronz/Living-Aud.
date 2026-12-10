import json

def build_studio_html(payload: dict) -> str:
    data_json = json.dumps(payload)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<style>
  * {{ box-sizing:border-box; margin:0; padding:0; font-family:sans-serif; }}
  body {{ background:#090c10; color:#f8fafc; padding:10px; }}
  .bar {{ display:flex; gap:8px; flex-wrap:wrap; margin-bottom:10px; align-items:center; }}
  button {{ border:none; border-radius:8px; padding:9px 14px; font-size:12.5px; font-weight:700; cursor:pointer; }}
  .st-btn {{ background:#1e293b; color:#cbd5e1; }}
  .st-btn.active {{ color:#050d17; }}
  .gen-btn {{ background:#ef4444; color:#fff; }}
  .stop-btn {{ background:#f59e0b; color:#050d17; display:none; }}
  canvas {{ width:100%; aspect-ratio:16/9; background:#0b0f17; border:1px solid #1e293b; border-radius:12px; display:block; }}
  .yt-box {{ display:none; margin-top:14px; background:#0f141d; border:1px solid #334155; border-radius:12px; padding:12px; }}
  .yt-head {{ display:flex; justify-content:space-between; align-items:center; margin-bottom:8px; flex-wrap:wrap; gap:8px; }}
  .yt-title {{ font-size:13px; font-weight:700; color:#38bdf8; }}
  .dl-btn {{ background:#10b981; color:#041f15; text-decoration:none; padding:8px 14px; border-radius:8px; font-size:12.5px; font-weight:700; display:inline-block; }}
  video {{ width:100%; border-radius:8px; background:#000; }}
</style>
</head>
<body>

<div class="bar" id="controls"></div>
<canvas id="vidCanvas" width="1280" height="720"></canvas>

<div class="yt-box" id="ytPlayerBox">
  <div class="yt-head">
    <span class="yt-title" id="ytStatus">✅ Video Ready — Watch or Download</span>
    <a class="dl-btn" id="downloadLink" download="hzanalyst_lesson.webm">⬇ Download Video</a>
  </div>
  <video id="previewVideo" controls playsinline></video>
</div>

<script>
const CFG = {data_json};
const controls = document.getElementById('controls');
const canvas = document.getElementById('vidCanvas');
const ctx = canvas.getContext('2d');

let stageIdx = 0, target = CFG.stages[0], isGenerating = false, recorder = null, timers = Array.of();

CFG.stages.forEach((st, idx) => {{
  const b = document.createElement('button');
  b.className = 'st-btn'; b.innerText = st.btn;
  b.onclick = () => {{ if (!isGenerating) setStage(idx); }};
  controls.appendChild(b);
}});

const genBtn = document.createElement('button');
genBtn.className = 'gen-btn';
genBtn.innerText = '🎬 Generate Video (' + CFG.durationSec + 's)';
genBtn.onclick = startVideo;
controls.appendChild(genBtn);

const stopBtn = document.createElement('button');
stopBtn.className = 'stop-btn';
stopBtn.innerText = '⏹ Finish Now';
stopBtn.onclick = () => {{ if (recorder && recorder.state === 'recording') recorder.stop(); }};
controls.appendChild(stopBtn);

function setStage(idx) {{
  stageIdx = idx; target = CFG.stages[idx];
  document.querySelectorAll('.st-btn').forEach((b, i) => {{
    b.classList.toggle('active', i === idx);
    b.style.background = i === idx ? target.color : '#1e293b';
  }});
}}

let s = {{ hpf:20, lpf:20000, b1f:110, b1g:0, b1q:1.4, b2f:320, b2g:0, b2q:2.8, b3f:4500, b3g:0, b3q:1.5, air:0 }};
const minF = Math.log10(20), maxF = Math.log10(20000);
const freqToX = (f, x0, w) => x0 + ((Math.log10(f) - minF) / (maxF - minF)) * w;
const xToFreq = (x, x0, w) => Math.pow(10, minF + ((x - x0) / w) * (maxF - minF));
const dbToY = (db, y0, h) => y0 + (h / 2) - (db / 15) * (h * 0.42);
const bell = (f, fc, g, q) => g * Math.exp(-Math.pow(Math.log2(f / fc), 2) / (1.1 / Math.max(0.5, q)));

function getEqGain(f) {{
  let db = 0;
  if (s.hpf > 22 && f < s.hpf * 1.5) db -= 24 * Math.log2(1 / Math.max(f / s.hpf, 0.12)) * 0.65;
  if (s.lpf < 19500 && f > s.lpf * 0.7) db -= 18 * Math.log2(Math.max(f / s.lpf, 1)) * 0.85;
  db += bell(f, s.b1f, s.b1g, s.b1q) + bell(f, s.b2f, s.b2g, s.b2q) + bell(f, s.b3f, s.b3g, s.b3q);
  if (f > 5500) db += s.air * Math.min(1, Math.log2(f / 5500) / 1.3);
  return Math.max(-24, Math.min(14, db));
}}

function wrapText(text, x, y, maxW, lineH, maxLines) {{
  const words = text.split(' ');
  let line = '', count = 0;
  for (let n = 0; n < words.length; n++) {{
    const test = line + words[n] + ' ';
    if (ctx.measureText(test).width > maxW && n > 0) {{
      ctx.fillText(line, x, y); line = words[n] + ' '; y += lineH; count++;
      if (count >= maxLines) return;
    }} else {{ line = test; }}
  }}
  ctx.fillText(line, x, y);
}}

const GRID_F = Array.of(30, 60, 110, 210, 320, 600, 1000, 2400, 4500, 10000, 16000);
const GRID_DB = Array.of(-12, -6, 0, 6, 12);
let t = 0, recStart = 0;

function drawFrame() {{
  const W = 1280, H = 720, k = 0.08; t += 0.06;
  s.hpf += (target.hpf - s.hpf)*k; s.lpf += (target.lpf - s.lpf)*k;
  s.b1f += (target.b1.f - s.b1f)*k; s.b1g += (target.b1.g - s.b1g)*k; s.b1q += (target.b1.q - s.b1q)*k;
  s.b2f += (target.b2.f - s.b2f)*k; s.b2g += (target.b2.g - s.b2g)*k; s.b2q += (target.b2.q - s.b2q)*k;
  s.b3f += (target.b3.f - s.b3f)*k; s.b3g += (target.b3.g - s.b3g)*k; s.b3q += (target.b3.q - s.b3q)*k;
  s.air += (target.air - s.air)*k;

  ctx.fillStyle = '#090d14'; ctx.fillRect(0, 0, W, H);
  ctx.fillStyle = '#111827'; ctx.fillRect(24, 18, W - 48, 76);

  const vBadge = CFG.voiceType === 'female' ? 'WARM FEMALE VOCAL' : 'DEEP MALE VOCAL';
  ctx.fillStyle = CFG.voiceType === 'female' ? '#f472b6' : '#38bdf8';
  ctx.font = 'bold 13px sans-serif';
  ctx.fillText(CFG.part.toUpperCase() + '   •   ' + vBadge, 42, 42);
  ctx.fillStyle = '#ffffff'; ctx.font = 'bold 21px sans-serif';
  ctx.fillText(target.title, 42, 72);

  const gx = 24, gy = 108, gw = 860, gh = 390;
  ctx.fillStyle = '#0f1522'; ctx.fillRect(gx, gy, gw, gh);
  ctx.strokeStyle = '#1e293b'; ctx.lineWidth = 2; ctx.strokeRect(gx, gy, gw, gh);

  GRID_F.forEach(f => {{
    const x = freqToX(f, gx, gw); ctx.strokeStyle = '#1b2434'; ctx.lineWidth = 1;
    ctx.beginPath(); ctx.moveTo(x, gy); ctx.lineTo(x, gy + gh - 26); ctx.stroke();
    ctx.fillStyle = '#64748b'; ctx.font = '12px sans-serif';
    ctx.fillText(f >= 1000 ? (f/1000)+'k' : f+'Hz', x - 14, gy + gh - 8);
  }});
  GRID_DB.forEach(db => {{
    const y = dbToY(db, gy, gh - 26); ctx.strokeStyle = db === 0 ? '#334155' : '#1b2434';
    ctx.beginPath(); ctx.moveTo(gx, y); ctx.lineTo(gx + gw, y); ctx.stroke();
    ctx.fillStyle = '#64748b'; ctx.fillText((db>0?'+':'')+db+'dB', gx + 8, y - 4);
  }});

  // Vocal Spectrum Analyzer (Male ~105Hz fundamental vs Female ~205Hz fundamental)
  const f0 = CFG.voiceType === 'female' ? 205 : 105;
  const mudF = CFG.voiceType === 'female' ? 420 : 320;
  ctx.beginPath(); ctx.moveTo(gx, gy + gh - 26);
  for (let x = gx; x <= gx + gw; x += 4) {{
    const f = xToFreq(x, gx, gw);
    let raw = -13 + Math.exp(-Math.pow(Math.log2(f / f0), 2) / 0.24) * 11.5
                  + Math.exp(-Math.pow(Math.log2(f / mudF), 2) / 0.22) * 7.8
                  + Math.exp(-Math.pow(Math.log2(f / 3600), 2) / 0.65) * 5.0;
    if (f < 85) raw += (85 - f) * 0.11;
    const motion = Math.sin(t + f * 0.015) * 1.5 + Math.cos(t * 1.6 + x * 0.04) * 1.1;
    ctx.lineTo(x, Math.min(gy + gh - 26, Math.max(gy + 10, dbToY(raw + motion + getEqGain(f), gy, gh - 26))));
  }}
  ctx.lineTo(gx + gw, gy + gh - 26); ctx.closePath(); ctx.fillStyle = target.glow; ctx.fill();

  ctx.beginPath();
  for (let x = gx; x <= gx + gw; x += 2) {{
    const y = dbToY(getEqGain(xToFreq(x, gx, gw)), gy, gh - 26);
    x === gx ? ctx.moveTo(x, y) : ctx.lineTo(x, y);
  }}
  ctx.strokeStyle = target.color; ctx.lineWidth = 4; ctx.stroke();

  const rx = 900, rw = 356, fmt = v => (v > 0 ? '+' : '') + v.toFixed(1) + ' dB';
  const cards = Array.of(
    {{ k: 'HIGH-PASS FILTER', v: target.hpf <= 22 ? 'Bypassed (20 Hz)' : target.hpf + ' Hz (24dB/oct)' }},
    {{ k: target.b1.label, v: fmt(target.b1.g) + '  (Q: ' + target.b1.q + ')' }},
    {{ k: target.b2.label, v: fmt(target.b2.g) + '  (Q: ' + target.b2.q + ')' }},
    {{ k: target.b3.label, v: fmt(target.b3.g) + '  (Q: ' + target.b3.q + ')' }},
    {{ k: 'AIR SHELF & LPF', v: fmt(target.air) + '  |  LPF ' + (target.lpf/1000).toFixed(1) + 'kHz' }}
  );
  cards.forEach((c, i) => {{
    const cy = 108 + i * 79;
    ctx.fillStyle = '#111827'; ctx.fillRect(rx, cy, rw, 70);
    ctx.fillStyle = '#94a3b8'; ctx.font = 'bold 12px sans-serif'; ctx.fillText(c.k.toUpperCase(), rx + 14, cy + 24);
    ctx.fillStyle = '#ffffff'; ctx.font = 'bold 18px sans-serif'; ctx.fillText(c.v, rx + 14, cy + 52);
  }});

  ctx.fillStyle = '#111827'; ctx.fillRect(24, 512, W - 48, 134);
  ctx.fillStyle = target.color; ctx.fillRect(24, 512, 8, 134);
  ctx.fillStyle = '#f8fafc'; ctx.font = 'bold 16px sans-serif';
  wrapText(target.explanation, 46, 540, W - 90, 22, 2);

  if (CFG.showScript) {{
    ctx.fillStyle = '#94a3b8'; ctx.font = '14px sans-serif';
    wrapText('SCRIPT: ' + CFG.script.replace(/\\n+/g, ' '), 46, 595, W - 90, 20, 2);
  }}

  // Progress Bar at bottom of video frame during generation
  if (isGenerating) {{
    const pct = Math.min(1, (Date.now() - recStart) / (CFG.durationSec * 1000));
    ctx.fillStyle = target.color; ctx.fillRect(24, 650, (W - 48) * pct, 5);
  }}

  ctx.fillStyle = '#1e293b'; ctx.fillRect(24, 658, W - 48, 44);
  ctx.fillStyle = '#ffffff'; ctx.font = 'bold 16px sans-serif'; ctx.fillText('by hzanalyst', 42, 686);
  ctx.fillStyle = '#38bdf8'; ctx.fillText('books available at http://selar.com', 740, 686);

  requestAnimationFrame(drawFrame);
}}

function startVideo() {{
  if (isGenerating) return;
  isGenerating = true; recStart = Date.now();
  genBtn.style.display = 'none'; stopBtn.style.display = 'inline-block';
  document.getElementById('ytPlayerBox').style.display = 'block';
  document.getElementById('ytStatus').innerText = '⏺ Recording ' + CFG.durationSec + 's HD Video...';

  const stream = canvas.captureStream(30);
  recorder = new MediaRecorder(stream, {{ mimeType: 'video/webm' }});
  const chunks = Array.of();
  recorder.ondataavailable = e => {{ if (e.data.size > 0) chunks.push(e.data); }};
