import io

# app.js: desktop player never restores wallpaper clean mode
p = r"D:\Steam\steamapps\common\wallpaper_engine\projects\myprojects\Miku Study Room\js\app.js"
t = io.open(p, encoding="utf-8").read()
t = t.replace("      applyClean(cleanSaved);", "      applyClean(DESKTOP ? false : cleanSaved);")
io.open(p, "w", encoding="utf-8", newline="").write(t)
print("clean guard applied")

# DesktopOverlay: hide the overlay window when the page reports no interactive regions
d = r"D:\MikuWallpaper\player\src\DesktopOverlay.cs"
c = io.open(d, encoding="utf-8-sig").read()
old = "                    SyncInputProxies();\n                }catch{}"
new = """                    SyncInputProxies();
                    if(regions.Count==0){ presence.Active=false; if(IsVisible) Hide(); }
                    else if(regions.Count>0 && !IsVisible) Show();
                }catch{}"""
if old in c and "regions.Count==0" not in c:
    c = c.replace(old, new, 1)
    print("hide-on-empty added")
else:
    print("anchor missing")
io.open(d, "w", encoding="utf-8", newline="").write(c)
