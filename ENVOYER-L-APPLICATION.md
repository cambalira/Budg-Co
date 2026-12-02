# Envoyer Budg&Co à des testeurs (Android et iPhone), en privé

Je ne peux pas publier sur Internet depuis cet environnement (aucun compte d'hébergement n'y est connecté). Tout est prêt, il reste à déposer les fichiers chez un hébergeur, ce qui prend 5 minutes.

## Votre code d'invitation
Le fichier `ACCESS-CODE.txt` contient le code d'accès. Sans ce code, l'écran « Accès privé » bloque l'application. Pour en choisir un autre :
```bash
BUDGCO_CODE="mon-nouveau-code" python3 build/build.py
cd www && zip -r ../budgco-web.zip . && cd ..
```
C'est une barrière simple, pas une sécurité forte : quelqu'un de très motivé peut la contourner. Pour une vraie protection, utilisez la protection par mot de passe de l'hébergeur (payante chez Netlify, gratuite avec Cloudflare Access pour un petit nombre de personnes).

## Solution 1 : un lien qui marche sur iPhone ET Android (recommandée pour tester)
1. Allez sur https://app.netlify.com/drop (ou Cloudflare Pages, Vercel).
2. Déposez le dossier **`www`** (ou le contenu de `budgco-web.zip` décompressé).
3. Vous obtenez un lien du type `https://nom-hasard.netlify.app`. Créez un compte gratuit pour le garder : sans compte, un site déposé disparaît rapidement.
4. Envoyez le **lien + le code** aux testeurs.
5. Chaque testeur installe l'app :
   - **iPhone** : ouvrir le lien dans **Safari**, bouton Partager, « Sur l'écran d'accueil », Ajouter.
   - **Android** : ouvrir dans **Chrome**, menu ⋮, « Installer l'application ».
   L'application affiche aussi ces étapes dans un bandeau « Installer Budg&Co ».

Le lien n'est pas référencé par Google (`noindex`, `robots.txt`).

Limites de cette version web installée :
- Pas de verrouillage Face ID, pas de rappels de saisie programmés, stockage dans le navigateur (le vider efface les données : sauvegarde possible dans Réglages).
- Le scan de tickets et les alertes dans l'app fonctionnent. La lecture par IA et la banque en direct ne fonctionnent pas (pas de serveur).

## Solution 2 : fichier APK pour Android
1. Créez un dépôt GitHub privé avec ce dossier (le fichier `.github/workflows/android-apk.yml` est déjà prêt).
2. Onglet Actions, « APK Android », Run workflow. Téléchargez `app-debug.apk`.
3. Envoyez le fichier (Drive, WhatsApp). Le testeur l'ouvre et accepte « installer depuis cette source ».
C'est la version complète native (Face ID, rappels, stockage natif). Je n'ai pas pu la compiler ici.

## Solution 3 : iPhone avec l'application complète (TestFlight)
- Compte Apple Developer : 99 $ par an. Un Mac, ou un service de build cloud (Codemagic, Xcode Cloud).
- Après envoi de la compilation à App Store Connect, vous créez un **lien public TestFlight** (jusqu'à 10 000 testeurs). Les testeurs installent l'app TestFlight puis Budg&Co via le lien. La première version passe une courte relecture Apple.
- C'est la seule voie pour avoir Face ID et les rappels sur iPhone avant la publication.

## Solution 4 : Google Play (test)
Compte Google Play (25 $ une fois), test **interne** (jusqu'à 100 testeurs, lien d'invitation, sans relecture longue) ou test **fermé**. Les testeurs installent depuis le Play Store.

## Laquelle choisir ?
| Besoin | Choix |
|---|---|
| Montrer l'app demain à des amis, iPhone et Android | Solution 1 |
| Test complet Android | Solution 2 ou 4 |
| Test complet iPhone | Solution 3 |
| Publication publique | Voir `GUIDE-APP-STORE-PLAY-STORE.md` |

## Avant d'inviter des gens
- Les textes légaux ont des zones jaunes à compléter (éditeur, e-mail de contact).
- C'est une version de test : les données d'exemple apparaissent au premier lancement (bouton « Créer mon budget »).
- Dites aux testeurs que la connexion bancaire est une démonstration.
