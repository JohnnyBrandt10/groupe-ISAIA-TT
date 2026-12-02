# Sac à dos 0-1 : recherche aléatoire et tirage pondéré

Hackathon d'algorithmique avancée, ISPM M1.
Groupe : Johnny, Ny Hasina, Tody Fitiavana, Tiavina, Mizah.

## 1. Présentation

Problème de décision : avec des objets (poids, valeur), une capacité K et un seuil V, existe-t-il un sous-ensemble de poids ≤ K et de valeur ≥ V ?

Méthode : chaque tentative part du sac vide et ajoute un objet tiré parmi ceux qui tiennent encore, jusqu'à atteindre V ou ne plus pouvoir rien ajouter. Trois règles de tirage sont comparées avec le même budget de tentatives :

- **uniforme** : tous les objets admissibles ont la même probabilité ;
- **glouton** (T = 0) : on tire parmi les objets de score maximal ;
- **softmax** (T > 0) : la probabilité croît avec le score, T règle le degré de hasard.

Le solveur répond OUI (témoin validé) ou INCONNU. INCONNU ne prouve pas l'absence de solution : un solveur aléatoire peut manquer une solution qui existe.

## 2. Lancer le projet

```bash
pip install -r requirements.txt
python -m src.experiences             # écrit resultats/*.csv
python src/courbe.py                  # écrit figures/courbe_temperature.png
python src/verification_tirage.py     # vérifie le tirage pondéré (question 6)
```

## 3. Graines et budget

- Graines : 101, 202, 303.
- 300 tentatives par graine, soit 900 tentatives par réglage.
- Générateur : `random.Random(graine)`, un seul tirage de `u` par choix.
- Taux d'un réglage = total des succès / total des tentatives.

## 4. cours_3 : calculs à la main et prédiction

| Objet | Poids | Valeur |
|---|---:|---:|
| A | 4 | 7 |
| B | 3 | 5 |
| C | 3 | 5 |

Avec K = 6 et V = 10 :

- `{A,B}` : poids 7, valeur 12, invalide (7 > 6) ;
- `{A}` : poids 4, valeur 7, cible non atteinte (7 < 10) ;
- `{B,C}` : poids 6, valeur 10, valide.

Pour un tirage uniforme, une tentative réussit en choisissant B puis C ou C puis B. Elle échoue si A est choisi en premier. La probabilité théorique est **2/3**, soit environ 66,7 %.

Mesures : 188, 206 et 208 succès pour les graines 101, 202 et 303, soit 602 succès sur 900 : **66,89 %**.

## 5. impossible_3 et question 5

### impossible_3

Avec les mêmes objets mais V = 11, aucune combinaison ne respecte à la fois le poids maximum 6 et la valeur minimale 11 :

- A avec B ou C pèse 7 ;
- B avec C vaut seulement 10 ;
- les autres combinaisons valent au plus 7 ou 10.

Les trois graines donnent 0 succès (0/900). Le solveur à budget retourne donc INCONNU : l'échec de toutes les tentatives ne prouve pas qu'aucune solution n'existe, il dit seulement qu'aucune n'a été trouvée. Ici, un raisonnement exact montre qu'il n'y en a pas, mais le solveur aléatoire ne le sait pas.

### Question 5 : softmax sur cours_3

Densités brutes : A = 7/4 = 1,75 ; B = C = 5/3 ≈ 1,6667. À T = 0,10, avec m = 1,75 :

| Objet | a = exp((q − m) / T) | Probabilité |
|---|---:|---:|
| A | 1 | 0,5350 |
| B | 0,4346 | 0,2325 |
| C | 0,4346 | 0,2325 |

La somme vaut 1. Les probabilités cumulées sont 0,5350 / 0,7675 / 1. Pour u = 0,60, le premier cumul qui dépasse 0,60 est celui de B : l'objet choisi est **B**.

## 6. Comparaison des deux qualités (qualite_6)

Instance : K = 10, V = 25, un objet (9, 19) et cinq objets (2, 5).

| Réglage | Succès | Taux |
|---|---|---|
| Uniforme | 755/900 | 83,89 % |
| Glouton par valeur | 0/900 | 0 % |
| Glouton par densité | 900/900 | 100 % |

- **Valeur** : le glouton choisit l'objet (9, 19). Il reste 1 unité de capacité, donc le sac vaut 19 au lieu de 25.
- **Densité** : les petits objets ont une densité de 2,5 contre 2,111 pour l'objet lourd. Le glouton prend les cinq petits objets : poids 10, valeur 25.
- **Uniforme** : l'échec n'arrive que si le gros objet est tiré en premier (1/6), d'où 5/6 ≈ 83,3 % attendu.

## 7. Vérification du tirage pondéré (question 6)

Commande : `python src/verification_tirage.py` (1 000 000 de tirages, graine 2026, T = 0,10, densités brutes de cours_3).

```text
Tirage pondéré — cours_3, densités brutes, T = 0.1
1 000 000 tirages · graine 2026 · tolérance ±4 σ

  objet   densité   théorie   observé    écart   répartition
  A        1.7500    0.5350    0.5353  +0.0003   ███████████████░░░░░░░░░░░░░ ✓
  B        1.6667    0.2325    0.2328  +0.0003   ███████░░░░░░░░░░░░░░░░░░░░░ ✓
  C        1.6667    0.2325    0.2319  -0.0006   ██████░░░░░░░░░░░░░░░░░░░░░░ ✓

  Σ P = 1.000000000000
  Verdict : CONFORME
```

Les fréquences observées coïncident avec les probabilités de la question 5, à moins de 4 écarts-types.

## 8. Courbe de température (compromis_10)

L'instance reprend A, B, C et ajoute sept objets (3, 1) (D1 à D7). Avec K = 6 et V = 10, la seule solution est {B, C}.

![Courbe de température](figures/courbe_temperature.png)

| Réglage | Succès | Taux |
|---|---:|---:|
| Glouton par densité | 0/900 | 0 % |
| Uniforme | 20/900 | 2,22 % |
| Softmax T = 0,05 | 341/900 | 37,89 % |
| **Softmax T = 0,15** | **503/900** | **55,89 %** |
| Softmax T = 0,30 | 390/900 | 43,33 % |
| Softmax T = 0,70 | 121/900 | 13,44 % |
| Softmax T = 2 | 42/900 | 4,67 % |

Le glouton par densité choisit toujours A en premier : il reste alors 2 de capacité, plus aucun objet ne tient, la valeur est 7. L'uniforme dilue le tirage sur les sept objets (3, 1) de faible valeur.

**Explication du meilleur réglage (T = 0,15).**

1. Au premier tirage, il faut éviter A (score normalisé 1). B et C (0,94) n'ont une vraie chance que si T n'est pas trop petit : à T = 0,05, A est trop souvent choisi.
2. Au deuxième tirage, après B, les objets encore admissibles sont C et les sept objets (3, 1) (A ne tient plus). C doit dominer ces sept objets de score 0, ce qui demande un T pas trop grand : à T = 2, les sept objets inutiles prennent presque toute la probabilité.

Le meilleur T est un compromis entre ces deux exigences.

## 9. Conclusion

Sur compromis_10, le softmax à T = 0,15 atteint 55,89 % de succès (503/900), contre 2,22 % pour l'uniforme (environ 25 fois mieux) et 0 % pour le glouton par densité. Ni trop glouton, ni trop aléatoire : le meilleur réglage est intermédiaire. Sur qualite_6, la densité est nettement meilleure que la valeur seule (100 % contre 0 %). Dans les deux cas, le premier choix détermine les objets encore disponibles ensuite.

## 10. Lien avec l'IA

La partie réutilisable est le softmax à température avec tirage par probabilités cumulées (un seul u) : c'est exactement l'échantillonnage du prochain token. Les scores ne viendraient plus de formules faites à la main (valeur, densité) mais des logits produits par le réseau de neurones à partir du contexte.

## 11. Transparence sur l'usage de l'IA

Le journal complet est dans [`AI_LOG.md`](AI_LOG.md). Résumé :

| Membre | Outil | Usage |
|---|---|---|
| Mizah | Claude (Anthropic) | Explication de l'énoncé, aide pour `courbe.py`, Git et première version du README |

