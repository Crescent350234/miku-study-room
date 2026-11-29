import io

p = r"D:\MikuWallpaper\player\src\DesktopOverlay.cs"
t = io.open(p, encoding="utf-8-sig").read()

helper = '''
    static void RestartNeteaseExact()
    {
        try
        {
            string port = "17800";
            try
            {
                string ini = Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData), @"MikuWallpaper\netease.ini");
                if (File.Exists(ini))
                    foreach (string line in File.ReadAllLines(ini))
                        if (line.StartsWith("port=", StringComparison.OrdinalIgnoreCase)) port = line.Substring(5).Trim();
            }
            catch { }
            foreach (var p in System.Diagnostics.Process.GetProcessesByName("cloudmusic")) { try { p.Kill(); } catch { } }
            System.Threading.Thread.Sleep(1200);
            string exe = @"E:\\CloudMusic\\cloudmusic.exe";
            if (!File.Exists(exe))
            {
                string pf = Environment.GetFolderPath(Environment.SpecialFolder.ProgramFiles);
                exe = Path.Combine(pf, @"NetEase\CloudMusic\cloudmusic.exe");
            }
            if (File.Exists(exe))
                System.Diagnostics.Process.Start(new System.Diagnostics.ProcessStartInfo(exe, "--remote-debugging-port=" + port) { UseShellExecute = false });
        }
        catch { }
    }

'''

if "RestartNeteaseExact" not in t:
    t = t.replace("    public DesktopOverlay()", helper + "    public DesktopOverlay()", 1)
    print("netease helper added")

anchor = '        menu.Items.Add("重载壁纸", null, delegate { ReloadWallpaper(); });'
add = '        menu.Items.Add("重启网易云（精确进度）", null, delegate { RestartNeteaseExact(); });'
if "精确进度" not in t:
    t = t.replace(anchor, anchor + "\n" + add, 1)
    print("menu item added")

io.open(p, "w", encoding="utf-8", newline="").write(t)
