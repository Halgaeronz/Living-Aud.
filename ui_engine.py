JS_ENGINE = """
const controls = document.getElementById('controls');
const canvas = document.getElementById('vidCanvas');
const ctx = canvas.getContext('2d');
let stageIdx = 0, target = CFG.stages[0], isGenerating = false, recorder = null, timers = Array.of();

CFG.stages.forEach((st, idx) => {
  const b = document.createElement('button');
  b.className = 'st-btn'; b.innerText = st.btn;
  b.onclick = () => { if (!isGenerating) setStage(idx); };
  controls.appendChild(b);
});

const genBtn = document.createElement('button');
genBtn.className = 'gen-btn';
genBtn.innerText = 'Generate Video (' + CFG.durationSec + 's)';
genBtn.onclick = startVideo;
controls.appendChild(genBtn);

const stopBtn = document.createElement('button');
stopBtn.className = 'stop-btn';
stopBtn.innerText = 'Finish Now';
stopBtn.onclick = () => { if (recorder && recorder.state === 'recording') recorder.stop(); };
controls.appendChild(stopBtn);

function setStage(idx) {
  stageIdx = idx; target = CFG.stages[idx];
  document.querySelectorAll('.st-btn').forEach((b, i) => {
    b.classList.toggle('active', i === idx);
    b.style.background = i === idx ? target.color : '#1e293b';
  });
}

let s = { hpf:20, lpf:20000, b1f:110, b1g:0, b1q:1.4, b2f:320, b2g:0, b2q:2.8, b3f:4500, b3g:0, b3q:1.5, air:0 };
const minF = Math.log10(20), maxF = Math.log10(20000);
const freqToX = (f, x0, w) => x0 + ((Math.log10(f) - minF) / (maxF - minF)) * w;
const xToFreq = (x, x0, w) => Math.pow(10, minF + ((x - x0) / w) * (maxF - minF));
const dbToY = (db, y0, h) => y0 + (h / 2) - (db / 15) * (h * 0.42);
const bell = (f, fc, g, q) => g * Math.exp(-Math.pow(Math.log2(f / fc), 2) / (1.1 / Math.max(0.5, q)));

function getEqGain(f) {
  let db = 0;
  if (s.hpf > 22 && f < s.hpf * 1.5) db -= 24 * Math.log2(1 / Math.max(f / s.hpf, 0.12)) * 0.65;
  if (s.lpf < 19500 && f > s.lpf * 0.7) db -= 18 * Math.log2(Math.max(f / s.lpf, 1)) * 0.85;
  db += bell(f, s.b1f, s.b1g, s.b1q) + bell(f, s.b2f, s.b2g, s.b2q) + bell(f, s.b3f, s.b3g, s.b3q);
  if (f > 5500) db += s.air * Math.min(1, Math.log2(f / 5500) / 1.3);
  return Math.max(-24, Math.min(14, db));
}

function wrapText(text, x, y, maxW, lineH, maxLines) {
  const words = text.split(' ');
  let line = '', count = 0;
  for (let n = 0; n < words.length; n++) {
    const test = line + words[n] + ' ';
    if (ctx.measureText(test).width > maxW && n > 0) {
      ctx.fillText(line, x, y); line = words[n] + ' '; y += lineH; count++;
      if (count >= maxLines) return;
    } else { line = test; }
  }
  ctx.fillText(line, x, y);
}
"""
