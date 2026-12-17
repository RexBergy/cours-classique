"""Contrôle complet du dossier, lancé à chaque proposition (GitHub Actions)
et utilisable à la main : python3 verification/controle.py (depuis la racine).

Échoue si :
1. un extrait du relevé est introuvable dans le texte de sa source, ou si le texte manque ;
2. site/index.html ne correspond pas à ce que produit site/construire.py
   (on a retouché index.html à la main, ou oublié de le reconstruire) ;
3. une note {clé|lieu} du contenu renvoie à une clé absente du dictionnaire SRC ;
4. une source du relevé n'a pas de ligne dans sources/registre.md.
"""
import csv, os, re, subprocess, sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
fautes = []

# 1. Extraits
sortie = subprocess.run([sys.executable, "-I", os.path.join(RACINE, "verification", "verifier.py")],
                        capture_output=True, text=True, encoding="utf8").stdout
for ligne in sortie.splitlines():
    if ligne.startswith("[INTROUVABLE]") or ligne.startswith("[pas de texte]"):
        fautes.append("Extrait : " + ligne)
print(sortie.strip().splitlines()[-1] if sortie.strip() else "verifier.py n'a rien affiché")

# 2. Reconstruction du site
chemin = os.path.join(RACINE, "site", "index.html")
avant = open(chemin, encoding="utf8").read()
subprocess.run([sys.executable, "-I", os.path.join(RACINE, "site", "construire.py")], check=True, capture_output=True)
apres = open(chemin, encoding="utf8").read()
if avant != apres:
    open(chemin, "w", encoding="utf8").write(avant)
    fautes.append("Site : index.html ne correspond pas aux fichiers de site/src/ ; lancer site/construire.py et ne jamais retoucher index.html à la main.")

# 3. Clés des notes
contenu = open(os.path.join(RACINE, "site", "src", "contenu.js"), encoding="utf8").read()
notes = set(re.findall(r"\{([a-z0-9]+)\|", contenu))
src = set(re.findall(r"^\s*([a-z0-9]+):\{t:", contenu, re.M))
for cle in sorted(notes - src):
    fautes.append(f"Note : la clé « {cle} » est employée dans une note mais absente de SRC (contenu.js).")

# 4. Registre
registre = open(os.path.join(RACINE, "sources", "registre.md"), encoding="utf8").read()
inscrites = set(re.findall(r"^\|\s*([a-z0-9]+)\s*\|", registre, re.M))
with open(os.path.join(RACINE, "verification", "releve_citations.csv"), encoding="utf8") as f:
    sources = {c.strip() for r in csv.DictReader(f) for c in re.split(r"[;,]", r["source"]) if c.strip()}
for cle in sorted(sources - inscrites):
    fautes.append(f"Registre : la source « {cle} » du relevé n'a pas de ligne dans sources/registre.md.")

if fautes:
    print(f"\n{len(fautes)} faute(s) :")
    for x in fautes:
        print(" - " + x)
    sys.exit(1)
print("Tout est en ordre : extraits retrouvés, site reconstruit à l'identique, clés et registre complets.")
