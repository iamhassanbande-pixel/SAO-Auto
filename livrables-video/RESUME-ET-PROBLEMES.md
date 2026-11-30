# Vidéo de démonstration — maquette du site Garage SAO AUTO Services

## Fichiers livrés

Pour chacune des deux voix (**Chatterbox** et **Vivienne**) :

| Fichier | Usage |
|---|---|
| `…_avec-sous-titres_1080p.mp4` | Version principale, 1920×1080, sous-titres français incrustés |
| `…_sans-sous-titres_1080p.mp4` | Même vidéo, sans sous-titres |
| `…_WhatsApp_720p.mp4` | Version allégée (720p, < 16 Mo) pour envoi par WhatsApp |
| `….srt` | Sous-titres séparés (si vous préférez les ajouter vous-même) |

Autres fichiers : `SCRIPT-VOIX-OFF.md` (texte complet de la voix off avec timecodes), ce document.

## Pages et fonctionnalités présentées (dans l'ordre)

1. **Carte titre** puis **page d'accueil** : message principal, identité (rouge / bleu marine), boutons Appeler et WhatsApp (survolés, jamais cliqués).
2. **Accueil, suite** : les six services en cartes, section « Pourquoi SAO AUTO », bande de photos de l'atelier, aperçu des conseils, bandeau d'appel à l'action.
3. **Page Services** : un bloc par service ; détail de la mécanique générale (freinage, direction, suspension, silent blocs, biellettes) ; boutons « Demander un devis » et « Appeler ».
4. **Devis → formulaire de contact** : clic réel sur « Demander un devis » ; le formulaire s'ouvre avec le service présélectionné ; saisie de données fictives (« Client Exemple », « 70 00 00 00 », « Toyota Corolla ») ; survol du bouton « Envoyer sur WhatsApp » **sans clic** ; coordonnées et lien d'itinéraire.
5. **Réalisations** : galerie de 12 photos, filtres (Atelier, Mécanique, Équipe, Événements, Tout), visionneuse avec navigation.
6. **Conseils** : conseils de la saison des pluies.
7. **À propos** : approche en trois temps, communauté Facebook.
8. **Version mobile** : menu compact et barre fixe Appeler / WhatsApp (site affiché dans un cadre de téléphone).
9. **Ce qu'un site web peut apporter** : vitrine ouverte en permanence, image professionnelle, demandes simplifiées, présence qui appartient au garage, aide à être trouvé en ligne — formulé au conditionnel / « peut », avec la mention qu'aucun résultat n'est garanti.
10. **Conclusion** : message chaleureux et carte finale « Qu'en pensez-vous ? ».

## Ce qui n'a pas été fait / précautions

- Aucun formulaire n'a été envoyé. Les liens WhatsApp, téléphone, e-mail, Facebook et Google Maps n'ont jamais été ouverts : toute requête vers un site externe (hors polices Google) était bloquée pendant la capture.
- Le site n'a pas été modifié : il a été servi en lecture seule depuis `site/`.
- Aucun chiffre ni résultat commercial n'est annoncé. Le seul chiffre cité à l'oral (« plus de dix mille abonnés Facebook ») vient du texte du site.

## Problèmes et points à corriger sur la maquette (visibles dans la vidéo)

1. **Page Contact, cartes de coordonnées** : à 1920 px de large, le numéro de téléphone se coupe sur deux lignes (« +226 78 01 95 / 35 ») et l'e-mail se coupe au milieu d'un mot (« saoautoservic / es@gmail.com »). À corriger avant d'envoyer la vidéo si vous voulez une présentation irréprochable.
2. **Numéro WhatsApp** (+226 78 24 00 40) différent du numéro de la fiche Facebook : à confirmer (déjà noté dans `DOSSIER-HABEK.md`).
3. **Photos de cérémonie** (filtre « Événements ») : personnes identifiables, accord à valider avant mise en ligne (déjà noté dans le dossier).
4. **Polices Google Fonts** chargées depuis Internet : à héberger localement pour la production.
5. Le site affiche en pied de page « Proposition de maquette réalisée par HABEK » ; ce pied de page apparaît brièvement en bas des pages Conseils et À propos pendant le défilement (je n'ai rien ajouté de plus à ce sujet dans la vidéo).

## Voix et musique

- **Chatterbox** (modèle multilingue, exécuté sur CPU) : la voix de référence est un court extrait de Vivienne, afin d'obtenir un français naturel. Je n'ai pas pu écouter le résultat : je l'ai contrôlé par transcription automatique de la piste finale (95 % de concordance mot à mot avec le script, contre 96 % pour Vivienne) et j'ai régénéré les phrases les plus faibles. **Écoutez-la avant d'envoyer** ; quelques mots peuvent rester approximatifs (ex. « Services » lu « Service » par endroits). Chatterbox ajoute un tatouage numérique inaudible dans l'audio (comportement du modèle).
- **Vivienne** (`fr-FR-VivienneMultilingualNeural`) : mêmes textes, mêmes images, rythme propre à la voix.
- « SAO » est prononcé « Sao » (à la française) ; si le garage le prononce en épelant les lettres, le texte de la voix est à ajuster.
- **Musique de fond** : morceau doux composé spécialement par synthèse pour cette vidéo (aucun échantillon ni morceau tiers), donc sans droit d'auteur à gérer. Elle baisse automatiquement quand la voix parle.
