import io, re

p = r"D:\Steam\steamapps\common\wallpaper_engine\projects\myprojects\Miku Study Room\js\app.js"
t = io.open(p, encoding="utf-8").read()

# helper at end of init (after clean setup), guarded
helper = '''
  window.__mikuExclusive = function (except) {
    try {
      var f = $('focusBtn');
      var l = $('lyricsBtn');
      if (except !== 'focus' && f && f.classList.contains('on')) {
        fetch(BRIDGE + 'focus.toggle', { cache: 'no-store' }).catch(jlog);
      }
      if (except !== 'lyrics' && l && l.classList.contains('on')) {
        fetch(BRIDGE + 'overlay.toggle', { cache: 'no-store' }).catch(jlog);
      }
      if (except !== 'clean' && document.body.classList.contains('clean-wallpaper') && window.__exitClean) {
        window.__exitClean();
      }
    } catch (e) { jlog(e); }
  };
'''

anchor = "    var cleanCoverImg = $('cleanCoverImg');"
if "__mikuExclusive" not in t and anchor in t:
    t = t.replace(anchor, helper + "\n" + anchor, 1)
    print("helper added")
else:
    print("helper exists or anchor missing")

# focus handler: turn others off when enabling
old_focus = """        focusBusy = true;
        fetch(BRIDGE + 'focus.toggle', { cache: 'no-store' })"""
new_focus = """        focusBusy = true;
        if (!focusBtn.classList.contains('on') && window.__mikuExclusive) window.__mikuExclusive('focus');
        fetch(BRIDGE + 'focus.toggle', { cache: 'no-store' })"""
if old_focus in t:
    t = t.replace(old_focus, new_focus, 1)

old_lyr = """        lyricsBusy = true;
        fetch(BRIDGE + 'overlay.toggle', { cache: 'no-store' })"""
new_lyr = """        lyricsBusy = true;
        if (!lyricsBtn.classList.contains('on') && window.__mikuExclusive) window.__mikuExclusive('lyrics');
        fetch(BRIDGE + 'overlay.toggle', { cache: 'no-store' })"""
if old_lyr in t:
    t = t.replace(old_lyr, new_lyr, 1)

io.open(p, "w", encoding="utf-8", newline="").write(t)

h = r"D:\Steam\steamapps\common\wallpaper_engine\projects\myprojects\Miku Study Room\index.html"
s = io.open(h, encoding="utf-8").read()
s = re.sub(r"js/app\.js\?v=\d+", "js/app.js?v=289", s)
io.open(h, "w", encoding="utf-8", newline="").write(s)
print("bumped")
