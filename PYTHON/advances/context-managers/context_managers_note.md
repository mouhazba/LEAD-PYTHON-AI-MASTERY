# Context managers — fiche de révision

> Démarré le 2026-10-28 · cible 🔵 Advanced
>
> **Différé volontairement** : `async with` (`__aenter__` / `__aexit__`, avec Async Python),
> `contextlib.ExitStack`, `ContextDecorator`, réentrance.

---

## 1. Intuition

Beaucoup de code suit le schéma **acquérir → utiliser → libérer, quoi qu'il arrive**.
Exemples : ouvrir/fermer un fichier, prendre/relâcher un lock, démarrer une transaction
puis `commit` / `rollback`.

La solution manuelle est `try/finally` :

```python
f = open(chemin, encoding="utf-8")
try:
    traiter(f)
finally:
    f.close()
```

Un context manager **met ce `try/finally` dans un objet réutilisable** : celui qui
l'utilise écrit `with`, et il ne peut plus oublier la libération.

---

## 2. Définition précise

Un context manager est un objet qui implémente deux méthodes :

| Méthode | Appelée | Rôle |
|---|---|---|
| `__enter__(self)` | à l'entrée du bloc | acquiert la ressource ; **sa valeur de retour est liée à la variable après `as`** |
| `__exit__(self, exc_type, exc_value, traceback)` | à la sortie du bloc, **toujours** (sortie normale, exception, `return`, `break`) | libère la ressource ; peut inspecter l'exception |

### Ce que fait `with mgr as x: BODY` (version simplifiée)

```python
x = mgr.__enter__()
try:
    BODY
except BaseException as e:
    if not mgr.__exit__(type(e), e, e.__traceback__):
        raise                 # __exit__ a renvoyé une valeur falsy → l'exception continue
else:
    mgr.__exit__(None, None, None)
```

### Trois conséquences

1. **`as` reçoit le retour de `__enter__`, pas forcément le manager.**
   `open()` renvoie `self`, donc `f` est le fichier. Ce n'est pas une règle :
   `threading.Lock().__enter__()` renvoie `True`.
2. **Si `__exit__` renvoie une valeur truthy, l'exception est supprimée.**
   Si elle renvoie `None` (le cas par défaut), l'exception se propage.
   Renvoyer `True` par erreur fait donc disparaître les bugs silencieusement.
3. Pour une sortie normale, les trois arguments valent `None`.
   `__exit__` sait donc **comment** le bloc s'est terminé, ce que `finally` ne sait pas.

---

## 3. Petit exemple : version classe

```python
class Indentation:
    def __init__(self):
        self.niveau = 0

    def __enter__(self):
        self.niveau += 1
        return self

    def __exit__(self, exc_type, exc_value, tb):
        self.niveau -= 1
        # pas de return → None → les exceptions se propagent

ind = Indentation()
with ind:
    with ind:
        print(ind.niveau)   # 2
print(ind.niveau)           # 0, même si une exception avait été levée dedans
```

---

## 4. Exemple réaliste : transaction

Ici, `__exit__` **utilise** l'information sur l'exception :

```python
class Transaction:
    def __init__(self, connexion):
        self.connexion = connexion

    def __enter__(self):
        return self.connexion.cursor()

    def __exit__(self, exc_type, exc_value, tb):
        if exc_type is None:
            self.connexion.commit()
        else:
            self.connexion.rollback()
        return False   # explicite : on ne supprime JAMAIS l'erreur métier
```

> ⚠️ C'est ce que fait `with sqlite3.connect(...) as conn:` dans la bibliothèque standard.
> Il **ne ferme pas** la connexion, il gère seulement la transaction. C'est un piège classique.

---

## 5. Version générateur : `@contextlib.contextmanager`

S'appuie sur les générateurs et les décorateurs :

```python
from contextlib import contextmanager

@contextmanager
def transaction(connexion):
    curseur = connexion.cursor()      # ← équivaut à __enter__
    try:
        yield curseur                 # ← valeur liée à `as` ; le corps du with s'exécute ICI
    except BaseException:
        connexion.rollback()          # ← chemin exception
        raise                         # on la relance : pas de suppression
    else:
        connexion.commit()            # ← chemin normal
```

**Mécanique** : si le corps du `with` lève une exception, `contextmanager`
**réinjecte cette exception dans le générateur, au niveau du `yield`** (via `gen.throw(...)`).
Le `try` doit donc **entourer le `yield`**.

### Classe vs `@contextmanager`

| | Classe (`__enter__` / `__exit__`) | `@contextmanager` |
|---|---|---|
| Concision | plus verbeuse | courte, lecture linéaire avant/après `yield` |
| État exposé | naturel (attributs de `self`) | il faut `yield` un objet qui portera l'état |
| Réutilisable plusieurs fois | oui, si l'état est réinitialisé dans `__enter__` | un nouvel appel de la fonction crée un nouveau générateur à chaque `with` |
| Piège principal | `return True` dans `__exit__` | oublier le `try/finally` autour du `yield` |

---

## 6. Erreurs fréquentes

| Erreur | Conséquence |
|---|---|
| `yield` sans `try/finally` autour dans un `@contextmanager` | si le corps lève une exception, le code après `yield` **ne s'exécute jamais** et la ressource fuit |
| `__exit__` qui renvoie `True` « pour être tranquille » | toutes les exceptions sont avalées, les bugs deviennent invisibles |
| `except Exception: pass` dans un `@contextmanager` | même effet : suppression silencieuse |
| Croire que `as x` donne le manager | faux en général : on obtient le retour de `__enter__` |
| Plus d'un `yield` dans un `@contextmanager` | `RuntimeError: generator didn't stop` |
| Acquérir la ressource **avant** le `try`, puis tomber sur une erreur entre l'acquisition et le `try` | fuite ; garder la fenêtre entre les deux minimale |

---

## 7. Liens avec les concepts déjà vus

- **Exceptions** : `__exit__` est un `finally` qui connaît l'exception.
  Le translation pattern (`raise ErreurMetier(...) from e`) peut se placer dans `__exit__`.
- **Générateurs** : `@contextmanager` est un générateur à un seul `yield`, piloté de l'extérieur.
- **Décorateurs** : `@contextmanager` est un décorateur qui transforme une fonction génératrice
  en fabrique de context managers.
- **Files** : `with open(...)` est le premier context manager utilisé.
- **Iterators** : l'objet fichier est à la fois un iterator **et** un context manager.
  Ce sont deux protocoles distincts.

---

## 8. Dans le monde réel

- `open()`, `threading.Lock`, `tempfile.TemporaryDirectory`, `unittest.mock.patch`
- `sqlite3`, `Session` SQLAlchemy (transactions)
- `contextlib.suppress(...)` : suppression d'exception **explicite et ciblée**
- Fixtures `pytest` avec `yield` (même modèle : setup → `yield` → teardown)
- FastAPI : dépendances avec `yield`, `lifespan` de l'application

---

## 9. Exercice 1

### Partie A : prédictions (sans exécuter, une phrase de justification par réponse)

```python
from contextlib import contextmanager

@contextmanager
def ressource(nom):
    print(f"ouvre {nom}")
    yield nom.upper()
    print(f"ferme {nom}")

# A1
with ressource("db") as r:
    print(r)

# A2
try:
    with ressource("cache"):
        raise ValueError("boom")
except ValueError:
    print("attrapée")
```

- **A1** Qu'est-ce qui s'affiche, et dans quel ordre ?
- **A2** Qu'est-ce qui s'affiche ? Est-ce que `"ferme cache"` apparaît ? Si non, quelle modification minimale corrige le problème ?
- **A3** Dans `Indentation`, si `__exit__` faisait `return True`, que deviendrait une `ZeroDivisionError` levée dans le bloc ?

### Partie B : `Minuteur(nom)` (fichier `PYTHON/exercices/context_managers/minuteur.py`)

Deux versions : une classe, puis une fonction `@contextmanager`.

Contrat :

- mesure la durée du bloc avec `time.perf_counter()` ;
- à la sortie, affiche `"[nom] 0.123s"`, **y compris si le bloc lève une exception** ;
- **ne supprime jamais** l'exception ;
- après le bloc, la durée est accessible : `with Minuteur("x") as m: ...` puis `m.duree`.

Tests (ils doivent pouvoir échouer) :

1. `duree` est renseignée après un bloc normal ;
2. une exception levée dans le bloc **se propage** (`try/except` dans le test) **et** `duree` est quand même renseignée.

**Question de conception, à poser avant la version `@contextmanager`** : avec un générateur,
*quel objet* faut-il `yield` pour que `m.duree` existe *après* le bloc, alors que la durée
n'est connue qu'à la fin ?


---

## 10. Exercice 1 — corrigé et synthèse (2026-11-03)

### Réponses partie A

- **A1** : `ouvre db` → `DB` → `ferme db`. Le générateur se met en pause au `yield` ;
  `"DB"` est lié à `r` par `as`, c'est le `print(r)` du corps du `with` qui l'affiche.
- **A2** : `ouvre cache` → `attrapée`. `"ferme cache"` n'apparaît pas : l'exception est
  réinjectée au `yield`, et le code après n'est jamais atteint. Correction : `try/finally`
  autour du `yield` → `ouvre cache` → `ferme cache` → `attrapée` (`finally` nettoie **sans**
  supprimer l'exception).
- **A3** : l'exception est avalée. `__exit__` renvoie une valeur truthy → `with` considère
  l'exception comme traitée → l'exécution reprend **après** le bloc `with` (le reste du bloc
  est sauté).

### Pourquoi, sans `try/finally`, l'exception n'est-elle pas perdue ?

1. Le corps du `with` lève `ValueError`. `with` appelle `__exit__` de l'objet créé par
   `@contextmanager`.
2. Ce `__exit__` fait `gen.throw(exc)` : la `ValueError` est **levée à l'endroit du `yield`**,
   à l'intérieur du générateur.
3. Rien ne l'attrape dans le générateur → elle remonte hors du générateur → `__exit__`
   reconnaît la même exception et renvoie `False` → `with` la relance.

**La propagation est le comportement par défaut ; `try/finally` n'ajoute que le nettoyage.**
Sans `try/finally`, on ne perd pas l'exception, on perd le **nettoyage** (fuite de ressource).

Cas symétriques à connaître :

| Ce que fait le générateur après le `throw` | Résultat |
|---|---|
| ne l'attrape pas | l'exception se propage (nettoyage perdu sans `finally`) |
| `try/finally` | nettoyage **puis** propagation ✅ |
| l'attrape et se termine (`except: pass`) | `__exit__` renvoie `True` → **exception supprimée** ⚠️ |
| l'attrape et fait un 2e `yield` | `RuntimeError: generator didn't stop after throw()` |

### Ce que l'expérience des bugs a montré

| Bug | `assert exception_propagee` | `assert duree is not None` |
|---|---|---|
| A : `return True` dans `__exit__` | ❌ exception avalée | ✅ |
| B : pas de `try/finally` autour du `yield` | ✅ propagation par défaut | ❌ nettoyage non exécuté |

Chaque bug n'est détecté que par **une** assertion → un test d'exception doit vérifier
**deux choses distinctes** : la propagation **et** le nettoyage.
Et un test doit pouvoir échouer (version boguée) **et** passer (version correcte).

### Version attendue — classe

```python
import time


class Minuteur:
    def __init__(self, nom):
        self.nom = nom
        self.duree = None
        self._debut = None

    def __enter__(self):
        self._debut = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc_value, tb):
        self.duree = time.perf_counter() - self._debut
        print(f"[{self.nom}] {self.duree:.3f}s")
        return False  # ne jamais supprimer l'exception


# Test 1 : bloc normal
with Minuteur("normal") as m:
    sum(range(100_000))
assert m.duree is not None

# Test 2 : exception propagée ET durée mesurée
exception_propagee = False
try:
    with Minuteur("exception") as m:
        raise ValueError("boom")
except ValueError:
    exception_propagee = True
assert exception_propagee, "ValueError aurait dû sortir du with"
assert m.duree is not None
print("OK classe")
```

### Version attendue — `@contextmanager`

```python
import time
from contextlib import contextmanager


class EtatMinuteur:
    def __init__(self, nom):
        self.nom = nom
        self.duree = None


@contextmanager
def minuteur(nom):
    etat = EtatMinuteur(nom)
    debut = time.perf_counter()
    try:
        yield etat
    finally:
        etat.duree = time.perf_counter() - debut
        print(f"[{etat.nom}] {etat.duree:.3f}s")


# Test 1 : bloc normal
with minuteur("normal") as m:
    sum(range(100_000))
assert m.duree is not None

# Test 2 : exception propagée ET durée mesurée
exception_propagee = False
try:
    with minuteur("exception") as m:
        raise ValueError("boom")
except ValueError:
    exception_propagee = True
assert exception_propagee, "ValueError aurait dû sortir du with"
assert m.duree is not None
print("OK générateur")
```

### Choix de conception à retenir

- `as` est lié **avant** l'exécution du corps → `m` existe même si le bloc lève tout de suite.
- `duree = None` plutôt que `0.0` : on vérifie « mesuré » (`is not None`) et non
  « strictement positif », ce qui dépend de la précision de l'horloge.
- Version générateur : on `yield` une **référence** vers un objet mutable ; le `finally`
  le complète après le bloc, et `m` voit la modification car c'est le même objet.
- `return False` explicite dans `__exit__` : l'intention « ne jamais supprimer » est lisible.
