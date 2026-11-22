
import sqlite3
from contextlib import contextmanager
import logging
import os

chemin = "test_transaction.db"
logger = logging.getLogger(__name__)

@contextmanager
def connexion_db(chemin):
    conn = sqlite3.connect(chemin)
    curseur = conn.cursor()
    try:
        yield curseur
        conn.commit()
    except Exception:
        conn.rollback()
        logger.error("Erreur, transaction annulée")
    conn.close()


# ---------------------------------------------------------------------------
# TESTS + OUTPUTS avant correction
print("--- TEST CAS 1 : VERSION BUGGÉE ---")
# Préparation de la table, en dehors du context manager
conn = sqlite3.connect(chemin)
tr = conn.cursor()
conn.execute("DROP TABLE IF EXISTS test_1")
tr.execute("CREATE TABLE test_1 (id INT PRIMARY KEY)")
conn.commit()
conn.close()

propagee = False
try:
    with connexion_db(chemin) as cur:
        cur.execute("INSERT INTO test_1 VALUES (1)")
        raise ValueError("bug applicatif")
except ValueError as e:
    propagee = True



# contrat : une exception levée dans le bloc with doit remonter à l'appelant

assert propagee, "ValueError non propagée"

"""output
Erreur, transaction annulée
Traceback (most recent call last):
  File "/home/mahadiou/Desktop/LEAD-PYTHON-AI-MASTERY/REVIEW/context_manager_review/tmp.py", line 44, in <module>
    assert propagee, "ValueError non propagée"
           ^^^^^^^^
AssertionError: ValueError non propagée
"""

# ---------------------------------------------------------------------------
# MA REVUE (1)
# ---------------------------------------------------------------------------

"""
=> Dans la version itiale le except n'a pas de raise: l'exception levee dans le bloc
est avalee et l'appelant continue comme si la transaction avait reussi, c'est le bug principal.
  -> Corriger: rollback(), puis raise.

=> conn.close() est place le try et pas dans finally: pour toute exception non attrapee(ex: KeyboardInterrupt)
la ligne n'est jamais executee -> fuite de ressources.
  -> corriger: deplacer conn.close() dans finally.
"""
# ---------------------------------------------------------------------------
# connexion_db CORRIGÉE
# ---------------------------------------------------------------------------

# Préparer une base propre
if os.path.exists(chemin):
    os.remove(chemin)

@contextmanager
def connexion_db_corrigee(chemin):
    conn = sqlite3.connect(chemin)
    curseur = conn.cursor()
    try:
        yield curseur
        conn.commit()
    except Exception as e:
        conn.rollback()
        logger.error(f"Erreur inattendue dans la transaction: {e}")
        raise
    finally:
       conn.close()

# ---------------------------------------------------------------------------
# TESTS + OUTPUTS
print("--- TEST CAS 2 : VERSION CORRIGÉE ---")
# ---------------------------------------------------------------------------
# PRÉPARATION DU TEST 2
conn = sqlite3.connect(chemin)
conn.execute("DROP TABLE IF EXISTS test_2")
conn.execute("CREATE TABLE test_2 (id INT PRIMARY KEY)")
conn.commit()
conn.close()

# TEST DE PROPAGATION ET DE ROLLBACK
propagee = False
try:
    with connexion_db_corrigee(chemin) as tr:
        tr.execute("INSERT INTO test_2 VALUES (1)")
        raise ValueError("bug applicatif")
except ValueError as e:
    logger.error("Exception reçue %s", type(e).__name__)
    propagee = True


# contrat: test propage de ValueError reussi si propage == True
assert propagee, "ValueError non propagée"

# VÉRIFICATION DU ROLLBACK
conn = sqlite3.connect(chemin)
curseur = conn.cursor()
curseur.execute("SELECT COUNT(*) FROM test_2")
nb = curseur.fetchone()[0]

# contrat: Test du rollback()
# test rollback() operation annulee
assert nb == 0 ,  "Rollback non effectué"

print("Test 2 réussi : ValueError propagée et insertion annulée")
conn.close()

"""ouput
--- TEST CAS 2 : VERSION CORRIGÉE ---
Erreur inattendue dans la transaction: bug applicatif
Exception reçue ValueError
Test 2 réussi : ValueError propagée et insertion annulée
"""
# ---------------------------------------------------------------------------
# connexion_db Bug DOUBLON
# ---------------------------------------------------------------------------
@contextmanager
def connexion_db(chemin):
    conn = sqlite3.connect(chemin)
    curseur = conn.cursor()
    try:
        yield curseur
        conn.commit()
    except Exception as e:
        conn.rollback()
        logger.error(f"Erreur inattendue dans la transaction: {e}")
    finally:
       conn.close()

# PRÉPARATION DU TEST 3
conn = sqlite3.connect(chemin)
conn.execute("DROP TABLE IF EXISTS test_cas3")
conn.execute("CREATE TABLE test_cas3 (id INT PRIMARY KEY)")
conn.execute("INSERT INTO test_cas3 VALUES (1)")
conn.commit()
conn.close()

# ---------------------------------------------------------------------------
# TESTS + OUTPUTS

# ---------------------------------------------------------------------------

# test doublon code fautif
# contrat: echec de propagation de Integrity
# TENTATIVE DE DOUBLON
integrity_propagee = False

try:
    with connexion_db(chemin) as tr:
        tr.execute("INSERT INTO test_cas3 VALUES (1)")
except sqlite3.IntegrityError:
    integrity_propagee = True


print("--- TEST CAS 3 : CODE FAUTIF ---")

assert integrity_propagee, "IntegrityError non propagée"

"""ouput
Erreur inattendue dans la transaction: UNIQUE constraint failed: test_cas3.id
--- TEST CAS 3 : CODE FAUTIF ---
Traceback (most recent call last):
  File "/home/mahadiou/Desktop/LEAD-PYTHON-AI-MASTERY/REVIEW/context_manager_review/tmp.py", line 49, in <module>
    assert integrity_propagee, "IntegrityError non propagée"
           ^^^^^^^^^^^^^^^^^^
AssertionError: IntegrityError non propagée

"""

# ---------------------------------------------------------------------------
# connexion_db Bug DOUBLON CORRIGE
# ---------------------------------------------------------------------------
# ---------------------------------------------------------------------------
# TESTS + OUTPUTS
# ---------------------------------------------------------------------------
# test doublon code corrige
# code corrige et test4 
@contextmanager
def connexion_db(chemin):
    conn = sqlite3.connect(chemin)
    curseur = conn.cursor()
    try:
        yield curseur
        conn.commit()
    except Exception as e:
        conn.rollback()
        logger.error(f"Erreur inattendue dans la transaction: {e}")
        raise
    finally:
       conn.close()

# PRÉPARATION DU TEST 4
conn = sqlite3.connect(chemin)
conn.execute("DROP TABLE IF EXISTS test_cas4")
conn.execute("CREATE TABLE test_cas4 (id INT PRIMARY KEY)")
conn.execute("INSERT INTO test_cas4 VALUES (1)")
conn.commit()
conn.close()


# ---------------------------------------------------------------------------
# TESTS + OUTPUTS
# ---------------------------------------------------------------------------

# contrat: test de propagation de integrity
# TENTATIVE DE DOUBLON
integrity_propagee = False
try:
    with connexion_db(chemin) as tr:
        tr.execute("INSERT INTO test_cas4 VALUES (1)")
except sqlite3.IntegrityError:
    integrity_propagee = True

print("--- TEST CAS 4 : PROPAGATION DE INTEGRITY ---")

assert integrity_propagee, "IntegrityError non propagée"

print("Test IntegrityError réussi : exception correctement propagée")

"""ouput
--- TEST CAS 4 : PROPAGATION DE INTEGRITY ---
Erreur inattendue dans la transaction: UNIQUE constraint failed: test_cas4.id
Test IntegrityError réussi : exception correctement propagée

"""
# ---------------------------------------------------------------------------
# DÉFENSE (3)
"""
Le critère est de savoir qui possède la durée de vie de la connexion. Dans le contexte de l'exercice (SQLite, tâches ponctuelles), 
je défends connexion_db : elle ouvre, gère la transaction et ferme elle-même, donc aucune fuite de ressource n'est possible.
Transaction serait meilleure pour une connexion longue ou partagée, par exemple un traitement en plusieurs lots ou un pool de connexions :
 elle évite de rouvrir une connexion à chaque transaction et laisse la fermeture à celui qui a créé la connexion.
"""
# ---------------------------------------------------------------------------
