import json, pathlib, sys
ROOT=pathlib.Path(__file__).resolve().parents[2]
ALLOWED={"CC0-1.0","CC-BY-4.0","CC-BY-SA-4.0","CC-BY-NC-4.0"}
def load(path=None):
    return json.loads((path or ROOT/"data/manifest.json").read_text(encoding="utf-8"))
def check(m):
    errs=[]
    for d in m["datasets"]:
        if d["licence"] not in ALLOWED: errs.append(d["id"]+": licence")
        if not d["url"].startswith("https://"): errs.append(d["id"]+": url")
        if d["licence"]=="CC-BY-NC-4.0" and d.get("commercial") is not False: errs.append(d["id"]+": NC must be non-commercial")
    return errs
if __name__=="__main__":
    m=load(); e=check(m)
    print(f"{len(m['datasets'])} datasets, verified {m['verified']}, errors={e}")
    sys.exit(1 if e else 0)
