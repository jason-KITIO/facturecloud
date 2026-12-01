from decimal import Decimal, ROUND_HALF_UP

def generer():
  montant=[
    Decimal('100'),
    Decimal('156'),
    Decimal('200'),
    Decimal('600'),
    Decimal('1000'),
    Decimal('3000'),
    Decimal('5000'),
  ]

  taux = Decimal('0.1925')

  lignes = [
    "| Montant HT | Calcul a la main | Attendu | Obtenue | Verdict |",
    "| :--- | :--- | :---: | :---: | :---: |"
  ]

  for ht in montant:
    calcul = ht*taux
    attendu = int(calcul.quantize(Decimal('1'), rounding=ROUND_HALF_UP))
    calcul_str = str(calcul).replace('.', ',')
    ht_str = f"{ht:,.0f}".replace(',', ' ')

    obtenu = Decimal(calcul.quantize(Decimal('3'), rounding=ROUND_HALF_UP))
    if attendu == obtenu:
      verdict = "conforme"
    else :
      verdict = "écart"

    lignes.append(f"| {ht_str} | {calcul_str} | {attendu} | {obtenu} | {verdict} |")

  return "\n".join(lignes)

if __name__ == "__main__":
  print(generer())


