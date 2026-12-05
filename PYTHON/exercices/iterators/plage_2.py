"""
Partie 2 : application. Implémente Plage1(debut, fin, pas=1), qui se comporte comme un mini range :

- version 1 : avec une classe iterator séparée et un __next__ écrit à la main (pas de yield) ;
- version 2 : avec __iter__ écrit comme un générateur.

Les deux versions doivent passer ce test :

p = Plage1(0, 6, 2)
assert list(p) == [0, 2, 4]
assert list(p) == [0, 2, 4]                      # ré-itérable
assert [(a, b) for a in p for b in p][:2] == [(0, 0), (0, 2)]   # boucles imbriquées
"""

class Plage1:
    def __init__(self, debut, fin, pas=1): # Iterable: contient les
        if pas == 0:
            raise ValueError("le pas ne peut pas etre egal a zero")
        self.debut = debut
        self.fin = fin
        self.pas = pas

    def __iter__(self):
        return Plage1Iterator(self.debut, self.fin, self.pas) # nouveau curseur

class Plage1Iterator:
    def __init__(self, debut, fin, pas=1): # ietrator: Contient l'etat du parcours
        self.current = debut
        self.fin = fin
        self.pas = pas

    def __iter__(self):
        return self

    def __next__(self):
        
        if self.current >= self.fin:
            raise StopIteration
        courant = self.current
        self.current += self.pas
        return courant



