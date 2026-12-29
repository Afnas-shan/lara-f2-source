import json, re, urllib.request, os
req=urllib.request.Request("https://api.github.com/repos/Ping-2o/lara-f2/releases?per_page=10", headers={"Accept":"application/vnd.github+json","User-Agent":"lara-source", **({"Authorization":f"Bearer {os.environ['GITHUB_TOKEN']}"} if os.environ.get("GITHUB_TOKEN") else {})})
releases=json.load(urllib.request.urlopen(req))
versions=[]
for r in releases:
    if r.get("draft") or r.get("prerelease") or "terminus" in r["tag_name"]: continue
    ipa=next((a for a in r["assets"] if a["name"].endswith(".ipa")),None)
    if not ipa: continue
    v=r["tag_name"].lstrip("v")
    versions.append({"version":v,"buildVersion":str(int(re.sub(r"\D","",v.split(".")[-1]) or 0)+1),"date":r["published_at"][:10],"localizedDescription":(r.get("body") or "")[:2000],"downloadURL":ipa["browser_download_url"],"size":ipa["size"],"minOSVersion":"27.0"})
source={"name":"lara-f2 (auto)","identifier":"com.afnas.lara-f2-source","sourceURL":"https://raw.githubusercontent.com/Afnas-shan/lara-f2-source/main/apps.json","apps":[{"name":"lara-f2","bundleIdentifier":"com.example.calk1.lara","developerName":"Ping-2o","subtitle":"Auto-updated from GitHub releases","localizedDescription":"lara-f2, auto-updated hourly from Ping-2o/lara-f2 GitHub releases. Re-sign with your own Apple ID.","iconURL":"https://raw.githubusercontent.com/Afnas-shan/lara-f2-source/main/icon.png","tintColor":"#30D158","versions":versions,"appPermissions":{"entitlements":[],"privacy":{}}}],"news":[]}
open("apps.json","w").write(json.dumps(source,indent=2))
print(versions[0]["version"] if versions else "none")
