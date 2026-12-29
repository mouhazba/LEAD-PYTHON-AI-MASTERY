import pytest
from PYTHON.exercices.iterators.lignes_fichier import LignesFichier


# creation d'un fichier temporaire pour les tests
@pytest.fixture
def example_file(tmp_path):
    file_path = tmp_path / "test_file.txt"
    file_path.write_text(" alpha \nbeta gamma\n\n   \n", encoding="utf-8")
    return file_path


# comportement-1:  un fichier avec des lignes vides et des espaces (" alpha \nbeta gamma\n\n   \n") produit une liste de lignes nettoyées ["alpha", "beta gamma"]
def test_lignes_nettoyees(example_file):
    readfile = LignesFichier(example_file)
    assert list(readfile) == ["alpha", "beta gamma"]

# parametrage du test pour les lignes vides et les espaces
# comportement-2: un fichier uniquement avec des lignes vides et des espaces produit une liste vide []
@pytest.mark.parametrize(
        "content, expected",
        [
            pytest.param("", [], id="fichier vide"),
            pytest.param(" \n\t \n", [], id="lignes vides")
        ])
def test_lignes_vides_et_lignes_spaces(tmp_path, content, expected):
    example_file = tmp_path / "test_file.txt"
    example_file.write_text(content, encoding="utf-8")
    readfile = LignesFichier(example_file)
    assert list(readfile) == expected


# comportement-3: fichier inexistant lève une exception FileNotFoundError
def test_missing_file(tmp_path):
    missing_file = tmp_path / "missing_file.txt"
    readfile = LignesFichier(missing_file)
    with pytest.raises(FileNotFoundError):
        list(readfile)
        
# comportement-4: itération multiple sur le même objet produit les mêmes résultats
def test_multiple_iterations(example_file):
    readfile = LignesFichier(example_file)
    first_iteration = list(readfile)
    second_iteration = list(readfile)
    assert first_iteration == second_iteration == ["alpha", "beta gamma"]


# comportement-5: pour chaque ligne de la boucle externe, la boucle interne parcourt toutes les lignes du fichier
def test_nested_loop(example_file):
    readfile = LignesFichier(example_file)
    nested_lines = []
    for outer in readfile:
        for inner in readfile:
            nested_lines.append((outer, inner))
    assert nested_lines == [("alpha", "alpha"), ("alpha", "beta gamma"), ("beta gamma", "alpha"), ("beta gamma", "beta gamma")]


# comportement-6a: le fichier est lu au moment de l'iteration, pas au moment de la création de l'objet
def test_lecture_differee(example_file):
    readfile = LignesFichier(example_file)
    # modification du fichier avant la lecture
    example_file.write_text("nouvelle ligne\n", encoding="utf-8")

    # lecture du fichier au moment de l'iteration
    assert list(readfile) == ["nouvelle ligne"]
    

    
 
