# Base de données inscription Budg&Co

Cette « base de données » est celle de l'application. Elle est enregistrée **sur l'appareil de chaque utilisateur** (clé `budgco.bdd`), pas dans ce dossier GitHub : ce dossier explique seulement comment elle est organisée.

## Ce qu'elle contient

| Partie | Contenu | Exemple |
|---|---|---|
| `inscriptions` | une fiche par compte : e-mail, prénom, nom, choix « offres par e-mail », date d'inscription, mot de passe **chiffré** (jamais en clair) | `lea@exemple.fr` |
| `connexions` | le journal des inscriptions et connexions (200 dernières) : e-mail, type, date | `connexion · 2026-12-07 09:12` |
| `donnees` | le budget de chaque compte (salaire, catégories, dépenses, objectifs…), enregistré à la déconnexion | `lea@exemple.fr → budget` |

## Comment ça marche

1. À l'inscription : la fiche du compte est enregistrée et une ligne « inscription » est ajoutée au journal.
2. À chaque connexion : une ligne « connexion » est ajoutée, et le budget du compte est retrouvé tel qu'il était.
3. À la déconnexion : le budget du compte est mis de côté dans `donnees`.

## Limites (sans serveur)

- Tout reste sur le téléphone. Si l'application est désinstallée, ces informations sont perdues.
- Un compte créé sur un téléphone n'existe pas sur un autre.
- Pour retrouver son compte après une désinstallation ou sur un nouvel appareil, il faudra un **vrai serveur en ligne** (base hébergée). La structure ci-dessus pourra alors être reprise telle quelle.
