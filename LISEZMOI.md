# Dossier du projet « Le cours classique »

## Contenu
- INSTRUCTIONS.md : le texte à coller dans les instructions du projet.
- MEMOIRE.md : les décisions et repères à donner au projet au départ.
- JOURNAL.md : l'historique des changements.
- site/ : le site (index.html et images), ses sources de construction (src/) et construire.py.
- sources/registre.md : chaque source, son lien, son texte local et sa pagination.
- sources/textes/ : le texte numérisé des sources, nommé par sa clé.
- verification/releve_citations.csv : les notes du site, avec la phrase, la source, le lieu, l'extrait original et le statut.
- verification/verifier.py : retrouve chaque extrait dans le texte de la source et montre les en-têtes de page voisins.
- verification/controle.py : contrôle complet (extraits, reconstruction du site, clés, registre), lancé automatiquement à chaque pull request par .github/workflows/controle.yml.
- lectures/ : plan et fiches de la « lecture de la semaine ».
- Les leçons de latin retirées (Petitmangin) ne sont pas dans ce dépôt public ; elles restent dans l'ancienne archive privée.

## Mettre en place le projet
1. Dans Claude, ouvrir Projects et créer un projet nommé « Le cours classique ».
2. Coller le contenu d'INSTRUCTIONS.md dans les instructions du projet.
3. Ajouter le dépôt GitHub RexBergy/cours-classique au projet (Project settings, Resources) : c'est la seule référence.
4. Dans la conversation du projet, écrire : « Lis LISEZMOI.md et MEMOIRE.md, et retiens ce qui compte dans la mémoire du projet. »
5. Première tâche conseillée : « Lance verification/controle.py et dis-moi si tout est en ordre. »
