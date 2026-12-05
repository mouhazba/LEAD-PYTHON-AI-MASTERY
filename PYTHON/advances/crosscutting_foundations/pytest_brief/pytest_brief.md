# pytest — l'essentiel (Phase A n°1)

> Note de référence, séance du 2026-11-21.
> Exercice associé : `exercice_01_tester_plage.md` (même dossier) ; tests : `PYTHON/exercices/iterators/test_plage.py`

**Cible : 🔵 Advanced** — concept transverse (valide tous les concepts suivants)
et faiblesse récurrente (tests qui ne peuvent pas échouer).

**Couvert ici** : `assert` + pytest, tester une exception, vérifier qu'un test
peut échouer.
**Différé** (exercices suivants) : fixtures, `tmp_path`, `parametrize`,
doublures de test (mocks), `conftest.py`, layout `src/`.

---

## 1. L'idée de base

Un **test** est un petit programme qui appelle ton code avec une entrée connue
et **vérifie automatiquement** que le résultat est celui attendu. Sinon, il
**échoue bruyamment**.

- `print` → affiche ; c'est **toi** qui dois lire et juger.
- `assert` → **décide tout seul**. Un test doit pouvoir tourner 500 fois sans
  que personne le regarde, et ne crier qu'en cas de problème.

> **Règle d'or : un test n'a de valeur que s'il peut échouer.**
> Un test que tu n'as jamais vu échouer n'a encore rien prouvé.

### Structure d'un test : Arrange / Act / Assert

1. **Arrange** — préparer les données ;
2. **Act** — appeler le code testé (une seule action) ;
3. **Assert** — vérifier le résultat.

---

## 2. pytest en 4 règles

pytest est un **test runner** (exécuteur de tests) : il trouve tes tests, les
lance et fait un rapport.

1. **Découverte automatique** : fichiers `test_*.py`, fonctions `test_*`.
2. **`assert` Python normal** : pas de méthode spéciale. En cas d'échec, pytest
   affiche le détail des deux côtés de la comparaison.
3. **Chaque test est indépendant** : un échec n'empêche pas les autres de
   tourner (contrairement à une suite d'`assert` dans un script, qui s'arrête
   au premier).
4. **Tester une exception** : `with pytest.raises(TypeErreur, match="...")`.
   C'est un **context manager** : son `__exit__` fait échouer le test si
   **aucune** exception (ou la mauvaise) n'est levée. `match` est une regex
   cherchée dans le message.

### Lancer les tests

```bash
python -m pytest -v PYTHON/exercices/iterators
```

- `python -m` → garantit d'utiliser le Python (et le pytest) **du venv**.
  Effet sur les imports : vu en Phase A n°2.
- `-v` → affiche chaque test individuellement (verbose).

---

## 3. Exemple

```python
# stats.py
def moyenne(notes):
    if not notes:
        raise ValueError("liste de notes vide")
    return sum(notes) / len(notes)
```

```python
# test_stats.py
import pytest
from stats import moyenne          # on importe le VRAI code, on ne le recopie pas

def test_moyenne_de_plusieurs_notes():
    notes = [10, 12, 14]           # Arrange
    resultat = moyenne(notes)      # Act
    assert resultat == 12          # Assert

def test_moyenne_liste_vide_leve_valueerror():
    with pytest.raises(ValueError, match="vide"):
        moyenne([])
```

---

## 4. Vérification par mutation (mutation check)

Pour prouver qu'un test peut échouer :

1. introduire **volontairement** un bug dans le code testé ;
2. lancer pytest : le **bon** test doit devenir rouge, **pour la bonne raison** ;
3. remettre le code correct.

Exemple : `return sum(notes) / (len(notes) + 1)` →

```
FAILED test_stats.py::test_moyenne_de_plusieurs_notes
    assert 9.0 == 12
```

---

## 5. Erreurs classiques

| Erreur | Pourquoi c'est faux | Correction |
|---|---|---|
| Recopier le code dans le test | On teste la copie, pas le vrai code | `from module import ...` |
| `assert` dans un `except` | Si l'exception n'arrive pas, l'`assert` ne s'exécute jamais → le test passe quand même | `pytest.raises` |
| `print` au lieu d'`assert` | Personne ne juge le résultat | `assert` |
| Tautologie (`assert f(x) == f(x)`, attendu calculé comme le code) | Toujours vrai | Valeur attendue écrite à la main |
| Plusieurs comportements dans un test | Au premier échec, on ne sait plus ce qui est cassé | 1 test = 1 comportement, le nom le dit |

> Les trois premières ont déjà été rencontrées dans mes exercices
> (Context managers, 2026-11-08 → 2026-11-21).
