"""'Jó ha tudod' tételek és az ICON–Csányi kiegészítés (2026-12-04)."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def load(cid):
    with open(f"{ROOT}/data/companies/{cid}.json", encoding="utf-8") as f: return json.load(f)
def save(c):
    with open(f"{ROOT}/data/companies/{c['id']}.json", "w", encoding="utf-8") as f: json.dump(c, f, ensure_ascii=False, indent=1)
def src(c, title, url):
    for k, s in c['sources'].items():
        if s['url'] == url: return k
    n = max(int(k[1:]) for k in c['sources']) + 1
    c['sources'][f"s{n}"] = {"title": title, "url": url}; return f"s{n}"
def g(c, date, kind, text, check, srcs):
    c.setdefault('goodToKnow', [])
    if any(x['text'] == text for x in c['goodToKnow']): return
    c['goodToKnow'].append({"date": date, "kind": kind, "text": text, "check": check, "src": [src(c, t, u) for t, u in srcs]})

S = {
 'bona': ("Bonafarm-csoport – Bonafarm Zrt. vezetése", "https://bonafarmcsoport.hu/en/group-member-companies/bonafarm-zrt/"),
 'tm': ("Trademagazin – Csányi Attila a Bonafarm fejlesztéseiről", "https://trademagazin.hu/en/csanyi-attila-nagy-fejleszteseket-hajt-vegre-a-bonafarm"),
 'nkfih': ("NKFIH – Csányi Attila, Innovációs Testület", "https://nkfih.gov.hu/english-2017/innovation-board/attila-csanyi"),
 'kakosy': ("Portfolio – Kakosy Zsolt (ICON) előadói profil", "https://www.portfolio.hu/rendezvenyek/eloado/kakosy-zsolt/3831"),
}

# ---------- ICON ----------
c = load('icon')
cw = 's9'
g(c, '2026-12', 'állítás', "Saját közlésed szerint az ICON a Csányi-érdekkörhöz tartozik. Ezt cégadatból még nem tudtam igazolni (lásd a következő tételeket).", 'állítás', [])
g(c, '2017-07-20', 'háttér', "Az ICON egyik tulajdonosa, a Cragmont Zrt. igazgatóságában 2017. július 20. óta ül Csányi Attila (Kvancz Gábor és dr. Szűcs Ernő Péter mellett). A Cragmont négy tulajdonosa név szerint nem látható ingyenes forrásban.", 'egy forrás', [])
c['goodToKnow'][-1]['src'] = [cw]
g(c, '2026', 'háttér', "Csányi Attila 2009 óta a Bonafarm Zrt. vezérigazgatója és a Csányi Alapítvány kuratóriumi tagja. A Bonafarm-csoport tulajdonosa a sajtó szerint Csányi Sándor, az OTP elnök-vezérigazgatója.", 'egy forrás', [S['bona'], S['tm'], S['nkfih']])
g(c, '2026-12', 'állítás', "Hogy a Cragmont igazgatósági tagja és a Bonafarm-vezér ugyanaz a személy, az csak névegyezés. Születési dátumot vagy lakcímet nem tudtam összevetni .", 'állítás', [])
g(c, '2026', 'háttér', "A Bonafarm Zrt. székhelye a MOM Parkban van, és a MOM Park ingatlankezelését az ICON végzi. Ebből üzleti kapcsolat nem következik, csak egybeesés.", 'egy forrás', [S['bona'], S['kakosy']])
g(c, '2026', 'háttér', "Kakosy Zsolt irányítja az ICON kb. 640 000 m²-es ingatlankezelési portfólióját (MOM Park, Corvin5).", 'egy forrás', [S['kakosy']])
c['political']['summary'] = "A tulajdonos Cragmont Zrt. igazgatóságában ül Csányi Attila. Ha ő azonos a Bonafarm vezérigazgatójával, az ICON a Csányi család érdekköréhez köthető. Ez a te közlésed és névegyezés, cégadatból még nem igazolt. Közvetlen politikai szerepvállalásra utaló forrást nem találtam."
c['political']['items'] = [
 {"type": "tény", "check": "egy forrás", "fact": "Csányi Attila 2017 óta a Cragmont Zrt. (ICON-tulajdonos) igazgatósági tagja.", "src": [cw]},
 {"type": "tény", "check": "egy forrás", "fact": "Csányi Attila a Bonafarm Zrt. vezérigazgatója; a Bonafarm-csoport Csányi Sándor tulajdona.", "src": [src(c,*S['bona']), src(c,*S['tm'])]},
 {"type": "állítás", "fact": "A két Csányi Attila azonossága és az ICON Csányi-kötődése nem igazolt (felhasználói közlés + névegyezés).", "src": []},
]
for r in c['risk']['scores']:
    if r['dim'] == 'Politikai kitettség':
        r['score'] = 3; r['why'] = "Ha a Csányi-kötődés igaz, nagy magyar üzleti csoport része, amely minden kormánnyal együttműködött. Nem igazolt, ezért közepes."
c['risk']['overall'] = "Közepes politikai kitettség a nem igazolt Csányi-kötődés miatt. Gyorsan növő, magánpiaci cég; pénzügyileg csak részben átlátható."
save(c)

# ---------- többi cég ----------
def add(cid, items):
    c = load(cid)
    for it in items: g(c, *it)
    save(c)

add('leadec', [
 ('2026-03-18', 'hír', "2026 januárjától a Leadec bővítette a TFM- és karbantartási megbízást a BMW debreceni gyárában: a 120 fős helyi csapat 40 technikussal nőtt. Ügyvezető: Dákai Ferenc.", 'ellenőrzött',
  [("Leadec – BMW Debrecen sajtóközlemény (2026.03.18.)", "https://hungary.leadec-services.com/fileadmin/Hungary/Leadec-BMW-sajtokoezlemeny-2026_marcius_18.pdf"), ("produktion.de – Leadec erweitert TFM in Debrecen", "https://www.produktion.de/instandhaltung/leadec-erweitert-technisches-facility-management-in-debrecen/2632210")]),
 ('2026-03-18', 'háttér', "A Leadec Magyarországon több mint 1000 főt foglalkoztat 12 városban (Győr, Kecskemét, Szentgotthárd, Cegléd, Szeged, Makó, Szombathely, Debrecen, Budapest, Hatvan, Miskolc, Maklár). A debreceni munka 24/7 műszakban fut.", 'egy forrás',
  [("Leadec – angol sajtóközlemény (2026.03.18.)", "https://hungary.leadec-services.com/fileadmin/corporate/Documents/04_Press_Releases/2026/2026_03_18_Media_release_Leadec_takes_on_additional_technical_services_at_the_BMW_Group_plant_in_Debrecen.pdf")]),
 ('2026-03-10', 'hír', "Új SSC-központ Győrben.", 'egy forrás', [("HIPA – Leadec új SSC-központ", "https://a00.hipa.hu/news/leadec-strengthened-its-presence-with-a-new-ssc-centre/")]),
])
add('bn-liwo', [
 ('2026-03-04', 'hír', "A B+N Csoport LIWO Group néven folytatja; 9 országban, közel 30 000 fővel, kb. 21 000 helyszínen.", 'egy forrás', [("Xpatloop – B+N becomes LIWO Group", "https://xpatloop.com/channels/2026/specials/hungarys-b-plus-n-rebranding-to-liwo-group.html")]),
 ('2026', 'háttér', "Magyarországon kb. 16 000 munkavállaló.", 'egy forrás', [("Xpatloop – LIWO Group Hungary", "https://xpatloop.com/channels/2026/specials/liwo-group-hungary-scaled-from-a-family-home-to-a-regional-giant.html")]),
 ('2026', 'háttér', "Kapcsolat: Kokas János, Head of Hard FM Hungary (Portfolio Property Investment Forum 2026 előadó).", 'egy forrás', [("Portfolio – Property Investment Forum 2026 program", "https://www.portfolio.hu/en/events/conference-property/property-investment-forum-2026/2034/program")]),
 ('2026-05-01', 'háttér', "Az új egészségügyi miniszter, Hegedűs Zsolt Semmelweis-rendet hozott létre a kórházi fertőzések visszaszorítására, a takarításért felelősöket is bevonva. A kórházi takarítás így politikailag figyelt terület (Claude értékelése, nem a LIWO-ról szóló hír).", 'egy forrás',
  [("444 – Semmelweis-rend", "https://444.hu/2026/05/01/lex-guriga-utan-jon-a-semmelweis-rend-az-o-dolguk-lesz-hogy-mindig-legyen-wc-papir-es-szappan-a-korhazakban")]),
])
add('future-fm', [
 ('2026-01-01', 'hír', "Január 1-től Borné Takács Kata a vezérigazgató, Mikó Zoltánt váltotta.", 'egy forrás', [("Portfolio – Új vezető a Future FM élén", "https://www.portfolio.hu/ingatlan?page=57")]),
])
add('neo', [
 ('2026-02-15', 'hír', "A NEO nyert a MÁV Pályaműködtetési Zrt. épületépítési keretmegállapodás-tenderén. Állami (MÁV) megrendelő.", 'egy forrás', [("D&T Europe – NEO wins MÁV subsidiary tender", "https://dteurope.com/?p=78066")]),
])
add('dome', [
 ('2025-08-04', 'hír', "A Shopper Park Plus (14 Tesco-horgonyú bevásárlópark) szándéknyilatkozatot írt alá a Dome-mal a műszaki üzemeltetés folytatásáról, jelentős költségcsökkentés mellett.", 'egy forrás', [("D&T Europe – SPP signs Dome", "https://dteurope.com/?p=74753")]),
 ('2026', 'hír', "A Dome csoportszinten a SINGU CAFM-platformra állt át; terepi (Field Service) modul 2027 elejére tervezve.", 'egy forrás', [("LinkedIn – SINGU bejelentés (Tomasz Bąk)", "https://pl.linkedin.com/in/tomasz-bak-")]),
])
add('cbre', [
 ('2026-04-15', 'állás', "CBRE GWS: FM Operations Manager, Budapest – 25 000 m², kb. 3000 fős ügyfél, hard és soft FM, 7+ év tapasztalat. Ellenőrizd, él-e még.", 'egy forrás', [("CBRE Careers – FM Operations Manager (270396)", "https://careers.cbre.com/en_US/careers/JobDetail/FM-Operations-Manager/270396")]),
])
add('bif', [
 ('2026-07-13', 'hír', "Rendkívüli közgyűlés: Zdeborsky György exbankár az igazgatóság és az audit bizottság tagja lett (2027 április végéig). A BIF többségi tulajdonosa Schmidt Mária családi vállalkozása.", 'egy forrás', [("Economx – Zdeborsky György a BIF-ben", "https://www.economx.hu/vallalatok/bif-zdeborsky-gyorgy-schmidt-maria/")]),
])
add('graphisoft-park', [
 ('2026-02-13', 'hír', "2026. február 23-tól új műszaki igazgatói pozíció jött létre, Gilincsek Péter töltötte be. Az üzemeltetés tehát belső irányítás alatt van.", 'egy forrás', [("Graphisoft Park – Board/Management Information", "https://financialreports.eu/filings/graphisoft-park-se-real-estate-development/boardmanagement-information/2026/19460210/")]),
 ('2026-08-12', 'hír', "Kihasználtság 94% (2026. I. félév), a budapesti átlag 88%.", 'egy forrás', [("Economx – Graphisoft Park féléves jelentés", "https://www.economx.hu/vallalatok/graphisoft-park-feleves-jelentes-netto-eredmeny/")]),
 ('2026-02-24', 'hír', "2025: bérleti bevétel 17,51 M EUR; egy fejlesztési telek eladásán kb. 11,1 M EUR nyereség; 2026-os nettó eredmény-előrejelzés 8,1 M EUR.", 'egy forrás', [("Xpatloop – Graphisoft Park earnings", "https://xpatloop.com/channels/2026/02/graphisoft-park-mega-earnings-boosted-by-property-sale-in-north-budapest.html")]),
 ('2026-04-30', 'hír', "Az osztalékfizetés miatt 11,6 M EUR hitelt refinanszíroztak a UniCreditnél, ez évi kb. 0,5 M EUR többlet kamatköltség.", 'egy forrás', [("D&T Europe – Graphisoft Park dividend", "https://dteurope.com/?p=79371")]),
])
add('pannon-facility', [
 ('2026-07', 'háttér', "A Pannonfacility a Videoton-csoport szolgáltató cégei közé tartozik (Pannonjob, Ipari Park, VT ARtrans mellett). A csoport 2025-ben Limtronikot vett Németországban és az USA-ban.", 'egy forrás',
  [("Videoton – csoportbemutató 2026", "https://www.vtep.videoton.hu/wp-content/uploads/sites/12/2026/01/vtep_general-presentation-short_hun_2026_01.pdf"), ("Portfolio – Videoton expands abroad", "https://www.portfolio.hu/en/business/20250723/videoton-expands-abroad-with-acquisitions-in-germany-and-usa-775931")]),
])
add('strabag', [
 ('2026-08-20', 'hír', "A STRABAG PFS-csoport Romániába lépett (Brenneka felvásárlás).", 'egy forrás', [("Property Forum – STRABAG PFS acquires Brenneka", "https://www.property-forum.eu/news/tag/building-services")]),
 ('2026', 'háttér', "A STRABAG PFS csoportoldala a nemzeti cégek között Németországot, Ausztriát, Lengyelországot, Szlovákiát és Csehországot sorolja, Magyarországot nem. A magyar cég helyét a csoportban érdemes tisztázni.", 'egy forrás', [("STRABAG PFS – Our group of companies", "https://www.strabag-pfs.com/en/about-us/our-group-of-companies")]),
])
add('cushman', [
 ('2023-09', 'háttér', "Pados Gergely 2013 óta vezeti; a cég a DTZ-vel egyesült, 9 üzletág, 90+ szakértő.", 'egy forrás', [("Cushman & Wakefield – 30 years of success", "https://www.cushmanwakefield.com/en/hungary/news/2023/09/30-years-of-success")]),
])
add('apleona', [
 ('2026-06', 'háttér', "Korábbi név: Apleona HSG Kft.; 2005 óta van jelen a magyar piacon.", 'egy forrás', [("OPTEN – Apleona Magyarország Kft.", "https://webshop.opten.hu/apleona-magyarorszag-kft-e10370079.html")]),
])
print("ok")
