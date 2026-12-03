# Compter combien de personnes créent un compte (sans collecter de données)

**La feuille Google est créée** : https://docs.google.com/spreadsheets/d/1d8k7asDKxfohWLS4HYQ0-0LaR3fFctv7MuXGgdzsXfQ/edit
Elle contient une ligne par jour avec le nombre de nouveaux comptes, et en haut à droite le total, le total du jour et celui des 7 derniers jours.

L'application n'envoie **aucune** donnée personnelle : seulement un signal « +1 ». Pas d'adresse e-mail, pas d'identifiant.

## À faire une seule fois pour brancher l'application (5 minutes)
1. Ouvrez la feuille, menu **Extensions**, puis **Apps Script**.
2. Effacez le contenu et collez tout le fichier `server/stats-apps-script.gs`. Enregistrez.
3. Bouton **Déployer**, puis **Nouveau déploiement**, type **Application Web**.
   - Exécuter en tant que : **Moi**
   - Qui a accès : **Tout le monde**
4. Autorisez l'accès à votre compte quand Google le demande. Copiez l'**adresse de l'application Web** (elle se termine par `/exec`).
5. Collez cette adresse dans `build/app.tpl.html`, à la ligne `const STATS_URL=''`, puis reconstruisez et envoyez sur GitHub. (Ou donnez-moi l'adresse et je le fais.)
6. Test : ouvrez cette adresse dans un navigateur. Une ligne « +1 » doit apparaître dans la feuille. Supprimez ensuite cette ligne de test.

## À savoir
- Quiconque connaît l'adresse peut ajouter un « +1 » : le compteur donne un ordre de grandeur, pas un chiffre certifié.
- Le compteur mesure les **comptes créés**, pas les téléchargements dans les magasins. Pour les téléchargements, Google Play Console et App Store Connect donnent les chiffres exacts, gratuitement.
- La politique de confidentialité mentionne ce comptage anonyme.
