# Budg&Co : de ce dossier aux stores

## Ce qui est prêt
- `www/` : l'application web (sans requête externe, polices incluses, pages légales dans `www/legal/`).
- `android/` et `ios/` : projets natifs Capacitor générés, avec icônes et écran de lancement Budg&Co.
- `capacitor.config.json` : identifiant `fr.budgco.app`, nom « Budg&Co », fond noir.
- Stockage : les données sont aussi enregistrées dans le stockage natif du téléphone.
- Je n'ai **pas** pu compiler l'app ici (pas de SDK Android, pas de Mac). Le premier build est à faire chez vous.

## À décider AVANT le premier envoi
1. **Identifiant de l'app** (`appId`). Il ne change plus jamais après publication. `fr.budgco.app` suppose que vous possédez `budgco.fr`. Sinon choisissez un identifiant que vous maîtrisez, puis modifiez-le :
   - dans `capacitor.config.json` (`appId`),
   - dans `android/app/build.gradle` (`namespace` et `applicationId`),
   - dans Xcode, Bundle Identifier (ou `ios/App/App.xcodeproj/project.pbxproj`),
   - et le dossier Java `android/app/src/main/java/...` si le nom change.
   Le plus simple : modifiez `capacitor.config.json`, supprimez `android/` et `ios/`, puis relancez `npx cap add android` et `npx cap add ios` et `npm run assets`.
2. **Modèle économique** (gratuit, achat unique, abonnement) : à fixer avant de configurer les achats intégrés.
3. **Compléter les zones surlignées** dans `build/legal.py`, puis `npm run build:web` et `npx cap sync`.
4. **Héberger `www/legal/`** sur une URL HTTPS publique (Netlify, Vercel, GitHub Pages). Cette URL va dans les fiches des stores.

## Commandes (sur votre ordinateur)
```bash
npm install
npm run build:web     # régénère www/ (Python 3 requis). Facultatif si vous n'avez rien changé
npx cap sync          # copie www/ dans android/ et ios/
npm run android       # ouvre Android Studio
npm run ios           # ouvre Xcode (Mac uniquement)
```

## Android (Google Play)
1. Installer Android Studio, ouvrir `android/`, laisser Gradle se synchroniser.
2. Tester sur un téléphone ou un émulateur (Run).
3. Créer la clé de signature : Build, Generate Signed Bundle, Android App Bundle (AAB). **Sauvegardez le fichier .jks et ses mots de passe dans deux endroits sûrs.** Sans lui, aucune mise à jour possible. Activez aussi « Play App Signing » dans la Console.
4. Avant chaque envoi : augmenter `versionCode` (entier +1) et `versionName` dans `android/app/build.gradle`.
5. Console Google Play : créer l'app, charger l'AAB, remplir fiche, politique de confidentialité, « Data safety », classification de contenu, déclaration application financière, pays, prix.
6. Compte personnel créé récemment : test fermé avec 12 testeurs pendant 14 jours avant la production.

## iOS (App Store)
1. Un Mac avec Xcode est nécessaire. Sans Mac : service cloud (Codemagic, Xcode Cloud, Bitrise) ou location d'un Mac.
2. `cd ios/App && pod install` si Xcode le demande, puis ouvrir `App.xcworkspace`.
3. Onglet Signing & Capabilities : choisir votre équipe Apple Developer.
4. Augmenter `CURRENT_PROJECT_VERSION` (build) à chaque envoi, `MARKETING_VERSION` pour la version affichée.
5. Product, Archive, Distribute App, App Store Connect. Test via TestFlight avant de soumettre.
6. App Store Connect : fiche, captures d'écran, « App Privacy », classification d'âge, URL de politique de confidentialité et de support, notes pour la relecture, achats intégrés si besoin.
7. **Risque de rejet (guideline 4.2, fonctionnalité minimale)** : l'app est web dans une coque. Ajoutez au moins une vraie fonction native avant de soumettre. Pistes : rappels de saisie (`@capacitor/local-notifications`), verrouillage Face ID (plugin biométrique), partage / export de fichier.

## Après le premier envoi
- Achats intégrés : plugin RevenueCat (`@revenuecat/purchases-capacitor`) ou StoreKit / Play Billing, bouton « Restaurer mes achats ».
- Les textes légaux de `www/legal/` et ceux de l'app sont générés par `build/legal.py` : modifiez ce fichier, pas les pages.
- Logos de marques : `LOGOS=true` dans `build/app.tpl.html`. Mettez `false` pour une version sans logos si les stores ou une marque protestent.

## Fichiers à ne jamais perdre ni publier
Clé de signature Android (.jks), mots de passe, certificats et profils Apple. Le `.gitignore` les exclut déjà.

## Rappels de saisie et verrouillage biométrique (ajoutés)
- Rappels : plugin `@capacitor/local-notifications`. Réglages, « Rappel de saisie » : notification locale quotidienne à l'heure choisie (20 h par défaut). Sur Android 13+ et iOS, la permission est demandée à l'activation.
- Verrouillage : plugin `@aparajita/capacitor-biometric-auth` (Face ID, empreinte, ou code du téléphone en secours). L'écran se verrouille à l'ouverture et dès que l'app passe en arrière-plan.
- Permissions déjà ajoutées : `POST_NOTIFICATIONS` et `USE_BIOMETRIC` (Android), `NSFaceIDUsageDescription` (iOS).
- **À tester sur de vrais téléphones** avant l'envoi. Le plugin de biométrie annonce une compatibilité Capacitor 8 alors que le projet est en Capacitor 9 (`cap sync` affiche un avertissement). S'il pose problème, remplacez-le par un plugin biométrique compatible Capacitor 9.
- Ces fonctions n'existent pas dans le navigateur : les réglages affichent « Disponible dans l'app mobile ».
- Côté Apple : ces deux fonctions peuvent aider à répondre à la guideline 4.2 (fonctionnalités natives).

## Logo
`build/assets/logo/` : `logo-tile.svg/png` (icône aux coins arrondis), `logo-full.png` (plein cadre, iOS), `logo-fg.png` (Android adaptatif), `logo-lockup.svg/png` (logo + « Budg&Co »). Régénération : `python3 build/make_logo.py` puis `npm run assets`, `npm run build:web`, `npx cap sync`.
Le CLI Capacitor reste en 8.6.3 car la version 9 exige Node 24 (ici Node 22). Si vous avez Node 24, vous pouvez mettre à jour `@capacitor/cli`.

## Scan de tickets et alertes de budget (ajoutés)
- **Scan:** Mes dépenses, « Scanner un ticket », ou le bouton du même nom dans « Nouvelle dépense » (caméra ou galerie). La lecture se fait **sur le téléphone** avec Tesseract.js (fichiers dans `www/ocr/`, environ 13 Mo, français). Rien n'est envoyé, la photo n'est pas conservée.
- **Ce qui est extrait:** montant total (lignes TOTAL, NET À PAYER, CB…), date, nom du commerçant, et catégorie par mots-clés (Carrefour, Lidl, SNCF, Total, cinéma, etc.). La liste est dans `KW` de `build/app.tpl.html`, complétez-la au besoin.
- **Ajout automatique:** si le ticket est reconnu, la dépense est ajoutée directement avec un bouton « Annuler ». Sinon la fiche s'ouvre préremplie. Réglable dans Réglages.
- **Limites:** la qualité dépend de la photo (ticket à plat, bien éclairé). Le montant doit toujours être vérifié. Les tickets très froissés ou en police très fine échouent parfois.
- **Permissions ajoutées:** `CAMERA` (Android), `NSCameraUsageDescription` et `NSPhotoLibraryUsageDescription` (iOS). À déclarer dans « Data safety » (photos et caméra, traitement local, rien collecté) et « App Privacy ».
- **Alertes de budget:** notification locale à 80 % puis au dépassement, par catégorie et pour le budget total, une seule fois par seuil et par mois. Bannière rouge sur l'onglet Budget. Se règle dans Réglages.
- Test conseillé sur de vrais tickets (supermarché, restaurant, carburant) avant l'envoi aux stores.

## Photo de justificatifs (tickets, quittances, factures)
- Le bouton « + » ouvre « Ajouter une dépense » : Photographier, Choisir une photo, ou Saisir à la main.
- Testé sur trois documents générés et photographiés de travers avec du bruit : quittance de loyer (750 €, Logement, « Loyer décembre 2026 »), ticket Zara (82,85 €, Shopping) et ticket Auchan (63,47 €, Courses).
- Reconnaissance : marques et mots-clés par catégorie (`BR` dans `build/app.tpl.html`), total, date, mois de loyer. Une quittance sans ligne « Total » est recalculée en additionnant loyer et charges.
- Deux lectures successives si la première est douteuse. Si un document identique existe déjà (même montant, catégorie, date), la fiche s'ouvre pour confirmation au lieu d'ajouter en double.
- Limites : la lecture est locale (Tesseract), donc moins fiable qu'un service d'IA en ligne sur des photos floues ou des tickets très froissés. Une lecture par IA en ligne demanderait un serveur, une clé d'API payante, et la mise à jour de la politique de confidentialité (la photo quitterait le téléphone).

## Lecture par IA (option)
- **Dans l'aperçu Claude** (lien de l'app) : la lecture par IA utilise le compte Claude de la personne qui ouvre la page (capacité `sample` avec images). Elle demande une autorisation à la première photo et consomme l'usage de ce compte.
- **Dans l'app des stores** : la fonction `window.claude` n'existe pas. L'IA n'est active que si vous renseignez `AI_ENDPOINT` (`build/app.tpl.html`) avec l'adresse d'un petit serveur qui appelle l'API Claude. Un exemple prêt à adapter est dans `server/ai-proxy-worker.js` (Cloudflare Workers). Je ne l'ai pas déployé ni testé.
- **À prévoir avant production** : clé d'API stockée côté serveur uniquement, quota et authentification par utilisateur (sinon n'importe qui peut consommer votre budget d'API), aucun journal du contenu des images, contrat de sous-traitance RGPD, mise à jour de la politique de confidentialité, du formulaire « Data safety » (photos envoyées) et de « App Privacy ».
- **Coût** : chaque photo est un appel payant à l'API. Prévoir l'option dans un abonnement ou une limite mensuelle.
- Si l'IA échoue, l'app retombe sur la lecture locale (Tesseract).
