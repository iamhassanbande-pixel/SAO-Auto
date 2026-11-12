# Dossier HABEK — Garage SAO AUTO Services (Ouagadougou)

> Document interne : ne pas montrer au client. Le site (`site/`) ne contient aucune note interne.

## 1. Synthèse de l'entreprise
- **Nom :** Garage SAO AUTO Services (page Facebook `SAO.AUTOSERVICES`, ~10 K abonnés).
- **Catégorie Facebook :** « Garage et vendeur de pneus ». Bio : « 100 % moderne — Diagnostic — Maintenance — Réparation ».
- **Activités affichées sur le logo et les affiches :** Diagnostic auto, Mécanique générale, Tuning performance, Électricité auto, Entretien toutes marques.
- **Cible :** automobilistes de Ouagadougou. **Action visée :** appel / WhatsApp / passage au garage.
- **Slogans repris :** « Votre véhicule entre de bonnes mains ! », « Votre sécurité, notre priorité ! ».
- **Contenu de la page :** conseils (saison des pluies), quiz auto, posts de début de semaine, affiche promo, photos d'atelier, photos de cérémonie (gâteau au logo). Les publications récentes portent la mention « Contenu IA » (visuels générés) ; je n'ai repris que des photos réelles ou les textes de leurs propres affiches.

## 2. Informations confirmées / à vérifier
| Information | Statut | Source |
|---|---|---|
| Nom, logo, couleurs (rouge / bleu marine / noir / blanc) | Confirmé | Page Facebook |
| Adresse : Avenue de la ZAD, Ouagadougou | Confirmé | Fiche Facebook + bannière « Nous sommes à la ZAD » |
| Tél. +226 78 01 95 35 | Confirmé | Fiche Facebook, bannière, affiche promo |
| E-mail saoautoservices@gmail.com | Confirmé | Fiche Facebook |
| +226 78 24 00 40 (utilisé pour WhatsApp) | **À vérifier** | Affiche « Bon début de semaine » avec icône WhatsApp ; différent du numéro de la fiche |
| Services (5 domaines + pneus) | Confirmé | Logo, affiche, catégorie |
| Freinage / direction / suspension (plaquettes, rotules, silent blocs, biellettes, amortisseurs) | Plutôt confirmé | Affiche promo (pièces citées) |
| Électricité auto, tuning : détail des prestations | **À vérifier** | Seuls les intitulés sont publics ; les descriptions du site sont génériques |
| Horaires d'ouverture | **Absent** | « Fermé en ce moment » vu, aucune plage ; le site invite à appeler |
| Tarifs, délais, garanties, certifications, marques partenaires | **Absent** | Rien n'est affiché sur le site (volontairement) |
| Zones listées sur Facebook (Koulouba, Ouaga 2000, Bobo-Dioulasso…) | **Incertain** | Non repris : peut être une zone de ciblage, pas des agences |
| Compte Instagram | **Absent** | Icône vue sur l'affiche, identifiant inconnu : non lié |
| Photo du camion « Groupe SAO AUTO International » / « SAO Motors luxury » | **Incertain** | Lien avec une autre entité à clarifier ; photo du camion non utilisée, « SAO Motors » masqué |
| Occasion de la cérémonie (gâteau avec bougie « 0 ») | **Incertain** | Légendes neutres (« temps fort au garage ») |
| Offre « Diagnostic gratuit + 20 % » (21 juin–21 juillet) | Périmée | Non affichée comme offre en cours |
| Avis / témoignages | **Inaccessibles** | Aucun consulté ; aucun inventé |

**Limites d'accès :** Facebook n'a affiché que ~5 publications et ~18 photos en navigation publique ; les Reels n'ont pas été analysés. Aucune autre source web fiable n'a été trouvée (recherche web sans résultat sur « SAO AUTO Services »).

## 3. Direction artistique
- **Couleurs :** rouge logo `#d8232d`, bleu marine `#12296e` / `#0a1a4c`, encre `#0f1630`, blanc. Le vert WhatsApp n'apparaît que sur les boutons WhatsApp.
- **Typo :** Barlow Condensed (titres en majuscules, énergie « atelier ») + Barlow (texte).
- **Motif :** lignes de vitesse tirées du logo (hero), cartes sobres, ombres légères. Pas d'animation gratuite (apparition douce uniquement, désactivée si « réduire les animations »).
- **Photos :** 100 % photos réelles du garage (façade, équipe, atelier). Le logo officiel est conservé tel quel.

## 4. Pages et fonctionnalités
- `index.html` — Hero + 6 services + pourquoi SAO AUTO + aperçu galerie + conseils + appel à l'action.
- `services.html` — 6 blocs détaillés avec « Demander un devis » (préremplit le formulaire) et « Appeler ».
- `realisations.html` — Galerie de 12 photos, filtres, visionneuse (clavier, flèches, balayage tactile).
- `conseils.html` — Conseils saison des pluies, repris de leur propre affiche.
- `a-propos.html` — Présentation, approche, équipe, communauté Facebook.
- `contact.html` — Coordonnées cliquables, itinéraire (recherche Google Maps), formulaire qui prépare un message **WhatsApp** (aucun backend, aucune donnée stockée).
- Transverse : menu mobile, barre fixe « Appeler / WhatsApp » sur mobile, métadonnées SEO + Open Graph, données structurées `AutoRepair`, images WebP (2 tailles), `loading=lazy`, accessibilité (focus visibles, aria, lien d'évitement).
- Mention discrète « Proposition de maquette réalisée par HABEK » en pied de page uniquement.

## 5. Tests réalisés
- 6 pages × tous les liens internes, images, srcset : **0 lien ou image cassé**.
- Aucun débordement horizontal à 320 / 375 / 768 / 1280 px.
- Menu mobile (ouverture, fermeture Échap, libellés, liens), barre d'actions mobile.
- Galerie : filtres (12 / 2 / 3 photos selon le filtre), visionneuse (ouverture, suivant, fermeture).
- Formulaire : validation des champs requis, présélection du service par l'URL, message WhatsApp correctement composé.
- Console navigateur : aucune erreur. Rendu visuel contrôlé en mobile (390 px) et bureau (1366 px) via Chrome.

## 6. Points restant à régler
1. Confirmer le numéro WhatsApp (78 24 00 40 ou 78 01 95 35) et les horaires.
2. Valider les descriptions de services (textes rédigés, génériques) avec le gérant.
3. Récupérer les photos originales haute définition (les fichiers viennent de Facebook, 1,5–2 K px max).
4. Clarifier le lien avec « SAO Motors » / « Groupe SAO AUTO International ».
5. Faire valider l'usage des photos de cérémonie (personnes identifiables) avant publication.
6. Nom de domaine, hébergement, Google Business Profile : **non engagés, à autoriser par HABEK**.
7. Polices chargées depuis Google Fonts : à auto-héberger pour la mise en production.

## 7. Lancer et présenter la maquette
- Double-clic sur `lancer-maquette.bat` → ouvre http://localhost:8790/index.html (Python requis).
- Ou : `python -m http.server 8790 --directory site`.
- Régénérer les pages après modification de `build.py` : `python build.py`.
- **Présentation :** ouvrir sur un smartphone Android (même réseau Wi-Fi : `http://<IP-du-PC>:8790`) ; commencer par le hero, montrer la barre Appeler/WhatsApp, la galerie, puis le formulaire WhatsApp.

## Arborescence
```
SAO Auto/
  site/            maquette (HTML, assets/css, assets/js, assets/img)
  build.py         génère les pages
  _sources/        photos brutes téléchargées depuis Facebook (+ urls.txt)
  DOSSIER-HABEK.md ce document
  lancer-maquette.bat
```
