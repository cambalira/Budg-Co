# Génère les icônes et écrans de lancement natifs (Android + iOS) pour Budg&Co.
from PIL import Image, ImageDraw, ImageFont
import os
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F='/usr/share/fonts/opentype/inter/InterDisplay-SemiBold.otf'
BG=(11,11,14); GOLD=(201,169,110); TXT=(236,220,190)
L=os.path.join(P,'build/assets/logo')
FULL=Image.open(L+'/logo-full.png').convert('RGB'); FG=Image.open(L+'/logo-fg.png').convert('RGBA')
def mark(size, scale=1.0, bg=True):
    """Logo glassmorphism. bg=False : premier plan transparent pour les icônes adaptatives Android."""
    return (FULL if bg else FG).resize((size,size),Image.LANCZOS).convert('RGBA')
res=os.path.join(P,'android/app/src/main/res')
for dpi,(l,fg) in {'mdpi':(48,108),'hdpi':(72,162),'xhdpi':(96,216),'xxhdpi':(144,324),'xxxhdpi':(192,432)}.items():
    d=os.path.join(res,'mipmap-'+dpi)
    sq=mark(l); sq.convert('RGB').save(d+'/ic_launcher.png')
    rd=Image.new('RGBA',(l,l),(0,0,0,0)); mk=Image.new('L',(l*4,l*4),0); ImageDraw.Draw(mk).ellipse((0,0,l*4-1,l*4-1),fill=255)
    full=mark(l*4).copy(); rd4=Image.new('RGBA',(l*4,l*4),(0,0,0,0)); rd4.paste(full,(0,0),mk); rd4.resize((l,l),Image.LANCZOS).save(d+'/ic_launcher_round.png')
    mark(fg,bg=False).save(d+'/ic_launcher_foreground.png')
open(os.path.join(res,'values/ic_launcher_background.xml'),'w').write('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="ic_launcher_background">#0B0B0E</color>\n</resources>\n')
# iOS : icône 1024 sans transparence
mark(1024).convert('RGB').save(os.path.join(P,'ios/App/App/Assets.xcassets/AppIcon.appiconset/AppIcon-512@2x.png'))
# Écrans de lancement unis (fond noir + monogramme)
def splash(w,h):
    tile=Image.open(L+'/logo-tile.png').convert('RGBA'); im=Image.new('RGB',(w,h),BG); sz=int(min(w,h)*.46); t=tile.resize((sz,sz),Image.LANCZOS)
    ty=int(h*.5-sz*.62); im.paste(t,((w-sz)//2,ty),t); d=ImageDraw.Draw(im); f=ImageFont.truetype(F,max(14,int(min(w,h)*.045)))
    txt='Gérer votre budget en toute simplicité'; bb=d.textbbox((0,0),txt,font=f)
    d.text(((w-(bb[2]-bb[0]))/2,ty+sz+int(min(w,h)*.045)),txt,font=f,fill=(190,190,198)); return im
for r,dirs in [('ios/App/App/Assets.xcassets/Splash.imageset',[ 'splash-2732x2732.png','splash-2732x2732-1.png','splash-2732x2732-2.png'])]:
    for f in dirs: splash(2732,2732).save(os.path.join(P,r,f))
sizes={'mdpi':(320,480),'hdpi':(480,800),'xhdpi':(720,1280),'xxhdpi':(960,1600),'xxxhdpi':(1280,1920)}
for dpi,(w,h) in sizes.items():
    splash(w,h).save(os.path.join(res,f'drawable-port-{dpi}/splash.png')); splash(h,w).save(os.path.join(res,f'drawable-land-{dpi}/splash.png'))
splash(480,800).save(os.path.join(res,'drawable/splash.png'))
# icône de la PWA (cohérente)
for n in (180,192,512): mark(n).convert('RGB').save(os.path.join(P,f'build/assets/icons/icon-{n}.png'))
print('icônes générées')

# icône 'maskable' pour Android (zone sûre)
bgc=Image.new('RGBA',(512,512),(11,11,14,255)); fg=FG.resize((512,512),Image.LANCZOS); bgc.alpha_composite(fg); bgc.convert('RGB').save(os.path.join(P,'build/assets/icons/icon-maskable-512.png'))
print('maskable ok')
