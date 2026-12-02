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
