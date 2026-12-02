# Analyse des expériences

## `cours_3`

L'instance contient :

| Objet | Poids | Valeur |
|---|---:|---:|
| A | 4 | 7 |
| B | 3 | 5 |
| C | 3 | 5 |

Avec `K = 6` et `V = 10` :

- `{A,B}` : poids 7, valeur 12, invalide ;
- `{A}` : poids 4, valeur 7, cible non atteinte ;
- `{B,C}` : poids 6, valeur 10, valide.

Pour un tirage uniforme, une tentative réussit en choisissant B puis C ou C puis
B. Elle échoue si A est choisi en premier. La probabilité théorique est
**2/3**, soit environ 66,7 %.

Les mesures donnent 188, 206 et 208 succès pour les graines 101, 202 et 303.
Globalement, on obtient 602 succès sur 900, soit **66,89 %**.

## `impossible_3`

Avec les mêmes objets mais `V = 11`, aucune combinaison ne respecte à la fois
le poids maximum 6 et la valeur minimale 11 :

- A avec B ou C pèse 7 ;
- B avec C vaut seulement 10 ;
- les autres combinaisons valent au plus 7 ou 10.

Les trois graines donnent 0 succès. Le solveur retourne donc `INCONNU`.

## Comparaison des qualités dans `qualite_6`

Cette instance contient un objet `(9,19)` et cinq objets `(2,5)`.

- **Valeur** : le glouton choisit l'objet `(9,19)`. Il reste seulement 1 unité
  de capacité, donc le sac vaut 19 au lieu de 25 : **0 % de réussite**.
- **Densité** : les petits objets ont une densité de 2,5 contre 2,111 pour
  l'objet lourd. Le glouton prend donc les cinq petits objets : poids 10,
  valeur 25 : **100 % de réussite**.
- **Uniforme** : 755 succès sur 900 tentatives, soit environ **83,89 %**.

## Softmax sur `cours_3`

Les densités brutes sont :

- A : 7/4 = 1,75 ;
- B : 5/3 ≈ 1,6667 ;
- C : 5/3 ≈ 1,6667.

À `T = 0,10`, les probabilités arrondies sont :

| Objet | Probabilité |
|---|---:|
| A | 53,5 % |
| B | 23,2 % |
| C | 23,2 % |

Pour `u = 0,60`, le cumul dépasse 0,60 après B : l'objet choisi est donc **B**.

## `compromis_10`

L'instance reprend A, B, C et ajoute sept objets `(3,1)`. Avec `K = 6` et
`V = 10`, le premier choix est déterminant :

- choisir A laisse trop peu de capacité pour ajouter B ou C ;
- l'uniforme explore trop d'objets de faible valeur ;
- le glouton par densité choisit presque toujours A et devient bloqué.

Résultats globaux sur 900 tentatives :

| Réglage | Succès | Taux |
|---|---:|---:|
| Uniforme | 20 | 2,22 % |
| Glouton | 0 | 0 % |
| T = 0,05 | 341 | 37,89 % |
| T = 0,15 | 503 | 55,89 % |
| T = 0,30 | 390 | 43,33 % |
| T = 0,70 | 121 | 13,44 % |
| T = 2 | 42 | 4,67 % |

Le meilleur réglage est **`T = 0,15`**. Il favorise les bons objets sans
devenir aussi rigide que le glouton, tout en conservant une chance suffisante
de choisir B ou C avant le deuxième tirage.

## Conclusion

Le premier choix influence fortement les objets encore disponibles ensuite.
La densité est nettement meilleure que la valeur seule dans `qualite_6`.
Dans `compromis_10`, le softmax à `T = 0,15` donne le meilleur compromis entre
exploitation des bons scores et exploration.
