# Budg&Co : checklist avant publication et vente

Ce document est une aide, pas un avis juridique. Faites relire les textes par un avocat ou un juriste (comptez quelques centaines d'euros) avant la mise en vente.

## 1. Bloquants techniques
- [ ] Une PWA ne se vend pas dans les stores telle quelle. Il faut l'empaqueter en vraie app avec Capacitor (iOS + Android).
- [ ] Apple refuse souvent les simples « sites dans une coque » (guideline 4.2). Ajoutez de vraies fonctions natives : notifications de rappel, Face ID / Touch ID, widget, sauvegarde iCloud.
- [x] Stockage : les données sont maintenant copiées dans le stockage natif (Capacitor Preferences) en plus de `localStorage`. Conservez la sauvegarde manuelle.
- [x] Polices : Sora et Plus Jakarta Sans sont hébergées dans l'app (`www/fonts`, licence OFL). Plus aucune requête externe.
- [ ] Mode hors ligne testé, accessibilité (contrastes, tailles de texte, VoiceOver / TalkBack), test sur plusieurs téléphones.

## 2. Comptes et coûts
- [ ] Apple Developer Program : 99 $ par an.
- [ ] Google Play Console : 25 $ une fois. Pour un compte personnel récent, Google exige un test fermé avec 12 testeurs pendant 14 jours avant la production.
- [ ] Commission des stores : 15 % (petits développeurs) à 30 %.
- [ ] Mac nécessaire (ou service de build cloud) pour compiler la version iOS.

## 3. Statut légal en France
- [ ] Créer une structure : micro-entreprise ou société. Vendre régulièrement impose un statut, un SIREN et des déclarations.
- [ ] TVA : suivez le régime applicable. Les stores gèrent la TVA des ventes aux consommateurs mais pas votre déclaration de revenus.
- [ ] Apple et Google demandent le statut de « trader » (DSA) pour vendre dans l'UE : nom, adresse, e-mail, téléphone affichés publiquement. Utilisez une adresse professionnelle ou une domiciliation.
- [ ] Vérifier la disponibilité de « Budg&Co » à l'INPI (et EUIPO), nom de domaine, nom sur les stores. Déposer la marque si possible.
- [ ] Assurance responsabilité civile professionnelle conseillée.

## 4. Documents (fournis, à compléter)
Les zones surlignées `[À compléter : …]` sont à remplir avec vos informations réelles.
- [x] Conditions générales d'utilisation (dans l'app et `legal/cgu.html`)
- [x] Politique de confidentialité RGPD (`legal/confidentialite.html`)
- [x] Mentions légales (`legal/mentions-legales.html`)
- [x] Conditions de vente et d'abonnement (`legal/conditions-de-vente.html`)
- [x] Avis sur les marques de tiers (`legal/marques.html`)
- [ ] Hébergez le dossier sur un site HTTPS public : les stores exigent une **URL publique de politique de confidentialité**.
- [ ] Médiateur de la consommation : obligatoire pour tout professionnel qui vend à des consommateurs (adhésion à un médiateur agréé, par exemple CM2C, Médicys, AME).
- [ ] Registre des traitements RGPD (même simple) ; DPO seulement si requis.
- [ ] Si vous ajoutez plus tard compte, synchronisation cloud, analytics ou publicité : mettre à jour la politique, ajouter le consentement (CNIL / ATT d'Apple) et la suppression de compte dans l'app.

## 5. Fiches des stores
- [ ] Apple : « App Privacy » (étiquettes de confidentialité), questionnaire d'âge, notes de test pour les relecteurs, URL de support, URL de politique de confidentialité.
- [ ] Google Play : formulaire « Data safety », classification de contenu, déclaration « application financière » (Google la demande), politique de confidentialité.
- [ ] Icône 1024×1024 sans transparence, captures d'écran par taille d'appareil, description en français, mots-clés.
- [ ] Achats : abonnements ou achat unique via les achats intégrés (obligatoire pour du contenu numérique), avec un outil comme RevenueCat. Bouton « Restaurer mes achats », prix et durée du renouvellement affichés avant l'achat.
- [ ] Pas de lien vers un paiement externe sans respecter les règles des stores.

## 6. Logos de tiers (Netflix, Spotify, etc.)
- Risque pénal : faible dans un usage purement identifiant, mais pas nul. Il n'y a pas de garantie « sans aucun risque ».
- Risques concrets : mise en demeure, retrait de l'app par Apple / Google (règles sur la propriété intellectuelle et l'usurpation), demande de dommages et intérêts.
- Mesures : n'utiliser les logos que dans la liste d'abonnements, jamais dans l'icône, le nom, les captures et la publicité ; garder l'avis de non-affiliation ; supprimer vite sur demande ; idéalement obtenir une autorisation ou utiliser une source de logos sous licence.
- Alternative sans risque : passer `LOGOS=false` dans le code (pastilles neutres avec initiales).
- Le logo « Claude » de l'app est un dessin simplifié, pas le logo officiel. Pour utiliser le vrai, voir les règles de marque d'Anthropic.

## 7. Autres points
- [ ] Pas d'affirmation « conseil financier » ni de promesse d'économies. Garder la mention de non-conseil.
- [ ] Si un jour vous connectez des banques : agrément ou partenariat (DSP2 / agrégateur agréé ACPR). Ne pas le faire sans cadre.
- [ ] Support client : une adresse e-mail qui répond, un délai annoncé.
- [ ] Prix des abonnements dans la liste : repères indicatifs, à vérifier ou à rendre modifiables.
- [ ] Langues : version anglaise si vous visez plus large (et textes légaux traduits).
- [ ] Mises à jour : calendrier, compatibilité avec les nouveaux iOS / Android.
