import json, os, re, urllib.request

ANON = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InFnbm9reHRqZnRyaHNqYmZrZnR4Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3OTc1NDcyODEsImV4cCI6MjExMzEyMzI4MX0.56Dj_Lb6_bMwQVk3JCoQI2WBuY-H4sQAzAEVdJUeIyg"
BASE = "https://qgnokxtjftrhsjbfkftx.supabase.co/storage/v1"


def newest_name():
    hdr = {"Authorization": "Bearer " + ANON, "apikey": ANON,
           "Content-Type": "application/json"}
    body = json.dumps({"prefix": "site", "limit": 200}).encode()
    req = urllib.request.Request(BASE + "/object/list/redeem", data=body,
                                 method="POST", headers=hdr)
    rows = json.load(urllib.request.urlopen(req, timeout=30))
    names = [r["name"] for r in rows if re.match(r"^index-\d+\.html$", r["name"])]
    names.sort(key=lambda n: int(re.search(r"index-(\d+)\.html", n).group(1)))
    return names[-1] if names else "index.html"


def main():
    name = newest_name()
    url = BASE + "/object/public/redeem/site/" + name
    print("source:", url)
    data = urllib.request.urlopen(url, timeout=60).read()
    os.makedirs("_site", exist_ok=True)
    with open("_site/index.html", "wb") as f:
        f.write(data)
    open("_site/.nojekyll", "w").write("")
    print("bytes:", len(data))


if __name__ == "__main__":
    main()
