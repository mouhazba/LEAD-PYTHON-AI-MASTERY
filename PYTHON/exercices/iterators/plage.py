# Partie 1 : prédiction (sans exécuter). Écris ce que tu attends en commentaire, puis vérifie :

z = zip([1, 2, 3], "abc") # zip iterator epuisable
print(list(z))
print(list(z))
"""ouput 
[(1, 'a'), (2, 'b'), (3, 'c')]
[]
"""
d = {"a": 1, "b": 2}
items = d.items() # view ieterable reutilisable
print(list(items))
print(list(items))
"""ouput
[('a', 1), ('b', 2)]
[('a', 1), ('b', 2)]
"""

