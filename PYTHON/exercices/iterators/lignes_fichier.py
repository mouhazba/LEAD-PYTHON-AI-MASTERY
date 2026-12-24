from pathlib import Path


class LignesFichier:
    def __init__(self, chemin):
        self.chemin = Path(chemin)

    def __iter__(self):
        with self.chemin.open("r", encoding="utf-8") as fichier:
            for ligne in fichier:
                ligne = ligne.strip()
                if ligne:
                    yield ligne

