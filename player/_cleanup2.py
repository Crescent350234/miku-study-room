import io

# bridge: drop unused routes
p = r"D:\MikuWallpaper\bridge\bridge.cs"
t = io.open(p, encoding="utf-8").read()

blocks = [
'''                        else if (path.StartsWith("/stats.json"))
                        {
                            Send(stream, "application/json; charset=utf-8",
                                Encoding.UTF8.GetBytes("{\\"pushes\\":" + _pushCount + ",\\"src\\":\\"" + Esc(_lyricsSrc) + "\\",\\"srcChanges\\":" + _srcChanges + "}"));
                        }
''',
'''                        else if (path.StartsWith("/ui.json"))
                        {
                            Send(stream, "application/json; charset=utf-8", Encoding.UTF8.GetBytes("{\\"font\\":\\"" + Esc(GetUiFont()) + "\\"}"));
                        }
''',
'''                        }else if (path.StartsWith("/music.folder"))
                        {
                            try { Directory.CreateDirectory(MusicDir()); Process.Start("explorer.exe", "\\"" + MusicDir() + "\\""); } catch { }
                            Send(stream, "application/json; charset=utf-8", Encoding.UTF8.GetBytes("{\\"ok\\":true}"));
                        }
                        else if (path.StartsWith("/music.list"))
                        {
                            Send(stream, "application/json; charset=utf-8", Encoding.UTF8.GetBytes(MusicJson()));
                        }
''',
]
for b in blocks:
    if b in t:
        t = t.replace(b, "", 1)
        print("removed bridge block")
    else:
        print("block not found:", b.splitlines()[0][:60])

io.open(p, "w", encoding="utf-8", newline="").write(t)

# installer: stop shipping tray
q = r"D:\MikuWallpaper\installer\Installer.cs"
s = io.open(q, encoding="utf-8").read()
s = s.replace('foreach (var extra in new string[] { "MikuTray.exe", "MikuLyrics.exe" })',
              'foreach (var extra in new string[] { "MikuLyrics.exe" })')
io.open(q, "w", encoding="utf-8", newline="").write(s)

# app.js: remove leftover spectrum property listener
a = r"D:\Steam\steamapps\common\wallpaper_engine\projects\myprojects\Miku Study Room\js\app.js"
j = io.open(a, encoding="utf-8").read()
j = j.replace('''        if (p.spectrum && p.spectrum.value === false && el.spectrum) {
          el.spectrum.style.display = 'none';
        }
''', "")
io.open(a, "w", encoding="utf-8", newline="").write(j)
print("cleanup done")
