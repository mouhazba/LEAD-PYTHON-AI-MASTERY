import sqlite3


class ErreurDoublon(Exception):
    pass

class Transaction:
    def __init__(self, conn):
        self.conn = conn

    def __enter__(self):
        return self.conn

    def __exit__(self, exc_type, exc_val, exc_trb):
        if exc_type is not None:
            self.conn.rollback()
            return True
            if issubclass(exc_type, sqlite3.IntegrityError):
                raise ErreurDoublon("Message clair pour l'application") from exc_val

            return False
        self.conn.commit()
            

# Préparation de la base en mémoire
conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE clients (email TEXT PRIMARY KEY)")
conn.commit()

# test 1
with Transaction(conn) as tra:
    tra.execute("INSERT INTO clients (email) VALUES ('alice@example.com')")

# Vérification physique en base
cursor = conn.execute("SELECT email FROM clients WHERE email = 'alice@example.com'")
assert cursor.fetchone() is not None, "La ligne devrait être présente après un commit normal !"
print("Test 1 OK.")

# 2. Si le bloc lève une ValueError, la ligne est absente (rollback) et l'erreur se propage.
valeur_test = "bob@example.com"
exception_attrapee = False
try:
    with Transaction(conn) as trb:
        trb.execute("INSERT INTO clients (email) VALUES (?)", (valeur_test,))
        raise ValueError("Erreur métier simulée")
except ValueError as e:
    exception_attrapee = True
    print(f"ValueError bien propagée : {e}")

assert exception_attrapee, "L'erreur ValueError aurait dû se propager hors du with !"

# 3. Si on insère deux fois le même email, on obtient une ErreurDoublon avec __cause__
doublon_attrape = False
cause_valide = False
try:
    with Transaction(conn) as tr:
        # On réinsère 'alice@example.com' qui existe déjà
        tr.execute("INSERT INTO clients (email) VALUES ('alice@example.com')")
except ErreurDoublon as e:
    doublon_attrape = True
    if isinstance(e.__cause__, sqlite3.IntegrityError):
        cause_valide = True
    print(f"Test 3: {e} (Cause d'origine : {e.__cause__})")
# Les assertions s'exécutent de façon certaine après le try/except
assert doublon_attrape, "L'ErreurDoublon aurait dû être levée !"
assert cause_valide, "La cause d'origine doit être une IntegrityError !"


"""ouput avec return True simule
Test 1 OK.
Traceback (most recent call last):
  File "/home/mahadiou/Desktop/LEAD-PYTHON-AI-MASTERY/PYTHON/advances/context-managers/transaction.py", line 51, in <module>
    assert exception_attrapee, "L'erreur ValueError aurait dû se propager hors du with !"
           ^^^^^^^^^^^^^^^^^^
AssertionError: L'erreur ValueError aurait dû se propager hors du with !
"""

 # **************************************************************
class transaction:
    def __init__(self, conn):
        self.conn = conn

    def __enter__(self):
        return self.conn

    def __exit__(self, exc_type, exc_val, exc_trb):
        if exc_type is not None:
            self.conn.rollback()

            if issubclass(exc_type, sqlite3.IntegrityError):
                raise ErreurDoublon("Message clair pour l'application") from exc_val

            return False
        self.conn.commit()

# Préparation de la base en mémoire
conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE clients (email TEXT PRIMARY KEY)")
conn.commit()

# test 1
with transaction(conn) as tra:
    tra.execute("INSERT INTO clients (email) VALUES ('alice@example.com')")

# Vérification physique en base
cursor = conn.execute("SELECT email FROM clients WHERE email = 'alice@example.com'")
assert cursor.fetchone() is not None, "La ligne devrait être présente après un commit normal !"
print("Test 1 OK.")

# 2. Si le bloc lève une ValueError, la ligne est absente (rollback) et l'erreur se propage.
valeur_test = "bob@example.com"
exception_attrapee = False
try:
    with transaction(conn) as trb:
        trb.execute("INSERT INTO clients (email) VALUES (?)", (valeur_test,))
        raise ValueError("Erreur métier simulée")
except ValueError as e:
    exception_attrapee = True
    print(f"ValueError bien propagée : {e}")

assert exception_attrapee, "L'erreur ValueError aurait dû se propager hors du with !"

# Vérification du rollback (la ligne ne doit PAS être dans la table)
cursor = conn.execute("SELECT email FROM clients WHERE email = ?", (valeur_test,))
assert cursor.fetchone() is None, "La ligne aurait dû être supprimée suite au rollback !"
print("Test 2 OK: Rollback sur exception externe OK.")

# 3. Si on insère deux fois le même email, on obtient une ErreurDoublon avec __cause__
doublon_attrape = False
cause_valide = False
try:
    with transaction(conn) as tr:
        # On réinsère 'alice@example.com' qui existe déjà
        tr.execute("INSERT INTO clients (email) VALUES ('alice@example.com')")
except ErreurDoublon as e:
    doublon_attrape = True
    if isinstance(e.__cause__, sqlite3.IntegrityError):
        cause_valide = True
        print(f"Test 3 Ok: {e} (Cause d'origine : {e.__cause__})")

assert doublon_attrape, "L'ErreurDoublon aurait dû être levée !"
assert cause_valide, "La cause d'origine doit être une IntegrityError !"
            
""" output bug corrige
Test 1 OK.
ValueError bien propagée : Erreur métier simulée
Test 2 OK: Rollback sur exception externe OK.
Test 3 Ok: Message clair pour l'application (Cause d'origine : UNIQUE constraint failed: clients.email)
"""
