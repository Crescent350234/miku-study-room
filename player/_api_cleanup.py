import json, subprocess, urllib.request, time

REPO = "Crescent350234/miku-study-room"
cred = subprocess.run(["git","credential","fill"], input="protocol=https\nhost=github.com\n\n", text=True, capture_output=True).stdout
token = [l[9:] for l in cred.splitlines() if l.startswith("password=")][0].strip()
H = {"Authorization":"Bearer "+token,"User-Agent":"dsh","Accept":"application/vnd.github+json"}

def api(method, path, data=None):
    body = json.dumps(data).encode() if data is not None else None
    for i in range(5):
        try:
            req = urllib.request.Request("https://api.github.com"+path, data=body, headers=H, method=method)
            with urllib.request.urlopen(req, timeout=90) as r:
                return json.loads(r.read().decode())
        except Exception as e:
            print("retry", i, e); time.sleep(2)
    raise RuntimeError(path)

ref = api("GET", f"/repos/{REPO}/git/ref/heads/main")
sha = ref["object"]["sha"]
commit = api("GET", f"/repos/{REPO}/git/commits/{sha}")
tree = commit["tree"]["sha"]
entries = []
for n in ["_fix_tray_path.py","_patch_desktopmode.py","_patch_docs_v5.py","_patch_docs_v5post.py","_patch_hotkey.py","_patch_installer_player.py","_patch_pageroot.py","_patch_panel_regions.py","_patch_presence_page.py","_patch_region_fix.py","_patch_tray_player.py","_patch_tray_startup.py","_patch_webview_args.py","_api_push.py","_api_push2.py"]:
    entries.append({"path":"player/"+n,"mode":"100644","type":"blob","sha":None})
newtree = api("POST", f"/repos/{REPO}/git/trees", {"base_tree":tree,"tree":entries})
newcommit = api("POST", f"/repos/{REPO}/git/commits", {"message":"chore: remove local patch scripts","tree":newtree["sha"],"parents":[sha]})
api("PATCH", f"/repos/{REPO}/git/refs/heads/main", {"sha":newcommit["sha"],"force":False})
print("cleaned", newcommit["sha"])
