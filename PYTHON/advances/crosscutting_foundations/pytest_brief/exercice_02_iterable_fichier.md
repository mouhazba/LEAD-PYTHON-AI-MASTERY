# Exercice 2 — un iterable sur fichier, testé avec fixtures, `tmp_path`, `parametrize`

> Donné le 2026-12-05. Note de référence : `pytest_brief.md` §6–9 (même dossier).

**Objectifs**
- Testing : fixtures, `tmp_path`, `parametrize` (vers 🔵).
- Iterators : critère 🟢 — écrire **sans indices** un iterable réutilisable
  sur un fichier.

**Fichiers** (dans `PYTHON/exercices/iterators/`) :
- `lignes_fichier.py` — la classe ;
- `test_lignes_fichier.py` — les tests.

> Partie A = critère d'évaluation Iterators : pas d'indice de conception
> tant que tu ne le demandes pas explicitement.

---

## Partie A — `LignesFichier(chemin)`

Un **iterable réutilisable** qui produit les lignes **non vides** d'un fichier
texte, **sans le saut de ligne et sans les espaces autour**.

```
contenu du fichier :      list(LignesFichier(chemin)) :
"  alpha \n"
"\n"                      ["alpha", "beta gamma"]
"beta gamma\n"
"   \n"
```

Contraintes :
1. Ré-itérable (plusieurs parcours du même objet) et boucles imbriquées
   indépendantes.
2. Le fichier n'est **ouvert que pendant un parcours**, et **fermé** ensuite
   (lecture paresseuse, `encoding="utf-8"`).
3. Fichier inexistant : décider du comportement (quoi, et **quand**).

### Étapes
1. En commentaire en tête de `test_lignes_fichier.py` : la liste des
   comportements (une affirmation vraie/fausse chacun).
2. Écrire les tests **avant** la classe, les voir rouges.
3. Écrire `LignesFichier`, suite verte.
4. Exigences de test :
   - au moins **une fixture** qui crée le fichier d'exemple dans `tmp_path`
     et renvoie son chemin ;
   - au moins **un test paramétré** sur plusieurs contenus de fichier
     (dont le fichier vide et un fichier de lignes blanches) ;
   - le cas fichier inexistant avec `pytest.raises`.
5. Deux mutations prouvant que deux tests différents peuvent échouer.
   **Après chaque retour arrière : toute la suite.**

## Partie B — refactor de `test_plage.py`

Les tests « nominal », « pas par défaut », « debut > fin », « debut == fin »,
« dépasse fin » ont la même forme. Les fusionner en **un** test paramétré.
Vérifier dans le rapport `-v` combien de tests sont exécutés, et qu'une
mutation fait toujours échouer le bon cas.

## Défense (en mots)
- **a.** Ouvrir le fichier dans `__init__` ou dans `__iter__` ? Conséquences
  sur la ré-itérabilité, la fermeture du fichier et le moment de l'erreur.
  Compare avec ton choix « fail fast » pour `pas=0` : même logique ou non ?
- **b.** Pourquoi `tmp_path` plutôt qu'un fichier versionné dans le dépôt ?
- **c.** Donne un cas où `parametrize` serait un **mauvais** choix.

---

## Suivi

> État au 2026-12-20 : classe `LignesFichier` écrite sans aide (générateur dans
> `__iter__`, `with` + `Path.open`), suite complète 16 verte (vérifiée par le
> mentor). Rouge initial vu, mais pour une seule raison (`TypeError`, classe
> vide). Test du comportement 6 par `mock_open` abandonné (le patch de
> `builtins.open` n'intercepte pas `Path.open` ; `with` sur un mock n'appelle
> pas `close`) → remplacé par `test_lecture_differee`, prouvé par mutation
> (lecture dans `__init__` → seul ce test échoue). 6b : fermeture garantie
> par `with`, jugée non observable simplement — juste.
> 2026-12-24 : `exists()` ajouté puis retiré (redondant avec `open()` ;
> TOCTOU / LBYL vs EAFP expliqués par le mentor, la 2ᵉ question n'ayant pas
> été répondue). Comportements réécrits en affirmations précises.
> Mutation 1 (`strip()` retiré) : 5 tests rouges (non ciblée, prédiction
> partielle). Mutation 2 (iterator stocké dans `__init__`) : exactement
> `test_multiple_iterations` + `test_nested_loop`, **prédits correctement**,
> reproduits par le mentor. Point de vigilance : les sorties collées ne
> montraient que `test_lignes_fichier.py` (7 tests) ; l'apprenant lançait
> aussi `python -m pytest PYTHON/exercices/iterators/` (16 verts) sans le
> coller. Habitude à garder : coller la sortie de la suite complète.
> 2026-12-26 : partie B faite. 5 tests fusionnés (`args` + unpacking, ids via
> `pytest.param`). En ajoutant les ids, 4 tests supprimés par erreur (12
> collectés au lieu de 16), non vu avant signalement ; restaurés. Mutation
> `pas=1` → `pas=2` : seul `pas_par_defaut` échoue, prédit correctement.
> 2026-12-27 : défense faite. `break` et b/c justes ; a incomplète (fermeture
> et moment de l'erreur non traités). **Exercice terminé.**

- [x] A1. Comportements (affirmations précises, au-dessus de chaque test)
- [x] A2–A3. Tests rouges → classe → vert
- [x] A4. Fixture + `tmp_path` + `parametrize` + fichier inexistant
- [x] A5. Deux mutations + suite complète (16 verts)
- [x] B. Refactor paramétré de `test_plage.py`
- [x] Défense a / b / c
