import io, os, shutil

root = r"D:\MikuWallpaper\_v51\Miku Study Room"

# docs
p = os.path.join(root, "README.md")
t = io.open(p, encoding="utf-8").read()
t = t.replace("Miku Study Room · 音乐壁纸 v5post", "Miku Study Room · 音乐壁纸 v5.1")
notes = '''
### v5.1 清理

- 删除不再使用的 `player.html` / `player.css` / `player.js` 和 `player/web`
- 删除频谱、FX 粒子等死代码，不再分配空的 2 倍 DPR 画布
- 桥接移除未使用端点：`/stats.json`、`/ui.json`、`/music.list`、`/music.folder`
- 托盘并入桌面播放器，安装器不再安装 `MikuTray.exe`
- `v5.css`、`desktop-mode.css` 合并进 `style.css`，样式只剩一份
- 桌面播放器保持单进程：`MikuPlayer.exe`

'''
anchor = "## 使用\n"
if "v5.1 清理" not in t:
    t = t.replace(anchor, anchor + notes, 1)
io.open(p, "w", encoding="utf-8", newline="").write(t)

p2 = os.path.join(root, "使用说明.txt")
u = io.open(p2, encoding="utf-8").read()
u = u.replace("Miku Study Room 音乐壁纸 v5post · 使用说明", "Miku Study Room 音乐壁纸 v5.1 · 使用说明")
io.open(p2, "w", encoding="utf-8", newline="").write(u)

# sync sources
src = os.path.join(root, "src")
for f in ["bridge.cs", "Installer.cs", "MikuLyrics.cs"]:
    pass
mapping = {
    r"D:\MikuWallpaper\bridge\bridge.cs": "bridge.cs",
    r"D:\MikuWallpaper\installer\Installer.cs": "Installer.cs",
    r"D:\MikuWallpaper\lyrics\MikuLyrics.cs": "MikuLyrics.cs",
    r"D:\MikuWallpaper\watchdog.cs": "watchdog.cs",
}
for s, name in mapping.items():
    if os.path.exists(s):
        shutil.copy2(s, os.path.join(src, name))
for f in ["DesktopOverlay.cs", "PlayerPresence.cs", "NativeInputGuard.cs", "OverlayPaths.cs", "SetupCore.cs", "Version.cs"]:
    s = os.path.join(r"D:\MikuWallpaper\player\src", f)
    if os.path.exists(s):
        shutil.copy2(s, os.path.join(src, f))
for stale in ["MikuTray.cs"]:
    fp = os.path.join(src, stale)
    if os.path.exists(fp):
        os.remove(fp)
print("docs and src updated")
