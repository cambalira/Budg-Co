# Connexion bancaire de Budg&Co : de la démonstration à la vraie connexion

## Ce qui existe aujourd'hui
- Au premier lancement : consentement, création du compte (prénom, stocké sur l'appareil), puis la question « Souhaitez-vous connecter Budg&Co à votre application bancaire pour automatiser vos dépenses en temps réel ? » avec OUI / NON.
- Choix de la banque (16 banques), écran de consentement (lecture seule, 180 jours), puis connexion.
- Réception d'un débit : détection, nettoyage du libellé, catégorie automatique (liste de marques + règles apprises), ajout au budget, notification « Débit détecté », alertes de dépassement.
- Rapprochement : si le même montant existe déjà à ±3 jours (photo de ticket, saisie manuelle), le débit est relié sans doublon.
- Libellé inconnu : l'opération va dans « à classer » ; votre choix est mémorisé pour la prochaine fois.
- **C'est une démonstration.** Aucune vraie banque n'est connectée : la connexion est simulée et les débits arrivent par le bouton « Simuler un débit » (Réglages, Connexion bancaire). Le code réel est prêt côté application (`BANK_API`, `bankSync`) mais n'a jamais été testé contre une vraie banque.

## Pourquoi on ne peut pas se connecter directement aux banques
Lire les comptes d'un client est une activité réglementée en Europe (DSP2) : il faut un agrément d'« agrégateur d'informations sur les comptes » (AISP) délivré par l'ACPR. La solution courante : passer par un prestataire déjà agréé, qui gère la connexion aux banques et l'authentification forte, et que vous intégrez comme partenaire.

## Prestataires à comparer (à vérifier : tarifs, conditions, banques couvertes)
Powens, Bridge (Bankin'), Tink (Visa), GoCardless Bank Account Data, Salt Edge. Demandez : couverture des banques françaises (dont Boursorama, Revolut, N26), tarif par utilisateur connecté, webhooks temps réel, contrat de sous-traitance RGPD, hébergement en UE.

## Architecture à construire
1. **Serveur à vous** (obligatoire) : l'application ne doit jamais contenir les clés du prestataire.
   - `POST /connect` : crée une session de connexion chez le prestataire, renvoie l'URL de sa fenêtre sécurisée (la banque identifie le client, pas Budg&Co).
   - Callback : le prestataire renvoie un jeton ; le serveur le garde chiffré et l'associe à l'utilisateur.
   - **Webhook** du prestataire : « nouvelles opérations ». Le serveur les enregistre et envoie une **notification push** (Firebase / APNs) pour réveiller l'app.
   - `GET /transactions?since=` : renvoie les nouveaux débits `{id, date, label, amount}` (débit = montant négatif), plus un `cursor`.
2. **Application** : renseigner `BANK_API` dans `build/app.tpl.html`. L'app appelle `/connect`, ouvre l'URL du prestataire, puis `bankSync()` au lancement, au retour au premier plan et à la réception d'un push. Il reste à brancher : le navigateur intégré (Capacitor Browser) pour la fenêtre bancaire, le retour par lien profond (`budgco://`), l'authentification de l'utilisateur auprès de votre serveur, et les notifications push.
3. **Compte utilisateur** : aujourd'hui le « compte » est un prénom local. Pour la banque il faut un vrai compte (e-mail ou Sign in with Apple / Google) afin de rattacher les jetons au bon utilisateur, avec suppression de compte dans l'app (obligatoire sur l'App Store).

## Contraintes à ne pas oublier
- **Réglementation** : contrat avec un AISP agréé ; vous restez responsable du traitement des données au sens du RGPD. Prévoir une analyse d'impact (AIPD) : données financières.
- **Authentification forte** : l'autorisation bancaire dure 180 jours, puis le client doit la renouveler. Prévoir l'écran et la notification « Reconnectez votre banque ».
- **Données** : minimiser (débits seulement, pas de soldes si inutiles), chiffrer au repos, durée de conservation courte, suppression à la déconnexion.
- **Stores** : Google Play (déclaration des fonctions financières, formulaire « Data safety » : informations financières collectées) et App Store (App Privacy). Ne jamais demander ni stocker les identifiants bancaires.
- **Textes légaux** : la politique de confidentialité mentionne déjà l'option, avec des espaces jaunes à compléter (nom du prestataire, conservation, hébergeur).
- **Coût** : le prestataire facture en général par utilisateur connecté. À intégrer dans le prix ou l'abonnement.
- **Fiabilité** : les libellés bancaires sont irréguliers ; gardez le classement manuel « à classer » et les règles apprises.
