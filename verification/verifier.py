"""Contrôle des citations du site « Le cours classique ».

Pour chaque ligne de releve_citations.csv qui porte un extrait original,
le script cherche l'extrait dans le texte numérisé de la source et affiche
les en-têtes de page voisins, afin de contrôler la page citée.

Usage : python3 verifier.py            (depuis le dossier verification/)
"""
import csv, re, os
ICI = os.path.dirname(os.path.abspath(__file__))
TEXTES = os.path.join(ICI, "..", "sources", "textes")
ENTETE = re.compile(r"TRAIT|DISCOURS|MANI|ETUDE|LIV|CH\.|M.MOIRES|EDUCATION|RATIO|^\s*[—-]+\s*\S{1,4}\s*[—-]+\s*$|^\s*\d{1,3}\s*$")

def norm(s):
    return re.sub(r"\s+", " ", s).lower().replace("’", "'")

cache = {}
def lignes(cle):
    if cle not in cache:
        chemin = os.path.join(TEXTES, cle + ".txt")
        cache[cle] = open(chemin, encoding="utf8").read().split("\n") if os.path.exists(chemin) else None
    return cache[cle]

ok = manque = 0
with open(os.path.join(ICI, "releve_citations.csv"), encoding="utf8") as f:
    for r in csv.DictReader(f):
        extrait = r["extrait_original"].strip()
        if not extrait:
            continue
        L = lignes(r["source"])
        if L is None:
            print(f"[pas de texte] {r['source']} {r['lieu']}"); continue
        n = [norm(x) for x in L]
        cible = norm(extrait)
        trouve = next((i for i in range(len(n)) if cible in norm(" ".join(n[i:i+3]))), None)
        if trouve is None:
            manque += 1
            print(f"[INTROUVABLE] {r['page']} | {r['source']} {r['lieu']} | « {extrait} »"); continue
        ok += 1
        avant = [L[j].strip() for j in range(max(0, trouve-70), trouve) if ENTETE.search(L[j])][-1:]
        apres = [L[j].strip() for j in range(trouve, min(len(L), trouve+70)) if ENTETE.search(L[j])][:1]
        print(f"[trouvé] {r['source']} {r['lieu']} — ligne {trouve} — en-tête avant : {avant} — après : {apres}")
print(f"\n{ok} extraits retrouvés, {manque} introuvables.")
