# Partie 2 — Qualités et tirage pondéré (Hasina)

**Code** : `src/qualites.py` (`qualites`, `normaliser_minmax`), `src/tirage.py`
(`probabilites`, `choisir`), `src/verification_tirage.py` (vérification de la question 6),
branchés sur `src/solveur.py`. Tests : `python3 -m unittest discover -s tests` (25 tests).

## Choix de conception

- **Qualités** : valeur `q_i = v_i` et densité `q_i = v_i / w_i`.
- **Min-max** : `q'_i = (q_i - min) / (max - min)` ; si tous les scores sont égaux, chacun vaut 1.
- **Glouton (T = 0)** : tirage uniforme parmi les candidats de score maximal (égalités tirées au sort).
- **Softmax (T > 0)** : on retranche `m = max q` avant l'exponentielle pour éviter tout
  débordement, sans changer la loi.
- **Un seul tirage `u` par choix** ; on renvoie le premier candidat dont le cumul dépasse
  **strictement** `u`, sinon le dernier (garde-fou contre les arrondis).

## Question 5 : cours_3, densités brutes, T = 0,10

Densités : A = 1,75 ; B = C = 1,6667 ; `m = 1,75`.
`a = (1 ; 0,4346 ; 0,4346)`, somme = 1,8692.

| Objet | P théorique | Fréquence observée (1 000 000 tirages) |
|---|---|---|
| A | 0,5350 | 0,5353 |
| B | 0,2325 | 0,2328 |
| C | 0,2325 | 0,2319 |

Cumuls : A = 0,5350 ; B = 0,7675. Pour `u = 0,60`, le premier cumul qui dépasse
est celui de B, donc le choix est **B**.

Reproduire : `python3 src/verification_tirage.py` (écarts dans ±4 σ : **CONFORME**).

## Comparaison des deux qualités (graines 101, 202, 303 × 300 tentatives)

| Instance | Uniforme | Glouton valeur | Glouton densité |
|---|---|---|---|
| `qualite_6` | 83,89 % (755/900) | **0 %** (0/900) | **100 %** (900/900) |
| `cours_3` | 66,89 % (602/900) | — | **0 %** (0/900) |

- `qualite_6` : le glouton par **valeur** prend d'abord l'objet (9, 19) ; il ne reste que 1 de
  capacité, aucun (2, 5) ne tient et 19 < 25. Le glouton par **densité** (19/9 ≈ 2,11 < 5/2 = 2,5)
  prend les cinq objets (2, 5) : poids 10, valeur 25, cible atteinte.
- `cours_3` : le glouton par densité choisit toujours A (1,75 > 1,667), puis plus rien ne tient :
  0 %. Le glouton n'est donc pas toujours meilleur, ce qui motive le softmax (partie 3).
- Prédiction uniforme `qualite_6` : 5/6 ≈ 83,3 % (échec seulement si le premier tirage est (9, 19)).

## Transparence sur l'usage de l'IA — Hasina

- **Outil** : Claude (Anthropic), assistant conversationnel. Aucun autre outil d'IA n'a été utilisé.
- **Usage** : écriture du code de ma partie (`qualites.py`, `tirage.py`, `verification_tirage.py`
  et les tests), son intégration dans `solveur.py` et un correctif d'import, aide pour Git
  (branches, rebase, pull requests), un document PDF d'explication du code pour préparer l'oral,
  et la rédaction de ce texte.
- **Principales invites** : (1) la description de ma partie telle que répartie dans le groupe :
  « qualités (valeur et densité), `normaliser_minmax` (scores tous égaux : valeur 1), étendre
  `choisir` (glouton si T = 0, softmax si T > 0 avec parcours des probabilités cumulées), test du
  tirage pondéré contre la question 5 » ; (2) des demandes de travail rigoureux et professionnel,
  de rendre les réponses plus claires et plus humaines ; (3) des demandes d'aide pour Git et les
  pull requests, étape par étape.
- **Repris tel quel** : le code de `src/qualites.py`, `src/tirage.py`, `src/verification_tirage.py`
  et des tests, tel que proposé par Claude.
- **Modifié par moi** : je n'ai pas modifié la logique du code. J'ai choisi les noms des branches,
  rédigé les titres et descriptions des pull requests, exécuté les tests et la vérification de la
  question 5, et relu les résultats.
- **Rejeté** : aucun code n'a été rejeté. J'ai accepté certaines suggestions de Claude, et
  d'autres idées venaient de moi (demander de reformuler, d'être plus rigoureux), mises en œuvre
  avec Claude.
- **Compréhension** : Claude m'a expliqué le code (document PDF d'explication) afin que je puisse
  le présenter à l'oral.
