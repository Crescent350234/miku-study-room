import io, re

# 1) wallpaper: in desktop mode never load the background video
p = r"D:\Steam\steamapps\common\wallpaper_engine\projects\myprojects\Miku Study Room\js\app.js"
t = io.open(p, encoding="utf-8").read()
anchor = "  function applyBg(i) {"
guard = """  function applyBg(i) {
    if (DESKTOP) {
      try {
        el.bg.pause();
        el.bg.removeAttribute('src');
        el.bg.load();
        el.bg.style.display = 'none';
        el.bgStill.style.display = 'none';
      } catch (e) {}
      return;
    }"""
if "if (DESKTOP) {" not in t.split("function applyBg")[1][:200]:
    t = t.replace(anchor, guard, 1)
    print("applyBg desktop guard added")
else:
    print("guard exists")
io.open(p, "w", encoding="utf-8", newline="").write(t)

h = r"D:\Steam\steamapps\common\wallpaper_engine\projects\myprojects\Miku Study Room\index.html"
s = io.open(h, encoding="utf-8").read()
s = re.sub(r"js/app\.js\?v=\d+", "js/app.js?v=287", s)
io.open(h, "w", encoding="utf-8", newline="").write(s)

# 2) player: recover from renderer crash instead of exiting
d = r"D:\MikuWallpaper\player\src\DesktopOverlay.cs"
c = io.open(d, encoding="utf-8-sig").read()
old = '''            view.CoreWebView2.ProcessFailed+=delegate {
                if(closing)return;
                presence.Active=false;ready=false;
                SetupCore.Log("桌面播放器的网页进程已停止。");
                Close();
            };'''
new = '''            view.CoreWebView2.ProcessFailed+=delegate {
                if(closing)return;
                presence.Active=false;ready=false;
                SetupCore.Log("桌面播放器的网页进程已停止，准备重载。");
                try {
                    if(DateTime.Now-(recoverTime==DateTime.MinValue?DateTime.MinValue:recoverTime)<TimeSpan.FromSeconds(5)) crashCount++;
                    else crashCount=1;
                    recoverTime=DateTime.Now;
                    if(crashCount>3){ SetupCore.Log("渲染进程连续崩溃，退出播放器。"); Close(); return; }
                    Dispatcher.BeginInvoke(new Action(async delegate {
                        try { await Task.Delay(1200); if(!closing){ view.Reload(); SetupCore.Log("已重载播放器页面。"); } }
                        catch(Exception ex){ SetupCore.Log("重载失败："+ex.Message); Close(); }
                    }));
                } catch { Close(); }
            };'''
if old in c:
    c = c.replace(old, new, 1)
    c = c.replace("bool safetyStopping;", "bool safetyStopping;\n    DateTime recoverTime=DateTime.MinValue;int crashCount;")
    print("process failed recovery added")
else:
    print("handler not found")
io.open(d, "w", encoding="utf-8", newline="").write(c)
