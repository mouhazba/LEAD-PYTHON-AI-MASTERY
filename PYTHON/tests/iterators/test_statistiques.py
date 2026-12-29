import pytest
from PYTHON.exercices.iterators.statistiques import compter_lignes


@pytest.mark.parametrize(
    "content, expected",
    [
        pytest.param("alpha\nbeta\ngamma\n", 3, id="cas_nominal"),
        pytest.param("alpha\nbeta\n\n\tgamma\n\n", 3, id="cas_melange),"),
        pytest.param("", 0, id="fichier_vide"),
        pytest.param("\n\t \n", 0, id="lignes_vides")
    ]
)
def test_compter_lignes(tmp_path, content, expected):
    example_file = tmp_path / "test_file.txt"
    example_file.write_text(content, encoding="utf-8")
    nombre_lignes = compter_lignes(example_file)
    assert nombre_lignes == expected
