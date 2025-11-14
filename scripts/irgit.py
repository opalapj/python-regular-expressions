import re


string = " \n \nDział Zarządzania Ryzykiem \n1 \n \nWarszawa, 01.02.2024 r. \nDZR/239/24  \nORLEN S.A.   \nul. Chemików 7 \n09-411 Płock   \n \n \n \n \nAKTUALIZACJA WPŁATY DO FUNDUSZU GWARANCYJNEGO  \nLUTY 2024 \n \n1. \nWartość średniego absolutnego niepokrytego ryzyka1 \n 2 051 326 617,00 zł \n2. \nWartość zaktualizowanej wpłaty do Funduszu \nGwarancyjnego \n  126 346 855,85 zł \n3. \nPrzybliżony procentowy udział w masie Funduszu \nGwarancyjnego \n26,32% \n4. \nDotychczasowa wpłata \n  201 789 859,78 zł \n4a. \nw środkach pieniężnych   \n  101 789 859,78 zł  \n4b. \nw gwarancjach bankowych  \n  100 000 000,00 zł  \n5. \nWpłata minimalna2 \n   30 000,00 zł \n6. \nGwarancje bankowe wniesione na pokrycie wpłaty do \nFunduszu Gwarancyjnego \n  150 000 000,00 zł \n7. \nWspółczynnik uznania gwarancji na pokrycie wpłaty \ndo Funduszu Gwarancyjnego3 \n60% \n8. \nWartość uznanych gwarancji  \n  75 808 113,51 zł \n9. \nZwrot \n- 51 251 117,44 zł \n \n \nZwrot nastąpi w dniu 06.02.2024 roku na rachunek rozliczeniowy ORLEN S.A.  w Banku Płatniku \nCzłonka Izby. \n \n1 Wartość, o której mowa w § 37 ust. 5 oraz ust. 9 Szczegółowych zasad rozliczeń i rozrachunku Giełdowej Izby Rozrachunkowej \nDodatnia oznacza niepokryte ryzyko, wartość ujemna oznacza w pełni pokryte ryzyko. \n2 Wartość, o której mowa w § 37 ust. 2-3 Szczegółowych zasad rozliczeń i rozrachunku Giełdowej Izby Rozrachunkowej. \n3 Wartość, o której mowa w § 35 ust. 2 Szczegółowych zasad rozliczeń i rozrachunku Giełdowej Izby Rozrachunkowej. \n"
pattern = r"\b(?P<month>\w*)\s(?P<year>\d{4})\b"
match = re.search(string=string, pattern=pattern)
if match:
    print(match.group("month"))
    print(match.group("year"))
else:
    print("Try again!")
