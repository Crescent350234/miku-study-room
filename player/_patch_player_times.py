import io

p = r"D:\MikuWallpaper\player\web\js\player.js"
t = io.open(p, encoding="utf-8").read()

t = t.replace("    fill: document.getElementById('fill'),", "    fill: document.getElementById('fill'),\n    pos: document.getElementById('pos'),\n    dur: document.getElementById('dur'),")

old = """      var p = Math.max(0, Math.min(1, (d.pos || 0) / d.max));
      el.fill.style.width = (p * 100).toFixed(2) + '%';"""
new = """      var p = Math.max(0, Math.min(1, (d.pos || 0) / d.max));
      el.fill.style.width = (p * 100).toFixed(2) + '%';
      function mmss(v) { var s = Math.max(0, Math.floor(v || 0)); return Math.floor(s / 60) + ':' + ('0' + (s % 60)).slice(-2); }
      if (el.pos) el.pos.textContent = mmss(d.pos);
      if (el.dur) el.dur.textContent = mmss(d.max);"""
if old in t:
    t = t.replace(old, new)
    print("times wired")
else:
    print("playback block missing")

io.open(p, "w", encoding="utf-8", newline="").write(t)
