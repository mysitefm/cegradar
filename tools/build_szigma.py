import sys; sys.path.insert(0,"tools")
from _helpers import company, save
B="egyedi"
def gv(x,note="CompanyWall: teljes bevétel",src=["s1"]): return {"v":x,"src":src,"check":"egy forrás","note":note}
c=company("szigma-coop", name="Szigma-Coop Kft.", segment="Épületgépészeti kivitelező (építőipar) / üzemeltetés-karbantartás", city="Győr",
 summary="Győri épületgépészeti vállalkozás, a weboldala szerint 1990 óta. Fő- és szakkivitelezés, mérnöki szolgáltatás és hosszú távú üzemeltetés-karbantartás: légtechnika, fűtés-hűtés, víz-csatorna, tűzvédelem, technológiai közegellátás. Ipari ügyfelek (Bosch Hatvan, Bridgestone, Lotte, Tetra Pak, Toray stb.). 2025: 5,17 Mrd Ft bevétel, 489 M Ft adózott eredmény, 26 fő. Magánszemély tulajdonosok.",
 basics={"fullName":"Szigma-Coop Korlátolt Felelősségű Társaság","shortName":"Szigma-Coop Kft.","regNo":"08-09-026312","taxNo":"24845173-2-08","seat":"9028 Győr, Serfőződombi dűlő 3.","activity":"4322 Víz-, gáz-, fűtés-, légkondicionáló-szerelés","founded":"2014. 02. 10. (a csoport 1990 óta működik)","capital":"","formerNames":[],"rating":"CompanyWall 2026: AA+","src":["s1","s3"]},
 group={"ownerChain":[{"name":"Horváth Zoltán, Fulmer Gábor, Grosz Alexandra","role":"Magánszemély tulajdonosok (arányok nem ismertek)","src":"s1"}],
  "related":[{"name":"Szigma-Coop Group Kft. (korábban HOPFERWIESER Kft.)","regNo":"08-09-035484","seat":"9028 Győr, Serfőződombi dűlő 3.","status":"Testvércég, tulajdonosok: Fulmer Gábor, Horváth Zoltán","detail":"1990-ben alapítva. 2025: 74 M Ft bevétel, 15 M Ft eredmény, 4 fő. A 2024-es 160 M Ft-os eredmény meghaladja a bevételt, valószínűleg osztalék vagy egyéb bevétel; ezért csoportösszeg nem készült (kettős számítás veszélye).","src":"s2"}],
  "facts":[],"note":"A Group Kft. kicsi és holding-jellegű, a számok a működő Szigma-Coop Kft.-é."},
 fin={2023:{"basis":B,"revenue":gv(3840),"netProfit":gv(261,"CompanyWall"),"equity":gv(1232,"CompanyWall"),"fixedAssets":gv(140,"CompanyWall"),"headcount":gv(24,"CompanyWall")},
      2024:{"basis":B,"revenue":gv(4850),"netProfit":gv(993,"CompanyWall"),"equity":gv(2075,"CompanyWall"),"fixedAssets":gv(176,"CompanyWall"),"headcount":gv(24,"CompanyWall")},
      2025:{"basis":B,"revenue":gv(5172),"netProfit":gv(489,"CompanyWall"),"equity":gv(2112,"CompanyWall"),"fixedAssets":gv(156,"CompanyWall"),"headcount":gv(26,"CompanyWall")}},
 extra=[{"label":"Árbevétel / fő","value":"kb. 199 M Ft (alvállalkozói modellre utal)","src":"s1","year":2025}],
 gaps="A bevétel a CompanyWall 'teljes bevétel' adata (nettó árbevétel külön nincs ellenőrizve). A 2021–2022-es adatok és az üzemeltetési bevétel aránya hiányzik.",
 people=[{"name":"Horváth Zoltán","role":"ügyvezető, tulajdonos","note":"","src":["s1"]},{"name":"Fulmer Gábor","role":"ügyvezető, tulajdonos","note":"","src":["s1"]},{"name":"Grosz Alexandra","role":"tulajdonos","note":"","src":["s1"]}],
 contact={"phone":"+36 96 999 291","email":"info@szigma-coop.hu","web":"https://www.szigma-coop.hu","career":"","linkedin":"","src":"s3"},
 sites=[{"city":"Győr","address":"Serfőződombi dűlő 3."}], sitesSrc="s1",
 services=["Fő- és szakkivitelezés (épületgépészet)","Mérnöki szolgáltatás, műszaki tanácsadás","Hosszú távú üzemeltetés és karbantartás","Légtechnika, fűtés-hűtés","Víz- és csatornarendszerek","Tűzvédelmi rendszerek","Technológiai közegellátás"],
 state={"summary":"A CompanyWall szerint ajánlattevőként részt vesz közbeszerzéseken; konkrét állami megbízás nem azonosított. A referencialista magánipari ügyfelekből áll.","publicShare":{"value":"Nem ismert; a referenciák alapján valószínűleg kicsi.","src":"s1","check":"egy forrás"},"procurements":[],"subsidies":[],"financing":[]},
 political={"summary":"Magánszemély tulajdonosok. Politikai kapcsolatra utaló forrás nem található.","items":[],"proceedings":[],"policy":[]},
 rating={"value":"CompanyWall 2026: AA+","src":["s1"]},
 scores=[(2,"Közbeszerzéseken indul, de megnevezett állami megbízás nem azonosított."),(1,"Nincs utaló jel."),(1,"Magánipari ügyfélkör."),(1,"Nyereséges, erős saját tőke (2,1 Mrd Ft), AA+ minősítés."),(2,"Családias, magánszemély tulajdonosi kör; utódlás nem ismert."),(3,"Ipari beruházási ciklusnak kitett kivitelezés.")],
 overall="Alacsony kockázat. Kicsi, nagyon nyereséges épületgépész cég; az üzemeltetési üzletág súlya nem ismert.",
 forJob="Neked releváns: ipari (gyári) épületgépészet és karbantartás Győr és Komárom-Esztergom környékén (Környe-i ipari park). 26 fővel kicsi szervezet; az üzemeltetés-karbantartás ág felépítése, bővítése lehet téma, ha a tulajdonosok erre nyitottak.",
 checks=[{"item":"Pénzügyek, tulajdonosok","result":"egy forrás","detail":"CompanyWall 2023–2025."},{"item":"Profil, referenciák","result":"cég álláspontja","detail":"szigma-coop.hu"}],
 news=[],
 sources={"s1":{"title":"CompanyWall – Szigma-Coop Kft.","url":"https://www.companywall.hu/v%C3%A1llalat/szigma-coop-kft/MM2BvaHC"},
  "s2":{"title":"CompanyWall – Szigma-Coop Group Kft.","url":"https://www.companywall.hu/v%C3%A1llalat/szigma-coop-group-kft/MM2BvWRR"},
  "s3":{"title":"Szigma-Coop – weboldal","url":"https://www.szigma-coop.hu/"},
  "s4":{"title":"Szigma-Coop – Referenciák","url":"https://www.szigma-coop.hu/referenciak"},
  "s5":{"title":"OPTEN – Szigma-Coop Group Kft.","url":"https://webshop.opten.hu/szigma-coop-group-kft-e10933976.html"},
  "s6":{"title":"EMIS – Szigma-Coop Kft.","url":"https://www.emis.cn/php/company-profile/HU/Szigma-Coop_Kft_en_4100258.html"}})
c["references"]=[{"name":n,"src":["s4"]} for n in ["Bridgestone (Környe)","Becton Dickinson (Környe)","AGC (Környe)","Baolong (Szigetszentmiklós)","Coloplast (Környe)","Graphisoft Park (Budapest)","IC Hotel (Budapest)","Lotte (Környe)","Jégcsarnok (Budapest)","Nordiclight (Budapest)","Robert Bosch (Hatvan)","Tetra Pak (Budaörs)","Toray (Nyergesújfalu)","Wuppermann (Gönyű)"]]
c["goodToKnow"]=[
 {"date":"2025","kind":"háttér","check":"egy forrás","src":["s1"],"text":"Nagyon magas árbevétel/fő (kb. 200 M Ft) és 2024-ben 20% feletti nettó eredményhányad: a munka nagy részét valószínűleg alvállalkozók végzik (Claude értékelése)."},
 {"date":"1990","kind":"háttér","check":"egy forrás","src":["s5"],"text":"A Szigma-Coop Group Kft. korábbi neve HOPFERWIESER Kft.; 1990 óta működik."},
 {"date":"2026","kind":"háttér","check":"cég álláspontja","src":["s3"],"text":"ISO 9001 és ISO 14001 tanúsítás; egyes munkatársak LEED-akkreditált tervezők."},
 {"date":"2026","kind":"háttér","check":"egy forrás","src":["s4"],"text":"Referenciái között szerepel a Graphisoft Park is, amely szintén a Cégradarban van."}]
save(c)
