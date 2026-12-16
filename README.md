# Cégradar

Személyes céginformációs felület: céglista, céges adatlapok (alapadatok, cégcsoport, 5 éves pénzügyek, létszám, vezetők, referenciák, állások, hírek, források) és a „Mi érdekel” séma.

## Felépítés

```
index.html                     # a teljes felület (HTML + CSS + JS, keretrendszer nélkül)
data/companies.json            # céglista (id, név, szegmens, város, státusz, prioritás, fájl)
data/companies/<id>.json       # egy cég adatlapja
data/schema-mi-erdekel.json    # mit gyűjtünk, honnan, milyen gyakran (+ ellenőrzési jelölések, kockázati szempontok)
tests/validate.py              # adatteszt: források, évek, számok, kockázati pontok, kitöltöttség
```

## Teszt

```
python3 tests/validate.py
```

Hibát jelez, ha egy hivatkozott forrás hiányzik, egy érték nem szám, az évek nincsenek sorrendben, vagy egy kockázati pont 1–5-ön kívül esik. Cégenként kiírja a kitöltöttséget is.

Minden adat statikus JSON. A felület `fetch()`-csel tölti be, ezért bármilyen statikus webszerveren fut.

## Futtatás saját gépen vagy szerveren

```
python3 -m http.server 8080     # majd: http://localhost:8080
```

Saját szerveren elég a mappát feltölteni (Apache/nginx, cPanel public_html alá is).
Közvetlenül fájlként (file://) megnyitva a böngésző nem engedi a JSON betöltését.

## Új cég felvétele

1. `data/companies/<id>.json` a Leadec mintájára.
2. Új sor a `data/companies.json`-ba.

## Adatmodell, röviden

- Pénzügyek: `financials.years[]` évenként; minden érték `{ "v": szám (M Ft), "src": "sX", "note": "opcionális" }` vagy `null`, ha nincs adat.
- Forrás: a `sources` objektumban, `sX` kulccsal (cím + URL). Minden adat mellett látszik a forrás száma.
- Ellenőrzés: minden adat mellett `check` = ellenőrzött / egy forrás / ellentmondó / állítás; a cégfájl `checks[]` listája a keresztellenőrzési napló.
- Állami és politikai rész: `state`, `political`, `risk` (6 szempont, 1–5).
- Kitöltöttség: a séma `path` mezői alapján számolódik (pl. `financials.years[].ebitda`).

## Továbbfejlesztési irány (Code / saját szerver)

- Ütemezett letöltők (Node vagy Python) a JSON-ok frissítésére.
- Az e-beszamolo.im.gov.hu keresője captchát használ, ezért a beszámolókat kézzel kell letölteni, vagy fizetős API kell hozzá.
- Később SQLite vagy Postgres, ha 50+ cég lesz, vagy több felhasználó.

## Összehasonlítás nézet (`#osszehasonlitas`)
A fejléc „Összehasonlítás” gombja. Az összes cég JSON-jából számol, külön adatfájl nincs.
- Szűrők: év, rangsor mutatója, csoport (FM-szolgáltató / Ingatlantanácsadó / Ingatlantulajdonos / Csak üzemeltetés – a `segment` mezőből), kizárt munkáltatók, 500 M Ft alatti cégek.
- KPI-csempék, rangsor-sávdiagram, méret–jövedelmezőség pontdiagram (log skála), kockázati hőtérkép, rendezhető táblázat sparkline-nal.
- Ha a választott év hiányzik, az előző év adatát mutatja „(év)” jelöléssel; `*` = csoport- vagy konszolidált adatalap.

## Jó ha tudod
Cégenként opcionális `goodToKnow` lista: `{date, kind: hír|háttér|állás|állítás, text, check, src[]}`. Az adatlapon a Hírek után jelenik meg, dátum szerint csökkenő sorrendben. Az `állítás` típus nem igazolt információ (pletyka, felhasználói közlés, névegyezés). Generálás: `tools/good_to_know.py`.
