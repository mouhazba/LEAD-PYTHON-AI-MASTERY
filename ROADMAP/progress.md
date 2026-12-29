# My Lead Python / AI Progress

## Python

- [x] Core syntax
- [x] Functions
- [x] Lists
- [x] tuple
- [~] Dictionnaires (dict) — 🟢 Competent séances du 2026-08-22 et 2026-08-25
- [ ] Dictionnaires imbriqués / fusion (`|`, `.update()`) — en attente depuis le 2026-08-22
- [~] Sets — 🟢 Competent séance du 2026-08-29
- [ ] Set comprehension — en attente depuis le 2026-09-02
- [~] comprehensions — 🟢 Competent séance du 2026-09-02
- [x] Exceptions — 🔵 Advanced séances du 2026-09-06 au 2026-09-16 (mécanique, translation pattern, revue de code, propagation multi-couches)
- [x] Generators — 🔵 Advanced séance du 2026-09-19/20 (yield, protocole itérateur/StopIteration, épuisement, générateurs infinis + itertools.islice, pipeline de générateurs, anti-pattern argument par défaut mutable)
- [x] *args-**kwargs — 🟢 Competent séance du 2026-09-17 (mécanique + rationale wrapper générique)
- [x] lambda — 🟢 Competent séance du 2026-09-17 (déjà solide au diagnostic)
- [x] Decorators — 🔵 Advanced séance du 2026-09-17 (empilement, propagation `@wraps`, décoration de méthodes, anti-pattern `lru_cache`/self, revue de code `retry` avec chaînage `from e`)
- [x] Files — 🟢 Competent séance du 2026-10-16 (lecture paresseuse `readline()`/walrus vs `read()` eager déjà vue le 2026-10-02 ; exercice `compter_mots`/`ecrire_rapport` : contrat de retour respecté après une déviation corrigée seul, choix de mode `"w"` vs `"a"` raisonné et justifié en mots propres, `with`+`encoding` systématiques). Différé volontairement (réemploi prévu en projet) : itération directe `for line in f`, gestion d'un fichier absent par exception plutôt que `if exists()`, autres modes (`"r+"`, `"x"`, binaire).
- [x] Modules — 🟢 Competent séance du 2026-10-16/18 : refactor réel de `PYTHON/projects/v_001_intermediare/resolution.py` (~270 lignes) en 6 modules (`exceptions.py`, `parser.py`, `extractions.py`, `traduction.py`, `validations.py`, `pipeline.py`) + `main.py`. Mécanique de `import`/`from...import`, `sys.path`, `__name__`/`"__main__"` expliquées puis appliquées correctement. Critère anti-cycle ("dépendance partagée → troisième module importé par les deux") appliqué deux fois par l'apprenant lui-même (exceptions, puis `extracteur_path`/dicts de dispatch), sans qu'on le redise la seconde fois. Pipeline testé, s'exécute sans erreur d'import.
- [x] Packages — 🟢 Competent séance du 2026-10-18 : même projet transformé en package réel (`__init__.py` vide, décidé après avoir évalué correctement qu'aucun import externe n'en avait besoin — pas de façade construite sans besoin). Imports absolus convertis en imports relatifs (`from .module import ...`) dans les 5 fichiers. Testé dans les deux sens : `python -m PYTHON.projects.v_001_intermediare.main` depuis la racine fonctionne, `python main.py` depuis le dossier échoue avec `ImportError: attempted relative import with no known parent package` — comprend pourquoi (pas de parent package connu hors `-m`).
- [x] Virtual Environments — 🟢 Competent séance du 2026-10-19 : `python3 -m venv`, activation, `pip install`, `pip freeze > requirements.txt` exécutés correctement. Deux erreurs réelles rencontrées et comprises : (1) venv nommé `.env` au lieu de `.venv` — confusion de convention avec les fichiers de variables d'environnement, corrigée après signalement ; (2) venv **renommé** après coup (`mv .env .venv`) plutôt que recréé — a cassé `bin/pip` (shebang à chemin absolu figé à la création, pointant vers l'ancien chemin), diagnostiqué concrètement (`bad interpreter`), conclusion correcte retenue : un venv n'est pas déplaçable, il faut le recréer. `.gitignore` corrigé (typo `__pycache__`, ajout explicite de `.venv/` en plus du `.gitignore` auto-généré à l'intérieur du venv lui-même).

Level: 🟡 Intermediate

## Ordre d'apprentissage (validé le 2026-11-21)

Phase A — Fondations transverses → Phase B — OOP → Phase C — Python avancé
→ Design Patterns → FastAPI → suite du roadmap.

Principes : prérequis d'abord ; Testing en tête car faiblesse transverse
(tests qui ne peuvent pas échouer) ; chaque concept suivant est validé par
de vrais tests pytest.

---

## Python Advance — acquis

- [x] Modules — voir section "Python" ci-dessus
- [x] Package — voir section "Python" ci-dessus
- [x] Virtual Environments — 🟢 Competent séance du 2026-10-19 (voir section "Python" ci-dessus)
- [x] Context managers — 🔵 Advanced séance du 2026-10-28 → 2026-11-21 : ex.1 `Minuteur` (classe + `@contextmanager`), ex.2 `Transaction` sqlite3 (commit/rollback selon `exc_type`, traduction `from`), ex.3 revue de code `REVIEW/context_manager_review/` : swallow + `close()` hors `finally` (`connexion_db`) ; verrou non exclusif `"w"` → `open(..., "x")` atomique, acquisition dans `__init__`, `return True` (`VerrouFichier`). Prédiction juste sans exécuter : `__exit__` non appelé si `__enter__` échoue → nettoyage dans `__enter__` lui-même, implémenté. `VerrouDejaPrisError(...) from exc`, masquage d'exception dans `__exit__` évité (`raise` seulement si `exc_type is None`). Défense ownership `connexion_db` vs `Transaction` argumentée. Réserves : problème principal du verrou trouvé après une question guidée ; confusion verbale `__enter__`/`__exit__` récurrente (code juste). Faiblesse transverse **tests** (à traiter dans Testing) : tests inversés à deux reprises, affirmations par `print`, test 4 qui exerce une copie du code (ne peut pas échouer — vérifié par mutation). Différé : `async with`, `ExitStack`, `ContextDecorator`, réentrance.
- [x] Iterators — 🟢 Competent le 2026-12-27 (cible atteinte) : exercice pytest 2, `LignesFichier` (iterable réutilisable sur fichier, générateur dans `__iter__`) écrit sans indice de conception ; mutation « iterator stocké dans `__init__` » conçue par l'apprenant, les deux tests en échec prédits exactement ; fermeture du fichier après `break` expliquée correctement. Historique — 🟡 Developing séance du 2026-10-21/28 : distinction iterable/iterator expliquée correctement en mots propres ; `Plage1` (iterator manuel) et `Plage2` (`__iter__` générateur) finalement correctes et ré-itérables, mais après 3 itérations guidées — valeurs codées en dur, puis curseur stocké dans `self` du générateur (piège du curseur partagé reproduit après explication), tests affaiblis deux fois (un seul cas ; `list(Plage(...))` sur objets neufs au lieu du même objet). Défense générateur vs classe iterator non produite seul. Note : `PYTHON/notes/data_structures/iterators/iterators_note.md`. Pour 🟢 : exercice autonome court (iterable réutilisable sur un fichier) sans indices. **2026-10-28 : consolidation reportée à la demande de l'apprenant** (priorité au rythme) — reste 🟡 ; à réinvestir dans les exercices `Context managers` (générateur + `with` sur fichier). **Plan 2026-11-21 : consolidation 🟡 → 🟢 intégrée à la Phase A**, comme premier sujet d'exercice pytest (tester un iterable réutilisable). **2026-12-05 : renforcé, reste 🟡** — exercice pytest 1 : ré-itérabilité testée sur le même objet, test iterator à curseur partagé ajouté seul, mutation « curseur unique » comprise ; mais simulation du curseur partagé fausse au premier essai. Critère 🟢 (iterable sur fichier, sans indices) reporté à l'exercice pytest 2.
- [~] pip — pratiqué en passant (`pip install`, `pip freeze`), pas encore couvert pour lui-même

---

## Phase A — Fondations transverses

1. - [ ] **Testing (pytest)** — cible 🔵. Section "Software Engineering" ci-dessous. Faiblesse prioritaire.
2. - [x] **Imports (avancé)** — 🟢 Competent le 2026-12-28 (cible atteinte), exercice pytest 3 : effet de `sys.path` prédit et expliqué, différence `python -m pytest` / `pytest` prédite, `pythonpath`/`testpaths` choisis et justifiés, import relatif dans un module, risque d'import circulaire et dépendance à sens unique expliqués. Différé : pratique du layout `src/` et `pip install -e .` (premier vrai projet). Traité *avec* Testing, pas en cycle séparé : layout `src/` + `tests/`, `conftest.py`, imports dans les tests, imports circulaires.
3. - [ ] **Type hints** — cible 🔵. Prérequis de Dataclasses, Protocols, Pydantic/FastAPI.

---

## Phase B — OOP

- [x] Classes
- [x] Objects

4. - [ ] **Memory model** — cible 🟢. Références, identité vs égalité, mutabilité, état partagé (pièges déjà rencontrés : argument par défaut mutable, curseur partagé).
5. - [ ] **Inheritance** — cible 🟢. `super()`, MRO, redéfinition.
6. - [ ] **Composition** — cible 🔵. Réemploi prévu sur `PYTHON/projects/v_001_intermediare`.
7. - [ ] **Polymorphism / duck typing** — cible 🟢. Pont vers Protocols.
8. - [ ] **Dataclasses** — cible 🟢. Nécessite Type hints ; pont vers Pydantic.
9. - [ ] **Protocols / ABC** — cible 🔵. Nécessite Type hints + Polymorphism.
10. - [ ] **SOLID** — cible 🔵. Synthèse OOP, porte d'entrée des Design Patterns.

Level: 🔴 Beginner

---

## Phase C — Python avancé

11. - [ ] **Descriptors** — cible 🟢. Mécanisme sous `property`, méthodes, champs de dataclass ; après OOP.
12. - [ ] **Concurrency** (threads, processus, GIL) — cible 🟢. Prérequis conceptuel d'Async.
13. - [ ] **Async Python** — cible 🔵. Juste avant FastAPI ; réemploie générateurs et context managers (`async with`).

Level: 🔴 Beginner

---

## Software Engineering

- [~] **Testing (pytest)** — 🟡 Developing (cible 🔵) après exercice 1 (2026-11-21 → 2026-12-05) : 9 tests pytest sur `Plage1` passant, `pytest.raises` + `match`, test écrit rouge d'abord (`DID NOT RAISE`) puis vert, deux mutations réelles détectées, test redondant retiré avec justification, « un test ne prouve que s'il peut échouer » formulé (après guidage). Faiblesses : régression introduite en annulant une mutation, non vue car un seul test relancé (attrapée par son propre test 8) ; copies de classes et sorties collées dans les fichiers de code ; liste de comportements d'abord hors cible. **Exercice 2 terminé le 2026-12-27, reste 🟡** : fixture, `tmp_path`, `parametrize` + ids utilisés correctement ; trois mutations, dont deux ciblées et prédites exactement ; test de lecture différée portant sur un comportement observable. Faiblesses : premier test comparant l'objet à un entier ; mock couplé à l'implémentation ; 4 tests supprimés par erreur, non vus car la suite restait verte (12 au lieu de 16). **Exercice 3 terminé le 2026-12-28, reste 🟡** : tests séparés dans `PYTHON/tests/iterators/`, factory fixture dans `conftest.py`, rouge sur `assert` avant l'implémentation, mutation prédite avec les valeurs, défense juste. Faiblesses : cas mixte oublié (une version fausse passait les 3 premiers tests), fixture importée depuis `conftest.py` malgré la note. Pour 🟢 : exercice 4 (doublures de test) avec choix des cas de test sans aide. Démarré le 2026-11-21 — note + consignes : `PYTHON/advances/crosscutting_foundations/pytest_brief/` (`pytest_brief.md`, `exercice_01_tester_plage.md`), tests : `PYTHON/exercices/iterators/test_plage.py`. Point de départ connu : faiblesse transverse relevée pendant Context managers — tests inversés (×2), `print` au lieu d'`assert`, `assert` dans l'`except`, test qui exerce une copie du code (mutation non détectée). À couvrir : `assert` + pytest, `pytest.raises`, fixtures, `tmp_path`, paramétrisation, test qui échoue pour la bonne raison (vérification par mutation), doublures de test, conception pour la testabilité.

Level: 🔴 Beginner

---

## Design Patterns

- [ ] Factory
- [ ] Strategy
- [ ] Adapter
- [ ] Decorator
- [ ] Repository

Level: 🔴 Beginner

---

## FastAPI

Level: 🔴 Beginner

---

## Machine Learning

Level: 🔴 Beginner

---

## AI / LLM

Level: 🔴 Beginner

---

## Data Engineering

Level: 🔴 Beginner

---

## Architecture

- [x] Décomposition en responsabilités, frontières, choix de mécanismes
  tracés aux besoins réels, défense de décisions — 🟢 Competent, projet
  capstone `PYTHON/projects/v_001_intermediare` (2026-10-02 → 2026-10-11,
  skill `architecture_review`) : pipeline de normalisation multi-sources
  (CSV/JSONL/log), hiérarchie d'exceptions technique/métier justifiée
  (classes fusionnées quand elles ne changeaient rien en aval), smell de
  naming drift corrigé (`verification_presence` scindée en présence +
  format), dédup avec état partagé entre appels, documentation vivante
  tenue à jour (`conception.md`). Pas encore 🔵 : les smells (double
  emballage d'exception, bug de précédence, incohérence de forme du
  rapport) ont été repérés par la revue du mentor, pas de façon autonome
  par l'apprenant — prochaine étape pour viser 🔵 : un exercice où
  l'auto-revue (checklist Design Smells) précède la revue du mentor.

Level: 🟢 Competent

---

## Leadership

Level: 🔴 Beginner
