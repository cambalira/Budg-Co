# -*- coding: utf-8 -*-
# Textes juridiques de Budg&Co. Les zones surlignées sont à compléter avant publication.
def P(x): return f'<mark>[À compléter : {x}]</mark>'
EDITEUR=P("raison sociale / nom et prénom de l'éditeur")
FORME=P("forme juridique, ex. SAS, micro-entreprise")
SIREN=P("n° SIREN / SIRET")
ADRESSE=P("adresse postale complète")
EMAIL="contact.budgandco@gmail.com"
TVA=P("n° de TVA intracommunautaire, si applicable")
MEDIATEUR=P("nom, adresse postale et site web du médiateur de la consommation")
DATE="2 décembre 2026"

LEGAL={}
LEGAL['cgu']=("Conditions générales d'utilisation",f"""
<p class="upd">Dernière mise à jour : {DATE}</p>
<h4>1. Objet</h4>
<p>Les présentes conditions générales d'utilisation (« CGU ») régissent l'utilisation de l'application mobile Budg&amp;Co (« l'Application »), éditée par {EDITEUR}, {FORME}, {SIREN}, {ADRESSE} (« l'Éditeur »). En utilisant l'Application, vous acceptez les CGU. Si vous les refusez, n'utilisez pas l'Application.</p>
<h4>2. Description du service</h4>
<p>Budg&amp;Co est un outil de suivi de budget personnel. Il permet de saisir ses revenus, de répartir un budget par catégories, de noter ses dépenses, de suivre des objectifs d'épargne et de visualiser ces informations. L'Application ne se connecte à aucun compte bancaire et ne réalise aucune opération financière.</p>
<h4>3. Accès et compatibilité</h4>
<p>L'Application est destinée aux personnes âgées d'au moins 15 ans. Les mineurs de moins de 18 ans déclarent utiliser l'Application avec l'accord de leur représentant légal. L'accès nécessite un appareil compatible. Les frais de connexion et de matériel restent à votre charge. Aucun compte utilisateur n'est nécessaire.</p>
<h4>4. Absence de conseil financier</h4>
<p>Les informations, calculs et visualisations fournis par l'Application sont donnés à titre indicatif. Ils ne constituent ni un conseil en investissement, ni un conseil financier, fiscal, comptable ou juridique, ni une incitation à contracter un produit financier. Vous restez seul responsable de vos décisions financières. L'exactitude des résultats dépend des données que vous saisissez.</p>
<h4>5. Données et sauvegarde</h4>
<p>Vos données sont enregistrées localement sur votre appareil. Leur suppression (désinstallation de l'Application, effacement des données, changement d'appareil, panne) peut entraîner leur perte définitive. Il vous appartient d'utiliser la fonction de sauvegarde proposée dans les Réglages. Le traitement des données personnelles est décrit dans la Politique de confidentialité.</p>
<h4>6. Propriété intellectuelle</h4>
<p>L'Application, sa marque, son design, ses textes, ses animations et son code sont protégés par le droit de la propriété intellectuelle et appartiennent à l'Éditeur ou à ses concédants. L'Éditeur vous concède une licence personnelle, non exclusive, non cessible et non transférable pour utiliser l'Application sur vos appareils, pour un usage privé. Toute copie, extraction, décompilation, revente ou exploitation commerciale non autorisée est interdite.</p>
<h4>7. Marques de tiers</h4>
<p>Les noms et logos de services tiers affichés dans l'Application (par exemple des services de streaming) sont la propriété de leurs titulaires respectifs. Ils sont utilisés uniquement pour permettre d'identifier un abonnement. Budg&amp;Co n'est ni affilié, ni sponsorisé, ni approuvé par ces sociétés.</p>
<h4>8. Utilisation conforme</h4>
<p>Vous vous engagez à ne pas détourner l'Application de son usage, à ne pas tenter d'en perturber le fonctionnement, ni de contourner ses protections, ni de l'utiliser à des fins illicites.</p>
<h4>9. Disponibilité et évolution</h4>
<p>L'Éditeur s'efforce d'assurer le bon fonctionnement de l'Application mais ne garantit pas un accès continu ni l'absence d'erreurs. L'Éditeur peut faire évoluer, suspendre ou interrompre tout ou partie de l'Application. Il peut modifier les CGU ; la version en vigueur est celle affichée dans l'Application. En cas de modification substantielle, votre accord sera à nouveau demandé.</p>
<h4>10. Responsabilité</h4>
<p>Dans les limites autorisées par la loi, l'Éditeur n'est pas responsable des dommages indirects, de la perte de données ou d'une décision prise sur la base des informations de l'Application. Rien dans les CGU n'exclut ou ne limite la responsabilité de l'Éditeur en cas de faute lourde ou dolosive, de dommage corporel, ni les droits impératifs dont vous bénéficiez en tant que consommateur.</p>
<h4>11. Droit applicable et litiges</h4>
<p>Les CGU sont soumises au droit français. Si vous êtes consommateur, vous bénéficiez des dispositions impératives de protection du pays où vous résidez. Avant toute action en justice, vous pouvez contacter l'Éditeur à {EMAIL}. Conformément aux articles L.611-1 et suivants du Code de la consommation, vous pouvez recourir gratuitement au médiateur de la consommation : {MEDIATEUR}. La plateforme européenne de règlement en ligne des litiges est accessible sur https://ec.europa.eu/consumers/odr.</p>
<h4>12. Contact</h4>
<p>Pour toute question : {EMAIL}.</p>
""")

LEGAL['privacy']=("Politique de confidentialité",f"""
<p class="upd">Dernière mise à jour : {DATE}</p>
<h4>1. Responsable du traitement</h4>
<p>{EDITEUR}, {ADRESSE}. Contact pour toute question relative aux données personnelles : {EMAIL}. Délégué à la protection des données (si désigné) : {P("nom et contact du DPO, ou supprimer cette phrase")}.</p>
<h4>2. L'essentiel</h4>
<ul><li>Vos données budgétaires restent <b>sur votre appareil</b>. L'Éditeur ne les reçoit pas, sauf si vous activez la connexion bancaire ou la lecture par IA, décrites plus bas.</li><li>Pas de compte, pas de publicité, pas de suivi publicitaire, pas de vente de données.</li><li>Vous pouvez tout effacer à tout moment dans Réglages, « Tout effacer ».</li></ul>
<h4>3. Données traitées</h4>
<p>Les données que vous saisissez : salaire et revenus, montants budgétés par catégorie, dépenses (montant, libellé, date, catégorie), abonnements sélectionnés, objectifs d'épargne (nom, montant, échéance), préférences d'affichage et acceptation des conditions. Ces données peuvent révéler des informations sur votre situation financière : elles sont traitées avec soin et uniquement sur votre appareil.</p>
<h4>4. Finalités et bases légales</h4>
<ul><li>Fournir les fonctions de l'Application (calculs, graphiques, suivi) : exécution du contrat (article 6.1.b du RGPD).</li><li>Conserver la preuve de votre acceptation des CGU : intérêt légitime (article 6.1.f).</li><li>Scan de tickets : la photo est analysée sur votre appareil pour en extraire le montant, la date et le commerçant. Elle n'est ni enregistrée, ni envoyée, sauf si vous activez la lecture par IA décrite ci-dessous. L'accès à la caméra ou à vos photos est demandé par votre système au moment du scan.</li><li>Lecture par IA (option) : si vous l'activez, la photo du justificatif est envoyée à un service d'intelligence artificielle (Claude, édité par Anthropic) pour en extraire le montant, la date et la catégorie, puis n'est pas conservée par Budg&amp;Co. Cette option est désactivable à tout moment dans les Réglages. {P("si vous passez par votre propre serveur : indiquer l'hébergeur, le pays, la durée de conservation éventuelle et le contrat de sous-traitance (RGPD, article 28)")}</li><li>Connexion bancaire (option) : si vous l'activez, vous êtes redirigé vers votre banque pour autoriser, en lecture seule, l'accès à vos comptes et à vos opérations par un prestataire agréé d'agrégation de comptes ({P("nom du prestataire agréé, par exemple Powens, Bridge, Tink")}). Budg&amp;Co ne voit jamais vos identifiants bancaires et ne peut initier aucun paiement. Les opérations reçues servent à classer vos dépenses et à mettre à jour votre budget. L'autorisation dure 180 jours, est renouvelable, et peut être retirée à tout moment dans les Réglages ou auprès de votre banque. {P("conservation des opérations, hébergeur, localisation des données, sous-traitance")}</li><li>Comptage anonyme : lors de la création d'un compte, l'Application envoie un simple signal « +1 » à un compteur, afin de savoir combien de personnes utilisent Budg&amp;Co. Ce signal ne contient ni adresse e-mail, ni identifiant, ni autre donnée personnelle.</li><li>Alertes de budget : des notifications locales vous préviennent quand une catégorie approche ou dépasse son budget. Aucun serveur n'intervient.</li><li>Rappel de saisie : si vous l'activez, une notification locale est programmée sur votre appareil à l'heure choisie. Aucun serveur n'intervient.</li><li>Verrouillage Face ID / empreinte : l'Application demande au système de vérifier votre identité. Budg&amp;Co ne reçoit, ne stocke et n'a accès à aucune donnée biométrique.</li><li>Achats et abonnements éventuels : le paiement est géré par Apple App Store ou Google Play, qui sont responsables de leurs propres traitements. L'Éditeur ne reçoit pas vos moyens de paiement.</li></ul>
<h4>5. Destinataires et transferts</h4>
<p>Aucune donnée budgétaire n'est transmise à l'Éditeur ni à des tiers. Si vous utilisez la fonction « Copier une sauvegarde », vous décidez seul où coller ce texte. {P("Si l'Application charge des polices ou des services depuis des serveurs tiers, ou utilise un outil d'analyse ou de plantages, le décrire ici : sinon supprimer cette phrase. Avant publication, hébergez les polices localement.")}</p>
<h4>6. Durée de conservation</h4>
<p>Les données restent sur votre appareil jusqu'à ce que vous les supprimiez ou désinstalliez l'Application.</p>
<h4>7. Vos droits</h4>
<p>Vous disposez des droits d'accès, de rectification, d'effacement, de limitation, d'opposition et de portabilité de vos données. Comme elles se trouvent sur votre appareil, vous pouvez les exercer directement dans l'Application (modification, suppression, sauvegarde). Pour toute demande ou question : {EMAIL}. Vous pouvez aussi introduire une réclamation auprès de la CNIL : www.cnil.fr, 3 place de Fontenoy, TSA 80715, 75334 Paris Cedex 07.</p>
<h4>8. Mineurs</h4>
<p>L'Application est réservée aux personnes d'au moins 15 ans. L'Éditeur ne collecte sciemment aucune donnée concernant des enfants plus jeunes.</p>
<h4>9. Sécurité</h4>
<p>Les données sont stockées dans l'espace de l'Application sur votre appareil et bénéficient des protections de votre système (verrouillage de l'écran, chiffrement). Protégez votre appareil par un code. Une sauvegarde copiée est lisible par toute personne qui y accède : conservez-la en lieu sûr.</p>
<h4>10. Modifications</h4>
<p>Cette politique peut évoluer. La version en vigueur est celle affichée dans l'Application, avec sa date de mise à jour.</p>
""")

LEGAL['mentions']=("Mentions légales",f"""
<h4>Éditeur de l'application</h4>
<p>{EDITEUR}<br>{FORME}<br>{SIREN}<br>{TVA}<br>Siège : {ADRESSE}<br>Contact : {EMAIL}<br>Directeur de la publication : {P("nom du responsable")}</p>
<h4>Hébergement du site et des pages légales</h4>
<p>{P("nom, adresse et site de l'hébergeur, ex. Netlify, Vercel, OVH")}</p>
<h4>Propriété intellectuelle</h4>
<p>La marque Budg&amp;Co, le design et les contenus de l'Application sont protégés. Toute reproduction non autorisée est interdite. {P("indiquer le dépôt de la marque à l'INPI si effectué")}</p>
<h4>Marques de tiers</h4>
<p>Les marques citées appartiennent à leurs propriétaires. Budg&amp;Co n'a aucun lien avec eux.</p>
<h4>Médiation de la consommation</h4>
<p>{MEDIATEUR}</p>
""")

LEGAL['cgv']=("Conditions de vente et d'abonnement",f"""
<p class="upd">Dernière mise à jour : {DATE}</p>
<p><mark>[À adapter selon votre modèle : achat unique, abonnement mensuel/annuel, essai gratuit. Supprimez les paragraphes qui ne s'appliquent pas.]</mark></p>
<h4>1. Offres et prix</h4>
<p>Les fonctions de base de l'Application sont {P("gratuites / payantes")}. {P("Décrire l'offre payante : par exemple « Budg&Co Premium : X € TTC par mois ou Y € TTC par an »")}. Les prix sont indiqués toutes taxes comprises dans l'App Store ou Google Play, dans votre devise locale.</p>
<h4>2. Paiement</h4>
<p>L'achat est conclu avec Apple (App Store) ou Google (Google Play), qui encaissent le paiement selon leurs propres conditions. L'Éditeur n'a accès ni à vos coordonnées bancaires ni à votre moyen de paiement.</p>
<h4>3. Abonnement et renouvellement</h4>
<p>L'abonnement se renouvelle automatiquement pour une durée identique, sauf résiliation au moins 24 heures avant la fin de la période en cours. Vous gérez et résiliez votre abonnement dans les réglages de votre compte Apple ou Google Play. La désinstallation de l'Application ne résilie pas l'abonnement. La résiliation prend effet à la fin de la période payée.</p>
<h4>4. Essai gratuit</h4>
<p>{P("Si vous proposez un essai gratuit : durée, et prix applicable à la fin de l'essai")}. Si vous ne résiliez pas avant la fin de l'essai, l'abonnement payant démarre.</p>
<h4>5. Droit de rétractation</h4>
<p>Vous disposez de 14 jours pour vous rétracter d'un achat, sans motif (article L.221-18 du Code de la consommation). Toutefois, en demandant l'accès immédiat à un contenu numérique, vous reconnaissez perdre votre droit de rétractation dès le début de l'exécution (article L.221-28 13°). Les demandes de remboursement sont traitées par Apple ou Google selon leurs règles.</p>
<h4>6. Garantie légale de conformité</h4>
<p>Vous bénéficiez de la garantie légale de conformité des contenus et services numériques (articles L.224-25-1 et suivants du Code de la consommation). Pour toute réclamation : {EMAIL}.</p>
<h4>7. Modification des prix</h4>
<p>Les prix peuvent évoluer. Toute hausse vous est notifiée par les stores et, selon les règles de ceux-ci, nécessite votre accord avant d'être appliquée.</p>
<h4>8. Médiation</h4>
<p>{MEDIATEUR}</p>
""")

LEGAL['marques']=("Marques et logos de tiers",f"""
<p>Netflix, Spotify, Disney+, Prime Video, Apple TV, Canal+, YouTube, Claude et les autres noms et logos présentés dans Budg&amp;Co sont des marques ou des signes distinctifs appartenant à leurs titulaires respectifs.</p>
<p>Ils sont affichés uniquement pour permettre à l'utilisateur d'identifier ses propres abonnements. Budg&amp;Co n'est ni affilié, ni sponsorisé, ni approuvé par ces sociétés, et n'indique aucune relation commerciale avec elles.</p>
<p>Les prix indiqués pour ces services sont des repères indicatifs, qui peuvent différer des tarifs réels. Vérifiez-les auprès de chaque service.</p>
<p>Si vous êtes titulaire de droits et souhaitez le retrait d'un élément, écrivez à {EMAIL}.</p>
""")

LEGAL['contact']=("Contact et support",f"""
<p>Une question, un problème, une demande liée à vos données ?</p>
<p>Écrivez-nous : <b>{EMAIL}</b></p>
<p>Précisez la version de l'application (1.0.0) et votre type de téléphone. Nous répondons sous {P("délai, ex. 72 heures")}.</p>
""")
