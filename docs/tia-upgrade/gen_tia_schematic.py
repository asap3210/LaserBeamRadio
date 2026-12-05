W,H=1750,1160
o=[]; a=o.append
INK='#222'; GOLD='#e6b800'; YB='#fff8d0'; YS='#d9b800'; BR='#7a5f00'
a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Helvetica, Arial, sans-serif">')
a(f'<rect width="{W}" height="{H}" fill="#ffffff"/>')
def T(x,y,t,size=14,anchor='start',bold=False,fill=INK):
    a(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" font-weight="{"bold" if bold else "normal"}" fill="{fill}">{t}</text>')
def ln(d,w=2.5,c=INK,extra=''): a(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {extra}/>')
def jd(x,y): a(f'<circle cx="{x}" cy="{y}" r="4.5" fill="{INK}"/>')
def gnd(x,y):
    ln(f'M{x} {y} V{y+4}')
    for i,wd in enumerate((20,13,6)): ln(f'M{x-wd/2} {y+4+i*5} H{x+wd/2}')
def rv(x,y,h=40): a(f'<rect x="{x-8}" y="{y}" width="16" height="{h}" fill="#fff" stroke="{INK}" stroke-width="2.2"/>')
def rh(x,y,w=80): a(f'<rect x="{x-w/2}" y="{y-9}" width="{w}" height="18" fill="#fff" stroke="{INK}" stroke-width="2.2"/>')
def capv(x,y,plus=False):
    ln(f'M{x-13} {y} H{x+13}',3); ln(f'M{x-13} {y+8} H{x+13}',3)
    if plus: T(x-18,y+2,'+',15,'end',True)
def term(x,y): a(f'<circle cx="{x}" cy="{y}" r="8" fill="{GOLD}" stroke="#6b5a1e" stroke-width="2"/>')
def flag(x1,y1,x2,y2,t):
    a(f'<rect x="{x1}" y="{y1}" width="{x2-x1}" height="{y2-y1}" rx="5" fill="#fff" stroke="{INK}" stroke-width="1.8"/>')
    T((x1+x2)/2,(y1+y2)/2+5,t,14,'middle',True)
def flagL(xr,y,t): w=len(t)*9+14; flag(xr-w,y-12,xr,y+12,t)
def flagR(xl,y,t): w=len(t)*9+14; flag(xl,y-12,xl+w,y+12,t)
def flagT(x,yb,t): w=len(t)*9+14; flag(x-w/2,yb-24,x+w/2,yb,t)
def box(x,y,w,h,title,fill=YB,stroke=YS,tc=BR):
    a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="3"/>'); T(x+16,y+24,title,14,'start',True,tc)
T(40,42,'Mini TIA board for the BPW34 photodiode · full schematic',28,'start',True)
T(40,68,'Powered from the RX board 9 V (J1-3 and J1-4) · A = photodiode pad A · OUT = to the Co + pad · 4 connections in total',16,'start',False,'#555')
# ---------- FILTRO ----------
box(40,90,500,250,'SUPPLY FILTER')
term(80,170); T(60,150,'J1-3 · 9 V',14,'start',True,'#c25e00')
ln('M80 170 H180'); rh(210,170,60); ln('M240 170 H480'); T(210,150,'R3 · 100 Ω',13,'middle')
jd(330,170); jd(420,170)
ln('M330 170 V230'); capv(330,230,True); ln('M330 238 V285'); gnd(330,285); T(322,266,'C2 · 100 µF',13,'end')
ln('M420 170 V230'); capv(420,230); ln('M420 238 V285'); gnd(420,285); T(436,238,'C3 · 100 nF',13)
flagR(484,170,'Vf')
term(80,255); ln('M80 255 V262'); gnd(80,262); T(100,259,'J1-4 · GND',14,'start',True)
# ---------- Vref ----------
box(570,90,270,250,'Vref REFERENCE')
flagT(665,150,'Vf'); ln('M665 150 V165'); rv(665,165,40); ln('M665 205 V255'); jd(665,235)
rv(665,255,40); ln('M665 295 V305'); gnd(665,305)
ln('M665 235 H735 V262'); capv(735,262,True); ln('M735 270 V305'); gnd(735,305)
flagL(615,235,'Vref'); ln('M615 235 H665')
T(681,190,'R1 · 10 k',13); T(650,280,'R2 · 10 k',13,'end'); T(751,272,'C1 · 10 µF',13)
# ---------- BOM ----------
a('<rect x="870" y="90" width="830" height="250" rx="8" fill="#fafafa" stroke="#bbb" stroke-width="2"/>')
T(886,114,'PARTS LIST',15,'start',True)
rows=[('U1','TL072 (DIP-8)','amplifier; half A is used'),('R1, R2','10 kΩ','divider that creates Vref'),('R3','100 Ω','9 V filter'),
('Rf1 / Rf2 / Rf3','10 k / 47 k / 100 k','feedback (gain)'),('Cf1 / Cf2 / Cf3','1 n / 220 p / 100 p (ceramic)','rolls off highs and stabilises'),
('C1','10 µF electrolytic','filters Vref'),('C2','100 µF electrolytic','filters Vf'),('C3','100 nF ceramic','right next to pins 8 and 4'),
('JP1 a JP3','link (pads or jumper)','choose Rf: only one closed'),('J1','4-pin terminal','A, OUT, 9 V, GND')]
for i,(r,v,f) in enumerate(rows):
    y=140+i*20
    T(886,y,r,13,'start',True); T(1040,y,v,13); T(1290,y,f,13,'start',False,'#444')
# ---------- TIA ----------
box(40,365,1150,500,'TIA (transimpedance amplifier, TL072 half A)')
term(80,645); T(60,625,'J1-1 · A (photodiode pad A)',14,'start',True)
ln('M80 645 H560'); jd(470,645); ln('M470 645 V410')
rowsf=[('JP1','Rf1 · 10 k','Cf1 · 1 nF'),('JP2','Rf2 · 47 k','Cf2 · 220 pF'),('JP3','Rf3 · 100 k','Cf3 · 100 pF')]
for i,(jp,rl,cl) in enumerate(rowsf):
    y=410+i*70
    jd(470,y); ln(f'M470 {y} H500'); 
    for xp in (500,530): a(f'<circle cx="{xp}" cy="{y}" r="6" fill="#fff" stroke="{INK}" stroke-width="2.2"/>')
    ln(f'M503 {y-8} Q515 {y-24} 527 {y-8}',2,'#888','stroke-dasharray="4 3"'); T(515,y-28,jp,12,'middle',True,'#555')
    ln(f'M530 {y} H590'); jd(590,y); ln(f'M590 {y} H610'); rh(650,y,80); ln(f'M690 {y} H710'); jd(710,y)
    ln(f'M590 {y} V{y+26} H646'); ln(f'M646 {y+14} V{y+38}',3); ln(f'M654 {y+14} V{y+38}',3); ln(f'M654 {y+26} H710 V{y}')
    ln(f'M710 {y} H880'); T(650,y-14,rl,13,'middle'); T(722,y+32,cl,13)
    if i>0: jd(880,y)
ln('M880 410 V700'); jd(880,700)
T(900,432,'Close ONE jumper only (JP1/JP2/JP3):',14,'start',True); T(900,452,'gain: 10, 47 or 100 mV per µA.',14,'start',False,'#444')
a(f'<polygon points="560,620 560,780 720,700" fill="#fff" stroke="{INK}" stroke-width="3"/>')
T(566,652,'−',22); T(566,772,'+',22); T(578,705,'U1A',13,'start',True); T(578,722,'TL072',12,'start',False,'#555')
T(548,638,'2',13,'end',False,'#a00'); T(550,746,'3',13,'end',False,'#a00'); T(730,692,'1',13,'start',False,'#a00')
ln('M720 700 H1150'); term(1150,700); T(1140,682,'J1-2 · OUT → Co + pad',14,'end',True)
ln('M560 755 H500'); flagL(500,755,'Vref')
ln('M640 660 V626'); flagT(640,626,'Vf'); T(652,646,'8',13,'start',False,'#a00')
ln('M640 740 V800'); gnd(640,800); T(652,775,'4',13,'start',False,'#a00')
# ---------- U1B ----------
box(1220,365,480,260,'U1B: the other half of the TL072 (unused)')
a(f'<polygon points="1300,440 1300,560 1420,500" fill="#fff" stroke="{INK}" stroke-width="3"/>')
T(1306,472,'−',20); T(1306,550,'+',20); T(1326,505,'U1B',12,'start',True)
ln('M1300 465 H1270 V415 H1460 V500 H1420'); ln('M1300 535 H1260'); flagL(1260,535,'Vref')
T(1288,458,'6',13,'end',False,'#a00'); T(1288,528,'5',13,'end',False,'#a00'); T(1432,492,'7',13,'start',False,'#a00')
T(1236,598,'Tied as a follower to Vref: it neither oscillates nor adds noise.',13,'start',False,'#444')
# ---------- DIP ----------
box(1220,645,480,220,'TL072 · pinout (top view)',fill='#f3f3f3',stroke='#bbb',tc='#555')
a('<rect x="1400" y="690" width="80" height="160" fill="#333" rx="3"/><path d="M1420 690 a20 20 0 0 0 40 0" fill="#f3f3f3"/>')
L=['1 · OUT A','2 · − A','3 · + A','4 · V− (GND)']; R=['8 · V+ (Vf)','7 · OUT B','6 · − B','5 · + B']
for i in range(4):
    y=718+i*38
    a(f'<rect x="1385" y="{y-4}" width="15" height="8" fill="#bbb"/><rect x="1480" y="{y-4}" width="15" height="8" fill="#bbb"/>')
    T(1378,y+5,L[i],13,'end'); T(1502,y+5,R[i],13,'start')
# ---------- NOTAS ----------
a('<rect x="40" y="885" width="1660" height="250" rx="8" fill="#fbfbfb" stroke="#bbb" stroke-width="2"/>')
T(60,914,'HOW IT WORKS',16,'start',True)
for i,t in enumerate(['Vout = Vref − I(PD) × Rf. With more light the output DROPS (PD has K at 9 V); irrelevant for audio.',
 'Rf1 gives 10 mV per µA, Rf2 47 mV per µA and Rf3 100 mV per µA.',
 'Vref = Vf / 2 ≈ 4.3 V. At rest pins 1, 2 and 3 sit at that value, slightly lower with ambient light (20 µA × 10 k = 0.2 V).',
 'Vf ≈ 8.7 V: the TL072 draws about 3 mA and R3 (100 Ω) drops ~0.3 V. Estimate from typical consumption.',
 'I(PD) × Rf must stay below ~2.5 V with the full beam (0.1–0.4 mA, estimated): with 10 k you just make it.']):
    T(60,944+i*26,t,14)
T(60,1090,'Cf is chosen to roll off near 15 kHz: Cf ≈ 1 / (2π · Rf · 15 kHz).',14,'start',False,'#444')
T(960,914,'ASSEMBLY AND TEST',16,'start',True)
for i,t in enumerate(['Keep Rf, Cf and the A wire as short as possible, next to pin 2.',
 'C3 right next to TL072 pins 8 and 4.',
 'Start with JP1 (10 k) and check whether the signal is strong enough.',
 'Before joining OUT to Co: measure pin 3 ≈ 4.3 V and pin 1 ≈ 4.3 V without strong light.',
 'Twist the 9 V and GND wires; keep A and OUT short.']):
    T(960,944+i*26,t,14)
a('</svg>')
open('TIA_schematic.svg','w').write('\n'.join(o))
