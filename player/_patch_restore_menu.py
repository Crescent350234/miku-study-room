import io

p = r"D:\MikuWallpaper\player\src\DesktopOverlay.cs"
t = io.open(p, encoding="utf-8-sig").read()

helper = '''
    static string InstallerWe()
    {
        try
        {
            string ini = Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData), @"MikuWallpaper\installer.ini");
            if (!File.Exists(ini)) return "";
            foreach (string line in File.ReadAllLines(ini))
                if (line.StartsWith("we=", StringComparison.OrdinalIgnoreCase)) return line.Substring(3).Trim();
        }
        catch { }
        return "";
    }

    static void RestartBridge()
    {
        try
        {
            foreach (var p in System.Diagnostics.Process.GetProcessesByName("bridge")) { try { p.Kill(); } catch { } }
            System.Threading.Thread.Sleep(600);
            string dir = Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData), @"MikuWallpaper\bridge");
            string exe = Path.Combine(dir, "bridge.exe");
            if (File.Exists(exe)) System.Diagnostics.Process.Start(new System.Diagnostics.ProcessStartInfo(exe) { WorkingDirectory = dir, UseShellExecute = true, WindowStyle = System.Diagnostics.ProcessWindowStyle.Hidden });
        }
        catch { }
    }

    static void ReloadWallpaper()
    {
        try
        {
            string we = InstallerWe();
            if (we == "") return;
            string exe = Path.Combine(we, "wallpaper32.exe");
            if (!File.Exists(exe)) exe = Path.Combine(we, "wallpaper64.exe");
            if (!File.Exists(exe)) return;
            System.Diagnostics.Process.Start(new System.Diagnostics.ProcessStartInfo(exe, "-control reloadWallpaper") { UseShellExecute = false });
        }
        catch { }
    }

    static void OpenWallpaperDir()
    {
        try
        {
            string we = InstallerWe();
            string dir = we == "" ? "" : Path.Combine(we, @"projects\myprojects\Miku Study Room");
            if (Directory.Exists(dir)) System.Diagnostics.Process.Start("explorer.exe", "\\"" + dir + "\\"");
        }
        catch { }
    }

'''

if "static void RestartBridge()" not in t:
    t = t.replace("    public DesktopOverlay()", helper + "    public DesktopOverlay()", 1)
    print("helpers added")

anchor = '        menu.Items.Add("恢复桌面图标",null,delegate { BridgeGet("showicons"); });'
add = '''        menu.Items.Add("恢复桌面图标",null,delegate { BridgeGet("showicons"); });
        var posMenu = new Forms.ToolStripMenuItem("歌词位置");
        posMenu.DropDownItems.Add("顶部", null, delegate { BridgeGet("overlay.prefs?pos=top"); });
        posMenu.DropDownItems.Add("底部", null, delegate { BridgeGet("overlay.prefs?pos=bottom"); });
        menu.Items.Add(posMenu);
        var alphaMenu = new Forms.ToolStripMenuItem("歌词透明度");
        foreach (double a in new double[] { 0.4, 0.55, 0.7, 0.85, 1.0 })
        {
            double value = a;
            alphaMenu.DropDownItems.Add(((int)(a * 100)) + "%", null, delegate { BridgeGet("overlay.prefs?alpha=" + value.ToString(System.Globalization.CultureInfo.InvariantCulture)); });
        }
        menu.Items.Add(alphaMenu);
        var sizeMenu = new Forms.ToolStripMenuItem("歌词字号");
        foreach (string pair in new string[] { "小|0.8", "标准|1.0", "大|1.2", "特大|1.4" })
        {
            string[] parts = pair.Split('|');
            string val = parts[1];
            sizeMenu.DropDownItems.Add(parts[0], null, delegate { BridgeGet("overlay.prefs?scale=" + val); });
        }
        menu.Items.Add(sizeMenu);
        menu.Items.Add("重启桥接", null, delegate { RestartBridge(); });
        menu.Items.Add("打开壁纸目录", null, delegate { OpenWallpaperDir(); });
        menu.Items.Add("重载壁纸", null, delegate { ReloadWallpaper(); });'''

if "歌词透明度" not in t:
    t = t.replace(anchor, add, 1)
    print("menu restored")
else:
    print("already restored")

io.open(p, "w", encoding="utf-8", newline="").write(t)
