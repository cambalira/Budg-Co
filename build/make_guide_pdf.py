# -*- coding: utf-8 -*-
"""Génère « Budg-Co-fonctionnalites.pdf » : le guide illustré, très simple, pour quelqu'un qui ne connaît pas l'application.
Les images viennent de build/guide/*.png (captures de l'application). Pour les refaire : node /tmp/s28.js (voir DEPLOY dans les notes)
Lancer : python3 build/make_guide_pdf.py"""
import os
from PIL import Image, ImageDraw
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, KeepTogether, PageBreak, Table, TableStyle, Image as RImg
from reportlab.lib.styles import ParagraphStyle
from reportlab.graphics.barcode import qr
from reportlab.graphics.shapes import Drawing
from reportlab.graphics import renderPDF
LINK='https://cambalira.github.io/Budg-Co/'
def qrcode(url,size=34*mm):
    w=qr.QrCodeWidget(url);b=w.getBounds();d=Drawing(size,size,transform=[size/(b[2]-b[0]),0,0,size/(b[3]-b[1]),0,0]);d.add(w);return d

HERE=os.path.dirname(os.path.abspath(__file__));G=os.path.join(HERE,'guide');OUT=os.path.join(os.path.dirname(HERE),'Budg-Co-fonctionnalites.pdf')
F='/usr/share/fonts/truetype/liberation/'
pdfmetrics.registerFont(TTFont('S',F+'LiberationSans-Regular.ttf'));pdfmetrics.registerFont(TTFont('SB',F+'LiberationSans-Bold.ttf'))
pdfmetrics.registerFontFamily('S',normal='S',bold='SB',italic='S',boldItalic='SB')
GOLD=colors.HexColor('#ffb300');ORANGE=colors.HexColor('#ff8a00');INK=colors.HexColor('#16161a');GREY=colors.HexColor('#5c5c66');SOFT=colors.HexColor('#fff4e3')
VERSION='MAJ 28 · décembre 2026'

def phone(name,w=620):
    """image de l'application dans un cadre de téléphone arrondi"""
    src=Image.open(os.path.join(G,name)).convert('RGB');r=src.width/w;src=src.resize((w,int(src.height/r)))
    pad=10;im=Image.new('RGB',(w+2*pad,src.height+2*pad),(255,255,255));d=ImageDraw.Draw(im)
    d.rounded_rectangle([0,0,im.width-1,im.height-1],radius=64,fill=(22,22,26))
    m=Image.new('L',src.size,0);ImageDraw.Draw(m).rounded_rectangle([0,0,src.width-1,src.height-1],radius=54,fill=255)
    im.paste(src,(pad,pad),m)
    mm_=Image.new('L',im.size,0);ImageDraw.Draw(mm_).rounded_rectangle([0,0,im.width-1,im.height-1],radius=64,fill=255)
    out=Image.new('RGB',im.size,(255,255,255));out.paste(im,(0,0),mm_)
    p=os.path.join(G,'f_'+name.replace('.png','.jpg'));out.save(p,quality=84);return p,im.width/im.height

S=lambda n,**k:ParagraphStyle(n,fontName=k.pop('font','S'),**k)
H1=S('h1',fontSize=26,leading=30,textColor=INK,font='SB',spaceAfter=6)
H2=S('h2',fontSize=17,leading=21,textColor=INK,font='SB',spaceBefore=4,spaceAfter=4)
KICK=S('k',fontSize=10,leading=12,textColor=ORANGE,font='SB')
P=S('p',fontSize=11.5,leading=16.5,textColor=INK,spaceAfter=5)
PS=S('ps',fontSize=10,leading=14,textColor=GREY)
BUL=S('b',fontSize=11.5,leading=16.5,textColor=INK,leftIndent=14,bulletIndent=2,spaceAfter=3)
BIG=S('big',fontSize=40,leading=44,textColor=INK,font='SB')
SUB=S('sub',fontSize=15,leading=21,textColor=GREY)
CELL=S('c',fontSize=10.5,leading=14,textColor=INK)
CELLB=S('cb',fontSize=10.5,leading=14,textColor=INK,font='SB')

def feature(num,title,lead,points,img,tip=None):
    ip,ar=phone(img);iw=50*mm;ih=iw/ar
    txt=[Paragraph('ÉTAPE '+str(num) if isinstance(num,int) else num,KICK),Paragraph(title,H2),Paragraph(lead,P)]
    txt+=[Paragraph(x,BUL,bulletText='•') for x in points]
    if tip:txt+=[Spacer(1,4),Paragraph('<b>Astuce :</b> '+tip,PS)]
    t=Table([[RImg(ip,iw,ih),txt]],colWidths=[iw+8*mm,None])
    t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),0),('TOPPADDING',(0,0),(-1,-1),0)]))
    return KeepTogether([t,Spacer(1,12)])

def box(rows,widths):
    t=Table(rows,colWidths=widths)
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),SOFT),('LINEBELOW',(0,0),(-1,-1),.4,colors.HexColor('#e6e1d8')),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7),('LEFTPADDING',(0,0),(-1,-1),8)]))
    return t

def build(out=OUT):
    W,H=A4
    def page(c,d):
        c.saveState();c.setFillColor(GOLD);c.rect(0,H-10*mm,W,10*mm,fill=1,stroke=0)
        c.setFont('SB',9);c.setFillColor(INK);c.drawString(18*mm,H-6.5*mm,'Budg&Co');c.setFont('S',9);c.drawRightString(W-18*mm,H-6.5*mm,'Guide simple · '+VERSION)
        c.setFillColor(GREY);c.drawCentredString(W/2,9*mm,'Page %d'%d.page);c.restoreState()
    doc=BaseDocTemplate(out,pagesize=A4,title='Budg&Co · le guide simple',author='Budg&Co')
    doc.addPageTemplates([PageTemplate(id='p',frames=[Frame(18*mm,16*mm,W-36*mm,H-36*mm,id='f',leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)],onPage=page)])
    st=[]
    # ---- couverture
    ip,ar=phone('g1-budget.png');iw=62*mm
    st+=[Spacer(1,18*mm),Paragraph('Budg&amp;Co',BIG),Paragraph('Votre budget, enfin simple.',S('t',fontSize=22,leading=28,textColor=ORANGE,font='SB')),Spacer(1,6),
         Paragraph('Le guide pour bien démarrer, expliqué simplement. Pas besoin d’être bon en maths : l’application fait les calculs pour vous.',SUB),Spacer(1,14*mm)]
    t=Table([[RImg(ip,iw,iw/ar),[Paragraph('En 3 lignes',KICK),Paragraph('Vous dites combien vous gagnez.',H2),Paragraph('Vous notez ce que vous dépensez (une photo de ticket suffit).',H2),Paragraph('Budg&amp;Co vous montre ce qu’il vous reste, jour après jour.',H2),Spacer(1,10),Paragraph('Fini les mauvaises surprises en fin de mois.',P)]]],colWidths=[iw+12*mm,None])
    t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LEFTPADDING',(0,0),(-1,-1),0)]));st+=[t,PageBreak()]
    # ---- à quoi ça sert
    st+=[Paragraph('À quoi sert Budg&amp;Co ?',H1),
     Paragraph('Budg&amp;Co est un petit carnet de budget dans votre téléphone. Il répond à une seule question : <b>« Combien puis-je encore dépenser ? »</b>',P),Spacer(1,6),
     Paragraph('Comment il change votre quotidien',H2)]
    for b in ['<b>Vous savez où vous en êtes</b>, sans calcul : le chiffre « Il me reste » est toujours à jour.',
              '<b>Vous gardez le contrôle</b> : une catégorie devient rouge quand le budget est atteint, avant qu’il ne soit trop tard.',
              '<b>Vous ne perdez plus vos tickets</b> : une photo, et la dépense est classée toute seule.',
              '<b>Vous mettez de l’argent de côté</b> sans y penser : les objectifs vous disent combien épargner par mois.',
              '<b>Vous avez un bilan clair</b> chaque fin de mois, à garder en PDF.',
              '<b>Vos données restent chez vous</b> : elles sont enregistrées sur votre téléphone.']:
        st.append(Paragraph(b,BUL,bulletText='•'))
    st+=[Spacer(1,10),Paragraph('Comment ça marche, en 3 gestes',H2)]
    rows=[[Paragraph('1',S('n',fontSize=22,textColor=ORANGE,font='SB')),Paragraph('<b>Je donne mon salaire</b> et je répartis mon argent par catégorie (logement, courses, sorties…). On le fait une fois, puis on retrouve les mêmes chiffres chaque mois.',CELL)],
          [Paragraph('2',S('n2',fontSize=22,textColor=ORANGE,font='SB')),Paragraph('<b>Je note mes dépenses.</b> Avec le gros bouton « + » : photo du ticket, ou saisie à la main en quelques secondes.',CELL)],
          [Paragraph('3',S('n3',fontSize=22,textColor=ORANGE,font='SB')),Paragraph('<b>Je regarde ce qu’il me reste.</b> L’écran Budget me dit tout : combien je peux encore dépenser, et combien je peux mettre de côté.',CELL)]]
    t=Table(rows,colWidths=[14*mm,None]);t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LINEBELOW',(0,0),(-1,-2),.4,colors.HexColor('#e6e1d8')),('TOPPADDING',(0,0),(-1,-1),9),('BOTTOMPADDING',(0,0),(-1,-1),9)]));st+=[t,PageBreak()]
    # ---- les écrans
    st+=[Paragraph('Visite guidée de l’application',H1),Paragraph('Voici chaque écran, avec une phrase pour comprendre à quoi il sert.',P),Spacer(1,6)]
    st.append(feature(1,'Budget : mon tableau de bord','C’est l’écran d’accueil. Tout ce qu’il faut savoir en un coup d’œil.',
        ['<b>Mes revenus</b> : votre salaire du mois. Touchez-le pour le modifier.','<b>Il me reste</b> : ce que vous pouvez encore mettre de côté.','<b>À dépenser avant la fin du mois</b> : la somme qu’il vous reste, avec le montant à ne pas dépasser <i>par jour</i>.','<b>Ma semaine</b> : vos 7 derniers jours en petites barres. Le jour le plus cher apparaît en doré.'],
        'g1-budget.png','le bouton « Mon budget prévisionnel / Déjà dépensé » change la vue : ce que vous avez prévu, ou ce que vous avez vraiment dépensé.'))
    st.append(feature(2,'Mes catégories','Chaque catégorie est une petite carte avec son budget.',
        ['La barre se remplit à mesure que vous dépensez.','Elle devient <b>rouge</b> quand le budget est dépassé. À 0 € restant, le chiffre passe aussi en rouge.','<b>Touchez</b> une carte pour changer son montant, <b>maintenez appuyé</b> pour la supprimer.','Le bouton « + Ajouter une catégorie » crée la vôtre.'],
        'g2-categories.png'))
    st.append(feature(3,'Où part mon argent ?','Un dessin pour comprendre en 3 secondes où va votre salaire.',
        ['Au centre : votre salaire.','Autour : une bulle par catégorie, avec son montant.','Touchez une bulle pour voir la part de chaque euro.','Sous le dessin, la liste du plus cher au moins cher.'],
        'g3-argent.png'))
    st.append(feature(4,'Mes dépenses','La liste de tout ce que vous avez payé, classée jour par jour.',
        ['Chaque ligne : l’icône de la catégorie, le nom et le prix.','<b>Touchez</b> une dépense pour la corriger.','<b>Maintenez appuyé</b> longtemps sur une dépense pour la supprimer.','Le bouton « Télécharger le PDF » enregistre le mois dans les fichiers de votre téléphone.'],
        'g4-depenses.png'))
    st.append(feature(5,'Ajouter une dépense','Le gros bouton jaune « + » est toujours à portée de pouce.',
        ['<b>Photographier</b> : ticket, facture ou quittance de loyer. L’application lit le prix et classe la dépense.','<b>Choisir une photo</b> déjà dans votre galerie.','<b>Saisir à la main</b> : un montant, un nom, une catégorie, c’est tout.'],
        'g5-ajouter.png','si la photo est floue, l’application vous laisse corriger : vous n’êtes jamais bloqué.'))
    st.append(feature(6,'Toutes mes dépenses par mois','Retrouvez n’importe quel mois, en liste ou en calendrier.',
        ['Les flèches ‹ › changent de mois.','« Liste » : toutes les dépenses du mois.','« Calendrier » : la semaine avec le montant de chaque jour. Plus le jour est doré, plus vous avez dépensé.','En bas : <b>« Il vous reste X €</b> sur votre budget » si vous êtes dans les clous.'],
        'g6-mois.png'))
    st.append(feature(7,'Objectifs','Pour ce qui compte vraiment : un voyage, un fonds d’urgence…',
        ['Donnez un nom, un montant et une date.','Budg&amp;Co calcule <b>combien mettre de côté chaque mois</b>.','Une barre montre où vous en êtes.'],
        'g7-objectifs.png'))
    st.append(feature(8,'William, l’assistant','Une question sur l’application ou sur l’argent ? William répond en mots simples.',
        ['Des questions toutes prêtes : « Comment scanner un ticket ? », « Comment ça marche ? »…','Il explique aussi tous les paramètres et donne des repères sur l’épargne.','Pour une situation personnelle, il vous conseille de voir un spécialiste : il ne remplace pas un conseiller financier.'],
        'g9-william.png'))
    st.append(feature(9,'Profil et résumés du mois','Votre espace personnel.',
        ['<b>Mon abonnement</b> : le plan gratuit ou le plan payant.','<b>Résumé du mois dernier</b> : le bilan de fin de mois, à lire dans l’application.','<b>Mes résumés</b> : un dossier avec tous vos mois. Touchez-en un pour le lire, ou « Tout télécharger en PDF ».','<b>Connexion bancaire</b>, <b>Paramètres</b> (notifications, Face ID, apparence) et <b>Déconnexion</b>.'],
        'g8-profil.png'))
    st.append(feature(10,'Mes résumés : le dossier de tous mes mois','Chaque mois est rangé automatiquement, comme dans un classeur.',
        ['Vous voyez le total dépensé et si le budget est respecté (vert) ou dépassé (rouge).','Vous pouvez télécharger <b>un mois</b> ou <b>tous les mois d’un coup</b> en PDF.','Le PDF se range dans les fichiers de votre téléphone, prêt à envoyer par mail.'],
        'g10-resumes.png'))
    st.append(PageBreak())
    # ---- essayer l'application
    st+=[Paragraph('Essayer l’application',H1),Paragraph('Deux façons simples, une pour chaque téléphone. Rien à payer.',P)]
    st+=[Paragraph('Sur iPhone : avec un lien',H2),Paragraph('Apple ne permet pas d’installer un fichier comme sur Android. On utilise donc un <b>lien</b> : l’application s’ouvre comme une vraie application, avec son icône sur l’écran d’accueil.',P)]
    t=Table([[[Paragraph('1.  Envoyez ce lien à la personne (SMS, WhatsApp, mail) :',CELL),Paragraph('<b>%s</b>'%LINK,CELLB),Spacer(1,4),
        Paragraph('2.  Elle l’ouvre <b>dans Safari</b> (pas dans Chrome).',CELL),Paragraph('3.  Elle touche le carré avec la flèche (<b>Partager</b>), en bas de l’écran.',CELL),
        Paragraph('4.  Elle touche <b>« Sur l’écran d’accueil »</b>, puis <b>« Ajouter »</b>.',CELL),Paragraph('5.  Elle ouvre Budg&amp;Co depuis son écran d’accueil : c’est prêt.',CELL)],qrcode(LINK)]],colWidths=[None,40*mm])
    t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'MIDDLE'),('BACKGROUND',(0,0),(-1,-1),SOFT),('LEFTPADDING',(0,0),(-1,-1),10),('TOPPADDING',(0,0),(-1,-1),10),('BOTTOMPADDING',(0,0),(-1,-1),10)]));st+=[t,Spacer(1,4)]
    st+=[Paragraph('Le carré à droite est un QR code : la personne le scanne avec l’appareil photo de son iPhone et arrive sur le lien.',PS),
         Paragraph('<b>À savoir :</b> sur iPhone, cette version n’a pas Face ID ni les rappels programmés. Le budget, le scan des tickets, les objectifs et les PDF fonctionnent. Le lien se met à jour tout seul : rien à réinstaller.',PS),Spacer(1,10)]
    st+=[Paragraph('Sur Android : avec le fichier de l’application (APK)',H2),
         Paragraph('<b>Pour vous (une fois) :</b> récupérer le fichier.',P)]
    for b in ['Ouvrez <b>github.com/cambalira/Budg-Co</b> et connectez-vous.','Touchez l’onglet <b>Actions</b>, puis <b>« APK Android »</b>, puis la <b>dernière ligne verte</b>.','Tout en bas de la page, touchez <b>« budgco-apk »</b> : un fichier ZIP se télécharge. Dedans se trouve <b>app-debug.apk</b>.','Envoyez ce fichier à la personne (WhatsApp, mail, Google Drive…).']:
        st.append(Paragraph(b,BUL,bulletText='•'))
    st+=[Spacer(1,4),Paragraph('<b>Pour la personne qui teste :</b>',P)]
    for b in ['Elle touche le fichier <b>app-debug.apk</b> reçu.','Android demande l’autorisation : elle touche <b>« Paramètres »</b> et active <b>« Autoriser depuis cette source »</b>.','Elle revient en arrière et touche <b>« Installer »</b>, puis <b>« Ouvrir »</b>.']:
        st.append(Paragraph(b,BUL,bulletText='•'))
    st+=[Spacer(1,2),Paragraph('<b>Aussi possible :</b> le lien de l’iPhone marche sur Android (Chrome, menu « trois points », « Installer l’application »). L’APK donne la version complète : Face ID, rappels et lecture des tickets sur le téléphone.',PS),Spacer(1,4),
         Paragraph('Message prêt à copier',H2),
         Paragraph('« Bonjour ! Je te fais essayer mon application de budget, Budg&amp;Co. <b>iPhone</b> : ouvre %s dans Safari, touche Partager puis « Sur l’écran d’accueil ». <b>Android</b> : je t’envoie un fichier à installer. Dis-moi ce que tu en penses ! »'%LINK,S('q',fontSize=11,leading=16,textColor=INK,leftIndent=10,borderPadding=6,backColor=SOFT)),PageBreak()]
    # ---- plans
    st+=[Paragraph('Gratuit ou payant ?',H1),Paragraph('Budg&amp;Co s’utilise <b>gratuitement</b> : budget, dépenses, objectifs, scan des tickets et William. Vous testez <b>7 jours avec tout ouvert et sans publicité</b>. Ensuite, vous choisissez.',P),Spacer(1,8)]
    st.append(box([[Paragraph('',CELLB),Paragraph('Gratuit',CELLB),Paragraph('Payant',CELLB)],
        [Paragraph('Budget, dépenses, objectifs, scan, William',CELL),Paragraph('Oui',CELL),Paragraph('Oui',CELL)],
        [Paragraph('Publicités',CELL),Paragraph('Oui',CELL),Paragraph('<b>Aucune</b>',CELL)],
        [Paragraph('1. Connexion à votre banque (les paiements arrivent tout seuls)',CELL),Paragraph('—',CELL),Paragraph('<b>Oui</b>',CELL)],
        [Paragraph('2. Lecture des tickets par IA (plus précise)',CELL),Paragraph('—',CELL),Paragraph('<b>Oui</b>',CELL)],
        [Paragraph('3. « Ma semaine » en détail (sinon floutée)',CELL),Paragraph('—',CELL),Paragraph('<b>Oui</b>',CELL)],
        [Paragraph('4. Résumés du mois, dossier « Mes résumés » et PDF',CELL),Paragraph('—',CELL),Paragraph('<b>Oui</b>',CELL)]],[100*mm,32*mm,None]))
    st+=[Spacer(1,8),Paragraph('<b>Plan payant : 19,99 € par an</b> ou 2,49 € par mois, résiliable à tout moment depuis l’App Store ou Google Play.',P),
         Paragraph('<b>Vous avez déjà payé ?</b> Si vous avez changé de téléphone ou réinstallé l’application, touchez « Restaurer mes achats » : vous retrouvez votre abonnement, sans payer une deuxième fois.',P),Spacer(1,14)]
    st+=[Paragraph('Vos données et votre vie privée',H2),
         Paragraph('Vos dépenses restent <b>sur votre téléphone</b>. Vous pouvez copier une sauvegarde (Paramètres › Mes données) et la restaurer si vous changez d’appareil. Vous restez connecté jusqu’à ce que vous touchiez « Déconnexion ».',P),
         Paragraph('Budg&amp;Co donne des repères simples, mais ne remplace pas un conseiller financier.',PS),Spacer(1,14),
         Paragraph('Une question ?',H2),Paragraph('Écrivez-nous : <b>contact.budgandco@gmail.com</b>, ou demandez à William dans l’application.',P)]
    doc.build(st)

if __name__=='__main__':build();print('OK',OUT)
