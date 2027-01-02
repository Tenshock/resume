# CV bilingue de Cédric Prezelin

Le CV se consulte en français à la racine du site et en anglais sous `/en/`. Chaque version propose un PDF dans la même langue.

## Contenu

Synchroniser les deux versions dans `content/fr.toml` et `content/en.toml`. Préserver le sens des réalisations et des chiffres dans la traduction. Les coordonnées communes figurent dans `content/contact.toml`.

## Affichage et impression

Les deux langues partagent `template.html` et `style.css`. Vérifier la lisibilité sur mobile, sur ordinateur et à l’impression.

**Chaque CV doit tenir sur deux pages A4 maximum**, en français comme en anglais. À l’impression, masquer la navigation et afficher l’adresse du CV avec les coordonnées.

Après toute modification du contenu ou de la mise en page, exécuter `python3 build.py`. Vérifier les deux PDF dans `dist/` pour contrôler le nombre de pages, les sauts de page et l’absence de texte tronqué.
