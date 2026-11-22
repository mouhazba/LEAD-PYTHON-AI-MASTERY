# Iterators — fiche de révision

## 1. Les deux rôles

| | Méthodes | Rôle | Réutilisable ? |
|---|---|---|---|
| **Iterable** | `__iter__()` → renvoie un **nouvel** iterator | la *source* / la *définition* (« je peux être parcouru ») | oui, chaque `iter()` donne un nouveau curseur |
| **Iterator** | `__next__()` → élément suivant ou `StopIteration`<br>`__iter__()` → `return self` | le *curseur* : retient la position courante | non, une fois épuisé il reste épuisé |

- Tout iterator est iterable (`__iter__` renvoie `self`), l'inverse est faux.
- `iter(obj)` → `obj.__iter__()` ; `next(it)` → `it.__next__()` ; `next(it, defaut)` évite l'exception.
- Un iterable ne *contient* pas forcément ses données : `range(0, 10**9)` les **calcule** à la demande.

Exemples (bibliothèque standard) :

- iterables réutilisables : `list`, `tuple`, `str`, `dict`, `set`, `range`, `dict.items()` (une *view*)
- iterators à usage unique : `iter([1, 2])`, `zip(...)`, `map(...)`, `filter(...)`, `enumerate(...)`,
  un générateur, **l'objet fichier `f`** renvoyé par `open()` (le `with` n'est que le context manager, pas l'iterator)

## 2. Ce que fait `for`

```python
it = iter(data)
while True:
    try:
        x = next(it)
    except StopIteration:   # fin normale, pas une erreur
        break
    ...
```

## 3. La règle essentielle

> L'**état du parcours** (la position) doit appartenir **au parcours**, jamais à l'iterable.
> Chaque appel à `__iter__` doit créer un curseur **neuf et indépendant**.

Deux façons de violer cette règle (même bug, deux formes) :

```python
# (a) l'iterable se renvoie lui-même → un seul curseur partagé
def __iter__(self):
    return self

# (b) le générateur modifie l'iterable → la position est stockée dans self, donc partagée
def __iter__(self):
    while self.debut < self.fin:
        yield self.debut
        self.debut += self.pas      # ❌ détruit la définition
```

Symptômes : le second `list(obj)` renvoie `[]` ; les boucles imbriquées s'arrêtent trop tôt.

Où doit vivre la position :

- iterator écrit à la main → un **attribut de l'objet iterator** (`self.courant`), car une variable
  locale de `__next__` est perdue à la fin de chaque appel ;
- générateur → une **variable locale de `__iter__`**, conservée par le générateur entre deux `yield`.

## 4. Les trois façons de rendre une classe iterable

```python
# (a) iterable + iterator séparés (explicite)
class Plage1:
    def __init__(self, debut, fin, pas=1):
        self.debut, self.fin, self.pas = debut, fin, pas
    def __iter__(self):
        return Plage1Iterator(self.debut, self.fin, self.pas)

class Plage1Iterator:
    def __init__(self, debut, fin, pas):
        self.courant, self.fin, self.pas = debut, fin, pas
    def __iter__(self):
        return self
    def __next__(self):
        if self.courant >= self.fin:
            raise StopIteration
        valeur = self.courant       # mémoriser...
        self.courant += self.pas    # ...puis avancer
        return valeur

# (b) __iter__ comme générateur (idiomatique, choix par défaut)
class Plage2:
    def __iter__(self):
        courant = self.debut
        while courant < self.fin:
            yield courant
            courant += self.pas

# (c) délégation à une collection interne
def __iter__(self):
    return iter(self._elements)
```

## 5. Générateur ou classe iterator ?

**Par défaut : le générateur (b) ou la délégation (c).** Python gère l'état, `__next__`,
`__iter__` et `StopIteration` à ta place. Moins de code manuel = moins de bugs de gestion d'état.

**Classe iterator écrite à la main (a) seulement si l'iterator doit être un vrai objet :**

- méthodes supplémentaires : `peek()` (voir le suivant sans avancer), `restants()`, `reset()` ;
- état à inspecter ou modifier de l'extérieur pendant le parcours (ex. exposer la ligne
  courante d'un parser pour les messages d'erreur) ;
- besoin de sérialiser l'iterator (`pickle`), impossible avec un générateur.

## 6. Pièges

1. `return self` dans `__iter__` d'une classe qui représente une collection.
2. Modifier `self` dans un générateur `__iter__` (même bug).
3. Oublier `StopIteration` → boucle infinie.
4. Parcourir deux fois un `zip`, un `map` ou un fichier.
5. Confondre iterable et indexable : un `set` ou un fichier ne supporte pas `obj[0]`.
6. `zip` apparie élément par élément (et s'arrête au plus court) ; le produit cartésien,
   c'est `itertools.product`.

## 7. Leçon de méthode (tirée de l'exercice `plage`)

Un test qui passe ne prouve rien s'il ne **peut pas échouer** sur le bug visé :

- un seul cas de test → du code « sur mesure » avec des valeurs codées en dur passe quand même ;
- `list(Plage(...))` deux fois crée **deux objets** : ça ne teste pas la ré-itérabilité.
  Il faut `p = Plage(...)` puis `list(p)` deux fois **sur le même objet**.
