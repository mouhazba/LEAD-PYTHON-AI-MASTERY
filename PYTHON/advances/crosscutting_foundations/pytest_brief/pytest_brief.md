# pytest — l'essentiel (Phase A n°1)

> Note de référence, séance du 2026-11-21.
> Exercices associés (même dossier) : `exercice_01_tester_plage.md` (§1–5),
> `exercice_02_iterable_fichier.md` (§6–9, ajoutés le 2026-12-05).

**Cible : 🔵 Advanced** — concept transverse (valide tous les concepts suivants)
et faiblesse récurrente (tests qui ne peuvent pas échouer).

**Couvert ici** : `assert` + pytest, tester une exception, vérifier qu'un test
peut échouer (§1–5) ; fixtures, `tmp_path`, `parametrize` (§6–9).
**Différé** : doublures de test (mocks), `conftest.py`, scopes de fixtures,
layout `src/`.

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

---

## 6. Fixtures — préparer les données une seule fois

**Problème** : plusieurs tests répètent le même *Arrange* (créer un fichier,
un objet…). Copier-coller = duplication, et un oubli dans une copie fausse
un test.

**Définition** : une **fixture** est une fonction décorée par
`@pytest.fixture`. Un test la **demande en la nommant comme paramètre** ;
pytest l'appelle lui-même et passe le résultat au test (on parle
d'**injection de dépendance**, *dependency injection* — on retrouvera la même
idée dans FastAPI avec `Depends`).

```python
@pytest.fixture
def notes():
    return [10, 12, 14]

def test_moyenne(notes):          # pytest appelle notes() et injecte le résultat
    assert moyenne(notes) == 12
```

- Par défaut, la fixture est **ré-exécutée pour chaque test** : chaque test
  reçoit une valeur neuve → les tests restent **indépendants**.
- On n'appelle **jamais** une fixture soi-même (`notes()` dans le test) :
  on la demande en paramètre.
- Une fixture peut utiliser `yield` au lieu de `return` : le code après
  `yield` est le **nettoyage** (*teardown*) — même idée que
  `@contextmanager`.

## 7. `tmp_path` — un dossier temporaire par test

`tmp_path` est une fixture **fournie par pytest** : un `pathlib.Path` vers un
dossier **neuf et unique pour chaque test**.

```python
def test_lit_un_fichier(tmp_path):
    chemin = tmp_path / "donnees.txt"
    chemin.write_text("a b\nc\n", encoding="utf-8")
    ...
```

- Le dépôt n'est jamais pollué, aucun nettoyage à écrire.
- Pas de dépendance à un fichier qui existe « par hasard » sur ta machine :
  le test crée exactement les données dont il a besoin → reproductible.
- Une fixture peut elle-même demander `tmp_path` en paramètre.

## 8. `parametrize` — même test, plusieurs jeux de données

```python
@pytest.mark.parametrize("contenu, attendu", [
    ("a b\nc\n", 3),
    ("", 0),
    ("\n\n", 0),
])
def test_compter_mots(tmp_path, contenu, attendu):
    chemin = tmp_path / "f.txt"
    chemin.write_text(contenu, encoding="utf-8")
    assert compter_mots(chemin)["mots"] == attendu
```

- Chaque tuple devient **un test séparé** dans le rapport : un cas qui échoue
  n'empêche pas les autres et on voit lequel (`test_compter_mots[-0]`…).
- Les noms dans la chaîne (`"contenu, attendu"`) = noms des paramètres du test.
- **Quand ne pas l'utiliser** : quand les cas demandent une logique ou des
  `assert` différents → ce sont des comportements différents → tests séparés.
  `parametrize` factorise des **données**, pas des comportements.

## 9. Erreurs classiques (fixtures / fichiers)

| Erreur | Conséquence | Correction |
|---|---|---|
| Appeler la fixture dans le test (`notes()`) | Erreur pytest | La demander en paramètre |
| État partagé au niveau module (liste globale modifiée par les tests) | Les tests dépendent de leur ordre | Fixture (valeur neuve par test) |
| Fichier de test écrit dans le dépôt / chemin relatif | Pollution, test qui dépend du dossier courant | `tmp_path` |
| `parametrize` avec des cas de nature différente | Test illisible, échec ambigu | Tests séparés |


## 10. Layout `src/` + `tests/`

**Problème** : code et tests mélangés dans un dossier → on ne sait plus ce
qui est livré et ce qui sert à vérifier. Un projet sépare les deux :

```
mon_projet/
├── pyproject.toml        # configuration du projet (dont pytest)
├── src/
│   └── boutique/         # le package : le code livré
│       ├── __init__.py
│       └── prix.py
└── tests/                # les tests
    ├── conftest.py
    └── test_prix.py
```

Dans un test, on importe depuis le **package**, jamais depuis `src` :
`from boutique.prix import total`.

## 11. Comment pytest trouve le code

`import boutique` cherche dans les dossiers listés par `sys.path`.

- Par défaut, pytest y ajoute le dossier **du fichier de test** (s'il n'a pas
  de `__init__.py`). Un module voisin du test est donc trouvé ; un module
  rangé dans `src/` ne l'est pas → `ModuleNotFoundError`.
- On déclare `src` dans `pyproject.toml` :

```toml
[tool.pytest.ini_options]
pythonpath = ["src"]
testpaths = ["tests"]
```

`pythonpath` : dossiers ajoutés à `sys.path`, pour pytest seulement.
`testpaths` : où chercher les tests si on ne donne pas de chemin.

## 12. `conftest.py` — partager des fixtures

Une fixture écrite dans `tests/conftest.py` est disponible dans **tous** les
tests de ce dossier et de ses sous-dossiers.

- **On ne l'importe jamais** : pytest charge ce fichier lui-même, et le test
  demande la fixture en paramètre, comme d'habitude.
- Une fixture utilisée par **un seul** fichier reste dans ce fichier.
