# -*- coding: utf-8 -*-
"""Génère « Budg-Co-fonctionnalites.pdf » : toutes les fonctionnalités de l'application, par catégorie.
Pour mettre à jour le document : modifiez la liste FEATURES ci-dessous puis lancez  python3 build/make_features_pdf.py"""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, KeepTogether, PageBreak, Table, TableStyle
from reportlab.lib.styles import ParagraphStyle

F='/usr/share/fonts/truetype/liberation/'
pdfmetrics.registerFont(TTFont('S',F+'LiberationSans-Regular.ttf'));pdfmetrics.registerFont(TTFont('SB',F+'LiberationSans-Bold.ttf'))
ORANGE=colors.HexColor('#ff8a00');INK=colors.HexColor('#16161a');GREY=colors.HexColor('#5c5c66');SOFT=colors.HexColor('#fff4e3')
VERSION='MAJ 7 · décembre 2026'

FEATURES=[
('1. Démarrer avec Budg&Co',[
 ('Connexion / Inscription','Une seule page : vous saisissez votre adresse e-mail, puis votre mot de passe (œil pour l’afficher). Mot de passe oublié ? disponible.'),
 ('Création de compte','Prénom, e-mail, mot de passe de 8 caractères minimum, et acceptation des conditions (15 ans minimum). La case « recevoir les nouveautés » est décochée par défaut : vous seul décidez.'),
 ('Rester connecté','Une fois connecté, vous n’êtes plus déconnecté tant que vous ne touchez pas « Déconnexion » (en bas des Réglages).'),
 ('Départ de zéro','À chaque nouvelle connexion volontaire, l’application repart d’une page blanche, prête à être remplie.'),
 ('E-mail de bienvenue','Un message de bienvenue vous est présenté à la création du compte (aperçu pour l’instant, envoi réel à la mise en service).'),
 ('Questions de départ','Votre salaire, vos loyers et abonnements, puis une répartition de votre budget par catégorie, en quelques écrans simples.'),
 ('Pages légales','CGV, mentions légales et politique de protection des données sont accessibles depuis la page de connexion et les Réglages.'),
]),
('2. Le Budget',[
 ('Mes revenus','Le salaire du mois en grand en haut de l’écran. Touchez-le une fois pour le voir, une seconde fois pour le modifier.'),
 ('Mon budget prévisionnel','Ce que vous prévoyez pour chaque catégorie. « Ce que je peux dépenser ce mois-ci » : le total des budgets. « Ce que j’économise ce mois-ci » : ce qui reste de votre salaire.'),
 ('Déjà dépensé','Bascule en un toucher vers ce que vous avez réellement dépensé et ce qu’il vous reste.'),
 ('Anneau coloré et bulles','Un graphique en anneau avec une bulle par catégorie. Touchez une bulle pour ouvrir directement la catégorie.'),
 ('Explications simples','Chaque grande case a un « i » : un court texte en français simple explique d’où vient le chiffre.'),
 ('Mes catégories','Courses, Logement, Restaurants, Loisirs, Shopping, Abonnements, Transport… avec barre de progression, montant restant ou dépassé.'),
 ('Ajouter / supprimer une catégorie','« + Ajouter une catégorie » avec un choix d’icônes et une liste d’idées prêtes à l’emploi. Toute catégorie peut être retirée.'),
 ('Toutes mes dépenses par mois','Dans l’onglet Budget : la liste de toutes les dépenses d’un mois, avec flèches pour changer de mois.'),
 ('Bilan du mois','En bas du tableau : « Dépenses du mois de décembre : X € ». En cas de dépassement, un petit message indique de combien vous avez dépassé votre budget, pour progresser le mois suivant.'),
 ('Où part ton argent','Un second graphique original, en cercle, qui montre où part l’argent du mois.'),
 ('Mois précédent / suivant','Un sélecteur en haut (par exemple « 1 déc. → 31 déc. ») pour naviguer de mois en mois. Chaque mois a son propre budget.'),
]),
('3. Mes dépenses',[
 ('Liste des dépenses','Toutes les dépenses du mois, classées par jour, avec icône de catégorie et montant.'),
 ('Ajouter à la main','Le gros bouton + : montant, libellé, catégorie, date. Un montant s’affiche d’abord, on touche « Modifier » pour le changer.'),
 ('Modifier / supprimer','Touchez une dépense pour la corriger ou la supprimer.'),
 ('Opérations à classer','Si votre banque est connectée, les paiements détectés arrivent ici : vous choisissez la catégorie en un toucher.'),
]),
('4. Le scan de tickets et de documents',[
 ('Prendre une photo','Ticket de caisse, quittance de loyer, facture : vous photographiez, Budg&Co lit le magasin, le prix et la date.'),
 ('Ajout automatique','Dès que le prix est lu, la dépense est ajoutée toute seule dans la bonne catégorie (courses, vêtements, loyer…). Un bouton « Annuler » reste affiché quelques secondes.'),
 ('Tickets abîmés','Redressement de la photo, nettoyage du fond et plusieurs lectures successives : même un ticket froissé est lu. L’essentiel : le lieu d’achat et le prix.'),
 ('Lecture sur le téléphone','Sur Android, la lecture utilise le moteur du téléphone (Google ML Kit). Rien n’est envoyé sur Internet.'),
 ('Jamais bloqué','Si la lecture échoue, l’écran ne tourne jamais sans fin : après un délai, vous pouvez reprendre la photo ou saisir à la main.'),
 ('Doublons','Si la même dépense existe déjà, l’application le signale sans vous empêcher de continuer.'),
]),
('5. Les objectifs',[
 ('Créer un objectif','Un nom (par exemple « Voyage en Chine »), un montant et une date. Une carte colorée en dégradé est créée.'),
 ('Calcul automatique','« Dans X mois · mai 2027 » et « À mettre de côté : X € par mois » sont calculés pour vous.'),
 ('Suivi','Barre de progression : combien vous avez déjà épargné pour cet objectif.'),
]),
('6. Alertes et notifications',[
 ('Alerte de budget','Une notification vous prévient quand une catégorie atteint 80 % de son budget, puis quand elle le dépasse.'),
 ('Avertissement de salaire','Un message apparaît si la somme de vos budgets dépasse votre salaire, ou si aucune épargne n’est prévue.'),
 ('Activez les notifications','Dans Réglages : un interrupteur pour activer ou couper les notifications et le rappel quotidien de saisie (heure au choix).'),
]),
('7. La banque',[
 ('Connecter sa banque','Une question simple à l’inscription : « Souhaitez-vous connecter Budg&Co à votre application bancaire ? » Oui ou non, modifiable ensuite.'),
 ('Détection automatique','Les paiements détectés s’ajoutent comme dépenses, avec une catégorie devinée. Vous pouvez désactiver les notifications bancaires.'),
 ('État actuel','Fonction en démonstration : le branchement réel nécessite un partenaire bancaire agréé (voir le dossier technique).'),
]),
('8. Réglages et compte',[
 ('Compte','Votre prénom et votre e-mail. Déconnexion en bas de la page.'),
 ('Apparence','Automatique, Noir ou Blanc. Design verre dépoli inspiré d’iOS, bords arrondis, animations douces.'),
 ('Sécurité','Verrouillage par Face ID ou empreinte (application installée).'),
 ('Mes données','Copier une sauvegarde, restaurer une sauvegarde, tout effacer. Vos données restent sur votre téléphone.'),
 ('Informations légales','Conditions d’utilisation, confidentialité, conditions de vente et d’abonnement, mentions légales, marques de tiers.'),
 ('Newsletter','Sous « Nous contacter » : recevoir ou arrêter les e-mails de Budg&Co quand vous voulez. Les e-mails ne sont envoyés qu’aux personnes qui ont accepté.'),
 ('Nous contacter','contact.budgandco@gmail.com (touchez pour copier).'),
 ('Chatbot William','Un assistant qu’on active ou désactive avec un interrupteur. Il répond aux questions sur l’application (scan, budget, notifications, prix…) sans attendre un e-mail. Un bouton « W » apparaît à l’écran.'),
]),
('9. Budg&Co Plus : plans et abonnement',[
 ('Rubrique dans les Réglages','La rubrique s’appelle « Budg&Co Plus » : vous y voyez votre plan et ses avantages, et vous pouvez restaurer vos achats.'),
 ('Version actuelle','Pour l’instant, toutes les fonctionnalités sont ouvertes, comme avec le plan payant.'),
 ('Plan payant','19,99 € par an ou 2,49 € par mois. Sans publicité, toutes les fonctionnalités.'),
 ('Plan gratuit','Avec publicités, sans connexion bancaire, avec certaines fonctionnalités limitées. Prévu pour la mise en vente, activable en un mot.'),
 ('Essai de 7 jours','Prévu en version gratuite : 7 jours sans publicité, un e-mail et une notification le jour 6, sans rien forcer.'),
 ('Restaurer mes achats','Si vous avez déjà payé puis réinstallé l’application, ce bouton retrouve votre abonnement via votre compte App Store ou Google Play.'),
]),
('10. Confort d’utilisation',[
 ('Retour par geste','Un glissement depuis le bord gauche ou droit de l’écran (ou le bouton retour d’Android) revient en arrière ou ferme une fenêtre.'),
 ('Écran stable','La barre d’onglets reste fixe à l’ouverture et à la relance de l’application.'),
 ('Installation','Android : fichier APK. iPhone : lien dans Safari puis « Sur l’écran d’accueil ». Aperçu sur ordinateur possible.'),
 ('Compteur anonyme','Seul le nombre d’inscriptions est compté, sans aucune donnée personnelle.'),
]),
]

def build(out):
    W,H=A4
    def page(c,d):
        c.saveState();c.setFillColor(INK);c.rect(0,H-16*mm,W,16*mm,stroke=0,fill=1)
        c.setFont('SB',12);c.setFillColor(ORANGE);c.drawString(18*mm,H-10.5*mm,'Budg');c.setFillColor(colors.white);c.drawString(18*mm+c.stringWidth('Budg','SB',12),H-10.5*mm,'&');c.setFillColor(ORANGE);c.drawString(18*mm+c.stringWidth('Budg&','SB',12),H-10.5*mm,'Co')
        c.setFont('S',8.5);c.setFillColor(colors.HexColor('#c9c9d1'));c.drawRightString(W-18*mm,H-10.2*mm,'Toutes les fonctionnalités · '+VERSION)
        c.setFillColor(GREY);c.setFont('S',8.5);c.drawCentredString(W/2,10*mm,'Page %d'%d.page);c.restoreState()
    doc=BaseDocTemplate(out,pagesize=A4,leftMargin=18*mm,rightMargin=18*mm,topMargin=24*mm,bottomMargin=18*mm,title='Budg&Co · Toutes les fonctionnalités',author='Budg&Co')
    doc.addPageTemplates([PageTemplate(id='p',frames=[Frame(18*mm,18*mm,W-36*mm,H-42*mm,id='f',leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)],onPage=page)])
    sT=ParagraphStyle('t',fontName='SB',fontSize=26,leading=30,textColor=INK);sSub=ParagraphStyle('s',fontName='S',fontSize=12.5,leading=18,textColor=GREY)
    sH=ParagraphStyle('h',fontName='SB',fontSize=15,leading=19,textColor=ORANGE,spaceBefore=14,spaceAfter=6)
    sN=ParagraphStyle('n',fontName='SB',fontSize=10.5,leading=14,textColor=INK);sD=ParagraphStyle('d',fontName='S',fontSize=10,leading=14,textColor=colors.HexColor('#33333a'))
    st=[Spacer(1,6*mm),Paragraph('Budg&amp;Co, tout ce que fait l’application',sT),Spacer(1,3*mm),
        Paragraph('Gérer votre budget en toute simplicité. Voici, par thème et en mots simples, toutes les fonctionnalités de l’application depuis le début.',sSub),Spacer(1,5*mm)]
    n=sum(len(x[1]) for x in FEATURES)
    box=Table([[Paragraph('<b>%d fonctionnalités</b> réparties en %d thèmes. Budg&amp;Co est un budget mensuel simple : vous notez votre salaire, répartissez-le en catégories, photographiez vos tickets, et l’application vous prévient avant de dépasser.'%(n,len(FEATURES)),sD)]],colWidths=[W-36*mm])
    box.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),SOFT),('BOX',(0,0),(-1,-1),.6,ORANGE),('LEFTPADDING',(0,0),(-1,-1),12),('RIGHTPADDING',(0,0),(-1,-1),12),('TOPPADDING',(0,0),(-1,-1),10),('BOTTOMPADDING',(0,0),(-1,-1),10)]))
    st+=[box]
    for title,items in FEATURES:
        rows=[[Paragraph(a,sN),Paragraph(b.replace('&','&amp;').replace('&amp;amp;','&amp;'),sD)] for a,b in items]
        t=Table(rows,colWidths=[46*mm,W-36*mm-46*mm])
        t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LINEBELOW',(0,0),(-1,-1),.4,colors.HexColor('#e4e4ea')),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),6),('LEFTPADDING',(0,0),(-1,-1),0)]))
        st+=[KeepTogether([Paragraph(title.replace('&','&amp;'),sH),t])] if len(items)<6 else [Paragraph(title.replace('&','&amp;'),sH),t]
    doc.build(st)
if __name__=='__main__':
    out=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','Budg-Co-fonctionnalites.pdf');build(out);print(os.path.abspath(out))
