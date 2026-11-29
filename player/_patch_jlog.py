import io

p = r"D:\Steam\steamapps\common\wallpaper_engine\projects\myprojects\Miku Study Room\js\app.js"
t = io.open(p, encoding="utf-8").read()

if "function jlog(" not in t:
    anchor = "  var $ = function (id) { return document.getElementById(id); };"
    helper = anchor + """

  var jlog = function (e) {
    try {
      if (window.console && console.warn) console.warn('[miku]', e && (e.message || e));
    } catch (_) {}
  };

  window.addEventListener('error', function (e) { jlog(e.error || e.message); });
  window.addEventListener('unhandledrejection', function (e) { jlog(e.reason); });"""
    t = t.replace(anchor, helper, 1)

before = t.count(".catch(function () {})")
t = t.replace(".catch(function () {})", ".catch(jlog)")
after = t.count(".catch(function () {})")
io.open(p, "w", encoding="utf-8", newline="").write(t)
print("replaced empty catches:", before, "remaining:", after)
