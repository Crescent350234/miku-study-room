import io, os, shutil

live = r"D:\Steam\steamapps\common\wallpaper_engine\projects\myprojects\Miku Study Room"
backup = r"D:\MikuWallpaper\_cleanup-backup"
os.makedirs(backup, exist_ok=True)
for f in ["index.html", r"js\app.js", r"css\style.css", r"css\v5.css", r"css\desktop-mode.css"]:
    src = os.path.join(live, f)
    dst = os.path.join(backup, os.path.basename(f))
    if os.path.exists(src):
        shutil.copy2(src, dst)

# ---- app.js: drop FX and spectrum dead code ----
p = os.path.join(live, r"js\app.js")
t = io.open(p, encoding="utf-8").read()

start = t.find("  var FX = { canvas: null")
end = t.find("  function buildScatterLine(idx) {")
if start > 0 and end > start:
    t = t[:start] + t[end:]

start = t.find("  var specGrad = null;")
end = t.find("  var bgIndex = 0;")
if start > 0 and end > start:
    t = t[:start] + t[end:]

t = t.replace("    spectrum: $('spectrum'),\n", "")
t = t.replace("    drawSpectrum(now);\n", "")
t = t.replace("    sizeSpectrum();\n", "")
t = t.replace("    initFx();\n", "")
io.open(p, "w", encoding="utf-8", newline="").write(t)
print("app.js cleaned")

# ---- index.html: drop fx canvas and css links ----
h = os.path.join(live, "index.html")
s = io.open(h, encoding="utf-8").read()
s = s.replace('<canvas id="fxCanvas"></canvas>\n', "")
s = s.replace('<link rel="stylesheet" href="css/v5.css?v=4">\n', "")
s = s.replace('<link rel="stylesheet" href="css/desktop-mode.css?v=9">\n', "")
io.open(h, "w", encoding="utf-8", newline="").write(s)

# ---- merge v5.css + desktop-mode.css into style.css ----
css = os.path.join(live, r"css\style.css")
base = io.open(css, encoding="utf-8").read()
for extra in ["v5.css", "desktop-mode.css"]:
    ep = os.path.join(live, "css", extra)
    if os.path.exists(ep):
        base += "\n\n/* ===== merged from " + extra + " ===== */\n" + io.open(ep, encoding="utf-8").read()
io.open(css, "w", encoding="utf-8", newline="").write(base)
print("css merged")

for f in [r"css\v5.css", r"css\desktop-mode.css", "player.html", r"css\player.css", r"js\player.js"]:
    fp = os.path.join(live, f)
    if os.path.exists(fp):
        os.remove(fp)
        print("removed", f)

import shutil as sh
web = r"D:\MikuWallpaper\player\web"
if os.path.isdir(web):
    sh.rmtree(web)
    print("removed player/web")
