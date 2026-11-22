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
