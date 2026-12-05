# Exercice 1 — tester `Plage1` avec pytest

> Donné le 2026-11-21. Note de référence : `pytest_brief.md` (même dossier).

**Objectifs** : écrire de vrais tests pytest qui peuvent échouer ;
consolider Iterators (🟡 → 🟢) au passage.

**Code testé** : `PYTHON/exercices/iterators/plage_2.py` (`Plage1`)
**Fichier de tests** : `PYTHON/exercices/iterators/test_plage.py`
(à côté du code testé, pour que `from plage_2 import Plage1` fonctionne —
voir Phase A n°2 Imports).

---

## Étapes

### 0. Installation
Dans le `.venv` racine : installer pytest et mettre à jour `requirements.txt`.

### 1. Avant de coder
Lister les comportements de `Plage1` qui méritent un test
(une affirmation vraie/fausse par comportement, sans code).

### 2. Écrire les tests
Un test par comportement, nom explicite. Supprimer les `assert` au niveau
module de `plage_2.py`.

### 3. Nouveau comportement : `Plage1(0, 6, 0)`
Décider du comportement attendu, écrire **d'abord** le test, le voir
échouer, **puis** modifier `Plage1`.

### 4. Mutation
Pour deux tests : introduire un bug qui fait échouer ce test, montrer la
sortie pytest, remettre le code correct — **puis relancer toute la suite**.

### 5. Défense (en mots)
- **a.** Pourquoi `list(Plage1(0,6,2))` sur deux objets neufs ne prouve pas
  la ré-itérabilité ?
- **b.** `pas=0` : erreur à la construction ou à l'itération ? Justifier.

---

## Suivi

- [x] 0. Installation — pytest 9.2.0, `requirements.txt` à jour.
- [x] 1. Comportements — 8 comportements ; erreurs corrigées en route
      (cible `zip`/`.items()` au lieu de `Plage1` ; « se partagent » au lieu
      de « curseurs indépendants »).
- [x] 2. Tests — 8 tests + test « iterator à curseur partagé » (initiative) ;
      test « fin exclue » retiré car redondant avec nominal et `debut == fin`.
- [x] 3. `pas=0` — rouge `DID NOT RAISE ValueError` → vert ; `ValueError`
      levée dans `__init__`.
- [x] 4. Mutations — `+= self.pas + 1` (nominal rouge) et curseur unique
      stocké dans `Plage1` (ré-itérable rouge). Retour arrière d'abord
      incomplet (`AttributeError`, régression attrapée par le test 8),
      corrigé ; suite complète : 9 passed.
- [x] 5. Défense — b : fail fast. a : le test sur deux objets neufs
      passerait avec un `Plage1` cassé → un test ne prouve un comportement
      que s'il peut échouer quand ce comportement est absent.

**Exercice terminé le 2026-12-05.**

## Limites connues (différées)

- Pas négatif : `Plage1(0, 6, -1)` boucle à l'infini ; `Plage1(6, 0, -2)`
  renvoie `[]` alors que `range(6, 0, -2)` donne `[6, 4, 2]`. Décision à
  prendre : supporter (condition d'arrêt selon le signe) ou refuser
  (`ValueError`).
