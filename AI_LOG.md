# AI_LOG — Journal d'usage de l'IA

Ce fichier est tenu par tout le groupe. Chaque membre complète sa propre section et ne modifie pas celles des autres. Son contenu est recopié dans la section « Transparence sur l'usage de l'IA » du `README.md`.

Chaque entrée indique : l'outil, l'usage, les principales invites, ce qui a été repris, modifié ou rejeté.

---

## Ny Hasina — Qualités et softmax (`src/qualites.py`, `tests/test_tirage.py`)

### Entrée 1 — Prise en main du sujet et du dépôt (2 décembre 2026)

- **Outil :** Claude (Anthropic), utilisé depuis l'interface web claude.ai.

- **Usage :** j'ai demandé de l'aide pour tenir ce journal et pour effectuer correctement mes opérations Git (choix de la branche, commit, push, Pull Request). Je lui ai fourni l'énoncé en PDF, les captures du dépôt du sujet et la répartition des rôles du groupe. Claude n'a pas écrit le code de mon module et n'a pas poussé lui-même dans le dépôt : il n'avait pas accès à notre GitHub, c'est moi qui ai exécuté les commandes.

- **Principales invites :**
  - « Voici l'énoncé et notre répartition. Mon rôle est le n° 2 (qualités et softmax), il est déjà fait. Rédige seulement l'entrée de `AI_LOG.md`, sans toucher aux autres fichiers. »
  - « Je dois travailler sur ma propre branche, pas sur une autre. »
  - « Guide-moi pour faire la Pull Request. »
  - Après avoir vu la liste des branches sur GitHub : « Y a-t-il un risque de conflit avec la branche `johnny/ai_log` ? »

- **Repris :**
  - La structure du journal (outil, usage, invites, repris / modifié / rejeté).
  - La séquence de commandes `git add`, `git commit`, `git show --stat HEAD` et `git push`, qui m'a permis de vérifier que mon commit ne contenait que `AI_LOG.md`.
  - La procédure de Pull Request sur GitHub, avec Johnny comme relecteur.
  - L'alerte sur le risque de conflit : une autre branche (`johnny/ai_log`, PR n° 9) touche aussi à `AI_LOG.md`.

- **Modifié :**
  - Les premières commandes proposées étaient écrites pour mon travail sur une autre branche. Je les ai adaptées : j'ai vérifié mes branches avec `git branch` et choisi `hasina/softmax`, qui correspond à mon rôle, plutôt que `hasina/readme` (celle de la partie README).
  - J'ai copié le fichier depuis mon dossier Téléchargements vers le dépôt, puis fait le commit et le push moi-même.

- **Rejeté :**
  - L'étape `git checkout main` / `git merge main`, proposée au départ : j'ai demandé à rester sur ma branche, et la fusion avec `main` revient à Johnny au moment de relire la PR.
  - Le choix de la branche `hasina/readme` et de `hasina/fix-import` pour ce commit.

### Entrée 2 — Code du module (`src/qualites.py`, `tests/test_tirage.py`)

- **Outil :** Claude (Anthropic).

- **Usage :** j'ai utilisé Claude pour mieux comprendre le fonctionnement du softmax (passage des scores aux probabilités, rôle de la température) et pour recueillir des idées d'implémentation de mon module. J'ai aussi demandé de l'aide pour diagnostiquer une erreur d'import rencontrée lors du lancement des expériences.

- **Principales invites :**
  - « Aide-moi à réaliser ma partie du projet (qualités et softmax). »
  - « Explique-moi le softmax et donne-moi des idées pour l'implémenter. »
  - Demande de diagnostic de l'erreur `ModuleNotFoundError: No module named 'tirage'` apparue avec `python -m src.experiences`.

- **Repris :** le code proposé, que j'ai relu et compris avant de l'intégrer, ainsi que les explications sur le softmax et le diagnostic de l'erreur d'import.

- **Modifié :** j'ai adapté le code proposé et corrigé moi-même le problème d'import, sur la branche `hasina/fix-import`. Le fichier `src/solveur.py` utilisait `from tirage import …` (qui ne fonctionne que pour `python src/solveur.py` et les tests), alors que `src/experiences.py` s'appuie sur `src.…` (lancement par `python -m src.experiences`). La correction, limitée à 4 lignes de `src/solveur.py`, a été vérifiée en relançant les quatre commandes : `python -m src.experiences`, les tests (25 réussis), `python src/solveur.py` et `verification_tirage`. Les résultats CSV restent identiques.

- **Rejeté :** aucune proposition notable n'a été écartée ; les suggestions ont été relues et ajustées au besoin.

---

## Johnny — Cœur du solveur

_À compléter par Johnny._

## Tody Fitiavana — Analyses à la main

_À compléter par Tody Fitiavana._

## Tiavina — Protocole de mesure

_À compléter par Tiavina._

## Mizah — Courbe, README, transparence IA

_À compléter par Mizah._
=======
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
=======
# Journal d'usage de l'IA

Chaque membre remplit **sa propre ligne** avec ce qu'il a réellement fait.
Si un membre n'a utilisé aucun outil d'IA, il écrit « Aucun usage d'IA » dans sa ligne.

| Membre | Outil | Usage | Principales invites | Repris / modifié / rejeté |
|---|---|---|---|---|
| Mizah | Claude (Anthropic) | Explication de l'énoncé et du partage des rôles ; aide pour écrire `src/courbe.py` (agrégation des CSV et tracé) ; aide pour Git (branche, commit, push, Pull Request) ; rédaction d'une première version du `README.md` ; calcul de valeurs théoriques de compromis_10 pour contrôler les mesures | « explique-moi l'énoncé et guide-moi étape par étape » ; « donne-moi le code pour faire la courbe avec ces CSV » ; « comment compléter README.md » | **Repris** : `courbe.py`, lancé sur les CSV de Tiavina (résultat contrôlé : 503/900 à T = 0,15) ; la structure du README ; les valeurs théoriques, qui concordent avec les mesures à moins de 1 point. **À compléter par Mizah** : ce qui a été modifié ou rejeté (par exemple : un `experiences.py` proposé par Claude n'a pas été utilisé, les CSV venant de la branche de Tiavina).

## Règles du groupe

- Un usage non déclaré est sanctionné : chaque membre déclare **tout** outil utilisé (assistant conversationnel, complétion de code, traducteur, correcteur...).
- Pour chaque usage, indiquer clairement ce qui a été **repris tel quel**, **modifié** ou **rejeté**.
- Chaque membre doit pouvoir expliquer à l'oral tout le code qu'il a rendu, y compris celui obtenu avec l'IA.
- Ce tableau est recopié dans la section « Transparence sur l'usage de l'IA » du `README.md`.
## Tody Fitiavana (rôle 3 : analyses à la main)

**Outil** : Claude (Anthropic), via l'interface web.

**Usage** :
- Rédaction de `Analyses.md` : Q1, Q5, INCONNU sur impossible_3, qualite_6 et compromis_10.
- Écriture d'un script de vérification `verif_analyses.py`, qui calcule les probabilités exactes de succès pour contrôler les calculs à la main, puis (deuxième version) les compare à une simulation.
- Aide pour les commandes Git (branche, commit, push, Pull Request, annulation d'un pull, conflit de fichiers non suivis).

**Principales invites** :
1. J'ai collé la répartition des tâches du groupe et l'énoncé du sujet (PDF), en précisant que ma tâche était le n°3 (analyses à la main).
2. « On fait ce projet en Python » : demande d'un script pour tester mes analyses.
3. « Est-ce que vous avez une idée de modifier ce code ? » : demande d'idées d'amélioration du script, puis du code modifié.
4. Questions sur l'exécution du script, l'explication orale de ma tâche, et l'usage de Git (push, Pull Request, merge, annulation).

**Repris** :
- Le contenu de `Analyses.md` : calculs de Q1 (2/3), Q5 (0,535 / 0,2325 / 0,2325, choix B pour u = 0,60), explication d'INCONNU, analyse de qualite_6 et raisonnement sur compromis_10, avec le tableau des taux théoriques.
- La première version de `verif_analyses.py` (probabilités exactes par énumération).
- Dans la deuxième version : la fonction `simuler` (même convention que le groupe : `rng = random.Random(graine)`, un seul tirage de u par choix, graines 101 / 202 / 303 et 300 tentatives par graine), proposée par Claude.

**Modifié** :
- Renommage `Analyse.md` en `Analyses.md` et adaptation de la mise en forme markdown (par moi).
- Deuxième version de `verif_analyses.py` : correction de la docstring (nom du fichier), ajout de contrôles `assert` sur les résultats attendus (2/3, 1/40, somme des probabilités égale à 1, choix B pour u = 0,60, qualite_6), affichage en pourcentage, et comparaison taux exact / taux simulé. Ces ajouts ont été rédigés par Claude à ma demande, puis exécutés et relus par moi.

**Rejeté** : rien de rejeté pour l'instant. Le point 8 (meilleur réglage) est resté en trame jusqu'aux résultats de Tiavina, et je ne l'ai complété qu'avec ses mesures.

**Vérification** : les résultats des calculs ont été confirmés par le script (exact et simulé : par exemple cours_3 uniforme, 66,67 % exact contre 66,89 % simulé). Mes calculs à la main de Q1 et Q5 .

