# AI_LOG.md — Transparence sur l'usage de l'IA

## Johnny

J'ai utilisé **Claude Sonnet 5.5** (Anthropic, interface chat) tout au long du projet,
surtout comme guide pour Git/GitHub et comme relecteur de code. Voici ce
que j'en ai fait.

**Organisation Git/GitHub et du groupe.** Je ne maîtrisais pas bien le
workflow en équipe (clone, branches, Pull Requests, fusions). J'ai demandé
de l'aide pour créer le dépôt sans fork, inviter les collaborateurs et
structurer les dossiers, puis pour débloquer des erreurs concrètes : « pas
un dépôt git », fusion restée ouverte dans vim, conflit entre branches. J'ai
appliqué les commandes proposées. J'ai aussi demandé une idée de répartition
des 5 rôles, que j'ai proposée au groupe et que nous avons adaptée.

**Mon code (`src/solveur.py`).** J'ai demandé un squelette pour la Partie 1
(chargement, `valider`, `tentative`, `solveur_budget`), que j'ai testé et
poussé. Le groupe l'a ensuite modifié : `choisir` délègue à `tirage.py`, et
nous avons réglé le problème d'import avec un `try/except` plutôt que la
solution proposée par l'IA (`from src.tirage import ...`).

**Relecture.** J'ai collé nos fichiers (`solveur.py`, `tirage.py`,
`qualites.py`, `experiences.py`, les tests) pour une relecture. L'IA a
signalé le risque d'import et des points à vérifier (un seul `rng.random()`
par choix, normalisation min-max). Ce que j'ai corrigé : ...

**Analyse des résultats et courbe.** L'IA a agrégé les CSV, calculé à la
main les probabilités théoriques de `compromis_10` (que je dois confirmer
avec `verif_analyse.py`) et proposé un script `courbe.py`. Repris / adapté
/ non utilisé : ...

**Dépannage d'environnement.** Installation de pytest et matplotlib sous
Fedora (environnement virtuel).

**Rejeté.** (par exemple : les fichiers `__init__.py` proposés, inutiles
ici)

**Ce que j'ai vérifié moi-même.** (tests lancés depuis un clone propre,
CSV régénérés, valeurs de `verif_analyse.py`, ce que je sais expliquer à
l'oral)