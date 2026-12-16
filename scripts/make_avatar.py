"""Generate images/pixel-oriel.svg: 8-bit mini-me writing on a blackboard (CSS-animated SVG)."""
import sys, os, random
sys.path.insert(0, os.path.dirname(__file__))
from make_agent_lab import CEO, PAL
PX=8
W,H=208,172
def rects(rows,px,shirt):
    out=[]
    for j,row in enumerate(rows):
        i=0
        while i<len(row):
            ch=row[i]
            if ch=='.': i+=1; continue
            k=i
            while k<len(row) and row[k]==ch: k+=1
            col=shirt if ch=='c' else PAL[ch]
            out.append(f'<rect x="{i*px}" y="{j*px}" width="{(k-i)*px}" height="{px}" fill="{col}"/>')
            i=k
    return ''.join(out)
parts=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="8-bit pixel art of Oriel writing equations on a blackboard" style="shape-rendering:crispEdges">']
T=9; N=7

# wall + floor
parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#f3efe4"/><rect x="0" y="152" width="{W}" height="20" fill="#d9c7a7"/>')
# blackboard with wooden frame and chalk tray
bx,by,bw,bh=6,6,196,104
parts.append(f'<rect x="{bx-4}" y="{by-4}" width="{bw+8}" height="{bh+8}" fill="#8b5a2b"/><rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="#2f4f3f"/><rect x="{bx-4}" y="{by+bh+4}" width="{bw+8}" height="6" fill="#5c3a16"/>')
parts.append(f'<rect x="{bx+10}" y="{by+bh+1}" width="12" height="3" fill="#f5f5f5"/><rect x="{bx+28}" y="{by+bh+1}" width="8" height="3" fill="#f7d774"/>')
# chalk scribbles (unreadable "equations"): pixel segments per line
rnd=random.Random(3)
def fade(on,off):
    """discrete opacity: 0 until `on` (s), 1 until `off` (s), then 0; loops every T s"""
    return f'<animate attributeName="opacity" values="0;1;0;0" keyTimes="0;{on/T:.3f};{off/T:.3f};1" calcMode="discrete" dur="{T}s" repeatCount="indefinite"/>'

def scribble(y,x0,x1,anim,color="#f5f5f5"):
    out=[f'<g opacity="0">{anim}']
    x=x0
    while x<x1:
        w=rnd.choice([3,4,6,8,10]); dy=rnd.choice([0,0,0,-2,2]); gap=rnd.choice([2,3,5])
        out.append(f'<rect x="{x}" y="{y+dy}" width="{min(w,x1-x)}" height="2" fill="{color}"/>')
        if rnd.random()<0.25: out.append(f'<rect x="{x+1}" y="{y+dy-5}" width="2" height="5" fill="{color}"/>')
        if rnd.random()<0.2: out.append(f'<rect x="{x+1}" y="{y+dy+2}" width="2" height="4" fill="{color}"/>')
        x+=w+gap
    out.append('</g>')
    return ''.join(out)
lines=[(22,14,120),(38,14,150),(54,24,100),(70,14,130),(86,30,118),(38,160,196),(70,150,196)]
for i,(y,x0,x1) in enumerate(lines):
    col="#f7d774" if i in (5,6) else "#f5f5f5"
    parts.append(scribble(by+y,bx+x0,bx+x1,fade(0.8+i*1.05,8.4),col))
# wipe streaks (eraser pass at the end of the loop)
parts.append(f'<g opacity="0"><animate attributeName="opacity" values="0;1;0" keyTimes="0;0.933;1" calcMode="discrete" dur="{T}s" repeatCount="indefinite"/><rect x="{bx+40}" y="{by+10}" width="30" height="{bh-20}" fill="#3a5a4a"/><rect x="{bx+90}" y="{by+6}" width="44" height="{bh-12}" fill="#3a5a4a"/><rect x="{bx+150}" y="{by+12}" width="24" height="{bh-24}" fill="#3a5a4a"/></g>')
# mini-me standing in front of the board, lower right, back-ish turned (we draw him front-facing, arm up)
sx,sy=104,48
parts.append(f'<g transform="translate({sx},{sy})"><g><animateTransform attributeName="transform" type="translate" values="0 0;0 -2;0 0" keyTimes="0;0.5;1" calcMode="discrete" dur="1.2s" repeatCount="indefinite"/>')
parts.append(rects(CEO,PX,'#222222'))
# raised right arm: sleeve out from the shoulder, then up to the board, hand holding chalk
arm=[f'<rect x="{8*PX}" y="{7*PX}" width="{2*PX}" height="{PX}" fill="#222222"/>',
     f'<rect x="{9*PX}" y="{4*PX}" width="{PX}" height="{3*PX}" fill="#222222"/>',
     f'<rect x="{9*PX}" y="{3*PX}" width="{PX}" height="{PX}" fill="{PAL["s"]}"/>',
     f'<rect x="{9*PX+2}" y="{3*PX-4}" width="4" height="4" fill="#f5f5f5"/>',
     f'<rect x="{9*PX+8}" y="{3*PX-8}" width="2" height="2" fill="#f5f5f5"><animate attributeName="opacity" values="0;1;0" keyTimes="0;0.5;1" calcMode="discrete" dur="0.5s" repeatCount="indefinite"/></rect>']
parts.append('<g><animateTransform attributeName="transform" type="translate" values="0 0;3 -4;-2 -2;0 0" keyTimes="0;0.33;0.66;1" calcMode="discrete" dur="0.6s" repeatCount="indefinite"/>'+"".join(arm)+'</g>')
# hide the default right hand so the arm reads as raised
parts.append(f'<rect x="{7*PX}" y="{9*PX}" width="{PX}" height="{PX}" fill="#f3efe4"/>')
parts.append('</g></g>')
parts.append('</svg>')
open('images/pixel-oriel.svg','w').write(''.join(parts)); print("avatar ok")
