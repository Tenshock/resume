# CV de Cédric Prezelin

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack

Python, TOML, HTML et CSS. Chromium exporte les PDF A4.

## Users

Recruteurs et responsables techniques francophones ou anglophones qui parcourent le CV sur écran ou sur papier.

## Product Purpose

Identifier rapidement le profil, les missions, les résultats et les technologies. Retrouver les coordonnées et télécharger le CV dans la langue consultée.

## Positioning

CV personnel bilingue centré sur les expériences professionnelles.

## Operating Context

La racine sert le français et `en/` sert l’anglais. `python3 build.py` produit les deux pages et leurs PDF dans `dist/`.

## Capabilities and Constraints

Modifier les textes dans `content/fr.toml` et `content/en.toml`, les coordonnées dans `content/contact.toml`. Préserver le sens des chiffres et synchroniser les traductions. Réserver l’adresse du CV aux PDF.

## Brand Commitments

Ton professionnel et factuel. Donner la priorité aux réalisations concrètes.

## Evidence on Hand

Le contenu, le gabarit `template.html` et les styles de `style.css` servent de référence.

## Product Principles

Faciliter la lecture rapide. Vérifier les deux langues sur mobile, sur grand écran et en PDF après chaque changement de mise en page.

## Accessibility & Inclusion

Préserver la structure des titres, les liens explicites, le focus visible et la navigation au clavier. Vérifier les contrastes et les retours à la ligne.
