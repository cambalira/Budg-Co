# -*- coding: utf-8 -*-
"""Génère « Budg-Co-fonctionnalites-detail.pdf » : toutes les fonctionnalités de l'application, par catégorie.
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
VERSION='MAJ 28 · décembre 2026'

FEATURES=[
('1. Démarrer avec Budg&Co',[
 ('Connexion / Inscription','Une seule page : vous saisissez votre adresse e-mail, puis votre mot de passe (œil pour l’afficher). Mot de passe oublié ? disponible.'),
 ('Création de compte','Prénom, e-mail, mot de passe solide (voir ci-dessous), et acceptation des conditions (15 ans minimum). La case « recevoir les nouveautés » est décochée par défaut : vous seul décidez.'),
 ('Mot de passe solide','Pour votre sécurité, le mot de passe doit avoir 8 caractères minimum, une majuscule, une minuscule, un chiffre et un caractère spécial. Les cinq conditions se cochent en vert au fur et à mesure de la saisie.'),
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
 ('Anneau coloré et bulles','Un graphique en anneau avec une bulle par catégorie. Touchez une bulle pour voir son montant et sa part du budget.'),
 ('Explications simples','Chaque grande case a un « i » : un court texte en français simple explique d’où vient le chiffre.'),
 ('Mes catégories','Courses, Logement, Restaurants, Loisirs, Shopping, Abonnements, Transport… avec barre de progression, montant restant ou dépassé.'),
 ('Ajouter / modifier / supprimer','« + Ajouter une catégorie » avec un choix d’icônes et des idées prêtes à l’emploi. Touchez une catégorie pour changer son montant directement. Pour la supprimer, maintenez-la appuyée : « Supprimer cette catégorie ? Oui / Non ».'),
 ('Toutes mes dépenses par mois','Dans l’onglet Budget : la liste de toutes les dépenses d’un mois, avec flèches pour changer de mois.'),
 ('Bilan du mois','En bas du tableau : « Dépenses du mois de décembre : X € ». En cas de dépassement, un petit message indique de combien vous avez dépassé votre budget, pour progresser le mois suivant. Un bouton permet de télécharger le fichier du mois.'),
 ('Où part ton argent ?','Un graphique en cercle. Un toucher sur une icône affiche le prix, sans possibilité de modifier. En dessous, une explication très simple (compréhensible dès 15 ans) et le détail : pour chaque catégorie, le pourcentage du salaire et « sur 100 € gagnés, X € vont ici ».'),
 ('Choisir la période','Touchez la barre du haut (par exemple « 1 déc. → 31 déc. ») : le mois entier, cette semaine, la semaine dernière, les semaines du mois (S1, S2…) ou deux dates au choix. Les flèches avancent d’un mois ou d’une semaine. Sur une semaine, les budgets sont calculés au prorata des jours.'),
]),
('3. Mes dépenses',[
 ('Liste des dépenses','Toutes les dépenses du mois, classées par jour, avec icône de catégorie et montant.'),
 ('Ajouter à la main','Le gros bouton + : montant, libellé, catégorie, date. Un montant s’affiche d’abord, on touche « Modifier » pour le changer.'),
 ('Modifier / supprimer','Touchez une dépense pour la corriger ou la supprimer.'),
 ('Mes dépenses du mois','Une carte dans l’onglet Mes dépenses : « Mes dépenses du mois de décembre : X € », avec le détail et le fichier du mois à télécharger (Excel).'),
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
 ('Calcul automatique','« Dans 5 mois · 15 juin 2027 » (l’échéance complète) et « À mettre de côté : X € par mois » sont calculés pour vous.'),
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
('8. Profil et paramètres',[
 ('Cercle jaune en haut à gauche','Vos initiales (prénom et nom, par exemple TP) dans un cercle jaune : un toucher ouvre votre Profil, depuis n’importe quel écran.'),
 ('Onglet Profil','Le quatrième onglet, après Objectifs, regroupe tout ce qui vous concerne.'),
 ('Mon abonnement','Budg&Co Plus : « Vous utilisez le plan payant de Budg&Co ». Ou Budg&Co : « Vous utilisez le plan gratuit de Budg&Co ».'),
 ('Mes dépenses du mois','« Dépenses du mois de décembre », plus le résumé du mois dernier et son fichier.'),
 ('Connexion bancaire','Connecter ou déconnecter la banque, et les notifications à chaque débit.'),
 ('Assistant William','Un interrupteur pour l’activer ou le couper. Il ne dérange jamais : pas de bouton flottant par défaut, on le trouve dans le Profil et via « Une question ? Demandez à William » dans le Budget. Un petit bouton « W » est possible en option (désactivé au départ, il se cache quand on défile).'),
 ('Mes informations personnelles','Prénom, nom, adresse mail, date de création du compte, date d’acceptation des conditions, choix des e-mails, plan, revenus du mois, banque. Prénom et nom sont modifiables.'),
 ('Paramètres','Notifications et alertes, rappel quotidien, verrouillage Face ID, lecture IA, ajout automatique des photos, apparence (Auto / Noir / Clair), sauvegarde et restauration, tout effacer, informations légales, Newsletter, contact et déconnexion.'),
 ('Newsletter','Dans Paramètres, sous « Nous contacter » : recevoir ou arrêter les e-mails de Budg&Co quand vous voulez. Les e-mails ne sont envoyés qu’aux personnes qui ont accepté.'),
]),
('9. Budg&Co Plus : plans et abonnement',[
 ('Rubrique dans le Profil','La rubrique s’appelle « Budg&Co Plus » : vous y voyez votre plan et ses avantages, et vous pouvez restaurer vos achats.'),
 ('Version actuelle','Pour l’instant, toutes les fonctionnalités sont ouvertes, comme avec le plan payant.'),
 ('Plan payant','19,99 € par an ou 2,49 € par mois. Sans publicité, toutes les fonctionnalités (liste complète plus bas).'),
 ('Message de remerciement','À chaque passage au plan payant, un écran de remerciement chaleureux s’affiche. Il est aussi rappelé dans Budg&Co Plus.'),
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

('11. Résumé de fin de mois et accompagnement (Budg&Co Plus)',[
 ('Résumé du mois','Le 1er du mois, un résumé du mois écoulé : total dépensé, budgets respectés sur le total, écart par catégorie. Une notification prévient qu’il est prêt.'),
 ('Fichier automatique','Un fichier Excel (CSV) est créé tout seul pour chaque mois : dépenses détaillées, total, budget prévu et écart par catégorie.'),
 ('E-mail de fin de mois','Si la personne a accepté les e-mails, le résumé lui est aussi envoyé par e-mail pour vérifier qu’elle a respecté ses engagements (modèle prêt, envoi réel à la mise en service).'),
 ('Réfléchir avec William','En cas de dépassement, William pose des questions et la personne trouve elle-même sa solution (voir « Pourquoi et comment »).'),
 ('Mon engagement','La personne note elle-même une action pour le mois suivant ; elle la retrouve dans le Budget et dans le résumé suivant.'),
]),
('12. Deux fonctions pour donner envie du plan payant',[
 ('Prévision de fin de mois','Dans le Budget : « À ce rythme, vous finirez le mois à X € ». Dit si le budget sera dépassé et combien dépenser par jour pour le tenir. Avec le plan gratuit, la carte est visible mais floutée.'),
 ('Mon évolution sur 6 mois','Une rangée discrète dans le Budget (« À ouvrir quand vous voulez voir si vous progressez ») : 6 petites barres prévu / dépensé et « Votre mois le plus économe ». Avec le plan gratuit, la rangée porte un cadenas.'),
]),
('13. Abonnements et icônes',[
 ('Liste d’applications','Plus de 40 abonnements classés par thème : Vidéo (Netflix, Prime Video, Disney+, Canal+, Apple TV, YouTube, Max, Paramount+, Crunchyroll, DAZN, Ligue 1+, beIN SPORTS, Twitch, Arte), Musique et livres (Spotify, Apple Music, Deezer, YouTube Music, Amazon Music, Audible, Kindle Unlimited, Le Monde), Jeux (Xbox Game Pass, PlayStation Plus, Nintendo Switch Online), Cloud et IA (ChatGPT, Claude, iCloud+, Google One, Microsoft 365, Adobe, Dropbox, Canva, NordVPN), Téléphone et internet (Free, Orange, SFR, Bouygues, Sosh, RED), Sport, transport et quotidien (Salle de sport, Basic-Fit, Navigo, Uber One, Deliveroo, Strava, Duolingo, Cdiscount, Fnac+, Amazon Prime).'),
 ('Recherche et total','Une barre de recherche, et le total se calcule tout seul quand on coche des applications (prix indicatifs).'),
 ('Netflix, Spotify, Disney+, Prime Video, Apple TV, Canal+, YouTube','Icônes redessinées en vectoriel : nettes sur tous les écrans, même forme arrondie, léger reflet de verre. Sans défaut de découpe ni de fond.'),
]),
]

NEW28=['Budget du mois : la phrase en vert devient « Il vous reste X € sur votre budget »','« À dépenser avant la fin du mois » et les cartes du mode « Déjà dépensé » passent le 0 € en rouge quand le budget est atteint','Mode « Mon budget prévisionnel » : la barre de chaque catégorie se remplit avec vos dépenses (« budget atteint », rouge si dépassé)','Budg&Co Plus : phrase « Vous avez déjà payé ? » réécrite en mots simples','Mes dépenses : maintenir appuyé sur une dépense pour la supprimer (avec confirmation)','Le fichier du mois et le résumé du mois dernier se téléchargent maintenant en PDF, à ranger dans les fichiers du téléphone','Nouveau dossier « Mes résumés » : tous les bilans et dépenses mois par mois, lisibles dans l’application, téléchargeables en un seul PDF','Plan gratuit : 4 options payantes (connexion bancaire, lecture par IA, « Ma semaine » en détail, résumés et PDF) ; le reste devient gratuit (évolution sur 6 mois, dépenses par mois)','Guide illustré très simple (Budg-Co-fonctionnalites.pdf) avec images de l’application']
NEW27=['Calendrier en bande de la semaine : jours L à D avec le montant de chaque jour, flèches pour changer de semaine, liste des dépenses du jour choisi, bouton Aujourd’hui','Carte « Ma semaine » : retour à sa couleur d’origine','Icône « Mes dépenses » de la barre du bas en bleu']
NEW26=['Carte « Ma semaine » en bleu','Calendrier et liste réunis : « Toutes mes dépenses par mois » propose un interrupteur Liste / Calendrier (plus de doublon)','Explication de « Mes catégories » simplifiée (sans le mot « carte »)','5 propositions de design pour le calendrier (dossier maquettes)']
NEW25=['« Ma semaine » placée juste sous « À dépenser avant la fin du mois »','Nouveau calendrier du mois : chaque jour avec son montant (plus c’est doré, plus on a dépensé), détail au toucher, mois précédent et suivant','« Mes enveloppes » redevient « Mes catégories », avec une explication cohérente','« Déconnexion » placée juste sous « Paramètres » (dans Profil)','William : question prête « Quel est le prix de l’abonnement payant ? », réponses sur l’épargne, le crédit et les placements (avec rappel de voir un spécialiste en cas de question poussée), explication simple de l’application et de tous les paramètres']
NEW24=['Barre du bas harmonisée : sans fond, icônes de couleur, onglet actif en pleine couleur avec un petit trait doré','Nouvelle carte « Ma semaine » : total des 7 derniers jours, une barre par jour, aujourd’hui en doré, plus grosse dépense']
NEW23=['Sélecteur « Mon budget prévisionnel / Déjà dépensé » en forme oblongue (pilule) : le fond ne dépasse plus','« Mon évolution sur 6 mois » : nouveau texte « Mes 6 derniers mois en un coup d’œil »','Carte « Mon rythme du mois » retirée (doublon avec « À dépenser avant la fin du mois »), 5 idées de remplacement proposées','5 propositions de formes pour la barre du bas (dossier maquettes)']
NEW22=['Design B « Les enveloppes » : une carte de verre par catégorie (budget prévu, ou ce qu’il reste à dépenser)','Gros chiffre « Il me reste » en haut de l’écran Budget','Enveloppe rouge quand le budget est atteint ou dépassé','Toucher une enveloppe pour changer le montant, maintenir pour la supprimer','Nouveau : « À dépenser avant la fin du mois » (ex. 377 €, soit environ 17 € par jour pendant 22 jours)']
NEW21=['Écran Budget simplifié : « Je dépense » − « Il me reste » = clair dès la première visite (plus de carrés)','Nom des catégories écrit en petit sous chaque bulle de « Où part ton argent »','Sélecteur « Mon budget prévisionnel / Déjà dépensé » redimensionné : ne dépasse plus','Profil : icône en cercle','5 maquettes de design proposées (dossier maquettes)']
NEW20=['Nouveau design verre (glassmorphism) : fond aurore, icônes de couleur aux formes différentes (rond, carré, losange, goutte)','Barre du bas : € pour Budget, carte bancaire pour Mes dépenses, cible avec flèche pour Objectifs','Le cercle de marge est remplacé par une mosaïque de 20 carrés (1 carré = 5 % du salaire) : plus simple à comprendre','La barre verte et rouge est remplacée par une jauge de capsules dorées','Où part ton argent : le prix est écrit dans chaque bulle et change dès que vous modifiez un montant','Liste des prix gardée et utile : % du salaire par ligne, un toucher pour modifier le montant','Exemple « Voyage en Chine » à 2000 €, texte « Ouvrir pour voir votre progression », barre du bas qui ne saute plus à l’ouverture']
NEW19=['Prêt pour un serveur en ligne (Supabase) : comptes et budgets enregistrés en ligne, retrouvés après une désinstallation ou sur un autre téléphone','Vrais e-mails de réinitialisation du mot de passe, lien de nouveau mot de passe, « J’ai oublié mon e-mail »','Guide d’installation en 4 étapes et fichier de création des tables (dossier « serveur »)']
NEW18=['« Base de données inscription Budg&Co » : chaque inscription et chaque connexion est enregistrée, et le budget d’un compte est retrouvé quand on se déconnecte puis se reconnecte','À l’ouverture : page « S’identifier » si on n’est pas connecté ; sinon on arrive directement sur le budget prévisionnel','Dans les montants, le curseur clignote après le dernier chiffre (790|)','Ligne « Mon évolution sur 6 mois » : « À ouvrir pour voir votre progression » ; noms de mois complets sous le graphique (juil., août…)']
NEW17=['Page de connexion refaite avec deux icônes : « S’inscrire à Budg&Co » et « S’identifier »','Inscription : e-mail, mot de passe (règles affichées), 2e saisie du mot de passe, case pour recevoir les offres par e-mail, puis étape « prénom, nom et conditions »','Connexion : e-mail (bouton « Modifier »), mot de passe, « Suivant »','Obtenir de l’aide : réinitialiser le mot de passe par e-mail, ou retrouver son adresse e-mail avec le prénom, le nom et l’e-mail de création du compte']
NEW16=['Connexion en un seul écran : adresse mail + mot de passe (si le compte n’existe pas sur l’appareil, l’app propose de le créer)','À la création du budget, les icônes du haut sont plus grandes et cliquables : on touche une icône pour corriger un montant, puis on revient là où on était','Guillemets toujours collés au mot (« Logement ») partout dans l’app','Explication du graphique : « Le cercle du milieu : votre salaire. Les autres cercles : où va votre argent. »']
NEW15=['Logos et prix mis à jour pour RED by SFR, Fitness Park (remplace « Salle de sport »), Navigo, Uber One, Deliveroo Plus, Strava, Super Duolingo, Cdiscount à volonté, Fnac+ et Amazon Prime']
NEW14=['Logos de Bouygues Telecom et Sosh ; Sosh à 24,99 €']
NEW13=['Logos et prix mis à jour pour Free (19,99 €), Orange (29,99 €), SFR (27,99 €) et Bouygues Telecom (24,99 €)']
NEW12=['Vrais logos pour 27 abonnements (Disney+, Canal+, Max, Paramount+, Crunchyroll, DAZN, Ligue 1, HBO Max, Twitch, Apple Music, Deezer, YouTube Music, Amazon Music, Audible, Xbox, PlayStation, Switch Online, ChatGPT, iCloud, Google One, Microsoft 365, Adobe, Dropbox, Canva, NordVPN…)','Prix des abonnements mis à jour (Netflix 14,99 €, Disney+ 10,99 €, Canal+ 24,99 €, Spotify 12,14 €…)','Ajout de HBO Max ; suppression d’Arte']
NEW11=['Mot de passe à saisir deux fois à l’inscription (et pour en choisir un nouveau) pour éviter les fautes de frappe','Initiales parfaitement centrées dans le cercle (en haut et dans le profil)','Cercles du Budget plus jolis : couleurs transparentes, effet verre','Explications des cercles encore plus simples : « C’est ce que vous avez prévu pour… », déjà dépensé, il vous reste','Exemple d’objectif : « Voyage en Chine »','Thème clair adouci (beige doux) pour fatiguer moins les yeux ; « Blanc » devient « Clair »']
NEW10=['Initiales centrées dans le cercle, fond transparent, toujours en jaune','Passer de la semaine au mois garde automatiquement le mois de la semaine choisie','Graphique « Où part ton argent ? » expliqué en 3 phrases très simples ; toucher une bulle ou une ligne donne le montant (ex. « si vous gagnez 100 €, il y en a 14 € pour Logement »)','Lancement plus calme : l’écran ne bouge presque plus au démarrage']
NEW9=['Nom demandé juste sous le prénom à l’inscription ; initiales (prénom + nom) dans le cercle jaune','Logo de lancement revenu à son ancienne taille','Plus de 40 abonnements dans la liste (vidéo, musique, jeux, cloud et IA, téléphone, sport, presse…) avec recherche',
 'William ne dérange plus : aucun bouton flottant par défaut, il attend que vous veniez','Mon évolution sur 6 mois : une rangée discrète dans le Budget, à ouvrir en cas de besoin','Période au choix : mois entier, semaine, ou deux dates (le mois entier reste le réglage de départ)','« Où part ton argent ? » : un toucher affiche le prix (sans modification) avec une explication simple et un détail pour comprendre en un coup d’œil']
NEW8=['Mot de passe renforcé (majuscule, minuscule, chiffre, caractère spécial, 8 caractères)','Nouvel onglet Profil et cercle jaune en haut à gauche : abonnement, dépenses du mois, banque, William, informations personnelles, paramètres',
 'Résumé de fin de mois, fichier Excel automatique et e-mail pour Budg&Co Plus','William accompagne sans décider à votre place (engagement personnel)','Prévision de fin de mois et évolution sur 6 mois (Budg&Co Plus)',
 'Icônes Netflix, Spotify, Disney+… redessinées','Appui long sur une catégorie pour la supprimer (Oui / Non) ; un toucher modifie le montant','Message de remerciement au passage au plan payant',
 'Objectifs : échéance complète (15 juin 2027)','Logo plus grand au démarrage']
PAID=[
 'Aucune publicité, jamais','Toutes les fonctions de l’application ouvertes','Connexion de votre banque et détection automatique des paiements',
 'Toutes mes dépenses par mois, avec bilan et message en cas de dépassement','Fichier Excel du mois créé automatiquement','Résumé de fin de mois (et e-mail si vous l’acceptez)',
 'William, l’assistant qui vous accompagne pour progresser','Scan illimité des tickets, quittances et factures','Alertes de budget et notifications',
 'Prévision de fin de mois','Évolution sur 6 mois','Choix de la période (semaine, dates libres)']
NOTES=[
('Pourquoi ces deux nouvelles fonctions ?',[
 'Un abonnement se vend sur une promesse simple : « avec le plan payant, je sais ce qui va se passer, pas seulement ce qui s’est passé ». Le plan gratuit montre le passé (ce que j’ai dépensé). Les deux nouveautés regardent devant et autour :',
 '<b>La prévision de fin de mois</b> répond à la question que tout le monde se pose le 15 : « Vais-je tenir jusqu’au 31 ? ». Elle est utile maintenant, chaque jour, et chaque fois qu’on l’ouvre elle donne un chiffre concret (« 24 € par jour »).',
 '<b>L’évolution sur 6 mois</b> donne le sentiment de progresser. Voir ses barres baisser d’un mois à l’autre est la meilleure motivation à continuer, et elle n’a de sens qu’avec de l’historique : plus on utilise l’application, plus elle vaut cher.',
 'Dans le plan gratuit, les deux cartes sont visibles mais floutées, avec un cadenas : la personne voit exactement ce qu’elle gagnerait, sans qu’on l’y force. Un toucher ouvre la page Budg&Co Plus, où elle choisit librement.']),
('Ce qui convertit le mieux les utilisateurs du plan gratuit (exemples)',[
 '<b>1. Montrer la valeur au bon moment.</b> Exemple : une personne dépasse son budget Restaurants. Juste après, l’application affiche (floutée) la prévision « À ce rythme, vous finirez à 1 940 € ». Elle vient de vivre le problème, elle comprend l’utilité.',
 '<b>2. Un aperçu, pas un mur.</b> Exemple : la carte « Évolution sur 6 mois » floutée avec ses vraies barres. La curiosité est plus forte qu’un message « Passez au plan payant ».',
 '<b>3. Gagner de la place pour soi.</b> Exemple : « Sans publicité » mis en avant au moment où une publicité apparaît, avec le prix du mois (2,49 €, moins qu’un café).',
 '<b>4. Fin de mois = moment fort.</b> Exemple : le 1er du mois, le résumé du mois s’affiche à tous. Le gratuit voit le total ; le payant reçoit en plus le fichier et le bilan complet par e-mail.',
 '<b>5. L’annuel plutôt que le mensuel.</b> Exemple : « 19,99 € par an, soit 1,67 € par mois » à côté de 2,49 € par mois : l’offre annuelle paraît évidente (économie de 33 %).',
 '<b>6. Remercier et rassurer.</b> Exemple : message de remerciement à l’achat, résiliation possible à tout moment, « Restaurer mes achats » : la personne n’a pas peur de s’engager.',
 'À éviter : des publicités trop nombreuses (la personne désinstalle), bloquer une fonction qu’elle utilise déjà, ou répéter les demandes d’abonnement. Le plan gratuit doit rester agréable : c’est lui qui fait connaître l’application.']),
('William : aider sans rendre dépendant',[
 'Principe : <b>la personne cherche d’abord, William soutient ensuite</b>. William ne dit jamais quoi faire en premier.',
 '1. William montre les faits, sans jugement : le total, la catégorie la plus au-dessus du budget, les trois plus grosses dépenses.',
 '2. Il pose une question : « À votre avis, qu’est-ce qui explique l’écart ? ». La personne choisit ou écrit sa raison.',
 '3. Il demande : « Que pourriez-vous changer, vous-même, le mois prochain ? ». La personne écrit son idée avec ses mots (obligatoire) et fixe son propre budget cible.',
 '4. Seulement ensuite, William félicite, reformule l’engagement et pose une dernière question (« Qu’est-ce qui pourrait vous empêcher de tenir ? »).',
 '5. Une idée supplémentaire est possible, une seule, sur demande, « à adapter à votre situation ». Elle ne s’affiche jamais d’office.',
 'Les réponses de William sont préparées à l’avance : aucune donnée n’est envoyée à une IA. Plus tard, une IA pourrait seulement reformuler ce que la personne a écrit, jamais proposer le plan à sa place.']),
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
    st+=[box,Paragraph('Nouveautés de la MAJ 28',sH)]
    for x in NEW28: st.append(Paragraph('•&nbsp;&nbsp;'+x.replace('&','&amp;'),sD))
    st.append(Spacer(1,6));st.append(Paragraph('Nouveautés de la MAJ 27',sH))
    for x in NEW27: st.append(Paragraph('•&nbsp;&nbsp;'+x.replace('&','&amp;'),sD))
    for title,items in FEATURES:
        rows=[[Paragraph(a,sN),Paragraph(b.replace('&','&amp;').replace('&amp;amp;','&amp;'),sD)] for a,b in items]
        t=Table(rows,colWidths=[46*mm,W-36*mm-46*mm])
        t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LINEBELOW',(0,0),(-1,-1),.4,colors.HexColor('#e4e4ea')),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),6),('LEFTPADDING',(0,0),(-1,-1),0)]))
        st+=[KeepTogether([Paragraph(title.replace('&','&amp;'),sH),t])] if len(items)<6 else [Paragraph(title.replace('&','&amp;'),sH),t]
    st+=[Paragraph('14. Toutes les fonctionnalités du plan payant',sH)]
    for x in PAID: st.append(Paragraph('•&nbsp;&nbsp;'+x.replace('&','&amp;'),sD))
    for title,paras in NOTES:
        st+=[Paragraph(title.replace('&','&amp;'),sH)]
        for t in paras: st+=[Paragraph(t.replace('&','&amp;').replace('&amp;amp;','&amp;'),sD),Spacer(1,3*mm)]
    doc.build(st)
if __name__=='__main__':
    out=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','Budg-Co-fonctionnalites-detail.pdf');build(out);print(os.path.abspath(out))
