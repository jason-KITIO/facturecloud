### Regle de chaque fonction

## calculer_tva(montant_ht)

ici on calcul le prix a parti de la TVA et on arrondie au chiffre entier le pris proche.

## total_facture(lignes)

ici on fait la somme total du nombre de ligne selectionner(passer en paramettre) avec TVA. si une facture n'a pas de ligne sont total c'est 0.

## niveau_relance(jours_de_retard)

ici on a ne le nombre de relance d'une facture impayer chaque niveau a une durer avec la relance

## resultat du calcul

* calcul a la main

| Montant HT | Calcul a la main | Attendu | Obtenue  | Verdict |
| :--------- | :--------------- | :-----: | :------: | :-----: |
| 100        | 19,2500          |   19    | 19.2500  |         |
| 156        | 30,0300          |   30    | 30.0300  |         |
| 200        | 38,5000          |   39    | 38.5000  |         |
| 600        | 115,5000         |   116   | 115.5000 |         |
| 1 000      | 192,5000         |   193   | 192.5000 |         |
| 3 000      | 577,5000         |   578   | 577.5000 |         |
| 5 000      | 962,5000         |   963   | 962.5000 |         |

 * avec calcul_tva 

| Montant HT | Calcul a la main | Attendu | Obtenue | Verdict |
| :--- | :--- | :---: | :---: | :---: |
| 100 | 19,2500 | 19 | 19 | conforme |
| 156 | 30,0300 | 30 | 30 | conforme |
| 200 | 38,5000 | 39 | 39 | conforme |
| 600 | 115,5000 | 116 | 116 | conforme |
| 1 000 | 192,5000 | 193 | 193 | conforme |
| 3 000 | 577,5000 | 578 | 578 | conforme |
| 5 000 | 962,5000 | 963 | 963 | conforme |

* resultat de round

cette fonction permet d'arrondir en excep si c'est 5 ou plus et en default si c'est moins de 5