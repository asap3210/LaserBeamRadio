import schemdraw, schemdraw.elements as elm
schemdraw.use('svg')
def lab(d,x,y,t,ha='left',c='#222'):
    d.add(elm.Label().at((x,y)).label(t,loc='center',halign=ha,valign='center',color=c))
with schemdraw.Drawing(file='TX_schematic.svg',show=False) as d:
    d.config(unit=3,fontsize=12,lw=1.6)
    q=elm.BjtNpn(circle=True); d.add(q)
    cx,cy=q.collector; bx,by=q.base; ex,ey=q.emitter
    top=cy+8; nx=bx-3
    d.add(elm.Line().at((nx-7,top)).to((cx+9,top)).color('#b00020').linewidth(2.5))
    lab(d,nx-7,top+0.6,'+5 V  (USB, header J5)',c='#b00020',ha='left')
    lab(d,cx+0.9,by,'Q1  S8050',ha='left'); lab(d,cx+0.9,by-0.7,'(pins E-B-C)',ha='left')
    # laser
    d.add(elm.Line().at((cx,top)).to((cx,cy+4.5)))
    d.add(elm.LED().at((cx,cy+4.5)).to((cx,cy+2.2)))
    d.add(elm.Line().at((cx,cy+2.2)).to((cx,cy)))
    lab(d,cx+1.4,cy+3.6,'LD  650 nm laser diode',ha='left'); lab(d,cx+1.4,cy+3.0,'(LD+ top, LD- bottom; max 25-30 mA)',ha='left')
    # emisor
    d.add(elm.Resistor().at((ex,ey)).down().length(3)); lab(d,ex+0.9,ey-1.5,'Re 33 Ω'); d.add(elm.Ground())
    # Rt
    d.add(elm.Dot().at((nx,top)))
    d.add(elm.Line().at((nx,top)).to((nx,top-2)))
    d.add(elm.Resistor().at((nx,top-2)).down().length(3)); lab(d,nx+0.9,top-3.5,'Rt 10 kΩ')
    d.add(elm.Line().at((nx,top-5)).to((nx,by)))
    d.add(elm.Dot().at((nx,by)))
    d.add(elm.Line().at((nx,by)).to((bx,by)))
    lab(d,nx+0.4,by+0.6,'B',ha='left')
    # VR3
    d.add(elm.Potentiometer().at((nx,by)).down().length(3.5)); lab(d,nx-1.1,by-1.6,'VR3  pot 5 kΩ',ha='right'); lab(d,nx-1.1,by-2.3,'(laser DC current)',ha='right'); d.add(elm.Ground())
    # entrada
    d.add(elm.Line().at((nx,by)).to((nx-1,by)))
    d.add(elm.Resistor().at((nx-1,by)).left().length(3)); lab(d,nx-2.5,by+0.8,'Rin 100 Ω',ha='center')
    d.add(elm.Capacitor(polar=True).at((nx-4,by)).left().length(2.6)); lab(d,nx-5.3,by+0.9,'C1 10 µF',ha='center')
    xj=nx-6.6
    lab(d,xj-12,by,' ')
    d.add(elm.Dot().at((xj,by)))
    d.add(elm.Line().at((xj,by)).to((xj-1.2,by)))
    d.add(elm.Potentiometer().at((xj,by)).down().length(3.5)); lab(d,xj-1.1,by-1.7,'VR1  pot 10 kΩ',ha='right'); lab(d,xj-1.1,by-2.4,'(audio level)',ha='right'); d.add(elm.Ground())
    d.add(elm.Dot(open=True).at((xj-1.2,by)))
    lab(d,xj-1.7,by+0.5,'JIN  audio in',ha='right'); lab(d,xj-1.7,by-0.2,'(ESP32 DAC / phone)',ha='right')
    # desacoplo
    d.add(elm.Dot().at((cx+6,top)))
    d.add(elm.Line().at((cx+6,top)).to((cx+6,top-2)))
    d.add(elm.Capacitor().at((cx+6,top-2)).down().length(2)); lab(d,cx+6.9,top-3,'Cd 100 nF'); d.add(elm.Ground())
    lab(d,nx-7,top+2.0,'TRANSMITTER — S8050 as current sink (simulated: Ic ≈ 6 mA with VR3 at 1.5 kΩ, 21 mA at 3.3 kΩ, 30 mA at 5 kΩ)',c='#1d4e89',ha='left')
