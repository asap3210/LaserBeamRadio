import schemdraw, schemdraw.elements as elm
schemdraw.use('svg')
A=lambda d,e: d.add(e)
def lab(d,x,y,t,ha='left',c='#222'): d.add(elm.Label().at((x,y)).label(t,loc='center',halign=ha,valign='center',color=c))
def ln(d,*pts):
    for a,b in zip(pts,pts[1:]): d.add(elm.Line().at(a).to(b))
def dot(d,p): d.add(elm.Dot().at(p))
def R(d,x,y,L=3,dr='down'):
    e=elm.Resistor().at((x,y)); e=getattr(e,dr)().length(L); d.add(e)
with schemdraw.Drawing(file='RX_schematic.svg',show=False) as d:
    d.config(unit=3,fontsize=12,lw=1.6)
    top=10
    d.add(elm.Line().at((-3,top)).to((8.5,top)).color('#b00020').linewidth(2.5))
    lab(d,-3,top+0.8,'+5 V (header J5)',c='#b00020')
    lab(d,-3,top+2.4,'RECEIVER — photodiode + 2N3904 (gain ≈ 43, 1-100 kHz) + LM386 to speaker + ADC output for ESP32',c='#1d4e89')
    # ---------------- fotodiodo
    x0=0; yA=3
    dot(d,(x0,top)); ln(d,(x0,top),(x0,top-2))
    d.add(elm.Diode().at((x0,top-2)).down().length(2.4))
    lab(d,x0-0.7,top-3.2,'PD  photodiode',ha='right'); lab(d,x0-0.7,top-3.9,'K top (to +5 V)',ha='right'); lab(d,x0-0.7,top-4.6,'A bottom',ha='right')
    ln(d,(x0,top-4.4),(x0,yA)); dot(d,(x0,yA)); lab(d,x0-0.3,yA+0.6,'PDA',ha='right')
    R(d,x0,yA,3); lab(d,x0-0.7,yA-1.5,'Rpd 22 kΩ',ha='right'); d.add(elm.Ground())
    d.add(elm.Capacitor().at((x0,yA)).right().length(2.2)); lab(d,x0+1.1,yA+0.9,'Cin 100 nF',ha='center')
    xb=x0+5.6; ln(d,(x0+2.2,yA),(xb+0.0,yA)); dot(d,(xb,yA)); lab(d,xb-0.2,yA+0.6,'BB',ha='right')
    # polarizacion
    dot(d,(xb,top)); ln(d,(xb,top),(xb,top-2)); R(d,xb,top-2); lab(d,xb-0.7,top-3.5,'Rb1 47 kΩ',ha='right'); ln(d,(xb,top-5),(xb,yA))
    R(d,xb,yA); lab(d,xb-0.7,yA-1.5,'Rb2 20 kΩ',ha='right'); d.add(elm.Ground())
    # transistor
    xq=xb+2.4; ln(d,(xb,yA),(xq,yA))
    q=elm.BjtNpn(circle=True).at((xq,yA)).anchor('base'); d.add(q)
    cx,cy=q.collector; ex,ey=q.emitter
    lab(d,cx+0.9,yA+0.5,'Q2  2N3904'); lab(d,cx+0.9,yA-0.2,'(pins E-B-C)')
    dot(d,(cx,top)); ln(d,(cx,top),(cx,top-1.2)); R(d,cx,top-1.2); lab(d,cx+0.7,top-2.7,'Rc 2 kΩ'); ln(d,(cx,top-4.2),(cx,cy))
    R(d,ex,ey); lab(d,ex-0.7,ey-1.5,'Re2 1 kΩ',ha='right'); d.add(elm.Ground())
    dot(d,(ex,ey-0.6)); ln(d,(ex,ey-0.6),(ex+2.6,ey-0.6)); d.add(elm.Capacitor(polar=True).at((ex+2.6,ey-0.6)).down().length(2.0)); lab(d,ex+3.3,ey-1.7,'Ce 10 µF'); d.add(elm.Ground())
    # ---------------- salida colector -> ROUT
    yo=cy+1.2; dot(d,(cx,yo)); ln(d,(cx,yo),(cx+1.6,yo))
    d.add(elm.Capacitor(polar=True).at((cx+1.6,yo)).right().length(2.4)); lab(d,cx+2.8,yo+0.9,'Co 10 µF',ha='center')
    xr=cx+8.0; ln(d,(cx+4.0,yo),(xr,yo)); dot(d,(xr,yo)); lab(d,xr,yo+0.7,'ROUT',c='#1d4e89',ha='center')
    # ---------------- rama ADC
    ln(d,(xr,yo),(xr,yo-1.2)); d.add(elm.Capacitor(polar=True).at((xr,yo-1.2)).down().length(2.0)); lab(d,xr+0.7,yo-2.2,'Ca 10 µF')
    ya=yo-4.4; ln(d,(xr,yo-3.2),(xr,ya)); dot(d,(xr,ya)); lab(d,xr+0.3,ya+0.6,'ADCN',ha='left')
    ln(d,(xr,ya),(xr-2.0,ya)); R(d,xr-2.0,ya); lab(d,xr-2.7,ya-1.5,'Ra2 10 kΩ',ha='right'); d.add(elm.Ground())
    ln(d,(xr,ya),(xr+2.0,ya)); R(d,xr+2.0,ya,3,'up'); lab(d,xr+2.7,ya+1.5,'Ra1 22 kΩ'); d.add(elm.Vdd().label('+5 V'))
    ln(d,(xr,ya),(xr,ya-1.2)); R(d,xr,ya-1.2,3,'right'); lab(d,xr+1.5,ya-2.3,'Rs 1 kΩ',ha='center')
    d.add(elm.Dot(open=True).at((xr+3.0,ya-1.2))); lab(d,xr+3.4,ya-1.2,'ADC  (JADC → ESP32 ADC pin)')
    # ---------------- volumen + LM386
    xv=xr+6.8; ln(d,(xr,yo),(xv,yo))
    p=elm.Potentiometer().at((xv,yo)).down().length(3.5); d.add(p); d.add(elm.Ground())
    lab(d,xv-0.8,yo-1.0,'VR4 pot 10 kΩ',ha='right'); lab(d,xv-0.8,yo-1.7,'(volume)',ha='right')
    tx,ty=p.tap
    d.add(elm.Capacitor(polar=True).at((tx,ty)).right().length(2.4)); lab(d,tx+1.2,ty+0.9,'C5 10 µF',ha='center')
    icx=tx+2.4+1.4
    ic=elm.Ic(pins=[elm.IcPin(name='IN+',pin='3',side='left',slot='3/4'),elm.IcPin(name='IN-',pin='2',side='left',slot='2/4'),elm.IcPin(name='G1',pin='1',side='left',slot='4/4'),
        elm.IcPin(name='GND',pin='4',side='bottom'),elm.IcPin(name='V+',pin='6',side='top'),elm.IcPin(name='OUT',pin='5',side='right',slot='2/3'),
        elm.IcPin(name='G8',pin='8',side='right',slot='3/3'),elm.IcPin(name='BYP',pin='7',side='right',slot='1/3')],size=(4,4.6),pinspacing=1).at((icx,ty)).anchor('IN+')
    d.add(ic); ln(d,(tx+2.4,ty),(icx,ty))
    lab(d,icx-3.6,ty+2.4,'',ha='left')
    ix=icx+2.0
    lab(d,ix,ty+0.3,'IC2',ha='center'); lab(d,ix,ty-0.5,'LM386',ha='center')
    # IN- a GND
    ln(d,ic.__getattr__('IN-'),(ic.__getattr__('IN-')[0]-0.5,ic.__getattr__('IN-')[1])); d.add(elm.Ground())
    # ganancia: C7 entre pin1 y pin8, por debajo
    g1=ic.G1; g8=ic.G8; ybot=ic.GND[1]-2.6
    ln(d,g1,(g1[0]-2.0,g1[1]),(g1[0]-2.0,ybot),(g1[0]-2.0+0.0,ybot))
    d.add(elm.Capacitor(polar=True).at((g1[0]-2.0,ybot)).right().length(2.4)); lab(d,g1[0]+0.5,ybot-0.9,'C7 10 µF  (gain 200)',ha='left')
    ln(d,(g1[0]-2.0+2.4,ybot),(g8[0]+2.4,ybot),(g8[0]+2.4,g8[1]),g8)
    # GND pin
    ln(d,ic.GND,(ic.GND[0],ic.GND[1]-0.5)); d.add(elm.Ground().at((ic.GND[0],ic.GND[1]-0.5)))
    # V+ y desacoplo
    vp=ic.__getattr__('V+'); yv=vp[1]+1.2
    ln(d,vp,(vp[0],yv)); dot(d,(vp[0],yv)); d.add(elm.Vdd().at((vp[0],yv)).label('+5 V'))
    ln(d,(vp[0],yv),(vp[0]+2.2,yv)); d.add(elm.Capacitor().at((vp[0]+2.2,yv)).down().length(1.8)); d.add(elm.Ground()); lab(d,vp[0]+2.9,yv-1.0,'Cd2 100 nF')
    # BYP
    by=ic.BYP; ln(d,by,(by[0]+1.2,by[1])); d.add(elm.Capacitor(polar=True).at((by[0]+1.2,by[1])).down().length(2.0)); d.add(elm.Ground()); lab(d,by[0]+1.9,by[1]-1.0,'C6 10 µF')
    # OUT
    o=ic.OUT; xo=o[0]+4.2; ln(d,o,(xo,o[1])); dot(d,(xo,o[1]))
    d.add(elm.Capacitor(polar=True).at((xo,o[1])).right().length(2.4)); lab(d,xo+1.2,o[1]+0.9,'C9 220 µF',ha='center')
    d.add(elm.Speaker().at((xo+2.4+0.8,o[1])).right()) if False else None
    ln(d,(xo+2.4,o[1]),(xo+3.4,o[1])); d.add(elm.Speaker().at((xo+3.4,o[1])).down()) if False else None
    sp=elm.Speaker().at((xo+3.4,o[1])).right(); d.add(sp); lab(d,xo+5.2,o[1]+0.9,'LS 8 Ω',ha='center'); 
    # Zobel
    ln(d,(xo,o[1]),(xo,o[1]-1.0)); d.add(elm.Capacitor().at((xo,o[1]-1.0)).down().length(1.8)); lab(d,xo+0.7,o[1]-1.9,'C8 47 nF'); R(d,xo,o[1]-2.8,2.4); lab(d,xo+0.7,o[1]-4.0,'R4 10 Ω'); d.add(elm.Ground())
