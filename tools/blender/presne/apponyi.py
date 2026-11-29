# Apponyiho palác, Radničná 1 – neskorobarokový mestský palác grófa Juraja Apponyiho (1761–1762, prestavba starších
# domov, architekt neznámy), od obnovy 2004–2008 súčasť Múzea mesta Bratislavy. Trojpodlažné uličné krídlo s jedinou
# fasádou do Radničnej (12 osí v troch úsekoch po 4, fasáda sa dvakrát láme podľa krivky ulice): prízemie s pásovou
# bosážou, polkruhový portál na 2. osi od Starej radnice s pilastrami, segmentovo zdvihnutou rímsou a rokajovou
# kartušou s mestským erbom, tmavozelené vráta; piano nobile s vysokými oknami v šambránach s uchami a dvoma typmi
# rokokových nadokenných korún (oblúková s kartušou, nižšia lomená), 2. poschodie s menšími oknami a lambrekýnmi
# v parapetoch; lomená biela omietka, kamenný sokel. Sedlová strecha z červenohnedej bobrovky s vikiermi a bielymi
# komínmi, konce strechy opreté o susedné domy. Dvorová fasáda do nádvoria pri Starej radnici.
# Presný model exteriéru podľa prieskumu v napady/pamiatky-podklady.md („Apponyiho palác“):
#  - pôdorys z OSM (relácia 21996513), výšky z laserového skenovania ÚGKK (DMP/DMR, INSPIRE WMS),
#  - fasáda podľa verejných fotografií (Wikimedia Commons, len na porovnanie) a správ o obnove 2004–2008.
# Lokálna sústava: u = pozdĺž fasády (azimut 140°, od SZ nárožia pri Starej radnici na JV), v = do bloku (na SV);
# začiatok = SZ nárožie uličnej fasády (OSM). Nula výšky = dlažba Radničnej pred stredom fasády (≈ 138,45 m); ulica
# klesá od SZ (+0,25 m) k JV (−0,25 m).
import math

from veze import Geo
from spolocne import material
from presne.snd import Hrana, doska, blok, oblukova_doska, ovalna_doska, segmentova_rimsa
from presne.radnica import rovina, strecha, stena_pod_strechou, vikier

BIELA, STUK, RYHA, SOKEL = '#ece8dc', '#f3f0e8', '#d8d2c4', '#c9c0ae'
STRECHA, KOMIN, PLECH = '#9a5038', '#eeebe3', '#5b5e60'
RAMY, SKLO, VRATA, ERB_C, ERB_B = '#f6f5f1', '#2e3540', '#1f3b2e', '#a8322d', '#f2f0ea'

AZ = math.radians(140.0)
U = (math.sin(AZ), math.cos(AZ))
V = (-U[1], U[0])
O = (-17.37, 9.42)                      # SZ nárožie uličnej fasády (Blender: x = x hry, y = −z hry, od stredu)


def B(u, v):
    return (O[0] + U[0] * u + V[0] * v, O[1] + U[1] * u + V[1] * v)


def H(a, b):
    return Hrana(B(*a), B(*b))


def R(a, b, z0, sklon):
    return rovina(B(*a), B(*b), z0, sklon, uv=False)


# --- rozmery (m nad dlažbou Radničnej pred stredom fasády) ------------------------------------------------------------
# Laser (DMP, mriežka 1 m): hlavná rímsa ~13,6 m, hrebeň ~20,9 m (v strede traktu, sklon ~48°), komíny ~22 m; strecha
# na JV konci klesá k nižšiemu nárožnému domu na Laurinskej. Podlažia z fotiek (mierka z výšky rímsy): prízemie
# ~5 m, piano nobile ~4,5 m, 2. poschodie ~4 m.
Z_PATA = -0.8
Z_KORDON = 5.0
Z_RIMSA = 13.6
Z_HREBEN = 20.9
SKLON = 1.1
# uličná fasáda: tri úseky po 4 osiach (zlomy podľa ulice), SV strana (nádvorie) a koniec pri Laurinskej podľa OSM
FASADA = [(0.0, 0.0), (13.2, 0.0), (26.3, 1.4), (39.48, 4.47)]
DVOR = [(39.48, 4.47), (38.94, 8.72), (31.01, 13.05), (29.73, 16.32), (24.9, 15.15), (18.75, 13.79), (16.85, 13.46),
        (6.3, 13.29), (1.69, 13.23)]
USEKY = [[(0.0, 0.0), (13.2, 0.0), (13.2, 13.43), (1.69, 13.23)],
         [(13.2, 0.0), (26.3, 1.4), (26.3, 15.49), (13.2, 13.43)],
         [(26.3, 1.4), (39.48, 4.47), (38.94, 8.72), (29.73, 16.32), (26.3, 15.49)]]
STRECHY = [[R((0.0, 0.0), (13.2, 0.0), Z_RIMSA, SKLON), R((13.2, 13.43), (1.69, 13.23), Z_RIMSA, SKLON)],
           [R((13.2, 0.0), (26.3, 1.4), Z_RIMSA, SKLON), R((26.3, 15.49), (13.2, 13.43), Z_RIMSA, SKLON)],
           [R((26.3, 1.4), (39.48, 4.47), Z_RIMSA, SKLON), R((38.94, 8.72), (29.73, 16.32), Z_RIMSA, SKLON),
            R((29.73, 16.32), (26.3, 15.49), Z_RIMSA, SKLON)]]
PORTAL_OS = 1                           # portál na 2. osi od Starej radnice
KORUNY_A = (1, 4, 7, 10)                # osi s oblúkovou korunou s kartušou (ostatné majú nižšiu lomenú)


def teren(u):
    return 0.25 - 0.5 * u / 39.5


def osi_useku(i):
    """Stredy 4 osí v úseku i (vzdialenosť od začiatku úseku) a dĺžka úseku."""
    a, b = FASADA[i], FASADA[i + 1]
    L = math.hypot(b[0] - a[0], b[1] - a[1])
    return [L * (k + 0.5) / 4 for k in range(4)], L


# --- prvky fasády ----------------------------------------------------------------------------------------------------

def okno(G, M, h, s, w, z0, z1, ram=0.17, priecnik=True):
    """Biele drevené okno (2 krídla × 3 tabule) v profilovanej šambráne."""
    doska(G, M['stuk'], h, s, w + 2 * ram, z0 - ram, z1 + ram, 0.03)
    doska(G, M['sklo'], h, s, w, z0, z1, 0.05)
    doska(G, M['ramy'], h, s, 0.08, z0, z1, 0.07)
    if priecnik:
        for f in (1 / 3, 2 / 3):
            z = z0 + (z1 - z0) * f
            doska(G, M['ramy'], h, s, w, z - 0.03, z + 0.03, 0.07)
    doska(G, M['ramy'], h, s, w, z1 - 0.03, z1 + 0.02, 0.07)


def okno_prizemie(G, M, h, s):
    okno(G, M, h, s, 1.25, 1.45, 3.4)
    blok(G, M['stuk'], h, s, 1.75, 0.12, 1.12, 1.26)


def okno_1p(G, M, h, s, typ):
    """Okno piana nobile: šambrána s uchami, parapetné zrkadlo s kvapkami, rokoková koruna (A s kartušou / B lomená),
    kryté tmavosivým plechom."""
    okno(G, M, h, s, 1.3, 5.95, 8.5)
    for k in (-1, 1):
        blok(G, M['stuk'], h, s + k * 0.86, 0.22, 0.06, 8.25, 8.75)
    blok(G, M['stuk'], h, s, 1.8, 0.12, 5.6, 5.72)
    doska(G, M['stuk'], h, s, 1.35, 5.05, 5.55, 0.04)
    for k in (-1, 0, 1):
        blok(G, M['stuk'], h, s + k * 0.45, 0.12, 0.06, 4.88, 5.05)
    blok(G, M['stuk'], h, s, 1.9, 0.14, 8.78, 8.95)
    if typ == 'A':                                                         # oblúková koruna s rokajovou kartušou
        segmentova_rimsa(G, M['stuk'], h, s, 2.15, 8.95, 0.7, 0.22)
        segmentova_rimsa(G, M['plech'], h, s, 2.2, 9.1, 0.7, 0.07)
        ovalna_doska(G, M['stuk'], h, s, 9.3, 0.36, 0.3, 0.15, seg=12)
        ovalna_doska(G, M['stuk'], h, s, 9.33, 0.2, 0.17, 0.19, seg=10)
        for k in (-1, 1):
            ovalna_doska(G, M['stuk'], h, s + k * 0.62, 9.12, 0.22, 0.12, 0.13, seg=8)
            ovalna_doska(G, M['stuk'], h, s + k * 0.98, 8.85, 0.12, 0.2, 0.12, seg=8)
    else:                                                                  # nižšia lomená koruna s volútami
        a, b, c = (*h.bod(s - 1.0, 0.13), 8.95), (*h.bod(s, 0.13), 9.6), (*h.bod(s + 1.0, 0.13), 8.95)
        G.tram(M['stuk'], a, b, 0.22)
        G.tram(M['stuk'], b, c, 0.22)
        G.tram(M['plech'], (a[0], a[1], a[2] + 0.15), (b[0], b[1], b[2] + 0.15), 0.09)
        G.tram(M['plech'], (b[0], b[1], b[2] + 0.15), (c[0], c[1], c[2] + 0.15), 0.09)
        ovalna_doska(G, M['stuk'], h, s, 9.12, 0.2, 0.14, 0.13, seg=10)
        for k in (-1, 1):
            ovalna_doska(G, M['stuk'], h, s + k * 1.02, 8.82, 0.11, 0.18, 0.12, seg=8)


def okno_2p(G, M, h, s):
    okno(G, M, h, s, 1.2, 10.3, 12.05)
    for k in (-1, 0, 1):                                                    # parapet na troch kvádrikoch
        blok(G, M['stuk'], h, s + k * 0.45, 0.14, 0.1, 9.88, 10.02)
    blok(G, M['stuk'], h, s, 1.6, 0.1, 10.02, 10.12)
    zub = [(*h.bod(s - 0.65, 0.03), 9.4), (*h.bod(s + 0.65, 0.03), 9.4), (*h.bod(s + 0.65, 0.03), 9.78),
           (*h.bod(s, 0.03), 9.88), (*h.bod(s - 0.65, 0.03), 9.78)]          # lambrekýn so špicatým horným okrajom
    G.plocha(M['stuk'], zub)


def portal(G, M, h, s, u):
    """Polkruhový portál: archivolta s kľúčom, pilastre na vysokých podstavcoch s rokajovými hlavicami, kladie
    so segmentovo zdvihnutou rímsou, rokajová kartuša s mestským erbom, tmavozelené vráta."""
    zg = teren(u)
    w, zp = 2.5, zg + 2.75
    oblukova_doska(G, M['stuk'], h, s, w + 0.6, Z_PATA, zp, 0.05)
    oblukova_doska(G, M['vrata'], h, s, w, Z_PATA, zp, 0.08)
    doska(G, M['plech'], h, s, 0.05, zg, zp + w / 2, 0.1)
    for k in (-1, 1):
        for z0, z1 in ((zg + 0.4, zg + 1.6), (zg + 1.8, zp - 0.1)):
            doska(G, M['plech'], h, s + k * w / 4, w / 2 - 0.4, z0, z1, 0.09)
        doska(G, M['vrata'], h, s + k * w / 4, w / 2 - 0.5, zg + 0.5, zp - 0.2, 0.1)
    blok(G, M['stuk'], h, s, 0.5, 0.2, zp + w / 2 + 0.05, zp + w / 2 + 0.6)  # kľúč
    for k in (-1, 1):
        x = s + k * (w / 2 + 0.55)
        blok(G, M['sokel'], h, x, 0.7, 0.34, Z_PATA, zg + 1.2)             # podstavec
        blok(G, M['stuk'], h, x, 0.52, 0.26, zg + 1.2, zg + 3.85)
        blok(G, M['stuk'], h, x, 0.66, 0.36, zg + 3.85, zg + 4.25)          # hlavica
        blok(G, M['stuk'], h, x, 0.85, 0.42, zg + 4.25, zg + 4.6)           # kladie
    segmentova_rimsa(G, M['stuk'], h, s, w + 2.0, zg + 4.45, 0.75, 0.32)
    zc = zg + 4.75
    ovalna_doska(G, M['stuk'], h, s, zc, 0.85, 0.62, 0.2, seg=14)          # rokajová kartuša
    for k in (-1, 1):
        ovalna_doska(G, M['stuk'], h, s + k * 0.85, zc - 0.25, 0.35, 0.22, 0.16, seg=8)
    ovalna_doska(G, M['erb_c'], h, s, zc, 0.38, 0.42, 0.24, seg=12)        # mestský erb: červený štít, biela brána
    doska(G, M['erb_b'], h, s, 0.46, zc - 0.32, zc + 0.05, 0.26)
    for k in (-1, 0, 1):
        doska(G, M['erb_b'], h, s + k * 0.17, 0.12, zc + 0.05, zc + 0.27, 0.26)
    doska(G, M['erb_c'], h, s, 0.16, zc - 0.32, zc - 0.08, 0.27)


def rimsy(G, M, h, s0, s1, kordon=True):
    L, s = s1 - s0, (s0 + s1) / 2
    blok(G, M['sokel'], h, s, L, 0.1, Z_PATA, 0.75)
    if kordon:
        blok(G, M['stuk'], h, s, L, 0.24, Z_KORDON - 0.35, Z_KORDON)
        blok(G, M['stuk'], h, s, L, 0.12, Z_KORDON - 0.5, Z_KORDON - 0.35)
    blok(G, M['stuk'], h, s, L, 0.1, Z_RIMSA - 0.9, Z_RIMSA - 0.6)
    blok(G, M['stuk'], h, s, L + 0.3, 0.35, Z_RIMSA - 0.6, Z_RIMSA - 0.3)
    blok(G, M['stuk'], h, s, L + 0.6, 0.65, Z_RIMSA - 0.3, Z_RIMSA)


def bosaz(G, M, h, s0, s1):
    z = 1.15
    while z < Z_KORDON - 0.55:
        doska(G, M['ryha'], h, (s0 + s1) / 2, s1 - s0, z, z + 0.04, 0.012)
        z += 0.38


# --- stavba ------------------------------------------------------------------------------------------------------------

def postav_strechu(G, M):
    for obrys, roviny in zip(USEKY, STRECHY):
        strecha(G, M['strecha'], [B(*p) for p in obrys], roviny)
    # vikiere do ulice (malé sedlové, jeden väčší nad stredným úsekom) a biele komíny na hrebeni (skupiny 3 + 2)
    for i, (s, w, vys) in ((0, (1.65, 0.95, 1.05)), (0, (8.25, 0.95, 1.05)), (1, (1.6, 2.2, 1.7)), (1, (8.2, 0.95, 1.05)),
                           (2, (3.3, 0.95, 1.05)), (2, (9.9, 0.95, 1.05))):
        h = H(FASADA[i], FASADA[i + 1])
        d = 1.6
        vikier(G, M, h, s, d, Z_RIMSA + SKLON * d, SKLON, w, vys, M['biela'], M['strecha'], strmost=1.0, okno_w=w * 0.55)
    for u, v in ((21.8, 7.7), (23.2, 7.75), (24.6, 7.8), (31.5, 8.6), (33.0, 8.3)):
        c = B(u, v)
        G.kvader(M['komin'], c, U, 0.75, 0.55, 18.5, 22.0)
        G.kvader(M['komin'], c, U, 0.95, 0.75, 21.75, 21.9)
        G.kvader(M['plech'], c, U, 0.9, 0.7, 22.0, 22.08)


def postav_fasadu(G, M):
    ui = 0
    for i in range(3):
        a, b = FASADA[i], FASADA[i + 1]
        h = H(a, b)
        stena_pod_strechou(G, M['biela'], h.a, h.b, STRECHY[i])
        rimsy(G, M, h, 0.0, h.L)
        bosaz(G, M, h, 0.0, h.L)
        osi, L = osi_useku(i)
        for k, s in enumerate(osi):
            u = a[0] + (b[0] - a[0]) * s / L
            if ui == PORTAL_OS:
                portal(G, M, h, s, u)
            else:
                okno_prizemie(G, M, h, s)
            okno_1p(G, M, h, s, 'A' if ui in KORUNY_A else 'B')
            okno_2p(G, M, h, s)
            ui += 1
        # ploché lizény na zlomoch a nárožiach, dažďové zvody v zlomoch
        for s in (0.25, h.L - 0.25):
            blok(G, M['stuk'], h, s, 0.5, 0.05, Z_KORDON, Z_RIMSA - 0.9)
        if i < 2:
            p = h.bod(h.L - 0.05, 0.15)
            G.tram(M['plech'], (*p, Z_PATA + 0.8), (*p, Z_RIMSA - 0.1), 0.12)


def postav_dvor(G, M):
    """Dvorová (SV) fasáda do nádvoria a štítové steny na koncoch: hladká omietka, jednoduché okná v troch podlažiach."""
    steny = [(DVOR[i], DVOR[i + 1]) for i in range(len(DVOR) - 1)]
    for a, b in steny:
        h = H(a, b)
        roviny = STRECHY[2] if a[0] > 26.3 or b[0] > 26.3 else STRECHY[1] if a[0] > 13.2 or b[0] > 13.2 else STRECHY[0]
        stena_pod_strechou(G, M['biela'], h.a, h.b, roviny)
        if h.L < 3.0:
            continue
        rimsy(G, M, h, 0.0, h.L)
        koniec = a == (39.48, 4.47) or a == (38.94, 8.72)                  # koniec pri Laurinskej (štítová stena)
        if koniec:
            continue
        n = max(1, int(h.L / 3.3))
        for k in range(n):
            s = h.L * (k + 0.5) / n
            for z0, z1, w in ((1.45, 3.4, 1.2), (5.95, 8.3, 1.25), (10.3, 12.0, 1.15)):
                okno(G, M, h, s, w, z0, z1, ram=0.14)
    # SZ štítová stena pri Starej radnici (hladká, bez okien)
    stena_pod_strechou(G, M['biela'], B(1.69, 13.23), B(0.0, 0.0), STRECHY[0])


def postav():
    """Vracia (Geo, výška modelu)."""
    G = Geo()
    M = {
        'biela': material('omietka-apponyi', BIELA, drsnost=0.85),
        'stuk': material('stuk-apponyi', STUK, drsnost=0.8),
        'lizeny': material('stuk-apponyi', STUK, drsnost=0.8),
        'ryha': material('bosaz-ryha-apponyi', RYHA, drsnost=0.9),
        'sokel': material('kamen-sokel-apponyi', SOKEL, drsnost=0.85),
        'strecha': material('bobrovka-apponyi', STRECHA, drsnost=0.75),
        'komin': material('komin-apponyi', KOMIN, drsnost=0.9),
        'plech': material('plech-apponyi', PLECH, drsnost=0.5, kov=0.3),
        'ramy': material('ramy-apponyi', RAMY, drsnost=0.7),
        'sklo': material('sklo-apponyi', SKLO, drsnost=0.15, kov=0.4),
        'vrata': material('vrata-apponyi', VRATA, drsnost=0.6),
        'erb_c': material('erb-cervena-apponyi', ERB_C, drsnost=0.6),
        'erb_b': material('erb-biela-apponyi', ERB_B, drsnost=0.6),
    }
    postav_strechu(G, M)
    postav_fasadu(G, M)
    postav_dvor(G, M)
    return G, 22.1                      # vrch komínov (hrebeň 20,9 m)


# bod na dlažbe Radničnej pred stredom fasády (lokálne x, z hry) – model sa kladie naň
_zb = B(19.8, -2.3)
ZAKLADNA_BOD = [round(_zb[0], 2), round(-_zb[1], 2)]
