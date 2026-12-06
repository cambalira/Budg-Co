# E-mail de bienvenue

`bienvenue.html` est le modèle envoyé à chaque création de compte. Variables à remplacer :

| Variable | Contenu |
|---|---|
| `{{prenom}}` | prénom saisi à l'inscription |
| `{{email}}` | adresse du compte |
| `{{lien_confirmation}}` | lien personnel de confirmation (généré par le serveur) |
| `{{bloc_newsletter}}` | si la case « nouveautés » est cochée : « Vous recevrez les nouveautés et offres spéciales de Budg&Co. Si vous ne souhaitez plus recevoir ces messages, vous pouvez à tout moment vous désinscrire en vous rendant sur la page « Réglages » de votre profil Budg&Co. » ; sinon, laisser vide |

L'envoi réel demande un serveur (voir `server/send-welcome-email.js`) et un service d'envoi d'e-mails.
Important : on ne peut pas envoyer depuis une adresse `@gmail.com` avec un service d'envoi (les messages seraient rejetés ou classés en spam). Il faut un nom de domaine à vous (par exemple `budgandco.fr`) et une adresse `bonjour@budgandco.fr`, vérifiée chez le service d'envoi (SPF et DKIM).
Marketing : l'envoi de nouveautés ou d'offres exige le **consentement préalable** de la personne. L'application propose donc une case à cocher, décochée par défaut.

## Jour 6 : « Votre plan gratuit se termine demain »
`essai-6-jours.html` est le message envoyé 6 jours après la création du compte, uniquement si la personne a accepté les e-mails (case cochée à l’inscription ou inscription à « Newsletter » dans les Réglages). Le texte est volontairement sobre : la personne décide.
L’envoi réel demande un petit serveur (voir `server/send-welcome-email.js`) lancé chaque jour, qui sélectionne les comptes créés il y a 6 jours avec `newsletter=true`. L’application, elle, n’envoie rien toute seule.

## Fin de mois : `resume-mensuel.html`
Résumé des dépenses du mois (total, budgets respectés, écarts par catégorie, engagement personnel). Envoyé le 1er du mois, seulement aux personnes qui ont Budg&Co Plus ET qui ont accepté les e-mails. Le contenu se calcule dans l’application (`monthReport`), il faut un petit serveur pour l’envoi réel.
