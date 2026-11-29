import io

p = r"D:\MikuWallpaper\player\src\DesktopOverlay.cs"
t = io.open(p, encoding="utf-8-sig").read()

helper = '''
    static string BridgeGet(string path)
    {
        try
        {
            var req = (System.Net.HttpWebRequest)System.Net.WebRequest.Create("http://127.0.0.1:51789/" + path);
            req.Timeout = 800;
            using (var resp = (System.Net.HttpWebResponse)req.GetResponse())
            using (var sr = new StreamReader(resp.GetResponseStream()))
                return sr.ReadToEnd();
        }
        catch { return ""; }
    }

'''
if "BridgeGet(" not in t:
    t = t.replace("    public DesktopOverlay()", helper + "    public DesktopOverlay()", 1)
    print("helper added")

anchor = '        menu.Items.Add("设置 API / 网易云快捷键",null,delegate {try{OverlayPaths.OpenSettings();}catch(Exception ex){Forms.MessageBox.Show(ex.Message,"设置未能打开");}});'
add = '''        menu.Items.Add(new Forms.ToolStripSeparator());
        menu.Items.Add("播放 / 暂停",null,delegate { BridgeGet("playpause"); });
        menu.Items.Add("上一首",null,delegate { BridgeGet("prev"); });
        menu.Items.Add("下一首",null,delegate { BridgeGet("next"); });
        menu.Items.Add(new Forms.ToolStripSeparator());
        menu.Items.Add("纯净模式",null,delegate { BridgeGet("focus.toggle"); });
        menu.Items.Add("桌面歌词",null,delegate { BridgeGet("overlay.toggle"); });
        menu.Items.Add("恢复桌面图标",null,delegate { BridgeGet("showicons"); });
        menu.Items.Add(new Forms.ToolStripSeparator());
        menu.Items.Add("打开播放器目录",null,delegate { try { System.Diagnostics.Process.Start("explorer.exe", "\\"" + root + "\\""); } catch {} });
        menu.Items.Add("设置 API / 网易云快捷键",null,delegate {try{OverlayPaths.OpenSettings();}catch(Exception ex){Forms.MessageBox.Show(ex.Message,"设置未能打开");}});'''

if "播放 / 暂停" not in t:
    t = t.replace(anchor, add, 1)
    print("menu merged")
else:
    print("exists")

io.open(p, "w", encoding="utf-8", newline="").write(t)
