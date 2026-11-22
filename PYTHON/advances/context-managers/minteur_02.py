import time
from contextlib import contextmanager


# version contextmanager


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

#Les tests sont les mêmes que pour la classe : il suffit de remplacer Minuteur par minuteur.