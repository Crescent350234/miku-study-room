import io, os

root = r"D:\MikuWallpaper\_v6\Miku Study Room"

g = os.path.join(root, "使用说明.md")
t = io.open(g, encoding="utf-8").read()
t = t.replace("Miku Study Room v5.1 · 安装与使用说明", "Miku Study Room v6 · 安装与使用说明")

old_tray = """- 恢复桌面图标
- 打开播放器目录
- 设置 API / 网易云快捷键
- 开机显示播放器
- 退出"""
new_tray = """- 恢复桌面图标
- 歌词位置 ▶ 顶部 / 底部
- 歌词透明度 ▶ 40% / 55% / 70% / 85% / 100%
- 歌词字号 ▶ 小 / 标准 / 大 / 特大
- 重启桥接
- 打开壁纸目录
- 重载壁纸
- 重启网易云（精确进度）
- 打开播放器目录
- 设置 API / 网易云快捷键
- 开机显示播放器
- 退出"""
t = t.replace(old_tray, new_tray, 1)

t = t.replace("在旧版托盘里管理；现在播放器托盘不再提供歌单编辑，歌单文件位置：",
              "播放器托盘暂不提供歌单编辑，歌单保存在：", 1)

old_exact = """1. 托盘 `M` → **启用精确进度…**
2. 程序会尝试发现网易云的调试端口
3. 找不到时会提示重启一次网易云（会中断播放几秒）
4. 之后进度、暂停、拖动都会实时同步"""
new_exact = """1. 托盘 `M` → **重启网易云（精确进度）**
2. 会用 `%LOCALAPPDATA%\\MikuWallpaper\\netease.ini` 里的端口（默认 17800）重启网易云
3. 重启后进度、暂停、拖动会实时同步"""
t = t.replace(old_exact, new_exact, 1)
io.open(g, "w", encoding="utf-8", newline="").write(t)

r = os.path.join(root, "README.md")
s = io.open(r, encoding="utf-8").read()
s = s.replace("# Miku Study Room · 音乐壁纸 v5.1", "# Miku Study Room · 音乐壁纸 v6")
if "### v6 更新" not in s:
    s = s.replace("### v5.1 清理", """### v6 更新

- 播放器托盘恢复歌词位置 / 透明度 / 字号、重启桥接、打开壁纸目录、重载壁纸
- 新增「重启网易云（精确进度）」，用调试端口重启网易云，恢复精确进度
- 单进程播放器；安装器不再安装托盘程序
- 使用说明更新为 v6

### v5.1 清理""", 1)
io.open(r, "w", encoding="utf-8", newline="").write(s)
print("docs updated")
