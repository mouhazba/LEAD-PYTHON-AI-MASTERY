import pytest

@pytest.fixture
def creer_fichier(tmp_path):
    def _creer(content):
        example_file = tmp_path / "test_file.txt"
        example_file.write_text(content, encoding="utf-8")
        return example_file
    return _creer
