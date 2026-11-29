import io

# 1) bridge: stream /music instead of reading whole file
p = r"D:\MikuWallpaper\bridge\bridge.cs"
t = io.open(p, encoding="utf-8").read()
old = '''                                byte[] data = File.ReadAllBytes(full);
                                string ext = Path.GetExtension(file).ToLowerInvariant();
                                string mime = ext == ".flac" ? "audio/flac" : ext == ".wav" ? "audio/wav" : ext == ".m4a" ? "audio/mp4" : ext == ".ogg" || ext == ".opus" ? "audio/ogg" : "audio/mpeg";
                                Send(stream, mime, data);'''
new = '''                                string ext = Path.GetExtension(file).ToLowerInvariant();
                                string mime = ext == ".flac" ? "audio/flac" : ext == ".wav" ? "audio/wav" : ext == ".m4a" ? "audio/mp4" : ext == ".ogg" || ext == ".opus" ? "audio/ogg" : "audio/mpeg";
                                using (var fs = new FileStream(full, FileMode.Open, FileAccess.Read, FileShare.Read, 65536))
                                {
                                    string head = "HTTP/1.1 200 OK\\r\\nContent-Type: " + mime +
                                        "\\r\\nContent-Length: " + fs.Length +
                                        "\\r\\nConnection: close\\r\\nCache-Control: no-store\\r\\n" +
                                        "Access-Control-Allow-Origin: *\\r\\n" +
                                        "Access-Control-Allow-Private-Network: true\\r\\n\\r\\n";
                                    byte[] hb = Encoding.ASCII.GetBytes(head);
                                    stream.Write(hb, 0, hb.Length);
                                    byte[] chunk = new byte[65536];
                                    int n;
                                    while ((n = fs.Read(chunk, 0, chunk.Length)) > 0)
                                    {
                                        stream.Write(chunk, 0, n);
                                        stream.Flush();
                                    }
                                }'''
if old in t:
    t = t.replace(old, new, 1)
    print("music streaming patched")
else:
    print("music block not found")
io.open(p, "w", encoding="utf-8", newline="").write(t)

# 2) installer: stop tray + player before replacing files
q = r"D:\MikuWallpaper\installer\Installer.cs"
s = io.open(q, encoding="utf-8").read()
anchor = '            Directory.CreateDirectory(dataDir);\n            foreach (var extra in new string[] { "MikuTray.exe", "MikuLyrics.exe" })'
if 'Kill("MikuTray")' not in s:
    s = s.replace(anchor, '            Directory.CreateDirectory(dataDir);\n            Kill("MikuTray");\n            Kill("MikuPlayer");\n            System.Threading.Thread.Sleep(400);\n            foreach (var extra in new string[] { "MikuTray.exe", "MikuLyrics.exe" })', 1)
    print("installer kill added")
io.open(q, "w", encoding="utf-8", newline="").write(s)
