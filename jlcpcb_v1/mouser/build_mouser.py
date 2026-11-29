import csv, re, os
D='/home/user/ems-bus-isolated-interface/jlcpcb_v1/'
O=D+'mouser/'
USD=0.86; CAD=0.62; FX={'USD':USD,'CAD':CAD}
def R(v,mpn,mp,stock,b1,b10,b100,b1000,ref,cur,val):
    return dict(refs=ref,val=val,mpn=mpn,mou=mp,mfr='YAGEO',stock=stock,cur=cur,
        br=[(1,b1),(10,b10),(100,b100),(1000,b1000)],kind='pas',st='Ersatz',
        why='Yageo statt Uniroyal (LCSC): gleicher Wert/Toleranz 1 %/0805/125 mW, Standardteil',sol='leicht (0805)',per=len(ref.split(',')))
CADR=lambda v,mpn,mp,stock,ref,val: R(v,mpn,mp,stock,0.144,0.026,0.019,0.014,ref,'CAD',val)
USDR=lambda v,mpn,mp,stock,ref,val: R(v,mpn,mp,stock,0.10,0.018,0.012,0.010,ref,'USD',val)
def P(refs,val,mou,mpn,mfr,stock,cur,br,kind,st,why,sol):
    return dict(refs=refs,val=val,mou=mou,mpn=mpn,mfr=mfr,stock=stock,cur=cur,br=br,kind=kind,st=st,why=why,sol=sol,per=len(refs.split(',')))
L=[]
L.append(P('C1','68 pF 50 V C0G 5 % 0805','603-CC805JRNPO9BN680','CC0805JRNPO9BN680','YAGEO',1647,'CAD',[(1,.173),(10,.096),(50,.068),(100,.058),(500,.043)],'pas','exakt','gleiche MPN wie LCSC C107120','leicht (0805)'))
L.append(P('C2,C10','10 uF 25 V X5R 0805','603-CC805KKX5R8BB106','CC0805KKX5R8BB106','YAGEO',75179,'CAD',[(1,.634),(10,.374),(50,.275),(100,.243),(500,.192)],'pas','Ersatz','Samsung CL21A106KAYNNNE, Murata GRM21BR61E106KA73L, TDK C2012X5R1E106K125AB, KEMET C0805C106K3PACTU hatten 0 Lager; Yageo gleicher Wert/25 V/X5R/0805 (teurer)','leicht (0805)'))
L.append(P('C3','1 nF 50 V X7R 0805','187-CL21B102KBCNNNC','CL21B102KBCNNNC','Samsung Electro-Mechanics',50621,'CAD',[(1,.144),(10,.063),(50,.043),(100,.037),(500,.027)],'pas','exakt','gleiche MPN wie LCSC C46653','leicht (0805)'))
L.append(P('C4','1,5 nF 50 V X7R 0805','80-C0805C152K5RACTU','C0805C152K5RACTU','KEMET',8740,'CAD',[(1,.187),(10,.109),(50,.073),(100,.062),(500,.046)],'pas','Ersatz','FH 0805B152K500NT nicht bei Mouser; Yageo CC0805KRX7R9BB152 hat 0 Lager; KEMET gleicher Wert/50 V/X7R/0805','leicht (0805)'))
L.append(P('C5','4,7 nF 50 V X7R 0805','603-CC805KRX7R9BB472','CC0805KRX7R9BB472','YAGEO',71890,'CAD',[(1,.23),(10,.122),(50,.086),(100,.073),(500,.053)],'pas','Ersatz','FH 0805B472K500NT nicht bei Mouser; Yageo gleicher Wert/50 V/X7R/0805','leicht (0805)'))
L.append(P('C6,C7,C8,C9,C13','100 nF 50 V X7R 0805','603-CC805KRX7R9BB104','CC0805KRX7R9BB104','YAGEO',2171262,'USD',[(1,.19),(10,.116),(50,.081),(100,.071),(500,.053)],'pas','exakt','gleiche MPN wie LCSC C49678','leicht (0805)'))
L.append(P('C11','22 uF 25 V X5R 1206','187-CL31A226KAHNNNE','CL31A226KAHNNNE','Samsung Electro-Mechanics',1532,'USD',[(1,.81),(10,.494),(50,.366),(100,.326),(500,.283)],'pas','exakt','gleiche MPN wie LCSC C12891','leicht (1206)'))
L.append(P('D1,D2,D3,D4,D5','BAT42W Schottky 30 V SOD-123','621-BAT42W-F','BAT42W-7-F','Diodes Incorporated',2115,'USD',[(1,.43),(10,.191),(100,.167)],'dio','Ersatz','Original-Diodes-Inc statt hongjiacheng-BAT42W; gleiche Funktion/SOD-123; Katode = Streifen','leicht (SOD-123), Polaritaet beachten'))
L.append(P('D6','1N4148W 75 V SOD-123','621-1N4148W-F','1N4148W-7-F','Diodes Incorporated',8621,'CAD',[(1,.259),(10,.111),(100,.096),(500,.081)],'dio','Ersatz','Diodes statt Semtech/ST; gleicher Typ 1N4148W, SOD-123','leicht (SOD-123), Polaritaet beachten'))
L.append(P('D7','B5819W SL Schottky 1 A 40 V SOD-123','621-1N5819HW-F','1N5819HW-7-F','Diodes Incorporated',328165,'CAD',[(1,.446),(10,.196),(100,.17),(500,.15)],'dio','Ersatz','B5819W SL nicht bei Mouser; 1N5819HW-7-F: 1 A/40 V Schottky, SOD-123 (gleiches Gehaeuse, V1-Pads passen)','leicht (SOD-123), Polaritaet beachten'))
L.append(P('L1,L2','4,7 uH 1 A 1210 (L3225)','81-LQH32PN4R7NN0L','LQH32PN4R7NN0L','Murata Electronics',18432,'USD',[(1,.27),(10,.219),(100,.171),(1000,.135)],'pas','exakt','gleiche MPN wie LCSC C98021, passt wie bei JLC auf L3225M-Pads','leicht (1210)'))
L.append(P('L3','4,7 uH 5x5 (INDUCTOR_0520)','652-SRN5020TA-4R7M','SRN5020TA-4R7M','Bourns',724,'CAD',[(1,.547),(10,.455),(25,.397),(100,.373)],'ind','Ersatz (pruefen)','SWPA5020S4R7MT (Sunlord) nicht bei Mouser. Bourns SRN5020: 5,0x5,0x2,0 mm, 4,7 uH, 2,4 A (>= 2,2 A), halbgeschirmt, Anschluesse seitlich aussen; V1-Pads 2,0x2,5 mm bei +/-2,5 mm sind laenger als das Teil und decken die Anschluesse ab. Exakte Land-Pattern-Masse vor Bestellung im Datenblatt gegenpruefen','leicht bis mittel (Anschluesse an den Seiten, Kolben + Flussmittel)'))
L.append(P('LD1','LED rot 0805','604-APT2012SURCK','APT2012SURCK','Kingbright',38765,'CAD',[(1,.302),(10,.207),(100,.145)],'dio','Ersatz','NationStar NCD0805R1 nicht bei Mouser; Kingbright APT2012SURCK rot 0805 (Vf ca. 2 V, 20 mA). Polaritaetsmarkierung des Gehaeuses vor dem Loeten im Datenblatt pruefen','leicht (0805), Polaritaet beachten'))
L.append(P('LD2,LD3','LED gelb 0805','604-APT2012SYCK','APT2012SYCK','Kingbright',11076,'CAD',[(1,.302),(10,.207),(100,.145)],'dio','Ersatz','Kento KT-0805Y nicht bei Mouser; Kingbright APT2012SYCK gelb 0805 (Vf ca. 2 V). Polaritaet pruefen','leicht (0805), Polaritaet beachten'))
L.append(P('OC1','6N137 Optokoppler SO-8 (2,54 mm, Gull-Wing)','859-6N137STA1','6N137S-TA1','LITEON',47088,'CAD',[(1,1.27),(10,.887),(100,.651)],'ic','Ersatz','Lite-On 6N137S-TA1 = LCSC-Teil 6N137S-TA1-L ohne "-L" (bleifrei-Kennung); gleiche Bauform SOP-8 2,54 mm, daher Pad-kompatibel wie die JLC-Variante (README: nur ca. 1 mm Auflage statt 1,8 mm, mit Kolben aber gut loetbar)','leicht bis mittel (SO-8, Raster 2,54 mm)'))
L.append(P('OC2','6N136 Optokoppler SO-8 (2,54 mm, Gull-Wing)','859-6N136STA1','6N136S-TA1','LITEON',23848,'CAD',[(1,1.27),(10,.887),(100,.651)],'ic','Ersatz','wie OC1: Lite-On 6N136S-TA1 = ...-L ohne Suffix, gleiche Bauform','leicht bis mittel (SO-8, Raster 2,54 mm)'))
L.append(P('P1','Klemme 2-pol 5,08 mm THT (MSTBA2)','651-1757242','1757242','Phoenix Contact',21733,'CAD',[(1,.806)],'con','Ersatz (V1-Original)','Phoenix MSTBA 2,5/2-G-5,08 = das urspruengliche V1-Teil (Eagle-Package MSTBA2, Bohrung 1,397 mm passt sicher). Steckerseite (MSTB 2,5/2-STF-5,08) nicht in der BOM, ggf. separat bestellen','trivial (THT)'))
L.append(P('P2','Stiftleiste 1x4 2,54 mm THT','710-61300411121','61300411121','Wurth Elektronik',111036,'CAD',[(1,.274),(10,.235),(25,.194),(50,.163)],'con','Ersatz (ACHTUNG Bohrung)','Raster 2,54 mm passt, aber Quadratstift 0,64 mm hat Diagonale 0,91 mm > V1-Bohrung 0,8 mm (plattiert eher 0,7-0,75 mm): Stift passt NICHT ohne Aufbohren auf ca. 1,0 mm (Pad 2,0 mm Durchmesser reicht). Alternative: Rundstift-/Maschinenkontaktleiste mit <= 0,5 mm Stift (z. B. Mill-Max/Preci-Dip, hier 0 Lager bzw. Buchsenleiste, nicht bestellt). Bohren/Probe am Platinenmuster empfohlen','trivial (THT)'))
L.append(P('Q1','BC817-40 NPN SOT-23','771-BC817-40-T/R','BC817-40,215','Nexperia',701317,'CAD',[(1,.202),(10,.121),(100,.075),(500,.055)],'dio','Ersatz','Nexperia-Original statt hongjiacheng BC817-40; gleiche Pinbelegung B-E-C, SOT-23','leicht (SOT-23)'))
rs=[('R1,R7','10 k','RC0805FR-0710KL','603-RC0805FR-0710KL',4369518,'C'),('R5','390 R','RC0805FR-07390RL','603-RC0805FR-07390RL',276588,'C'),('R6','47 k','RC0805FR-0747KL','603-RC0805FR-0747KL',302708,'C'),('R8,R16','100 k','RC0805FR-07100KL','603-RC0805FR-07100KL',1386564,'C'),('R9,R11','4,7 k','RC0805FR-074K7L','603-RC0805FR-074K7L',181055,'C'),('R10','470 R','RC0805FR-07470RL','603-RC0805FR-07470RL',367597,'C'),('R12','6,8 k','RC0805FR-076K8L','603-RC0805FR-076K8L',218301,'C'),('R13','3,3 k','RC0805FR-073K3L','603-RC0805FR-073K3L',188102,'C'),('R14','150 R','RC0805FR-07150RL','603-RC0805FR-07150RL',470362,'C'),('R15','1,3 k','RC0805FR-071K3L','603-RC0805FR-071K3L',41562,'U'),('R17','1,2 k','RC0805FR-071K2L','603-RC0805FR-071K2L',119787,'U'),('R18,R19','330 R','RC0805FR-07330RL','603-RC0805FR-07330RL',316328,'U')]
for ref,val,mpn,mp,st,c in rs:
    d=(CADR if c=='C' else USDR)(0,mpn,mp,st,ref,val+' 1 % 0805'); d['val']=val+' 1 % 0805'; L.append(d)
L.append(P('U1','LM393 Komparator SOIC-8','863-LM393DR2G','LM393DR2G','onsemi',63690,'CAD',[(1,.259),(10,.179),(25,.157),(100,.134)],'ic','exakt','gleiche MPN wie LCSC C7955','leicht (SOIC-8, Raster 1,27 mm)'))

def price(br,q):
    p=br[0][1]
    for b,pp in br:
        if q>=b: p=pp
    return p
def choose(d):
    need=5*d['per']; sp=2 if d['kind'] in ('pas','dio') else 0
    base=need+sp
    best=(base,base*price(d['br'],base)); why=f'{need} + {sp} Reserve' if sp else f'{need} (keine Reserve)'
    for b,_ in d['br']:
        if b>base:
            c=b*price(d['br'],b)
            if c<=best[1]+1e-9: best=(b,c); why=f'aufgerundet auf Staffel {b} ({need} + {b-need}), billiger/gleich'
            break
    d['need']=need; d['qty']=best[0]; d['up']=price(d['br'],best[0]); d['sum']=best[1]; d['qwhy']=why
    d['eur']=d['sum']*FX[d['cur']]
for d in L: choose(d)

# --- JLC data
jl={}
for r in csv.DictReader(open(D+'EMSinterface_V1.0-BOM_JLCPCB.csv')): jl[r['Designator']]=r
# JLC unit prices (1+ tier or best tier for qty)
JP={'C107120':[(1,.0101),(500,.0079)],'C15850':[(1,.0306),(200,.0229)],'C46653':[(1,.0085),(200,.0066)],'C1717':[(1,.0075)],'C1744':[(1,.0087)],'C49678':[(1,.0138),(200,.0091)],'C12891':[(1,.0768),(200,.0619)],'C46550439':[(1,.6217),(10,.5036)],'C22466362':[(1,.0176)],'C81598':[(1,.0123)],'C8598':[(1,.0237)],'C910822':[(1,.0488)],'C98021':[(1,.1469),(50,.1183)],'C43183':[(1,.0675)],'C84256':[(1,.0134)],'C2296':[(1,.0149)],'C92651':[(1,.3567),(50,.2764)],'C336082':[(1,.543),(10,.4544)],'C441236':[(1,.0598)],'C32713270':[(1,.0329)],'C20069155':[(1,.0194)],'C17414':[(1,.0032)],'C53284030':[(1,.0202)],'C17655':[(1,.0021)],'C17713':[(1,.0068)],'C149504':[(1,.0035)],'C17673':[(1,.0023)],'C17710':[(1,.0048)],'C17772':[(1,.0028)],'C26010':[(1,.0043)],'C17471':[(1,.0028)],'C17384':[(1,.0029)],'C17379':[(1,.0048)],'C17630':[(1,.0044)],'C7955':[(1,.0593)],'C371172':[(1,.1492)]}
EXT={'C107120','C17384','C53284030','C98021','C43183','C910822','C92651','C336082','C371172','C441236','C32713270','C46550439'}
JLC_REST={'F1','F2','R2','R3','R4','U2','C12'}
def jcost(l): 
    n=5*len(l['Designator'].split(',')); return n*price(JP[l['LCSC Part #']],n)
full=sum(jcost(l) for l in jl.values()); 
rest_lines=[l for l in jl.values() if set(l['Designator'].split(','))&JLC_REST]
rest_cost=sum(jcost(l) for l in rest_lines)
# verify coverage
cov=set()
for d in L: cov|=set(d['refs'].split(','))
allr=set(); 
for l in jl.values(): allr|=set(l['Designator'].split(','))
assert cov|JLC_REST==allr and not cov&JLC_REST, (allr-cov-JLC_REST, cov&JLC_REST)

# --- order csv
with open(O+'MOUSER_ORDER.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['Mouser Part Number','Manufacturer Part Number','Manufacturer','Quantity','Customer Part Number','Description'])
    for d in L: w.writerow([d['mou'],d['mpn'],d['mfr'],d['qty'],d['refs'].replace(',',' '),d['val']])
# --- rest BOM/CPL
with open(D+'EMSinterface_V1.0-BOM_JLCPCB.csv',newline='',encoding='utf-8') as f:
    raw=f.read()
rows=list(csv.reader(raw.splitlines())); hdr=rows[0]
out=[hdr]+[r for r in rows[1:] if set(r[1].split(','))&JLC_REST]
nl='\r\n' if '\r\n' in raw else '\n'
with open(D+'EMSinterface_V1.0-BOM_JLCPCB_rest.csv','w',newline='',encoding='utf-8') as f:
    csv.writer(f,lineterminator=nl).writerows(out)
raw=open(D+'EMSinterface_V1.0-CPL_JLCPCB.csv',newline='',encoding='utf-8').read()
rows=list(csv.reader(raw.splitlines())); nl='\r\n' if '\r\n' in raw else '\n'
out=[rows[0]]+[r for r in rows[1:] if r[0] in JLC_REST]
with open(D+'EMSinterface_V1.0-CPL_JLCPCB_rest.csv','w',newline='',encoding='utf-8') as f:
    csv.writer(f,lineterminator=nl).writerows(out)
print(len(out)-1,'CPL rest rows')

# --- md
def f(x,n=3): return f'{x:.{n}f}'.replace('.',',')
tc={'CAD':0,'USD':0}
for d in L: tc[d['cur']]+=d['sum']
eur=sum(d['eur'] for d in L)
ext_full=len(EXT); ext_rest=len({l['LCSC Part #'] for l in rest_lines}&EXT)
usd_full=full+3*ext_full; usd_split_jlc=rest_cost+3*ext_rest
full_eur=usd_full*USD; split_eur=eur+usd_split_jlc*USD
M=[]
M.append('# Mouser-Bestellung V1.0 (Handloeten) + JLC-Restbestueckung\n')
M.append('Stand der Mouser-Daten: pcbparts.dev-Cache vom 2026-11-26/29 (`mouser_get_part`; Preise teils in **CAD (mouser.ca)**, teils **USD** - je Zeile angegeben; mouser.de zeigt EUR, Betraege weichen daher ab). Alle Preise netto. JLC-Preise: Tagessnapshot 2026-11-28.\n')
M.append('**Mengenbasis:** 5 Platinen. Reserve: +2 Stueck fuer Passive/Dioden/LEDs/Transistor/Induktivitaeten (L1/L2, nicht L3), keine Reserve fuer ICs, Optokoppler, Steckverbinder und L3; ist die naechsthoehere Preisstaffel in der Summe billiger oder gleich teuer, wird auf diese Staffel aufgerundet (Spalte "Menge" enthaelt dann mehr als Bedarf+2).\n')
M.append('Import: `MOUSER_ORDER.csv` im Mouser-BOM-Tool (mouser.de, "BOM-Tool" -> Datei hochladen); Spalte "Customer Part Number" = Bestueckungsplatz.\n')
M.append('## Teileliste Mouser\n')
M.append('| Ref | Wert | Mouser-Nr. | MPN | exakt / Ersatz (Begruendung) | Menge | Stueckpreis @Menge | Summe | Lager | Loeten |')
M.append('|---|---|---|---|---|---|---|---|---|---|')
for d in L:
    M.append(f"| {d['refs'].replace(',',', ')} | {d['val']} | {d['mou']} | {d['mpn']} ({d['mfr']}) | **{d['st']}**: {d['why']} | {d['qty']} ({d['qwhy']}) | {f(d['up'])} {d['cur']} | {f(d['sum'],2)} {d['cur']} | {d['stock']:,} | {d['sol']} |".replace(',','.',0))
M.append('')
M.append('## Summen\n')
M.append(f"- Teile Mouser netto: **{f(tc['CAD'],2)} CAD + {f(tc['USD'],2)} USD** (Waehrung je Zeile wie vom Cache geliefert)")
M.append(f"- Umrechnung (Annahme, nicht geprueft): 1 USD = {USD} EUR, 1 CAD = {CAD} EUR -> **ca. {f(eur,2)} EUR netto**, mit 19 % MwSt ca. {f(eur*1.19,2)} EUR brutto.")
M.append('- MwSt: mouser.de weist Preise netto aus, 19 % kommen im Warenkorb hinzu (nicht verifiziert).')
M.append('- Versand: Mouser DE liefert nach Erinnerung ab ca. 50 EUR Warenwert kostenlos, darunter Pauschale ca. 8-12 EUR (**nicht verifiziert**, Seite von hier nicht erreichbar). Diese Bestellung liegt'+(' darunter - Versandpauschale einplanen.' if eur<50 else ' darueber.'))
M.append('- Auf mouser.de koennen Stueckpreise und Lagerstaende von den (CAD/USD-)Cachewerten abweichen; Warenkorb "Kosten pruefen" vor dem Kauf.\n')
M.append('## Bei JLC bestueckt (Rest)\n')
M.append('Dateien: `EMSinterface_V1.0-BOM_JLCPCB_rest.csv` (%d Zeilen) und `EMSinterface_V1.0-CPL_JLCPCB_rest.csv` (7 Bauteile).\n'%len(rest_lines))
M.append('| Ref | Teil (LCSC) | Grund |')
M.append('|---|---|---|')
M.append('| F1, F2 | BSMD0805-050-24V (C910822) | 24 V/0,5 A PTC in 0805 nicht bei Mouser. Bourns MF-MSMF050/24X-2 (24 V, 0,5 A, 1.399 Lager) ist 1812, passt nicht auf die 0805-Pads; Bourns MF-PSMF050X-2 (0805) hat nur 6 V (Bus bis 24 V -> ungeeignet) |')
M.append('| R2, R3, R4 | CL2010FN68RB 68 R 2010 (C53284030) | 68 R 1 % 2010 bei Mouser: Yageo RC2010FK-0768RL, Vishay CRCW201068R0FKEF(HP), KOA RK73H2HTTE68R0F alle 0 Lager; Stackpole/Panasonic nur Rollen (min. 4.000/10.000) |')
M.append('| U2 | JW5017S (C371172) | nicht bei Mouser, kein pinkompatibler Ersatz mit gleichem Feedback (Vref) -> Spannung/Teiler wuerden sich aendern. SOT-23-6 waere handloetbar, aber ohne Teil sinnlos |')
M.append('| C12 | PA25V2200M10x17 Polymer-Al D10x17 (C46550439) | 2200 uF/25 V mit D10 mm gibt es bei Mouser nicht (Standard-Elkos dieser Klasse haben D13+ und passen nicht in E5-10,5; Panasonic EEH-ZA / Nichicon RNE nicht gefunden). Suche nicht erschoepfend |')
M.append('')
M.append('Hinweis zu JLC-Rest: JLC bekommt nur noch 7 Bauteile (4 Typen: 3 Extended-Gebuehren-Typen C910822, C53284030, C371172, C46550439 = 4 Extended). Alle Rest-Teile sind SMD bis auf C12 (Wave-Soldering, THT).\n')
M.append('## Handloet-Einschaetzung und Aufmerksamkeitspunkte\n')
M.append('- **Alles Gelieferte ist handloetbar** (0805/1206/SOD-123/SOT-23/SOIC-8/SO-8 2,54 mm/1210/5x5-Induktivitaet/THT). Nichts muss nur wegen Loetbarkeit zu JLC.')
M.append('- **P2 (Stiftleiste):** V1-Bohrung 0,8 mm ist zu klein fuer Standard-Quadratstifte 0,64 mm (Diagonale 0,91 mm). Vor der Bestellung klaeren (Aufbohren auf ca. 1,0 mm oder anderen Steckverbinder).')
M.append('- **L3:** Bourns SRN5020TA-4R7M statt Sunlord SWPA5020S4R7MT, Pad-Passung per Datenblatt pruefen (Anschluesse ausserhalb der 4,2 mm?). Ueberlappung mit V1-Pads (+/-2,5 mm, 2,0 mm breit) wahrscheinlich besser als beim JLC-Teil.')
M.append('- **OC1/OC2:** ohne "-L"-Suffix (gleiches Teil, nur Bleifrei-Kennzeichnung im LCSC-Namen); Isolationsspannung laut Mouser-Snippet fruehere Pruefung 2,5 kV vs. JLC-Beschreibung 5 kV - Datenblatt Lite-On pruefen.')
M.append('- **LEDs (Kingbright APT2012):** Polaritaetsmarkierung unterscheidet sich von den JLC-Teilen; vor dem Loeten Datenblatt/Messung. Dioden D1-D7: Katode = Strich.')
M.append('- **C2/C10 (10 uF):** Yageo CC0805KKX5R8BB106 ist teurer als Samsung/Murata, die bei Mouser 0 Lager hatten.')
M.append('- **P1:** Gegenstecker (MSTB 2,5/2-STF-5,08) nicht in der Liste.')
M.append('- Stand Mouser: Lager laut Cache (2-3 Tage alt). D1-D5: 25+ Stk. (Lager 2.115) kein Problem.\n')
M.append('## Kostenvergleich: Split vs. komplett JLC bestuecken\n')
M.append(f"JLC-Annahmen: Bauteilpreise = Staffel 1+ bzw. passende Staffel fuer 5 x Menge aus dem Snapshot; **Extended-Gebuehr 3 USD je Extended-Typ** (README: 12 Typen); Bestueckungs-Setup/Stencil/Versand/Platinenpreis nicht enthalten (gleich in beiden Varianten, soweit bestueckt wird; Stencil in beiden Faellen noetig). Umrechnung 1 USD = {USD} EUR.\n")
M.append('| Variante | Teile | JLC Extended-Gebuehr | Summe |')
M.append('|---|---|---|---|')
M.append(f"| A: komplett JLC (alle 54 Bauteile, 12 Ext-Typen) | {f(full,2)} USD | {3*ext_full} USD | **{f(usd_full,2)} USD = {f(full_eur,2)} EUR** |")
M.append(f"| B: Split: Mouser + JLC-Rest (4 Ext-Typen) | Mouser {f(eur,2)} EUR + JLC-Teile {f(rest_cost,2)} USD | {3*ext_rest} USD | **{f(split_eur,2)} EUR** (+ ggf. Versand Mouser, + 19 % MwSt auf Mouser {f(eur*0.19,2)} EUR) |")
M.append(f"| Gebuehrenersparnis JLC | | {3*(ext_full-ext_rest)} USD = {f(3*(ext_full-ext_rest)*USD,2)} EUR (8 Ext-Typen entfallen: C107120, C17384, C98021, C43183, C92651, C336082, C441236, C32713270) | |")
M.append('')
diff=split_eur-full_eur
M.append('## Empfehlung\n')
M.append(f"Der Split spart nur die JLC-Extended-Gebuehren (ca. {f(3*(ext_full-ext_rest)*USD,2)} EUR), kostet aber bei Mouser ca. {f(eur,2)} EUR netto (ca. {f(eur*1.19,2)} EUR mit MwSt) fuer Teile, die bei JLC zusammen nur ca. {f(full-rest_cost,2)} USD kosten. Unterm Strich ist der Split rund **{f(diff,2)} EUR teurer** als komplett JLC (netto, ohne Mouser-Versand) und bringt zusaetzlich Handloetaufwand (ca. 47 Bauteile x 5 Platinen, darunter 2 THT) und Beschaffungsrisiken (P2-Bohrung, L3-Pads, LED-Polaritaet).\n")
M.append('**Empfehlung: Split nur lohnend, wenn man die Teile ohnehin bei Mouser haben will (Originalmarken, 8 Extended-Typen vermeiden); finanziell ist komplett JLC bestuecken deutlich guenstiger.** Sinnvolle Mischform: nur P1/P2 (THT, Wave-Soldering-Aufpreis, P2-Bohrungsproblem) und eventuell OC1/OC2/L3 per Hand (Mouser ca. ca. 10 EUR), Rest JLC. Wer dennoch splittet: `*_rest.csv` an JLC, `MOUSER_ORDER.csv` an Mouser.\n')
M.append('Nicht verifiziert: Mouser-Preise/Lager auf mouser.de (Cache CAD/USD), Wechselkurse, Versandschwelle, JLC-Setup/Versand, Land-Pattern L3, Pinfit P2.')
open(O+'MOUSER_ORDER.md','w',encoding='utf-8').write('\n'.join(M)+'\n')
print(tc, eur, full, rest_cost, usd_full, usd_split_jlc, full_eur, split_eur, ext_full, ext_rest)
for d in L: print(d['refs'],d['qty'],d['qwhy'],round(d['sum'],2),d['cur'])
