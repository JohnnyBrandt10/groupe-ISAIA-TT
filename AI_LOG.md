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
