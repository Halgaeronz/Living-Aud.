HTML_HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<style>
  * { box-sizing:border-box; margin:0; padding:0; font-family:sans-serif; }
  body { background:#090c10; color:#f8fafc; padding:10px; }
  .bar { display:flex; gap:8px; flex-wrap:wrap; margin-bottom:10px; align-items:center; }
  button { border:none; border-radius:8px; padding:9px 14px; font-size:12.5px; font-weight:700; cursor:pointer; }
  .st-btn { background:#1e293b; color:#cbd5e1; }
  .st-btn.active { color:#050d17; }
  .gen-btn { background:#ef4444; color:#fff; }
  .stop-btn { background:#f59e0b; color:#050d17; display:none; }
  canvas { width:100%; aspect-ratio:16/9; background:#0b0f17; border:1px solid #1e293b; border-radius:12px; display:block; }
  .yt-box { display:none; margin-top:14px; background:#0f141d; border:1px solid #334155; border-radius:12px; padding:12px; }
  .yt-head { display:flex; justify-content:space-between; align-items:center; margin-bottom:8px; flex-wrap:wrap; gap:8px; }
  .yt-title { font-size:13px; font-weight:700; color:#38bdf8; }
  .dl-btn { background:#10b981; color:#041f15; text-decoration:none; padding:8px 14px; border-radius:8px; font-size:12.5px; font-weight:700; display:inline-block; }
  video { width:100%; border-radius:8px; background:#000; }
</style>
</head>
<body>
<div class="bar" id="controls"></div>
<canvas id="vidCanvas" width="1280" height="720"></canvas>
<div class="yt-box" id="ytPlayerBox">
  <div class="yt-head">
    <span class="yt-title" id="ytStatus">Video Ready - Watch or Download</span>
    <a class="dl-btn" id="downloadLink" download="hzanalyst_lesson.webm">Download Video</a>
  </div>
  <video id="previewVideo" controls playsinline></video>
</div>
"""
