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

> État au 2026-12-17 : `lignes_fichier.py` et `test_lignes_fichier.py`
> commités en cours de travail (`3209d61`) ; suite : 1 test rouge
> (`test_nombre_linges`), 9 verts. Pas encore revu par le mentor.

- [ ] A1. Comportements
- [ ] A2–A3. Tests rouges → classe → vert
- [ ] A4. Fixture + `tmp_path` + `parametrize` + fichier inexistant
- [ ] A5. Deux mutations + suite complète
- [ ] B. Refactor paramétré de `test_plage.py`
- [ ] Défense a / b / c
