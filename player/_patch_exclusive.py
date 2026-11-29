import io

p = r"D:\MikuWallpaper\player\web\js\player.js"
t = io.open(p, encoding="utf-8").read()

old_tail = """  el.prev.addEventListener('click', function () { action('prev'); });
  el.next.addEventListener('click', function () { action('next'); });
  el.play.addEventListener('click', function () { action('playpause'); });
  el.focus.addEventListener('click', function () { action('focus.toggle'); });
  el.lyrics.addEventListener('click', function () { action('overlay.toggle'); });
  el.clean.addEventListener('click', function () { document.body.classList.toggle('clean'); });
  el.list.addEventListener('click', function () { action('music.folder'); });
  el.settings.addEventListener('click', function () { action('ai.open'); });"""

new_tail = """  var modes = { focus: false, lyrics: false, clean: false };

  function renderModes() {
    el.focus.classList.toggle('on', modes.focus);
    el.lyrics.classList.toggle('on', modes.lyrics);
    el.clean.classList.toggle('on', modes.clean);
    document.body.classList.toggle('clean', modes.clean);
  }

  function syncModes() {
    get('focus.json').then(function (d) { modes.focus = !!d.focus; renderModes(); }).catch(function () {});
    get('overlay.json').then(function (d) { modes.lyrics = !!d.on; renderModes(); }).catch(function () {});
  }

  function exclusive(which) {
    if (which === 'focus') {
      if (modes.focus) { modes.focus = false; action('focus.toggle'); renderModes(); return; }
      if (modes.lyrics) { modes.lyrics = false; action('overlay.toggle'); }
      if (modes.clean) modes.clean = false;
      modes.focus = true; action('focus.toggle'); renderModes();
      return;
    }
    if (which === 'lyrics') {
      if (modes.lyrics) { modes.lyrics = false; action('overlay.toggle'); renderModes(); return; }
      if (modes.focus) { modes.focus = false; action('focus.toggle'); }
      if (modes.clean) modes.clean = false;
      modes.lyrics = true; action('overlay.toggle'); renderModes();
      return;
    }
    if (which === 'clean') {
      if (modes.clean) { modes.clean = false; renderModes(); return; }
      if (modes.focus) { modes.focus = false; action('focus.toggle'); }
      if (modes.lyrics) { modes.lyrics = false; action('overlay.toggle'); }
      modes.clean = true; renderModes();
      return;
    }
  }

  el.prev.addEventListener('click', function () { action('prev'); });
  el.next.addEventListener('click', function () { action('next'); });
  el.play.addEventListener('click', function () { action('playpause'); });
  el.focus.addEventListener('click', function () { exclusive('focus'); });
  el.lyrics.addEventListener('click', function () { exclusive('lyrics'); });
  el.clean.addEventListener('click', function () { exclusive('clean'); });
  el.list.addEventListener('click', function () { action('music.folder'); });
  el.settings.addEventListener('click', function () { action('ai.open'); });"""

if old_tail in t:
    t = t.replace(old_tail, new_tail, 1)
    t = t.replace("pollNow(); pollLyric(); pollPlayback(); postRegion();",
                  "pollNow(); pollLyric(); pollPlayback(); postRegion(); syncModes();\n  setInterval(syncModes, 3000);")
    print("exclusive modes added")
else:
    print("anchor missing")

io.open(p, "w", encoding="utf-8", newline="").write(t)

css = r"D:\MikuWallpaper\player\web\css\player.css"
c = io.open(css, encoding="utf-8").read()
if ".ctl.on" not in c:
    c += """

.ctl.on {
  color: #8ff0e2 !important;
  background: rgba(143, 240, 226, 0.16) !important;
  border-color: rgba(143, 240, 226, 0.35) !important;
}
"""
    io.open(css, "w", encoding="utf-8", newline="").write(c)
    print("css on state")
