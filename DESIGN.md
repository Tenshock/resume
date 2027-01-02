---
name: CV de Cédric Prezelin
description: CV bilingue sur fond papier avec accents vert foncé.
colors:
  canvas: "#f3f2ed"
  paper: "#fffefa"
  ink: "#192b28"
  muted: "#4a605b"
  accent: "#205a4b"
  active: "#e5eee8"
  line: "#d7dfd8"
---

## Overview

Une feuille centrée de 71rem maximum, avec une bordure supérieure verte de 5px. La barre de navigation précède le nom, le titre, les coordonnées et le résumé.

## Colors

Utiliser ink pour le texte, muted pour les informations secondaires, accent pour les liens, active pour la langue sélectionnée et line pour les séparateurs. À l’impression, le fond devient blanc.

## Typography

Sur écran, system-ui à 16px avec un interligne de 1,6. À l’impression, Arial à 10,5pt avec un interligne de 1,35 et un nom à 33pt.

## Layout

Les détails occupent deux colonnes sur grand écran et une seule à 47rem ou moins. Les marges intérieures de la feuille varient de 1,25rem à 4,5rem.

## Components

Garder le sélecteur FR/EN et le téléchargement PDF accessibles au clavier. À l’impression, masquer la barre de navigation et afficher l’adresse du CV avec les coordonnées.

## Where it lives

`template.html` définit la structure commune. `style.css` contient la palette, les règles adaptatives et les styles d’impression.
