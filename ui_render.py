JS_RENDER = """
const GRID_F = Array.of(30, 60, 110, 210, 320, 600, 1000, 2400, 4500, 10000, 16000);
const GRID_DB = Array.of(-12, -6, 0, 6, 12);
let t = 0, recStart = 0;

function drawFrame() {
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
  ctx.fillText(CFG.part.toUpperCase() + '   |   ' + vBadge, 42, 42);
  ctx.fillStyle = '#ffffff'; ctx.font = 'bold 21px sans-serif';
  ctx.fillText(target.title, 42, 72);

  const gx = 24, gy = 108, gw = 860, gh = 390;
  ctx.fillStyle = '#0f1522'; ctx.fillRect(gx, gy, gw, gh);
  ctx.strokeStyle = '#1e293b'; ctx.lineWidth = 2; ctx.strokeRect(gx, gy, gw, gh);

  GRID_F.forEach(f => {
    const x = freqToX(f, gx, gw); ctx.strokeStyle = '#1b2434'; ctx.lineWidth = 1;
    ctx.beginPath(); ctx.moveTo(x, gy); ctx.lineTo(x, gy + gh - 26); ctx.stroke();
    ctx.fillStyle = '#64748b'; ctx.font = '12px sans-serif';
    ctx.fillText(f >= 1000 ? (f/1000)+'k' : f+'Hz', x - 14, gy + gh - 8);
  });
  GRID_DB.forEach(db => {
    const y = dbToY(db, gy, gh - 26); ctx.strokeStyle = db === 0 ? '#334155' : '#1b2434';
    ctx.beginPath(); ctx.moveTo(gx, y); ctx.lineTo(gx + gw, y); ctx.stroke();
    ctx.fillStyle = '#64748b'; ctx.fillText((db>0?'+':'')+db+'dB', gx + 8, y - 4);
  });

  const f0 = CFG.voiceType === 'female' ? 205 : 105;
  const mudF = CFG.voiceType === 'female' ? 420 : 320;
  ctx.beginPath(); ctx.moveTo(gx, gy + gh - 26);
  for (let x = gx; x <= gx + gw; x += 4) {
    const f = xToFreq(x, gx, gw);
    let raw = -13 + Math.exp(-Math.pow(Math.log2(f / f0), 2) / 0.24) * 11.5
                  + Math.exp(-Math.pow(Math.log2(f / mudF), 2) / 0.22) * 7.8
                  + Math.exp(-Math.pow(Math.log2(f / 3600), 2) / 0.65) * 5.0;
    if (f < 85) raw += (85 - f) * 0.11;
    const motion = Math.sin(t + f * 0.015) * 1.5 + Math.cos(t * 1.6 + x * 0.04) * 1.1;
    ctx.lineTo(x, Math.min(gy + gh - 26, Math.max(gy + 10, dbToY(raw + motion + getEqGain(f), gy, gh - 26))));
  }
  ctx.lineTo(gx + gw, gy + gh - 26); ctx.closePath(); ctx.fillStyle = target.glow; ctx.fill();

  ctx.beginPath();
  for (let x = gx; x <= gx + gw; x += 2) {
    const y = dbToY(getEqGain(xToFreq(x, gx, gw)), gy, gh - 26);
    x === gx ? ctx.moveTo(x, y) : ctx.lineTo(x, y);
  }
  ctx.strokeStyle = target.color; ctx.lineWidth = 4; ctx.stroke();

  const rx = 900, rw = 356, fmt = v => (v > 0 ? '+' : '') + v.toFixed(1) + ' dB';
  const cards = Array.of(
    { k: 'HIGH-PASS FILTER', v: target.hpf <= 22 ? 'Bypassed (20 Hz)' : target.hpf + ' Hz (24dB/oct)' },
    { k: target.b1.label, v: fmt(target.b1.g) + '  (Q: ' + target.b1.q + ')' },
    { k: target.b2.label, v: fmt(target.b2.g) + '  (Q: ' + target.b2.q + ')' },
    { k: target.b3.label, v: fmt(target.b3.g) + '  (Q: ' + target.b3.q + ')' },
    { k: 'AIR SHELF & LPF', v: fmt(target.air) + '  |  LPF ' + (target.lpf/1000).toFixed(1) + 'kHz' }
  );
  cards.forEach((c, i) => {
    const cy = 108 + i * 79;
    ctx.fillStyle = '#111827'; ctx.fillRect(rx, cy, rw, 70);
    ctx.fillStyle = '#94a3b8'; ctx.font = 'bold 12px sans-serif'; ctx.fillText(c.k.toUpperCase(), rx + 14, cy + 24);
    ctx.fillStyle = '#ffffff'; ctx.font = 'bold 18px sans-serif'; ctx.fillText(c.v, rx + 14, cy + 52);
  });

  ctx.fillStyle = '#111827'; ctx.fillRect(24, 512, W - 48, 134);
  ctx.fillStyle = target.color; ctx.fillRect(24, 512, 8, 134);
  ctx.fillStyle = '#f8fafc'; ctx.font = 'bold 16px sans-serif';
  wrapText(target.explanation, 46, 540, W - 90, 22, 2);

  if (CFG.showScript) {
    ctx.fillStyle = '#94a3b8'; ctx.font = '14px sans-serif';
    wrapText('SCRIPT: ' + CFG.script.replace(/\\n+/g, ' '), 46, 595, W - 90, 20, 2);
  }
  if (isGenerating) {
    const pct = Math.min(1, (Date.now() - recStart) / (CFG.durationSec * 1000));
    ctx.fillStyle = target.color; ctx.fillRect(24, 650, (W - 48) * pct, 5);
  }
  ctx.fillStyle = '#1e293b'; ctx.fillRect(24, 658, W - 48, 44);
  ctx.fillStyle = '#ffffff'; ctx.font = 'bold 16px sans-serif'; ctx.fillText('by hzanalyst', 42, 686);
  ctx.fillStyle = '#38bdf8'; ctx.fillText('books available at http://selar.com', 740, 686);
  requestAnimationFrame(drawFrame);
}
"""
