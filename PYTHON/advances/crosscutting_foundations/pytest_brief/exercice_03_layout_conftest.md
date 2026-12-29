# Exercice 3 — séparer les tests : `PYTHON/tests/`, imports, `conftest.py`

> Donné le 2026-12-27. Note de référence : `pytest_brief.md` §10–12.
>
> **Structure choisie par l'apprenant** : un dossier `PYTHON/tests/` avec un
> sous-dossier par thème, sans `src/`. Adapté ici : le dépôt est une collection d'exercices, pas un projet
> livré. Le layout `src/` sera pratiqué dans le premier vrai projet.

**Objectifs** : Testing (vers 🔵) et Imports avancé (cible 🟢).

## Structure à obtenir

```
LEAD-PYTHON-AI-MASTERY/
├── pyproject.toml                 # nouveau, à la racine
└── PYTHON/
    ├── exercices/iterators/       # le code ne bouge pas
    │   ├── plage_2.py
    │   ├── lignes_fichier.py
    │   └── statistiques.py        # nouveau
    └── tests/
        └── iterators/             # un sous-dossier par thème
            ├── test_plage.py          # déplacé
            ├── test_lignes_fichier.py # déplacé
            └── test_statistiques.py   # nouveau
```

`conftest.py` n'est pas dans le schéma : son emplacement est à décider à
l'étape 5.

## Étapes (commandes lancées depuis la racine du dépôt)

1. Déplacer les 2 fichiers de tests avec `git mv` (pas de copie), **sans
   toucher aux imports**.
2. **Prédire** le résultat de `python -m pytest PYTHON/tests/`, lancer,
   coller l'erreur, l'expliquer avec `sys.path`.
3. Corriger les imports des tests avec le chemin complet depuis la racine.
   Lancer `python -m pytest PYTHON/tests/` **puis** `pytest PYTHON/tests/`.
   Comparer et expliquer. Écrire ensuite `pyproject.toml` pour que les deux
   commandes donnent 16 verts.
4. Écrire d'abord les tests, puis `compter_lignes(chemin)` dans
   `statistiques.py` : renvoie le nombre de lignes non vides, en
   **réutilisant** `LignesFichier` (import relatif).
5. Les deux tests paramétrés sur des contenus répètent la même préparation
   (créer un fichier, y écrire `content`). La sortir dans une fixture
   `creer_fichier` qui **renvoie une fonction** (*factory fixture*), placée
   dans un `conftest.py`, sans import. Choisir et justifier :
   `PYTHON/tests/conftest.py` ou `PYTHON/tests/iterators/conftest.py` ?
   `example_file` reste-t-elle dans `test_lignes_fichier.py` ?
6. Annoncer le nombre total de tests attendu, puis lancer la suite.
7. Une mutation de `compter_lignes`, prédite avant de lancer, puis annulée
   (`git diff` pour contrôler).

## Défense (en mots)
- **a.** Pourquoi les imports marchaient-ils sans configuration dans
  `iterators/`, et plus dans `PYTHON/tests/iterators/` ?
- **b.** Quand laisser une fixture dans son fichier de test plutôt que dans
  `conftest.py` ?
- **c.** Si `lignes_fichier.py` importait `statistiques.py`, que risque-t-on ?
  Comment l'éviter ?
- **d.** Pourquoi se passer de `src/` ici, et quand l'adopter ?

## Différé
Layout `src/`, `pip install -e .`, scopes de fixtures, doublures de test
(exercice 4).

---

## Suivi
- [x] 1. Déplacement des tests
- [x] 2. Erreur prédite et expliquée (2026-12-27, juste du premier coup)
- [x] 3. Imports + `pyproject.toml`, 16 verts avec les deux commandes (prédictions justes)
- [x] 4. `compter_lignes` + tests (rouge sur `assert`, puis 20 verts ; cas mixte ajouté après une version fausse non détectée)
- [x] 5. `conftest.py` : factory fixture `creer_fichier` dans `tests/iterators/` (import de la fixture retiré après deux signalements)
- [x] 6. Total annoncé (20), suite verte
- [x] 7. Mutation (`+= 1` → `+= 2` : 2 échecs sur 4, prédits avec leurs valeurs)
- [x] Défense a / b / c / d (2026-12-28, quatre réponses justes) — **exercice terminé**
