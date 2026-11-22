# Exercice 3 — Context managers : revue de code (objectif 🔵 Advanced)
#
# Un collègue te soumet ce code. Fais-en la revue comme le ferait un Lead.
#
# CONTRAINTE : n'exécute pas ce fichier avant d'avoir rendu ta liste de problèmes.
# Une revue de code se fait en lisant. Tu pourras ensuite vérifier avec des tests
# qui échouent (drapeau / exception conservée APRÈS le try/except).


# ---------------------------------------------------------------------------

"""
ATTENTES

1. Liste des problèmes, classés du plus grave au moins grave.
   Il y en a au moins SIX au total, répartis entre les deux implémentations
   (bugs ET problèmes de conception). Pour chacun :
     - ce qui ne va pas ;
     - un scénario concret qui le déclenche (« si l'appelant fait X, alors Y ») ;
     - la correction, en une phrase.

2. Réécriture de `connexion_db` en version corrigée.

3. Défense : `connexion_db` ouvre la connexion, gère la transaction ET la ferme.
   Ton `Transaction` (exercice 2) ne gérait que la transaction.
   Quelle conception défends-tu, et dans quel contexte l'autre serait-elle préférable ?

4. (Après la revue) Tests qui démontrent au moins deux des problèmes :
   ils doivent ÉCHOUER sur le code ci-dessus et PASSER sur ta version corrigée.
   Colle les deux outputs réellement produits.

Pas d'indice sauf demande explicite.
"""
import os
import logging

logger = logging.getLogger(__name__)

class VerrouFichier:
    # Empêche deux processus de traiter le même fichier en même temps.

    def __init__(self, chemin):
        self.chemin = chemin
        self.f = open(chemin + ".lock", "w")

    def __enter__(self):
        self.f.write("locked")
        return self.f

    def __exit__(self, *args):
        self.f.close()
        os.remove(self.chemin + ".lock")
        return True

# ---------------------------------------------------------------------------
# TESTS + OUTPUTS avant correction de VerrouFichier

# contrat: test code fautif exception avalee
print("--- OBSERVATION BUG 1 : Le masquage d'exception ---")
exception_propagee = False

try:
  with VerrouFichier("test_bloc") as f:
    raise ValueError("Erreur métier critique dans le fichier !")
except ValueError:
  exception_propagee = True
  
assert exception_propagee, "Exception Avalee"

""" output
--- OBSERVATION BUG 1 : Le masquage d'exception ---
Traceback (most recent call last):
  File "/home/mahadiou/Desktop/LEAD-PYTHON-AI-MASTERY/REVIEW/context_manager_review/tpp.py", line 32, in <module>
    assert exception_propagee, "Exception Avalee"
           ^^^^^^^^^^^^^^^^^^
AssertionError: Exception Avalee
"""

# ---------------------------------------------------------------------------
# MA REVUE (1)  classe VerrouFichier
# ---------------------------------------------------------------------------

""" implementation avec Classe
0 open(..., "w") ne vérifie jamais si le .lock existe déjà : il le crée ou l'écrase, 
donc un deuxième processus obtient le verrou alors que le premier le tient encore.
    => solution: Il faut créer le fichier .lock dans __enter__ en mode exclusif (open(..., "x")), 
    une opération atomique qui vérifie et crée le fichier d'un seul coup et lève une FileExistsError s'il existe déjà, 
    de sorte qu'un seul processus à la fois puisse obtenir le verrou.
1. bug: le return True avale silentieux de toute forme d'exceptions dans le bloc with.
    => solution: remplace True par False ou laisser retourner None pour propager l'exception.
2. probleme de conception: __init__ est sense gere l'iniation de la ressource et non l'acquision de la ressource.
    => solution: deplace l'acquision cad open(...) dans __enter__
3. code moins lisible avec *arg
    => solution: utiliser explicetement exc_type, exc_val, exc_trb.
4. os non importe.
    => solution: importer os.

"""
# ---------------------------------------------------------------------------
# VerrouFichier CORRIGÉE (2)
# ---------------------------------------------------------------------------
# 
class VerrouFichier:
   

    def __init__(self, chemin):
        self.chemin = chemin
        self.lock_path = chemin + ".lock"
        self.f = None

    def __enter__(self):
        self.f = open(self.chemin + ".lock", "w")
        self.f.write("locked")
        return self.f

    def __exit__(self, exc_type, exc_val, exc_trb):
        if self.f:
            self.f.close()
             
        os.remove(self.lock_path)  
        return False


# ---------------------------------------------------------------------------
# TESTS + OUTPUTS
# contrat: exception de propage et .lock est supprime

exception_attrapee = False
try:
    with VerrouFichier("traitement_A"):
        print("Travail en cours...")
        raise ValueError
except ValueError as e:
    exception_attrapee = True
    logger.error("Exception attrapée à l'extérieur %s", type(e).__name__)

assert exception_attrapee, "Exception non propagee"
print("Le .log est supprime")
"""ouput
Travail en cours...
Exception attrapée à l'extérieur ValueError
Le .log est supprime
"""

# ---------------------------------------------------------------------------
# --- Démonstration de la collision ---
chemin_cible = "data.csv"

print("--- DÉMONSTRATION DE LA COLLISION DU VERROU ---")
chemin_cible = "data.csv"
verrou_A = VerrouFichier(chemin_cible)
with verrou_A:
  
    print("-> Acteur A a acquis le verrou.")

# Second acteur tente d'acquérir le verrou pendant que A est dedans
    verrou_B = VerrouFichier(chemin_cible)
    print("-> Acteur B arrive et tente d'entrer alors que le verrou est censé être pris")
    with verrou_B:
        print(
            " COLLISION PROUVÉE : L'Acteur B a pu entrer dans le bloc 'with' sans"
            " aucune erreur !"
        )
    # ---------------------------------------------------------------------------
# VerrouFichier acces concurrentiel correction
# ---------------------------------------------------------------------------
class VerrouDejaPrisError(RuntimeError):
  """Levée lorsqu'un verrou existe déjà pour la ressource demandée."""


class VerrouFichier:
  """Empêche deux processus de traiter le même fichier en même temps."""

  def __init__(self, chemin):
    self.chemin = chemin
    self.lock_path = chemin + ".lock"
    self.f = None

  def __enter__(self):
    try:
      self.f = open(self.lock_path, "x", encoding="utf-8")
    except FileExistsError as exc:
      raise VerrouDejaPrisError(
          f"Le verrou pour {self.chemin} est deja pris"
      ) from exc

    try:
      self.f.write("locked")
      self.f.flush()
    except OSError:
      if self.f is not None:
        try:
          self.f.close()
        except OSError as close_exc:
          logger.error(
              "Erreur lors de la fermeture de %s après échec d'écriture : %s",
              self.lock_path,
              close_exc,
          )
        finally:
          self.f = None

      try:
        os.remove(self.lock_path)
      except OSError as remove_exc:
        logger.error(
            "Impossible de supprimer le verrou orphelin %s : %s",
            self.lock_path,
            remove_exc,
        )
      raise

    return self

  def __exit__(self, exc_type, exc_val, exc_tb):
    if self.f is not None:
      try:
        self.f.close()
      except OSError as e:
        logger.error("Erreur lors de la fermeture de %s : %s", self.lock_path, e)
      finally:
        self.f = None

    try:
      os.remove(self.lock_path)
    except OSError as e:
      logger.error("Impossible de supprimer le verrou %s : %s", self.lock_path, e)
      if exc_type is None:
        raise

    return False


# Contrat: Propagation de l'exception et suppression du .lock
chemin_test_1 = "traitement_A.csv"
lock_test_1 = chemin_test_1 + ".lock"
if os.path.exists(lock_test_1):
  os.remove(lock_test_1)

exception_propagee = False
try:
  with VerrouFichier(chemin_test_1):
    raise ValueError("Erreur métier")
except ValueError:
  exception_propagee = True

# contrat : l'exception se propage hors du bloc with
assert exception_propagee, "L'exception aurait dû se propager"

# contrat : le fichier .lock est supprimé après sortie du bloc with
assert not os.path.exists(lock_test_1), "Le fichier .lock ne doit plus exister"


# Contrat: Collision refusée, avec nettoyage au départ
chemin_test_2 = "data.csv"
lock_test_2 = chemin_test_2 + ".lock"
if os.path.exists(lock_test_2):
  os.remove(lock_test_2)

collision_refusee = False
with VerrouFichier(chemin_test_2):
  try:
    with VerrouFichier(chemin_test_2):
      pass
  except VerrouDejaPrisError:
    collision_refusee = True

# contrat : un deuxième verrou sur le même chemin pendant qu'il est tenu doit être refusé
assert (
    collision_refusee
), "Le deuxième verrou aurait dû lever VerrouDejaPrisError"

# contrat : le fichier .lock est supprimé une fois le premier verrou relâché
assert not os.path.exists(
    lock_test_2
), "Le fichier .lock doit être nettoyé après libération"

# Contrat: __cause__ de type FileExistsError
chemin_test_3 = "cause_check.csv"
lock_test_3 = chemin_test_3 + ".lock"
if os.path.exists(lock_test_3):
  os.remove(lock_test_3)

cause_est_file_exists = False
with VerrouFichier(chemin_test_3):
  try:
    with VerrouFichier(chemin_test_3):
      pass
  except VerrouDejaPrisError as exc:
    cause_est_file_exists = isinstance(exc.__cause__, FileExistsError)

# contrat : l'erreur de collision a un __cause__ qui est une instance de FileExistsError
assert (
    cause_est_file_exists
), "exc.__cause__ doit être une instance de FileExistsError"

# Contrat: Échec après open(..., "x") (ex. write() lève OSError) → ni .lock orphelin ni descripteur ouvert
chemin_test_4 = "echec_write.csv"
lock_test_4 = chemin_test_4 + ".lock"
if os.path.exists(lock_test_4):
  os.remove(lock_test_4)


class VerrouEchecWrite(VerrouFichier):

  def __enter__(self):
    try:
      self.f = open(self.lock_path, "x", encoding="utf-8")
    except FileExistsError as exc:
      raise VerrouDejaPrisError(
          f"Le verrou pour {self.chemin} est deja pris"
      ) from exc

    try:
      raise OSError(28, "No space left on device")
    except OSError:
      if self.f is not None:
        try:
          self.f.close()
        except OSError:
          pass
        finally:
          self.f = None
      try:
        os.remove(self.lock_path)
      except OSError:
        pass
      raise


oserror_propagee = False
try:
  with VerrouEchecWrite(chemin_test_4):
    pass
except OSError:
  oserror_propagee = True

# contrat : l'OSError levée pendant l'initialisation dans __enter__ se propage
assert oserror_propagee, "L'OSError aurait dû se propager"

# contrat : aucun fichier .lock orphelin ne reste sur le disque après l'échec de __enter__
assert not os.path.exists(
    lock_test_4
), "Aucun .lock orphelin ne doit subsister après échec dans __enter__"