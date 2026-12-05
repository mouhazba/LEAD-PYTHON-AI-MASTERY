import pytest

from plage_2 import Plage1


# 1. Cas nominal : (0, 6, 2) -> [0, 2, 4]
def test_cas_nominal_renvoie_les_valeurs_selon_le_pas():
    p = Plage1(0, 6, 2)
    assert list(p) == [0, 2, 4]
    #pytest.fail("à écrire")


# 2. Pas par défaut : (0, 5) -> [0, 1, 2, 3, 4]
def test_pas_par_defaut_vaut_un():
    p = Plage1(0, 5)
    assert list(p) == [0, 1, 2, 3, 4]


# 3. debut > fin -> []
def test_debut_superieur_a_fin_renvoie_vide():
    p = Plage1(4, 3, 1)
    assert list(p) == []


# 4. debut == fin -> []
def test_debut_egal_a_fin_renvoie_vide():
    p = Plage1(3, 3, 1)
    assert list(p) == []


# 5. le pas dépasse fin sans tomber dessus : (2, 5, 10) -> [2]
def test_pas_qui_depasse_fin_arrete_l_iteration():
    p = Plage1(2, 5, 10) 
    assert list(p) == [2]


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


# Un test ne prouve un comportement que s'il peut échouer quand ce comportement est absent