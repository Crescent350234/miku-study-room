import base64, json, subprocess, sys, urllib.request, urllib.error, os, time, ssl

REPO = "Crescent350234/miku-study-room"
ROOT = r"D:\MikuWallpaper"

def git(*args):
    return subprocess.check_output(["git", "-C", ROOT] + list(args), text=True).strip()

inp = "protocol=https\nhost=github.com\n\n"
cred = subprocess.run(["git", "credential", "fill"], input=inp, text=True, capture_output=True).stdout
token = ""
for line in cred.splitlines():
    if line.startswith("password="):
        token = line[9:]
if not token:
    print("no token"); sys.exit(1)

H = {"Authorization": "token " + token, "User-Agent": "dsh", "Accept": "application/vnd.github+json"}

def api(method, path, data=None, tries=5):
    body = json.dumps(data).encode() if data is not None else None
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request("https://api.github.com" + path, data=body, headers=H, method=method)
            with urllib.request.urlopen(req, timeout=90) as r:
                return json.loads(r.read().decode())
        except Exception as e:
            last = e
            print("retry", i, path, type(e).__name__)
            time.sleep(2 + i * 2)
    raise last

base_ref = api("GET", f"/repos/{REPO}/git/ref/heads/main")
base_sha = base_ref["object"]["sha"]
base_commit = api("GET", f"/repos/{REPO}/git/commits/{base_sha}")
base_tree = base_commit["tree"]["sha"]
print("base", base_sha[:8])

changed = git("diff", "--name-status", "origin/main..HEAD").splitlines()
entries = []
for line in changed:
    parts = line.split("\t")
    status, path = parts[0], parts[-1]
    full = os.path.join(ROOT, path.replace("/", os.sep))
    if status.startswith("D"):
        entries.append({"path": path, "mode": "100644", "type": "blob", "sha": None})
        continue
    if not os.path.isfile(full):
        continue
    data = open(full, "rb").read()
    blob = api("POST", f"/repos/{REPO}/git/blobs", {"content": base64.b64encode(data).decode(), "encoding": "base64"})
    entries.append({"path": path, "mode": "100644", "type": "blob", "sha": blob["sha"]})
    print("blob", path, len(data))

tree = api("POST", f"/repos/{REPO}/git/trees", {"base_tree": base_tree, "tree": entries})
commit = api("POST", f"/repos/{REPO}/git/commits", {
    "message": "v5post: separated desktop player, input region fix, tray player entry",
    "tree": tree["sha"],
    "parents": [base_sha]
})
print("commit", commit["sha"])
api("PATCH", f"/repos/{REPO}/git/refs/heads/main", {"sha": commit["sha"], "force": False})
print("main updated")

for tag in ["v5.0", "v5post"]:
    try:
        t = api("POST", f"/repos/{REPO}/git/tags", {"tag": tag, "message": tag, "object": commit["sha"], "type": "commit"})
        api("POST", f"/repos/{REPO}/git/refs", {"ref": "refs/tags/" + tag, "sha": t["sha"]})
        print("tag", tag)
    except Exception as e:
        print("tag fail", tag, e)

print("DONE", commit["sha"])
