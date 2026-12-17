"""Reconstruit site/index.html à partir des trois fichiers de src/.

- src/gabarit.html : la page (mise en forme, navigation, fonctions d'affichage)
- src/donnees.js   : les classes, la bibliothèque (B), la généalogie des sources (GEN), les images
- src/contenu.js   : tout le texte rédigé, avec ses notes {clé|lieu}, et le dictionnaire SRC

Usage : python3 construire.py   (depuis le dossier site/)
"""
import os
ICI = os.path.dirname(os.path.abspath(__file__))
lire = lambda n: open(os.path.join(ICI, "src", n), encoding="utf8").read()
page = lire("gabarit.html").replace("/*@@DATA@@*/", lire("donnees.js")).replace("/*@@CONTENU@@*/", lire("contenu.js"))
assert "/*@@" not in page, "un emplacement du gabarit n'a pas été rempli"
open(os.path.join(ICI, "index.html"), "w", encoding="utf8").write(page)
print("index.html reconstruit :", len(page), "caractères")
