import pytest

from PYTHON.exercices.iterators.plage_2 import Plage1

# parametrage des tests cas-nominal, pas-par-defaut, debut-superieur-fin, debut-egal-fin, pas-depassant-fin
@pytest.mark.parametrize(
    "args, expected",
    [
        # pytest.param(..., id="...") permet de donner un nom à chaque cas de test, ce qui est utile pour identifier les tests échoués
        pytest.param((0, 6, 2), [0, 2, 4], id="cas_nominal"),
        pytest.param((0, 5), [0, 1, 2, 3, 4], id="pas_par_defaut"),
        pytest.param((4, 3, 1), [], id="debut_superieur_fin"),
        pytest.param((3, 3, 1), [], id="debut_egal_fin"),
        pytest.param((2, 5, 10), [2], id="pas_depassant_fin"),
    ]
)
def test_plage_valeurs(args, expected):
    p = Plage1(*args)
    assert list(p) == expected


# 6. ré-itérable : deux parcours du MÊME objet donnent le même résultat
def test_meme_objet_est_reiterable():
    p = Plage1(0, 6, 2)
    assert list(p) == [0, 2, 4]
    assert list(p) == [0, 2, 4]


# 7. boucles imbriquées : chaque boucle a son propre curseur
def test_boucles_imbriquees_ont_des_curseurs_independants():
    p = Plage1(0, 6, 2)
    assert [(a, b) for a in p for b in p][:2] == [(0, 0), (0, 2)]

# 8. curseur partage
def test_un_iterator_partage_son_curseur():
    p = Plage1(0, 6, 2)
    it = iter(p)  # On extrait UN SEUL curseur (Plage1Iterator)
    
    # Les deux boucles partagent 'it', qui fait return self !
    assert [(a, b) for a in it for b in it] == [(0, 2), (0, 4)]


# 9. pas de zero
def test_pas_zero_delenche_valueerror():
    with pytest.raises(ValueError, match="pas"):
        Plage1(0, 6, 0)

