# Logo Budg&Co : « Budg » et « Co » en orange, « & » en blanc, sur verre noir (glassmorphism). Sans bulles.
import os, subprocess
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
here=os.path.dirname(os.path.abspath(__file__)); out=os.path.join(here,'assets','logo'); os.makedirs(out,exist_ok=True)
font=TTFont(os.path.join(here,'fonts','Sora-700-latin.woff2'))
if 'fvar' in font:
    from fontTools.varLib import instancer
    font=instancer.instantiateVariableFont(font,{'wght':700})
gs=font.getGlyphSet(); cmap=font.getBestCmap(); upm=font['head'].unitsPerEm
def glyph(ch,scale,x,y):
    pen=SVGPathPen(gs); n=cmap[ord(ch)]; gs[n].draw(TransformPen(pen,(scale,0,0,-scale,x,y))); return pen.getCommands(),gs[n].width*scale
def word(text,size,cx,base,kern=-4):
    """Renvoie (tracé orange, tracé blanc) pour « Budg&Co » centré en cx."""
    sc=size/upm; adv=[glyph(c,sc,0,0)[1]+kern for c in text]; x=cx-(sum(adv)-kern)/2
    o=w=''
    for c,a in zip(text,adv):
        p=glyph(c,sc,x,base)[0]
        if c=='&': w+=p
        else: o+=p
        x+=a
    return o,w
SIZE=166
dO,dW=word('Budg&Co',SIZE,512,512+0.36*SIZE)

DEFS='''<defs>
<linearGradient id="neon" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffe74a"/><stop offset=".55" stop-color="#ffb300"/><stop offset="1" stop-color="#ff7a00"/></linearGradient>
<linearGradient id="glassFill" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".20"/><stop offset=".45" stop-color="#fff" stop-opacity=".05"/><stop offset="1" stop-color="#fff" stop-opacity=".11"/></linearGradient>
<linearGradient id="glassEdge" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".9"/><stop offset=".4" stop-color="#fff" stop-opacity=".07"/><stop offset=".7" stop-color="#fff" stop-opacity=".10"/><stop offset="1" stop-color="#ffb300" stop-opacity=".75"/></linearGradient>
<linearGradient id="wFill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#e9e9ef"/></linearGradient>
<linearGradient id="spec" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".5"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<radialGradient id="bg" cx=".3" cy=".2" r="1.1"><stop offset="0" stop-color="#1d1d24"/><stop offset=".55" stop-color="#0c0c10"/><stop offset="1" stop-color="#030304"/></radialGradient>
<filter id="glow" x="-20%" y="-40%" width="140%" height="180%"><feGaussianBlur stdDeviation="9" result="g"/><feMerge><feMergeNode in="g"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="drop" x="-20%" y="-30%" width="140%" height="170%"><feDropShadow dx="0" dy="28" stdDeviation="30" flood-color="#000" flood-opacity=".7"/></filter>
<clipPath id="tile"><rect width="1024" height="1024" rx="236"/></clipPath>
</defs>'''
def card(s=1.0):
    return f'''<g transform="translate(512 512) scale({s}) translate(-512 -512)" filter="url(#drop)">
<rect x="64" y="332" width="896" height="360" rx="150" fill="#000" fill-opacity=".55"/>
<rect x="64" y="332" width="896" height="360" rx="150" fill="url(#glassFill)"/>
<rect x="64" y="332" width="896" height="360" rx="150" fill="none" stroke="url(#glassEdge)" stroke-width="6"/>
<rect x="76" y="344" width="872" height="336" rx="138" fill="none" stroke="#fff" stroke-opacity=".08" stroke-width="2"/>
<path d="M120 470C120 395 170 352 245 352H610C430 372 250 410 120 520Z" fill="url(#spec)" opacity=".55"/>
<path d="{dO}" fill="url(#neon)" filter="url(#glow)"/>
<path d="{dW}" fill="url(#wFill)"/>
</g>'''
def svg(mode):
    head='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="1024" height="1024">'+DEFS
    if mode=='tile':
        return head+f'<g clip-path="url(#tile)"><rect width="1024" height="1024" fill="url(#bg)"/>{card()}</g><rect width="1024" height="1024" rx="236" fill="none" stroke="url(#glassEdge)" stroke-opacity=".5" stroke-width="4"/></svg>'
    if mode=='full':
        return head+f'<rect width="1024" height="1024" fill="url(#bg)"/>{card()}</svg>'
    return head+card(.62)+'</svg>'   # fg : icônes adaptatives Android
open(os.path.join(out,'logo-pill.svg'),'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="40 312 944 420" width="944" height="420">{DEFS}{card()}</svg>')
for m in ('tile','full','fg'): open(os.path.join(out,f'logo-{m}.svg'),'w').write(svg(m))
# Lockup horizontal
LS=170; lo,lw=word('Budg&Co',LS,0,0,kern=-4)
width=sum(glyph(c,LS/upm,0,0)[1]-4 for c in 'Budg&Co')
lo,lw=word('Budg&Co',LS,1180+width/2,640)
tile=svg('tile').split('>',1)[1].rsplit('</svg>',1)[0]
open(os.path.join(out,'logo-lockup.svg'),'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {int(1180+width+120)} 1024" width="{int(1180+width+120)}" height="1024">{DEFS}<rect width="100%" height="100%" fill="#050506"/><g>{tile}</g><path d="{lo}" fill="url(#neon)"/><path d="{lw}" fill="#fff"/></svg>')
open(os.path.join(out,'pill.txt'),'w').write(card())
open(os.path.join(out,'symbol.txt'),'w').write(svg('tile').split('>',1)[1].rsplit('</svg>',1)[0])
LW=int(1180+width+120)
js=f'''const {{chromium}}=require('playwright');const fs=require('fs');
(async()=>{{const b=await chromium.launch();
for(const [m,w,h] of [['pill',944,420],['tile',1024,1024],['full',1024,1024],['fg',1024,1024],['lockup',{LW},1024]]){{
 const p=await b.newPage({{viewport:{{width:w,height:h}}}});
 await p.setContent('<body style="margin:0;background:transparent">'+fs.readFileSync("{out}/logo-"+m+".svg","utf8")+'</body>');
 await p.screenshot({{path:"{out}/logo-"+m+".png",omitBackground:true}});await p.close()}}
await b.close()}})()'''
open('/tmp/render_logo.js','w').write(js); print(subprocess.run(['node','/tmp/render_logo.js'],capture_output=True,text=True).returncode)
