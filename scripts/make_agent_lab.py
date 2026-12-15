"""Generate _includes/agent-lab.html: an animated 8-bit SVG of the agent lab."""
PAL={'s':'#f1c27d','h':'#2b1d0e','b':'#2b1d0e','e':'#111111','p':'#2f3a56','k':'#1a1a1a','t':'#c0392b','g':'#dddddd'}
AGENT=[
"..hhhh..",
".hhhhhh.",
".ssssss.",
".sesses.",
".ssssss.",
"..ssss..",
".cccccc.",
"cccccccc",
"s.cccc.s",
"..pppp..",
"..p..p..",
".kk..kk.",
]
CEO=[
"..hhhh..",
".hhhhhh.",
".hssssh.",
".sesses.",
".sbssbs.",
".bbbbbb.",
"..bbbb..",
".cctccc.",
"cccttccc",
"s.cccc.s",
"..pppp..",
"..p..p..",
".kk..kk.",
]
PX=4
def sprite(rows,x,y,shirt,cls='',extra=''):
    out=[f'<g transform="translate({x},{y})" {extra}><g class="{cls}">']
    for j,row in enumerate(rows):
        i=0
        while i<len(row):
            ch=row[i]
            if ch=='.': i+=1; continue
            k=i
            while k<len(row) and row[k]==ch: k+=1
            col=shirt if ch=='c' else PAL[ch]
            out.append(f'<rect x="{i*PX}" y="{j*PX}" width="{(k-i)*PX}" height="{PX}" fill="{col}"/>')
            i=k
    out.append('</g></g>')
    return ''.join(out)
def bubble(x,y,w,texts,cls_prefix):
    """speech bubble with cycling text lines"""
    out=[f'<g transform="translate({x},{y})"><rect x="0" y="0" width="{w}" height="22" rx="3" fill="#fff" stroke="#333" stroke-width="2"/><rect x="10" y="22" width="6" height="5" fill="#333"/><rect x="12" y="22" width="2" height="3" fill="#fff"/>']
    n=len(texts)
    for i,t in enumerate(texts):
        out.append(f'<text class="al-c{i} al-t" x="{w/2}" y="15" text-anchor="middle">{t}</text>')
    out.append('</g>')
    return ''.join(out)
def room(x,y,w,h,title,fill,body):
    return (f'<g transform="translate({x},{y})"><rect x="0" y="0" width="{w}" height="{h}" fill="{fill}" stroke="#333" stroke-width="3"/>'
            f'<rect x="0" y="0" width="{w}" height="18" fill="#333"/><text class="al-t al-title" x="8" y="13" fill="#fff">{title}</text>{body}</g>')
def build():
    W,H=640,440
    parts=[]
    parts.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="8-bit illustration of an AI lab: a CEO agent at the top sends tasks to four agent teams that read papers, write code, run experiments and write in Overleaf" style="max-width:640px;display:block;margin:0 auto;shape-rendering:crispEdges;font-family:\'Courier New\',Courier,monospace;font-weight:bold">')
    parts.append('''<style>
    .al-t{font-size:10px;fill:#333}
    .al-title{font-size:11px;letter-spacing:.5px}
    .al-bob{animation:al-bob 1.1s steps(1) infinite}
    .al-bob2{animation:al-bob 1.4s steps(1) infinite;animation-delay:.4s}
    .al-bob3{animation:al-bob 0.9s steps(1) infinite;animation-delay:.7s}
    @keyframes al-bob{0%{transform:translateY(0)}50%{transform:translateY(-3px)}100%{transform:translateY(0)}}
    .al-blink{animation:al-blink 1s steps(1) infinite}
    @keyframes al-blink{0%{opacity:1}50%{opacity:0}100%{opacity:1}}
    .al-c0{animation:al-c0 9s steps(1) infinite}
    @keyframes al-c0{0%{opacity:1}33.3%{opacity:0}100%{opacity:0}}
    .al-c1{opacity:0;animation:al-c1 9s steps(1) infinite}
    @keyframes al-c1{0%{opacity:0}33.3%{opacity:1}66.6%{opacity:0}100%{opacity:0}}
    .al-c2{opacity:0;animation:al-c2 9s steps(1) infinite}
    @keyframes al-c2{0%{opacity:0}66.6%{opacity:1}100%{opacity:1}}
    .al-type{transform-box:fill-box;transform-origin:left;animation:al-type 3s steps(8) infinite}
    @keyframes al-type{0%{transform:scaleX(0)}70%{transform:scaleX(1)}100%{transform:scaleX(1)}}
    .al-bar{animation:al-bar 6s linear infinite;transform-box:fill-box;transform-origin:left}
    @keyframes al-bar{0%{transform:scaleX(0.05)}100%{transform:scaleX(1)}}
    .al-flip{animation:al-flip 2s steps(1) infinite}
    @keyframes al-flip{0%{opacity:1}50%{opacity:0}100%{opacity:1}}
    .al-flip2{animation:al-flip 2s steps(1) infinite;animation-delay:1s}
    .al-draw{stroke-dasharray:120;stroke-dashoffset:120;animation:al-draw 5s linear infinite}
    @keyframes al-draw{to{stroke-dashoffset:0}}
    .al-line{opacity:0;animation:al-line 6s steps(1) infinite}
    @keyframes al-line{0%{opacity:0}20%{opacity:1}95%{opacity:1}100%{opacity:0}}
    </style>''')
    # wiring from CEO to rooms + packets
    parts.append('<rect x="0" y="0" width="640" height="440" fill="#f3efe4"/>')
    ceo_x,ceo_y=320,96
    for i,(rx,ry) in enumerate([(160,150),(480,150),(160,300),(480,300)]):
        pid=f'al-p{i}'
        parts.append(f'<path id="{pid}" d="M{ceo_x},{ceo_y} L{ceo_x},{(ceo_y+ry)//2} L{rx},{(ceo_y+ry)//2} L{rx},{ry}" fill="none" stroke="#9a948a" stroke-width="2" stroke-dasharray="4 4"/>')
        parts.append(f'<rect width="7" height="7" fill="#c0392b"><animateMotion dur="2.4s" begin="{i*0.6}s" repeatCount="indefinite"><mpath href="#{pid}"/></animateMotion></rect>')
    # CEO office
    parts.append('<rect x="240" y="8" width="160" height="92" fill="#fffaf0" stroke="#333" stroke-width="3"/><rect x="240" y="8" width="160" height="18" fill="#333"/><text class="al-t al-title" x="248" y="21" fill="#fff">CEO OFFICE</text>')
    parts.append(sprite(CEO,302,30,'#222222','al-bob'))
    parts.append('<rect x="256" y="72" width="128" height="8" fill="#8b5a2b"/><rect x="258" y="80" width="6" height="14" fill="#5c3a16"/><rect x="376" y="80" width="6" height="14" fill="#5c3a16"/>')
    parts.append('<rect x="340" y="54" width="30" height="18" fill="#222"/><rect x="343" y="57" width="24" height="12" fill="#1e3a5f"/><rect class="al-blink" x="345" y="60" width="8" height="2" fill="#7fe"/>')
    parts.append('<text class="al-t" x="320" y="97" text-anchor="middle" style="font-size:9px">Oriel (CEO)</text>')
    parts.append(bubble(400,30,182,['Deadline is Friday!','Did we check reward hacking?','One more ablation, please.'],'ceo'))
    # Rooms
    room_w,room_h=300,140
    # Paper reading
    body=[]
    body.append('<rect x="20" y="100" width="110" height="8" fill="#8b5a2b"/>')
    for j in range(4):
        body.append(f'<rect x="{30+j*3}" y="{92-j*4}" width="40" height="4" fill="#fff" stroke="#666" stroke-width="1"/>')
    body.append('<g class="al-flip"><rect x="82" y="70" width="36" height="28" fill="#fff" stroke="#666" stroke-width="1"/><rect x="86" y="76" width="26" height="2" fill="#999"/><rect x="86" y="82" width="26" height="2" fill="#999"/><rect x="86" y="88" width="18" height="2" fill="#999"/></g>')
    body.append('<g class="al-flip2"><rect x="84" y="72" width="36" height="28" fill="#fffde7" stroke="#666" stroke-width="1"/><rect x="88" y="78" width="20" height="2" fill="#999"/><rect x="88" y="84" width="26" height="2" fill="#999"/><rect x="88" y="90" width="22" height="2" fill="#999"/></g>')
    body.append(sprite(AGENT,150,52,'#1f77b4','al-bob'))
    body.append(sprite(AGENT,200,56,'#1f77b4','al-bob2'))
    body.append(bubble(118,22,176,['37 related papers...','arXiv: 2608.01012','"novel" is doing a lot of work'],'r'))
    parts.append(room(10,110,room_w,room_h,'TEAM PAPERS: literature review','#e8f1fb',''.join(body)))
    # Coding
    body=[]
    body.append('<rect x="20" y="100" width="120" height="8" fill="#8b5a2b"/>')
    body.append('<rect x="30" y="56" width="100" height="44" fill="#222"/><rect x="34" y="60" width="92" height="36" fill="#0d1117"/>')
    for j,(w,c) in enumerate([(50,'#79c0ff'),(70,'#ff7b72'),(40,'#a5d6ff'),(60,'#7ee787')]):
        body.append(f'<rect class="al-type" style="animation-delay:{j*0.4}s" x="38" y="{64+j*7}" width="{w}" height="3" fill="{c}"/>')
    body.append('<rect class="al-blink" x="38" y="92" width="4" height="3" fill="#fff"/>')
    body.append(sprite(AGENT,160,52,'#2ca02c','al-bob3'))
    body.append(sprite(AGENT,210,56,'#2ca02c','al-bob'))
    body.append(bubble(118,22,176,['pytest: 212 passed','it works on my GPU','refactoring the refactor'],'c'))
    parts.append(room(330,110,room_w,room_h,'TEAM CODE: implementation','#eaf7ea',''.join(body)))
    # Experiments
    body=[]
    body.append('<rect x="20" y="100" width="120" height="8" fill="#8b5a2b"/>')
    body.append('<rect x="28" y="60" width="60" height="40" fill="#2b2b2b"/>')
    for j in range(4):
        body.append(f'<rect class="al-blink" style="animation-delay:{j*0.25}s" x="{34+j*13}" y="66" width="8" height="8" fill="#76b900"/>')
    body.append('<text class="al-t" x="58" y="92" text-anchor="middle" fill="#ccc" style="font-size:8px">8x GPU</text>')
    body.append('<rect x="96" y="62" width="60" height="8" fill="#ddd" stroke="#666" stroke-width="1"/><rect class="al-bar" x="96" y="62" width="60" height="8" fill="#e8590c"/>')
    body.append('<text class="al-t" x="96" y="80" style="font-size:8px">GRPO step 142/200</text>')
    body.append('<polyline class="al-draw" points="96,98 104,92 112,94 120,88 128,89 136,86 144,86 152,85" fill="none" stroke="#2563eb" stroke-width="2"/>')
    body.append(sprite(AGENT,200,52,'#d62728','al-bob2'))
    body.append(sprite(AGENT,248,56,'#d62728','al-bob3'))
    body.append(bubble(118,22,176,['reward up... suspicious','KL is drifting again','seed 42 did not reproduce'],'e'))
    parts.append(room(10,270,room_w,room_h,'TEAM EXPERIMENTS: training &amp; eval','#fdf0e6',''.join(body)))
    # Overleaf
    body=[]
    body.append('<rect x="20" y="100" width="120" height="8" fill="#8b5a2b"/>')
    body.append('<rect x="28" y="52" width="70" height="48" fill="#fff" stroke="#666" stroke-width="1"/><rect x="28" y="52" width="70" height="8" fill="#138a36"/>')
    for j in range(5):
        body.append(f'<rect class="al-line" style="animation-delay:{j*0.8}s" x="34" y="{66+j*6}" width="{58-(j%3)*10}" height="2" fill="#777"/>')
    body.append('<rect class="al-blink" x="108" y="56" width="48" height="14" fill="#138a36"/><text class="al-t" x="132" y="66" text-anchor="middle" fill="#fff" style="font-size:8px">Recompile</text>')
    body.append('<text class="al-t" x="108" y="90" fill="#c0392b" style="font-size:8px">Undefined control</text><text class="al-t" x="108" y="99" fill="#c0392b" style="font-size:8px">sequence \\cite</text>')
    body.append(sprite(AGENT,200,52,'#9467bd','al-bob'))
    body.append(sprite(AGENT,248,56,'#9467bd','al-bob2'))
    body.append(bubble(118,22,176,['page 9 of 8...','\\vspace{-3mm} everywhere','camera-ready in 10 min'],'o'))
    parts.append(room(330,270,room_w,room_h,'TEAM WRITING: Overleaf','#efeafa',''.join(body)))
    parts.append('<text class="al-t" x="320" y="430" text-anchor="middle" fill="#777" style="font-size:9px;font-weight:normal">the lab, 8-bit edition</text>')
    parts.append('</svg>')
    svg=''.join(parts)
    open('_includes/agent-lab.html','w').write('<div class="agent-lab" style="margin:1em 0;border:1px solid #e0e0e0;border-radius:8px;overflow:hidden;background:#f3efe4">'+svg+'</div>\n')
    print("agent-lab ok", len(svg), "bytes")

if __name__=='__main__':
    build()
