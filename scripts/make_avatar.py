"""Generate images/pixel-oriel.svg: 8-bit mini-me used on the home page."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from make_agent_lab import CEO, PAL
PX=9
W,H=8*PX+100, 13*PX+30
parts=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="8-bit pixel art of Oriel at a laptop" style="shape-rendering:crispEdges;font-family:\'Courier New\',Courier,monospace;font-weight:bold">']
parts.append('<style>.av-bob{animation:av-bob 1.2s steps(1) infinite}@keyframes av-bob{0%{transform:translateY(0)}50%{transform:translateY(-3px)}100%{transform:translateY(0)}}.av-blink{animation:av-blink 1s steps(1) infinite}@keyframes av-blink{0%{opacity:1}50%{opacity:0}100%{opacity:1}}</style>')
# sprite
parts.append('<g transform="translate(6,8)"><g class="av-bob">')
for j,row in enumerate(CEO):
    i=0
    while i<len(row):
        ch=row[i]
        if ch=='.': i+=1; continue
        k=i
        while k<len(row) and row[k]==ch: k+=1
        col='#222222' if ch=='c' else PAL[ch]
        parts.append(f'<rect x="{i*PX}" y="{j*PX}" width="{(k-i)*PX}" height="{PX}" fill="{col}"/>')
        i=k
parts.append('</g></g>')
# laptop on a small desk to the right
dx=8*PX+14; dy=13*PX-30
parts.append(f'<rect x="{dx-6}" y="{dy+28}" width="84" height="8" fill="#8b5a2b"/><rect x="{dx-4}" y="{dy+36}" width="6" height="14" fill="#5c3a16"/><rect x="{dx+70}" y="{dy+36}" width="6" height="14" fill="#5c3a16"/>')
parts.append(f'<rect x="{dx+8}" y="{dy}" width="56" height="30" fill="#222"/><rect x="{dx+11}" y="{dy+3}" width="50" height="22" fill="#0d1117"/>')
parts.append(f'<rect x="{dx+15}" y="{dy+8}" width="22" height="3" fill="#79c0ff"/><rect x="{dx+15}" y="{dy+14}" width="34" height="3" fill="#7ee787"/><rect class="av-blink" x="{dx+15}" y="{dy+20}" width="5" height="3" fill="#fff"/>')
# thought bubble
bx,by=dx-2,8
parts.append(f'<rect x="{bx}" y="{by}" width="92" height="34" rx="3" fill="#fff" stroke="#333" stroke-width="2"/><rect x="{bx+6}" y="{by+34}" width="6" height="5" fill="#333"/><rect x="{bx+8}" y="{by+34}" width="2" height="3" fill="#fff"/>')
parts.append(f'<text x="{bx+46}" y="{by+14}" text-anchor="middle" font-size="9" fill="#333">reward went up.</text><text x="{bx+46}" y="{by+27}" text-anchor="middle" font-size="9" fill="#c0392b">is it hacking?</text>')
parts.append('</svg>')
open('images/pixel-oriel.svg','w').write(''.join(parts)); print("avatar ok")
