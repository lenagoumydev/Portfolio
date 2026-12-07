# Ajouter un projet au portfolio

Tout part de `projects.json` : c'est la liste unique des projets. Le README principal en est généré.

## En une commande

```bash
python scripts/portfolio.py new topology-5 \
  --title "Topologie 5 — OSPF" \
  --category reseau \
  --summary "Routage dynamique OSPF multi-aires entre 3 routeurs." \
  --stack "Cisco IOS,OSPF"
```

La commande :
1. crée `topology-5/` avec un `README.md` prérempli (modèle `templates/PROJECT_README.md`) et `docs/images/` ;
2. ajoute le projet à `projects.json` ;
3. régénère la liste de projets du `README.md` racine.

Catégories : `reseau`, `iac`, `tp`, `web` (modifiables dans `projects.json`).

## Ensuite

1. Copie ton `.pkt`, tes fichiers `.config` et tes captures (`docs/images/`) dans le dossier.
2. Complète le `README.md` du projet (objectif, schéma, adressage, tests).
3. Ajoute `"image": "topology-5/docs/images/schema.png"` dans `projects.json` si tu veux référencer l'aperçu.
4. `python scripts/portfolio.py check` puis `git add . && git commit`.

## Convention de structure (réseau)

```
topology-N/
├── README.md          # d'après templates/PROJECT_README.md
├── topology-N.pkt
├── docs/images/       # captures du schéma
├── routers/<nom>/*.config
└── switches/<nom>/*.config
```

## Autres commandes

- `python scripts/portfolio.py build` : régénère le README après modification manuelle de `projects.json`
- `python scripts/portfolio.py check` : vérifie dossiers, README et images
