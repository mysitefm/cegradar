"""Cégadatlapok generálása (2026-12-04, 9 cég). Futtatás: python3 tools/build_batch1.py"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TODAY = "2026-12-04"
DIMS = ["Állami bevételfüggés", "Politikai kitettség", "Kormányzati intézkedések, szerződéses kockázat",
        "Pénzügyi stabilitás, likviditás", "Tulajdonosi stabilitás", "Ügyfél- és ágazati koncentráció"]

def v(x, src, check="egy forrás", note=None):
    d = {"v": x, "src": src, "check": check}
    if note: d["note"] = note
    return d

def years(rows, basis="egyedi (HU GAAP)"):
    out = []
    for y in range(2021, 2026):
        r = rows.get(y, {})
        out.append({"year": y, "basis": r.pop("basis", basis) if r else "–",
                    **{k: r.get(k) for k in ["revenue", "netProfit", "ebitda", "equity", "totalAssets", "fixedAssets", "headcount"]}})
    return out

def company(cid, **k):
    c = {
        "id": cid, "name": k["name"], "updated": TODAY, "segment": k["segment"], "status": k.get("status", "figyelés"),
        "priority": k.get("priority", "közepes"), "summary": k["summary"],
        "basics": k["basics"], "group": k["group"],
        "financials": {"unit": "M Ft", "years": years(k.get("fin", {}), k.get("basis", "egyedi (HU GAAP)")),
                       "extra2025": k.get("extra", []), "gaps": k.get("gaps", "A részletes beszámoló az e-beszamolo.im.gov.hu oldalról tölthető le, a captcha miatt kézzel.")},
        "people": k.get("people", []), "contact": k["contact"], "sites": k.get("sites", []), "sitesSrc": k.get("sitesSrc", "s1"),
        "references": k.get("references", []), "industries": k.get("industries", ""), "services": k.get("services", []),
        "certifications": k.get("certs", []),
        "jobs": {"checked": "", "totalPortal": 0, "totalProfession": 0, "src": [], "items": [],
                 "otherSummary": "Az állásokat ennél a cégnél még nem ellenőriztem. A következő frissítéskor pótolandó."},
        "news": k.get("news", []),
        "state": k["state"], "political": k["political"],
        "risk": {"rating": k["rating"], "scores": [{"dim": d, "score": s, "why": w} for d, (s, w) in zip(DIMS, k["scores"])],
                 "overall": k["overall"], "forJobSeeker": k["forJob"], "method": "Claude értékelése a hivatkozott forrásokból, nem tényállítás."},
        "checks": k["checks"], "myNotes": k.get("notes", ""), "sources": k["sources"],
    }
    return c


def save(c):
    import json, os
    c.pop("city", None)
    json.dump(c, open(os.path.join(ROOT,"data","companies",c["id"]+".json"),"w",encoding="utf-8"), ensure_ascii=False, indent=2)
    p=os.path.join(ROOT,"data","companies.json"); idx=json.load(open(p))
    if c["id"] not in {x["id"] for x in idx["companies"]}:
        idx["companies"].append({"id":c["id"],"name":c["name"],"segment":c["segment"],"city":c.get("_city","Budapest"),"status":c["status"],"priority":c["priority"],"file":f"data/companies/{c['id']}.json"})
    json.dump(idx,open(p,"w"),ensure_ascii=False,indent=2)
