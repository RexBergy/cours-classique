Projet : « Le cours classique », site présenté comme le prospectus d'un collège classique imaginaire du Canada français, mais entièrement fondé sur des documents d'époque. Site publié : https://claude.ai/artifact/HQcB4Nh51u6zGf8KZcAwq1

Sources
- Uniquement des documents antérieurs à 1960, de préférence fin XIXe - début XXe siècle.

Hiérarchie des sources (décision de Philippe, 17 déc. 2026)
1. Maîtres à penser, au sommet : saint Thomas d'Aquin, le Ratio Studiorum, Lionel Groulx. Ils règlent les principes et le jugement : ce qu'est l'éducation, sa fin, la place de la foi, la valeur des lettres et de la philosophie, la façon de juger une critique.
2. Les documents canadiens (prospectus, programmes, règlements, annuaires, actes de congrès) établissent les faits : ce qu'on enseignait, où, quand et comment. Un maître à penser n'atteste pas un usage canadien ; un prospectus ne tranche pas une question de principe.
3. Les autres maîtres de la tradition : Rollin, Jouvancy, Dupanloup, Paquet, Sertillanges.
4. Les témoins et les critiques, cités pour être compris et, s'il y a lieu, réfutés par raisonnement.

Les maîtres à penser se citent dans leur texte, jamais de mémoire
- Rien sur saint Thomas, le Ratio ou Groulx n'est écrit d'après le souvenir qu'on a d'eux, ni d'après un résumé de seconde main : seulement d'après ce qu'ils ont écrit, avec le passage retrouvé dans le texte (registre + sources/textes + relevé vérifié).
- Si le texte n'est pas encore dans le dossier, on ne parle pas d'eux : on cherche d'abord le texte.
- Saint Thomas : citer l'œuvre, la question et l'article (ex. Somme théologique Ia q. 117 a. 1 ; De veritate q. 11, « De magistro »). Traduction française ancienne disponible : La somme théologique, trad. de l'abbé Drioux (l'auteur de manuels du programme de Rigaud), Paris, Belin, 1851 (archive.org, lasommethologi01thom et suivants). Le texte latin fait foi.
- Ratio Studiorum : clés rat (1832) et r06 (1606), citées par règle.
- Lionel Groulx (1878-1967) : seulement ses écrits d'avant 1960 (par exemple L'éducation de la volonté en vue du devoir social, 1906, archive.org lducationdela00grou). Ses Mémoires (1970-1974) sortent de la règle des dates : n'y recourir que si Philippe le décide.
- Chaque source a une clé dans sources/registre.md et, si possible, son texte dans sources/textes/.

Règle des notes
- Pas de source, pas de phrase. Toute affirmation porte une note {clé|lieu} dans site/src/contenu.js.
- Une page citée doit être vérifiée dans le texte numérisé ; ajouter la ligne au relevé verification/releve_citations.csv avec un court extrait original, puis lancer verification/verifier.py.
- Nommer la maison et l'année quand on décrit un usage ; ne généraliser (« les collèges du pays ») qu'avec plusieurs sources.
- Distinguer la citation exacte, le résumé fidèle et la synthèse ; signaler toute incertitude.

Style
- Français des manuels du XIXe siècle (« On », « Il importe », tirets, petites capitales), mais phrases claires. Pas de format de livre pour la navigation.
- Apparence : vieux livre crème, une colonne, page d'accueil en page de titre, une section par matière.

Façon de travailler
- Le site se construit avec site/construire.py ; ne jamais modifier index.html à la main.
- Un seul fil à la fois met le site à jour.
- Noter chaque changement dans JOURNAL.md.
- Pour une page importante, faire relire les notes par un fil qui n'a pas rédigé la page.
- Les éditions de Petitmangin révisées après 1937 peuvent être protégées : les leçons de latin restent archivées et privées.
