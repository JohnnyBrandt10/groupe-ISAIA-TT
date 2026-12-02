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
