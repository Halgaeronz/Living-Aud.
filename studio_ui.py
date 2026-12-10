import json
from ui_styles import HTML_HEAD
from ui_engine import JS_ENGINE
from ui_render import JS_RENDER

JS_RECORDER = """
function startVideo() {
  if (isGenerating) return;
  isGenerating = true; recStart = Date.now();
  genBtn.style.display = 'none'; stopBtn.style.display = 'inline-block';
  document.getElementById('ytPlayerBox').style.display = 'block';
  document.getElementById('ytStatus').innerText = 'Recording ' + CFG.durationSec + 's HD Video...';

  const stream = canvas.captureStream(30);
  recorder = new MediaRecorder(stream, { mimeType: 'video/webm' });
  const chunks = Array.of();
  recorder.ondataavailable = e => { if (e.data.size > 0) chunks.push(e.data); };
  recorder.onstop = () => {
    timers.forEach(id => clearTimeout(id)); timers = Array.of();
    const url = URL.createObjectURL(new Blob(chunks, { type: 'video/webm' }));
    document.getElementById('previewVideo').src = url;
    const dl = document.getElementById('downloadLink');
    dl.href = url; dl.download = CFG.chapter.replace(/[^a-z0-9]/gi, '_').toLowerCase() + '.webm';
    document.getElementById('ytStatus').innerText = 'Video Ready (' + CFG.durationSec + 's) - Preview or Download';
    isGenerating = false; genBtn.style.display = 'inline-block'; stopBtn.style.display = 'none';
  };

  const totalMs = CFG.durationSec * 1000;
  const stepMs = totalMs / CFG.stages.length;
  setStage(0);
  recorder.start();
  for (let i = 1; i < CFG.stages.length; i++) {
    timers.push(setTimeout(() => setStage(i), stepMs * i));
  }
  timers.push(setTimeout(() => { if (recorder.state === 'recording') recorder.stop(); }, totalMs));
}
setStage(0);
drawFrame();
</script>
</body>
</html>
"""

def build_studio_html(payload: dict) -> str:
    data_json = json.dumps(payload)
    return HTML_HEAD + f"<script>\nconst CFG = {data_json};\n" + JS_ENGINE + JS_RENDER + JS_RECORDER
