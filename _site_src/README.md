# jeanbarre.eu en français et en anglais

## Installation

Fusionner le contenu de l’archive avec la racine du dépôt existant, sur une branche de travail. Conserver les dossiers images/ et pdfs/, le fichier CNAME et les autres fichiers absents de l’archive. Les 16 pages et style.css sont déjà générés. Les fichiers de cette archive remplacent les versions homonymes. Examiner le diff si le site a changé depuis les copies fournies.

Pour une prévisualisation, depuis la racine du dépôt, exécuter `python3 -m http.server 8000 --bind 127.0.0.1` et ouvrir http://127.0.0.1:8000/. Les liens utilisent des chemins depuis la racine du domaine. Une ouverture directe par double-clic ne permettra pas de suivre tous les liens.

## Mise à jour

Depuis la racine du dépôt, préparer une fois l’environnement de génération local.

```sh
python3 -m venv ../jeanbarre-venv
../jeanbarre-venv/bin/python -m pip install -r _site_src/requirements.txt
```

Modifier les sources dans _site_src/, puis régénérer les deux langues avec la commande suivante.

```sh
../jeanbarre-venv/bin/python build.py
```

Publier ensemble les sources et les pages générées selon la procédure habituelle du dépôt. Le navigateur n’a besoin ni de Python ni de Jinja2. Si le dépôt contient déjà un build.py, renommer le script de cette archive avant la fusion et utiliser le nouveau nom dans la commande.

## Où intervenir

- textes.json contient les textes bilingues. Rechercher un extrait du texte affiché pour retrouver sa clé. Les numéros des clés sont des identifiants stables.
- publications.html contient la liste bibliographique commune. Dupliquer un bloc pub-entry dans la rubrique souhaitée. La sélection commentée sur l’accueil reste éditorialement indépendante dans index.html.
- communications.html contient les 27 interventions. Un bloc sans condition apparaît aussi dans la sélection des dix communications. Encadrer une intervention de [% if page == 'all_talks' %] et [% endif %] pour la réserver à la liste complète.
- teaching.html et index.html contiennent les cours et l’accueil. Pour ajouter une phrase, définir une clé dans textes.json avec les champs fr et en puis écrire [[= t.ma_cle =]] dans le modèle.
- nav.html et le tableau MENU de build.py pilotent le menu. switch.html et languages.html gèrent le sélecteur, la préférence de langue et les métadonnées. Le style global se trouve dans _site_src/style.css.
- Les fichiers corpus_*.json alimentent les deux versions de chaque page Gallica. Le résumé général et les deux listes sont indépendants. Après toute modification du corpus, vérifier aussi les effectifs cités dans les textes.
- Les titres des communications, les références, les noms et titres de romans restent en langue originale. Les documents joints et la visualisation intégrée conservent leur propre langue.

## Adresses

L’accueil anglais est à la racine et l’accueil français sous /fr/. Les pages académiques sont sous /html/ et /fr/html/. Gallica conserve ses liens français sous /phd/ et sa traduction anglaise est sous /en/phd/. Le choix explicite de langue est mémorisé sur ce navigateur. Une visite de la racine sans ancre ni paramètres reprend le français si ce choix a été enregistré. Pour ouvrir directement l’accueil anglais, utiliser /index.html. Les liens profonds restent accessibles dans la langue de leur URL.
