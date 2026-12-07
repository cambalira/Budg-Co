# Installer le serveur en ligne de Budg&Co (Supabase)

Avec ce serveur, un compte est enregistré **en ligne** : on peut désinstaller l'app, changer de téléphone, et retrouver son budget en se reconnectant avec son e-mail et son mot de passe. Le serveur envoie aussi les vrais e-mails (mot de passe oublié).

Durée : environ 15 minutes. Vous n'avez rien à programmer.

## Étape 1 : créer le compte et le projet
1. Allez sur **supabase.com** → **Start your project** → connectez-vous avec GitHub.
2. Cliquez sur **New project**.
3. **Name** : `budgco`. **Database password** : inventez-en un long et gardez-le. **Region** : **West EU (Paris)** ou **Central EU (Frankfurt)** (données en Europe, important pour la protection des données).
4. Cliquez sur **Create new project** et attendez 1 à 2 minutes.

## Étape 2 : créer les tables
1. Menu de gauche : **SQL Editor** → **New query**.
2. Ouvrez le fichier `serveur/schema.sql` du projet GitHub, copiez tout son contenu, collez-le, puis cliquez sur **Run**. Le message « Success » doit s'afficher.

## Étape 3 : régler les e-mails
1. Menu de gauche : **Authentication** → **URL Configuration**.
2. **Site URL** : `https://cambalira.github.io/Budg-Co/`
3. **Redirect URLs** : ajoutez la même adresse, puis **Save**.
4. **Authentication** → **Providers** → **Email** :
   - Pour tester, désactivez **Confirm email** (les comptes sont créés sans validation).
   - Avant le lancement public, réactivez-le et branchez un service d'e-mails (voir ci-dessous).

## Étape 4 : me donner 2 informations
Menu de gauche : **Project Settings** (la roue dentée) → **API**. Envoyez-moi :
- **Project URL** (ressemble à `https://abcdefgh.supabase.co`)
- **anon public key** (une longue ligne qui commence par `eyJ…`)

Ces deux informations sont faites pour être publiques : la sécurité repose sur les règles du fichier `schema.sql` (chaque personne ne voit que ses propres données). **Ne m'envoyez jamais la clé « service_role ».**

Je les place dans l'app (`SERVER_URL` et `SERVER_KEY`) et je publie la mise à jour.

## À prévoir avant le lancement public
- **E-mails** : le service d'e-mails de base de Supabase est très limité (quelques messages par heure). Pour la vraie vie, branchez un service d'envoi gratuit (par exemple **Brevo** ou **Resend**) dans **Project Settings → Authentication → SMTP Settings**, avec l'adresse contact.budgandco@gmail.com ou un domaine à vous.
- **Offre gratuite** : suffisante pour démarrer ; un projet gratuit inactif peut être mis en pause. Les tarifs évoluent : vérifiez sur supabase.com/pricing.
- **Protection des données** : mentionnez Supabase (hébergement en Europe) dans la politique de confidentialité.

## Comment l'app se comporte
- Tant que `SERVER_URL` est vide, l'app reste 100 % locale (comme aujourd'hui).
- Une fois renseigné : inscription, connexion et mot de passe oublié passent par le serveur ; le budget est envoyé automatiquement quelques secondes après chaque modification et à la déconnexion ; il est récupéré à chaque connexion.
- Les mots de passe sont gérés par Supabase (chiffrés), jamais stockés dans l'app.
- Si deux téléphones modifient le même budget en même temps, la dernière modification gagne.
