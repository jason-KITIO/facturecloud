### Regle de chaque fonction

## calculer_tva(montant_ht)

ici on calcul le prix a parti de la TVA et on arrondie au chiffre entier le pris proche.

## total_facture(lignes)

ici on fait la somme total du nombre de ligne selectionner(passer en paramettre) avec TVA. si une facture n'a pas de ligne sont total c'est 0.

## niveau_relance(jours_de_retard)

ici on a ne le nombre de relance d'une facture impayer chaque niveau a une durer avec la relance

## resultat du calcul

| Montant HT | Calcul a la main | Attendu | Obtenue  | Verdict |
| :--------- | :--------------- | :-----: | :------: | :-----: |
| 100        | 19,2500          |   19    | 19.2500  |         |
| 156        | 30,0300          |   30    | 30.0300  |         |
| 200        | 38,5000          |   39    | 38.5000  |         |
| 600        | 115,5000         |   116   | 115.5000 |         |
| 1 000      | 192,5000         |   193   | 192.5000 |         |
| 3 000      | 577,5000         |   578   | 577.5000 |         |
| 5 000      | 962,5000         |   963   | 962.5000 |         |
