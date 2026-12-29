from .lignes_fichier import LignesFichier


def compter_lignes(chemin):
    compteur = 0
    for _ in LignesFichier(chemin):
        compteur += 1
    return compteur