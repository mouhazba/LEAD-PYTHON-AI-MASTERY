import os

class LignesFichier:
    def __init__(self, file_name):
        ...
"""
class LignesFichier:
    def __init__(self, file_name):
        if not os.path.exists(file_name):
            raise
        with open(file_name) as f:
            while line:= f.read():
                line_cleaned = line.strip()
                if not line_cleaned or line_cleaned.isspace():
                    ...
"""
                