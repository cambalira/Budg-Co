import re
s=open('app.src.html').read()
def rep(old,new,cnt=1):
    global s
    assert old in s, old[:60]
    s=s.replace(old,new,cnt)
# --- CSS ---
s=re.sub(r"\.bub\{--c:#888.*?\.bub svg\{[^}]*\}\n", """.bub{--c:#888;--c2:#bbb;flex:none;width:var(--s,40px);height:var(--s,40px);border-radius:50%;display:grid;place-items:center;font-size:calc(var(--s,40px)*.5);
  color:color-mix(in srgb,var(--c2) var(--mixp),var(--c));position:relative;
  background:linear-gradient(145deg,color-mix(in srgb,var(--c2) 40%,transparent),color-mix(in srgb,var(--c) 14%,transparent));
  border:1px solid rgba(255,255,255,.34);-webkit-backdrop-filter:blur(14px) saturate(170%);backdrop-filter:blur(14px) saturate(170%);
  box-shadow:inset 0 1.5px 1px rgba(255,255,255,.6),inset 0 -7px 12px color-mix(in srgb,var(--c) 20%,transparent),0 10px 26px color-mix(in srgb,var(--c) 34%,transparent)}
.bub::after{content:"";position:absolute;left:14%;top:8%;width:46%;height:30%;border-radius:50%;background:linear-gradient(180deg,rgba(255,255,255,.55),transparent);pointer-events:none}
.bub.sq{border-radius:32%}
.bub svg{filter:drop-shadow(0 1px 3px color-mix(in srgb,var(--c) 60%,transparent))}
""", s, flags=re.S)
rep("color-scheme:dark}\n@media (prefers-color-scheme:light)","--mixp:100%;--hi:rgba(255,255,255,.2);color-scheme:dark}\n@media (prefers-color-scheme:light)")
s=s.replace("--red:#d9443a; --green:#1f9a5a; --shadow:0 16px 40px rgba(20,20,40,.10); color-scheme:light","--red:#d9443a; --green:#1f9a5a; --shadow:0 16px 40px rgba(20,20,40,.10); --mixp:0%; --hi:rgba(255,255,255,.95); color-scheme:light")
rep("--glass:rgba(255,255,255,.07)","--glass:rgba(255,255,255,.045)")
rep("radial-gradient(60% 40% at 60% 105%,rgba(255,214,10,.12),transparent 70%);","radial-gradient(60% 40% at 60% 105%,rgba(255,214,10,.12),transparent 70%),radial-gradient(40% 28% at 8% 92%,rgba(255,60,150,.16),transparent 70%),radial-gradient(38% 26% at 100% 55%,rgba(30,200,170,.14),transparent 70%);")
rep("backdrop-filter:blur(22px) saturate(160%);box-shadow:var(--shadow)}","backdrop-filter:blur(26px) saturate(170%);box-shadow:inset 0 1px 0 var(--hi),var(--shadow)}")
rep("z-index:40;background:rgba(0,0,0,.55)","z-index:120;background:rgba(0,0,0,.55)")
rep("z-index:41;background:var(--solid)","z-index:121;background:var(--solid)")
rep("transform:translateX(-50%);z-index:60","transform:translateX(-50%);z-index:130")
s=re.sub(r"\.tiles \.logo\{[^}]*\}", ".tiles .logo{width:64px;height:44px;border-radius:12px;display:grid;place-items:center;overflow:hidden;font-size:26px}\n.tiles .logo img{width:100%;height:100%;object-fit:contain;display:block}\n.tiles .logo>svg:not(.i){width:44px;height:44px}", s)
rep(".tiles{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:12px 0 4px;max-height:236px;overflow:auto}",".tiles{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:12px 0 4px;max-height:300px;overflow:auto}")
rep("@media (prefers-reduced-motion:reduce)","""button.float{padding:0}
.sat{animation:lev2 5s ease-in-out infinite;cursor:pointer;transform-box:fill-box;transform-origin:center}
@keyframes lev2{50%{transform:translateY(-5px)}}
.flow{animation:flow 1.6s linear infinite}
@keyframes flow{to{stroke-dashoffset:-22}}
.halo{animation:halo 3.2s ease-out infinite;transform-box:fill-box;transform-origin:center}
@keyframes halo{from{opacity:.55;transform:scale(1)}to{opacity:0;transform:scale(1.4)}}
.legend{display:grid;grid-template-columns:1fr 1fr;gap:10px 16px;margin-top:8px;padding:0 8px 4px}
.legend button{display:flex;align-items:center;gap:8px;font-size:13px;text-align:left;color:var(--muted);min-width:0}
.legend i{width:9px;height:9px;border-radius:50%;flex:none}
.legend b{color:var(--fg);font-weight:650;margin-left:auto}
.legal h4{font-family:var(--f-display);font-size:16px;letter-spacing:-.02em;margin:20px 0 6px}
.legal p,.legal li{color:var(--muted);font-size:14.5px;line-height:1.55;margin:0 0 8px}
.legal ul{padding-left:20px;margin:0 0 8px}
.legal b{color:var(--fg)}
.legal mark{background:rgba(255,214,10,.22);color:var(--fg);border-radius:6px;padding:0 4px}
.legal .upd{font-size:12px;letter-spacing:.06em;text-transform:uppercase}
.chk{width:26px;height:26px;border-radius:9px;border:1.5px solid var(--muted);display:grid;place-items:center;flex:none;color:transparent;font-size:16px}
[aria-checked="true"] .chk{background:var(--neon);border-color:transparent;color:var(--on-neon)}
.btn:disabled{opacity:.35;box-shadow:none}
.links{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin:14px 0}
.links button{padding:9px 14px;border-radius:99px;background:var(--glass-strong);border:1px solid var(--line);font-size:13px;font-weight:650}
.cons{z-index:95}
@media (prefers-reduced-motion:reduce)""")
rep('<div id="onb" hidden></div>','<div id="onb" hidden></div>\n<div id="consent" hidden></div>')
# --- JS ---
rep("const KEY='budgco.v2';","const KEY='budgco.v3';\nconst LOGOS=true; // false = pastilles neutres sans logos de marques\nconst LG=/*LOGOS*/{};\nconst LEGAL=/*LEGAL*/{};")
rep(" plus:'<path d=\"M12 5v14M5 12h14\"/>',",""" plus:'<path d="M12 5v14M5 12h14"/>',
 gamepad:'<rect x="2.5" y="7" width="19" height="10.5" rx="5"/><path d="M7.5 10.3v3.6M5.7 12.1h3.6"/><circle cx="15.6" cy="11.2" r=".9"/><circle cx="18" cy="13.4" r=".9"/>',
 dumbbell:'<path d="M6.5 6.5v11M17.5 6.5v11M3.5 9v6M20.5 9v6M6.5 12h11"/>',
 doc:'<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4M9.5 12h5M9.5 16h5"/>',
 lock:'<rect x="5" y="10.5" width="14" height="10" rx="3"/><path d="M8.5 10.5V8a3.5 3.5 0 017 0v2.5"/>',
 info:'<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/>',
 mail:'<rect x="3" y="5.5" width="18" height="13" rx="3"/><path d="M4 7.5l8 6 8-6"/>',""")
rep(" {id:'shopping',name:'Shopping'"," {id:'loisirs',name:'Loisirs',title:'Loisirs',ic:'gamepad',c:'#e0408a',c2:'#ff8fc0'},\n {id:'shopping',name:'Shopping'")
# ABOS
s=re.sub(r"const ABOS=\[.*?\];\n", """const ABOS=[
 {id:'netflix',n:'Netflix',p:13.49,bg:'#e50914',t:'N',img:LG.netflix},{id:'spotify',n:'Spotify',p:10.99,bg:'#1db954',t:'S',img:LG.spotify},{id:'disney',n:'Disney+',p:9.99,bg:'#1238c4',t:'D+',img:LG.disney},
 {id:'prime',n:'Prime Video',p:6.99,bg:'#12a8e0',t:'P',img:LG.prime},{id:'apple',n:'Apple TV',p:9.99,bg:'#111',t:'tv',img:LG.apple},{id:'canal',n:'Canal+',p:22.99,bg:'#222',t:'C+',img:LG.canal},
 {id:'yt',n:'YouTube',p:12.99,bg:'#ff1a1a',t:'▶',img:LG.yt},{id:'claude',n:'Claude',p:18,bg:'#D97757',t:'C',claude:true},{id:'gym',n:'Salle de sport',p:29.9,bg:'#ff7a00',t:'F',ic:'dumbbell'}];
function claudeSVG(){let r='';const L=[19,13.5,17,12,18.5,13,16.5,12,19,14,17.5,12.5];
  for(let i=0;i<12;i++){const a=i*Math.PI/6+.2,c=Math.cos(a),s=Math.sin(a);r+=`<line x1="${24+4*c}" y1="${24+4*s}" x2="${24+L[i]*c}" y2="${24+L[i]*s}" stroke="#fbeee6" stroke-width="3.6" stroke-linecap="round"/>`}
  return `<svg viewBox="0 0 48 48" aria-hidden="true"><rect width="48" height="48" rx="11" fill="#D97757"/>${r}</svg>`}
function logoHTML(a){
  if(LOGOS&&a.img)return `<span class="logo"><img src="${a.img}" alt=""></span>`;
  if(LOGOS&&a.claude)return `<span class="logo">${claudeSVG()}</span>`;
  if(a.ic)return `<span class="logo" style="background:var(--glass-strong)">${ico(a.ic)}</span>`;
  return `<span class="logo" style="background:${a.bg};color:#fff;font-weight:800;font-family:var(--f-display);font-size:15px">${a.t}</span>`}
""", s, flags=re.S)
rep("""<span class="logo" style="background:${a.bg}">${a.t}</span>${a.n}""","${logoHTML(a)}${a.n}")
rep("const GRADS=[","const GRADS=[['dragon','linear-gradient(160deg,#2a0508 0%,#b3121f 55%,#ffb347 115%)'],")
# demo
rep("shopping:{amount:150},abos","shopping:{amount:150},loisirs:{amount:100},abos")
rep("[13,'Brunch',28,'resto'],","[13,'Brunch',28,'resto'],[5,'Cinéma',23,'loisirs'],[20,'Bowling',32,'loisirs'],[26,'Concert',45,'loisirs'],")
rep("{id:uid(),name:'Voyage au Japon',target:3500,saved:900,date:d(8),g:'sunset'},","{id:uid(),name:'Voyage en Chine',target:3500,saved:900,date:(now.getMonth()<=4?now.getFullYear():now.getFullYear()+1)+'-05-15',g:'dragon'},")
# donut bubbles -> buttons
rep("""bubs+=`<span class="float" style=""","""bubs+=`<button class="float" data-act="${k.id==='epargne'?'income':'plan'}" data-id="${k.id}" aria-label="Modifier ${k.name}" style=""")
rep("""<span class="bub" style="--c:${k.c};--c2:${k.c2};--s:38px">${ico(k.ic)}</span></span>`;""","""<span class="bub" style="--c:${k.c};--c2:${k.c2};--s:40px">${ico(k.ic)}</span></button>`;""")
# sankey -> orbit
orbit=r'''function orbit(c){
  const m=c.m,items=[...CATS.map(k=>({k,v:m.plan[k.id]?.amount||0})),{k:EPA,v:Math.max(0,c.epargne)}].filter(x=>x.v>0);
  if(!items.length)return '';
  const id='o'+(++uidn),max=Math.max(...items.map(x=>x.v)),CX=180,CY=180,OR=121,n=items.length;
  let defs='',lines='',sats='';
  items.forEach((x,i)=>{
    const k=x.k,a=-Math.PI/2+i*2*Math.PI/n,r=16+18*Math.sqrt(x.v/max),ca=Math.cos(a),sa=Math.sin(a);
    const sx=CX+54*ca,sy=CY+54*sa,ex=CX+(OR-r-3)*ca,ey=CY+(OR-r-3)*sa,mx=(sx+ex)/2-sa*16,my=(sy+ey)/2+ca*16;
    const px=CX+OR*ca,py=CY+OR*sa,w=1.2+3.6*x.v/max,pct=Math.round(x.v/(m.income||1)*100),f=v=>v.toFixed(1);
    defs+=`<radialGradient id="${id}${k.id}" cx=".3" cy=".25" r=".9"><stop offset="0" stop-color="${k.c2}" stop-opacity=".85"/><stop offset="1" stop-color="${k.c}" stop-opacity=".2"/></radialGradient>`;
    const d=`M${f(sx)} ${f(sy)}Q${f(mx)} ${f(my)} ${f(ex)} ${f(ey)}`;
    lines+=`<path d="${d}" fill="none" stroke="${k.c}" stroke-opacity=".3" stroke-width="${f(w)}" stroke-linecap="round"/><path class="flow" d="${d}" fill="none" stroke="${k.c2}" stroke-width="2" stroke-linecap="round" stroke-dasharray="2 9"/>`;
    const isz=r*.95,show=r>=24;
    sats+=`<g class="sat" data-act="${k.id==='epargne'?'income':'plan'}" data-id="${k.id}" style="animation-delay:${-i*.7}s" tabindex="0" role="button" aria-label="${k.name} ${eur(x.v)}">
     <circle cx="${f(px)}" cy="${f(py)}" r="${f(r+7)}" fill="${k.c}" opacity=".14"/>
     <circle cx="${f(px)}" cy="${f(py)}" r="${f(r)}" fill="url(#${id}${k.id})" stroke="rgba(255,255,255,.5)" stroke-width="1.2"/>
     <svg x="${f(px-isz/2)}" y="${f(py-isz/2-(show?5:0))}" width="${f(isz)}" height="${f(isz)}" viewBox="0 0 24 24" fill="none" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" style="stroke:color-mix(in srgb,${k.c2} var(--mixp),${k.c})">${IC[k.ic]}</svg>
     ${show?`<text x="${f(px)}" y="${f(py+r*.62)}" text-anchor="middle" font-size="10" font-weight="700" style="fill:var(--fg)">${pct}%</text>`:''}</g>`;
  });
  const legend=items.map(x=>`<button data-act="${x.k.id==='epargne'?'income':'plan'}" data-id="${x.k.id}"><i style="background:${x.k.c}"></i>${x.k.name}<b class="num">${eur(x.v)}</b></button>`).join('');
  return `<svg viewBox="0 0 360 360" width="100%" style="max-width:400px;display:block;margin:0 auto" role="group" aria-label="Répartition des revenus"><defs>${defs}</defs>${lines}
   <circle class="halo" cx="180" cy="180" r="50" fill="none" stroke="#ffb300" stroke-width="2"/>
   <circle cx="180" cy="180" r="50" style="fill:var(--glass-strong)" stroke="rgba(255,179,0,.65)" stroke-width="1.5"/>
   <text x="180" y="173" text-anchor="middle" font-size="11" style="fill:var(--muted)">Revenus</text>
   <text x="180" y="194" text-anchor="middle" font-size="19" font-weight="700" font-family="Sora,system-ui" style="fill:var(--fg)">${eur(m.income)}</text>${sats}</svg><div class="legend">${legend}</div>`;
}

'''
s=re.sub(r"function sankey\(c\)\{.*?\n\}\n\n(?=/\* ---------- views)", lambda m_: orbit, s, flags=re.S)
rep('<h2>Où part ton argent</h2><div class="glass" style="padding:16px 12px">${sankey(c)}</div>','<h2>Où part ton argent</h2><div class="glass" style="padding:18px 10px 14px">${orbit(c)}</div>')
# reglages legal
rep("""  <p class="lead" style="font-size:13px;margin-top:14px">Vos données restent sur cet appareil.</p>`;""","""  <h2>Informations légales</h2><div class="glass rows">${[['cgu','doc','Conditions d’utilisation'],['privacy','lock','Politique de confidentialité'],['cgv','coin','Conditions de vente et d’abonnement'],['mentions','info','Mentions légales'],['marques','tv','Marques de tiers'],['contact','mail','Contact et support']].map(r=>`<button class="row" data-act="legal" data-id="${r[0]}"><span class="bub" style="--c:#5b72c9;--c2:#a9b9ff;--s:34px">${ico(r[1])}</span><span class="t"><b>${r[2]}</b></span><span class="a" style="color:var(--muted)">›</span></button>`).join('')}</div>
  <p class="lead" style="font-size:13px;margin-top:16px">Vos données restent sur cet appareil. Budg&amp;Co fournit des repères et ne constitue pas un conseil financier.<br>Version 1.0.0</p>`;""")
rep("function confirmSheet(","""function openLegal(k){const L=LEGAL[k];if(!L)return;openSheet(L[0],`<div class="legal">${L[1]}</div><div class="stack" style="margin-top:16px"><button class="btn soft" data-act="close">Fermer</button></div>`)}
function showConsent(){
  const el=$('#consent');el.hidden=false;document.body.style.overflow='hidden';const ok={age:false,cgu:false};
  const row=(k,t)=>`<button class="row" role="checkbox" aria-checked="false" data-chk="${k}"><span class="chk">${ico('check')}</span><span class="t" style="white-space:normal"><b style="white-space:normal">${t}</b></span></button>`;
  el.innerHTML=`<div class="onb cons"><div class="onb-in"><div style="margin-top:7vh;text-align:center"><span class="brand" style="font-size:30px">Budg<b>&amp;</b>Co</span></div>
   <h1>Bienvenue</h1><p class="lead" style="text-align:center">Votre budget, simplement. Vos données restent sur votre téléphone, sans compte et sans publicité.</p>
   <div class="glass rows">${row('age','J’ai au moins 15 ans')}${row('cgu','J’accepte les conditions d’utilisation et la politique de confidentialité')}</div>
   <div class="links"><button data-act="legal" data-id="cgu">Conditions d’utilisation</button><button data-act="legal" data-id="privacy">Confidentialité</button></div>
   <p class="note">Budg&amp;Co fournit des repères et ne constitue pas un conseil financier.</p><div class="push"></div><button class="btn" id="cok" disabled>Continuer</button></div></div>`;
  const btn=el.querySelector('#cok');
  el.onclick=e=>{const r=e.target.closest('[data-chk]');if(!r)return;const k=r.dataset.chk;ok[k]=!ok[k];r.setAttribute('aria-checked',ok[k]);btn.disabled=!(ok.age&&ok.cgu)};
  btn.onclick=()=>{S.consent={v:1,at:new Date().toISOString()};save();el.hidden=true;el.innerHTML='';document.body.style.overflow='';if(!S.onboarded)startOnb()};
}
function confirmSheet(""")
rep("else if(a==='backup')backupSheet();","else if(a==='legal')openLegal(id);\n  else if(a==='backup')backupSheet();")
rep("const base=S.demo?{months:{},goals:[],theme:S.theme}:S;","const base=S.demo?{months:{},goals:[],theme:S.theme,consent:S.consent}:S;")
rep("S={months:{},goals:[],demo:false,onboarded:false,theme:S.theme};save();render();startOnb()","S={months:{},goals:[],demo:false,onboarded:false,theme:S.theme,consent:S.consent};save();render();startOnb()")
rep("if(!S.onboarded)startOnb();","if(!S.consent)showConsent();else if(!S.onboarded)startOnb();")
open('app.tpl.html','w').write(s)
