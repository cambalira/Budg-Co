# Faire essayer Budg&Co sur iPhone, le plus simplement possible

Sur iPhone, Apple n'autorise que deux voies :
1. **Un lien web + « Sur l'écran d'accueil »** : gratuit, sans compte Apple, 2 touchers pour la personne qui teste. C'est la solution à utiliser pour faire essayer l'app à beaucoup de monde.
2. **TestFlight** : application complète (Face ID, rappels), mais il faut un compte Apple Developer (99 $ par an) et un Mac ou un service de build.

## La solution simple : un lien qui se met à jour tout seul (Netlify + GitHub)
À faire une seule fois, depuis un ordinateur ou un téléphone :
1. Allez sur **app.netlify.com** et connectez-vous avec GitHub.
2. **Add new site**, puis **Import an existing project**, puis **GitHub**, puis choisissez le dépôt **Budg-Co**.
3. Laissez la commande de build **vide**. Le dossier publié est `www` (déjà indiqué dans `netlify.toml`). Touchez **Deploy**.
4. Netlify donne un lien du type `https://nom.netlify.app`. Vous pouvez le renommer dans *Site configuration*.
À chaque mise à jour envoyée sur GitHub, le site se met à jour tout seul. Les testeurs n'ont rien à refaire.

## Ce que fait la personne sur iPhone (2 touchers)
1. Ouvrir le lien **dans Safari**.
2. Toucher **Partager**, puis **« Sur l'écran d'accueil »**, puis **Ajouter**.
La page de connexion de l'application affiche déjà ces étapes sur iPhone, avec une flèche.

## Pour qu'un testeur n'ait rien à comprendre
- Envoyez le lien dans un message avec cette phrase : « Ouvre ce lien dans Safari, touche le carré avec la flèche en bas, puis "Sur l'écran d'accueil". »
- Option : mettez le lien dans un QR code (par exemple avec qrcode-monkey.com) à imprimer ou à montrer à l'écran.

## Limites de la version web sur iPhone
Pas de Face ID, pas de rappels programmés, pas de lecture bancaire réelle. Le budget, le scan des tickets, les alertes dans l'app et les objectifs fonctionnent.
