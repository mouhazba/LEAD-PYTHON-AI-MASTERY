"""
    Partie 2 : application. Implémente Plage2(debut, fin, pas=1), qui se comporte comme un mini range :

    - version 1 : avec une classe iterator séparée et un __next__ écrit à la main (pas de yield) ;
    - version 2 : avec __iter__ écrit comme un générateur.

    Les deux versions doivent passer ce test :

"""

# Avec __iter__ ecrit comme un generateur
class Plage2:
    def __init__(self, debut, fin, pas=1):
        self.debut = debut
        self.fin = fin
        self.pas = pas

    def __iter__(self):
        courant =  self.debut
        while courant < self.fin:
            yield courant
            courant += self.pas

p = Plage2(0, 6, 2)
assert list(p) == [0, 2, 4]
assert list(p) == [0, 2, 4]
assert list(Plage2(1, 6, 2)) == [1, 3, 5]
assert list(Plage2(0, 5)) == [0, 1, 2, 3, 4]
assert list(Plage2(3, 10, 3)) == [3, 6, 9]
assert list(Plage2(5, 5)) == []
assert list(Plage2(2, 5, 10)) == [2]
