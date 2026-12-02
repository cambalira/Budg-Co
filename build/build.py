import json, os, html
from legal import LEGAL
import shutil,re
root=os.path.dirname(os.path.abspath(__file__)); proj=os.path.dirname(root); out=os.path.join(proj,'www'); os.makedirs(out,exist_ok=True)
logos=json.load(open(os.path.join(root,'logos.json')))
s=open(os.path.join(root,'app.tpl.html')).read()
import base64
img=lambda f:'data:image/png;base64,'+base64.b64encode(open(os.path.join(root,'assets','logo',f),'rb').read()).decode()
s=s.replace('/*PILLIMG*/',img('pill-app.png')).replace('/*TILEIMG*/',img('tile-app.png'))
s=s.replace('/*LOGOS*/{}',json.dumps(logos)).replace('/*LEGAL*/{}',json.dumps({k:list(v) for k,v in LEGAL.items()},ensure_ascii=False))
open(os.path.join(proj,'app.html'),'w').write(s.replace('/*ACCESSHASH*/',''))  # version pour l'aperçu Claude (polices Google)
import hashlib
code=os.environ.get('BUDGCO_CODE','').strip()
web=re.sub(r'<link rel="stylesheet" href="https://fonts.googleapis.com[^>]*>','<link rel="stylesheet" href="fonts/fonts.css">',s)
assert 'fonts.googleapis' not in web
web=web.replace('/*ACCESSHASH*/',hashlib.sha256(code.encode()).hexdigest() if code else '')
for f in ('manifest.json','sw.js'): shutil.copy(os.path.join(root,'assets',f),out)
shutil.copytree(os.path.join(root,'assets','icons'),os.path.join(out,'icons'),dirs_exist_ok=True)
os.makedirs(os.path.join(out,'fonts'),exist_ok=True)
for f in os.listdir(os.path.join(root,'fonts')):
    if f.endswith('.woff2'): shutil.copy(os.path.join(root,'fonts',f),os.path.join(out,'fonts',f))
nm=os.path.join(proj,'node_modules'); ocr=os.path.join(out,'ocr'); os.makedirs(os.path.join(ocr,'lang'),exist_ok=True)
for src,dst in [('tesseract.js/dist/tesseract.min.js','tesseract.min.js'),('tesseract.js/dist/worker.min.js','worker.min.js'),('tesseract.js-core/tesseract-core-lstm.wasm.js','tesseract-core-lstm.wasm.js'),('tesseract.js-core/tesseract-core-simd-lstm.wasm.js','tesseract-core-simd-lstm.wasm.js'),('tesseract.js-core/tesseract-core-relaxedsimd-lstm.wasm.js','tesseract-core-relaxedsimd-lstm.wasm.js'),('@tesseract.js-data/fra/4.0.0_best_int/fra.traineddata.gz','lang/fra.traineddata.gz')]:
    shutil.copy(os.path.join(nm,src),os.path.join(ocr,dst))
open(os.path.join(out,'fonts','fonts.css'),'w').write(open(os.path.join(root,'fonts','fonts.css')).read().replace('url(fonts/','url('))
head='''<!doctype html>
<html lang="fr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#050506"><meta name="robots" content="noindex,nofollow">
<meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Budg&Co">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<link rel="manifest" href="manifest.json"><link rel="apple-touch-icon" href="icons/icon-180.png"><link rel="icon" href="icons/icon-192.png">
<style>:root{padding:env(safe-area-inset-top,0) 0 env(safe-area-inset-bottom,0)}[hidden]{display:none!important}</style>
</head><body>
'''
open(os.path.join(out,'index.html'),'w').write(head+web+'\n</body></html>\n')
# pages légales publiques (URL requise par les stores)
os.makedirs(os.path.join(out,'legal'),exist_ok=True)
page='''<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>%(t)s · Budg&amp;Co</title><meta name="robots" content="index,follow">
<style>:root{color-scheme:light dark;--bg:#fff;--fg:#111;--mut:#555;--acc:#c46a00}@media(prefers-color-scheme:dark){:root{--bg:#0b0b0d;--fg:#f4f4f6;--mut:#a0a0aa;--acc:#ffb300}}
body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.6 -apple-system,"Plus Jakarta Sans",system-ui,sans-serif;padding:32px max(18px,env(safe-area-inset-left))}
main{max-width:720px;margin:0 auto}h1{font-size:30px;letter-spacing:-.03em;margin:.2em 0 .6em}h4{font-size:18px;margin:1.8em 0 .3em}
p,li{color:var(--mut)}b{color:var(--fg)}a{color:var(--acc)}mark{background:#ffd60a55;color:inherit;border-radius:4px;padding:0 4px}.brand{font-weight:800;letter-spacing:-.02em}.upd{font-size:13px;text-transform:uppercase;letter-spacing:.06em}
nav{display:flex;flex-wrap:wrap;gap:14px;margin:18px 0 8px;font-size:14px}</style></head><body><main>
<div class="brand">Budg&amp;Co</div><nav>%(nav)s</nav><h1>%(t)s</h1>%(b)s</main></body></html>'''
names={'cgu':'cgu','privacy':'confidentialite','mentions':'mentions-legales','cgv':'conditions-de-vente','marques':'marques'}
nav=' '.join(f'<a href="{names[k]}.html">{LEGAL[k][0]}</a>' for k in names)
for k,fn in names.items():
    open(os.path.join(out,'legal',fn+'.html'),'w').write(page%{'t':LEGAL[k][0],'b':LEGAL[k][1],'nav':nav})
print('built')

open(os.path.join(out,'_headers'),'w').write('/*\n  X-Robots-Tag: noindex, nofollow\n  Referrer-Policy: no-referrer\n  X-Content-Type-Options: nosniff\n/sw.js\n  Cache-Control: no-cache\n/index.html\n  Cache-Control: no-cache\n')
open(os.path.join(out,'robots.txt'),'w').write('User-agent: *\nDisallow: /\n')
print('accès privé :', 'oui' if code else 'non (aucun code)')
