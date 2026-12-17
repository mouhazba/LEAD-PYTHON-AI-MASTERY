import pytest
from lignes_fichier import LignesFichier


# comprotement-1: un fichier existant doit produire des lines existantes.
def test_nombre_linges(tmp_path):
    file_p = tmp_path / "example.txt" # arrange
    file_p.write_text("alpha\n beta gamma", encoding="utf-8") # act
    assert LignesFichier(file_p) == 2 # assert




# comportement-2: supprimer les spaces de debut et fin de chaque lignes.

# comportement-3: ignorer les lignes videes et les sauts de lignes.

# comportement-4: l'object doit supporter la multiple iterations sans les lignes precedentes produites.

# comportement-5: lever une raise FileNotFoundError quand on essaie de lire une fichier qui n'existe pas.

# Behavior 3 improved: remove from line the leadind and trailing spaces or contain whitespace-only lines.
# Behavior 6: The object should allow nestead looping over itself.
# Behavior 7: after finishing on working over the file, the file should be closed
# Behavior 8: raise a private(customer) classError when the file does contain nothing.
# Behavior 5 improved: raise FileNotFoundError when trying to read a file that does not exist.