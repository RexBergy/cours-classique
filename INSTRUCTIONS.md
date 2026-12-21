Projet : « Le cours classique », site qui expose au grand public et à l'administration le cours classique du Canada français, sa doctrine, ses fruits, ses critiques et les moyens de le rétablir, entièrement fondé sur les documents. Le site parle en son propre nom : il ne se présente plus comme le prospectus d'un collège fictif (décision de Philippe, 18 déc. 2026). Site publié : https://rexbergy.github.io/cours-classique/ (GitHub Pages, dépôt RexBergy/cours-classique)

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
- Apparence : vieux livre crème, une colonne ; l'accueil dit d'abord l'objet du site ; plus de page de titre ni de frontispice (retirés à la demande de Philippe, 18 déc.).
- Organisation (18 déc. 2026) : Entrée (Pourquoi ?) ; I. Du cours classique ; II. De sa valeur ; III. Du cours et de l'école d'aujourd'hui ; IV. De son rétablissement ; Appendice.
- Titres (relecture du 18 déc. 2026) : titres de pages courts, à la forme « De… / Des… » ; description sous le titre en une seule phrase « Où l'on… » ; sous-titre de la table en courte énumération du contenu. Une page ne se dit pas « exception à la règle » : elle dit d'où viennent ses sources, la règle étant exposée à la page « De la méthode suivie et des sources ». Les parties et l'ordre des pages se règlent dans PARTS (site/src/gabarit.html).
- Usages décrits : au passé, avec la maison et l'année (« Au collège Sainte-Marie, en 1919, … ») ; le présent est réservé aux principes.
- Lexique commun (script réapplicable : /mnt/project-files/refonte-grand-public/lexique.py) : classes de Sainte-Marie avec majuscule (Éléments latins, Syntaxe, Méthode, Versification, Belles-Lettres, Rhétorique, Philosophie) ; rangs de Québec en minuscule (septième… seconde) ; l'art ou la matière en minuscule (la rhétorique de Cicéron) ; « le présent site » ; renvois « à la page <i>Titre</i> » avec lien ; « langues anciennes » (« langues mortes » seulement dans les citations).
- Nos propres raisonnements se signalent toujours (« Il nous paraît », « c'est ici notre raisonnement », « Ce que nous proposons ») ; « on » sert à l'exposé.
- Une citation maîtresse a une seule page d'attache ; ailleurs, on la rappelle en une demi-phrase avec un lien. Ne pas finir chaque page en renvoyant le jugement au lecteur : cette réserve est dite une fois, à la page « De la méthode suivie et des sources ».
- Les reproches faits au cours s'examinent en forme d'articles de la Somme (Objection, Mais c'est le contraire, Réponse, réponses aux objections), numérotés de suite sur la page des critiques.

Façon de travailler
- Le dépôt GitHub RexBergy/cours-classique (branche main) est la seule référence. L'archive /mnt/project-files/cours-classique-projet.zip n'est qu'une copie ancienne : ne plus y écrire ; partir toujours d'un clone à jour du dépôt.
- Le site se construit avec site/construire.py ; ne jamais modifier index.html à la main.
- Tout changement passe par une branche et une pull request (PR) vers main ; personne ne pousse directement sur main.
- Chaque PR est contrôlée automatiquement par verification/controle.py (GitHub Actions) : extraits retrouvés, site reconstruit à l'identique, clés des notes et registre complets. On ne fusionne jamais une PR dont le contrôle est rouge. Le même contrôle se lance à la main : python3 verification/controle.py.
- Avant de demander l'accord de Philippe, le fil publie un aperçu privé de la page modifiée (artefact Claude) et joint une capture de la page telle qu'elle paraîtra.
- Gardien des fusions : une PR ne se fusionne qu'avec l'accord de Philippe, contrôle vert, et après avoir remis la branche à jour avec main. Une seule fusion à la fois ; après chaque fusion, vérifier le site en ligne.
- Idées et pages à faire : les « issues » du dépôt. Un fil qui prend une issue le dit dans l'issue et la ferme par sa PR (« Closes #N »).
- Noter chaque changement dans JOURNAL.md.
- Pour une page importante, faire relire les notes par un fil qui n'a pas rédigé la page.
- Les éditions de Petitmangin révisées après 1937 peuvent être protégées : les leçons de latin restent archivées et privées, hors du dépôt public.
