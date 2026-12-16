"""companies.json frissítése a cégfájlokból: név, státusz, prioritás, legutóbbi árbevétel; rendezés 2025-ös árbevétel szerint."""
import json
p="data/companies.json"; idx=json.load(open(p,encoding="utf-8"))
for c in idx["companies"]:
    f=json.load(open(c["file"],encoding="utf-8"))
    c.update(name=f["name"],status=f["status"],priority=f["priority"],segment=f["segment"])
    rv=None
    for y in sorted(f["financials"]["years"],key=lambda r:-r["year"]):
        if (y.get("revenue") or {}).get("v") is not None: rv=(y["year"],y["revenue"]["v"]); break
    c["revenue"]=rv[1] if rv else None; c["revenueYear"]=rv[0] if rv else None
idx["companies"].sort(key=lambda c:(c["revenueYear"]!=2025 and c["revenue"] is None, -(c["revenue"] or -1) if c["revenueYear"] in (2025,2024) else 1e12, ))
idx["companies"].sort(key=lambda c:-(c["revenue"] if c["revenue"] is not None else -1))
json.dump(idx,open(p,"w",encoding="utf-8"),ensure_ascii=False,indent=2)
for c in idx["companies"]: print(c["revenue"],c["revenueYear"],c["name"])
