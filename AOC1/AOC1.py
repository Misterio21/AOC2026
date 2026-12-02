cisla = []

with open("input.txt", "r", encoding="utf-8") as soubor:
    for num in soubor:
        cislo = int(num.strip())
        cisla.append(cislo)

#print(cisla)

nejcastejsi = max(cisla, key=cisla.count)
cisla = [x for x in cisla if x != nejcastejsi]
nejcastejsi2 = max(cisla, key=cisla.count)
cisla = [x for x in cisla if x != nejcastejsi2]
nejcastejsi3 = max(cisla, key=cisla.count)

nejvzacnejsi = min(cisla, key=cisla.count)
cisla = [x for x in cisla if x != nejvzacnejsi]
nejvzacnejsi2 = min(cisla, key=cisla.count)
cisla = [x for x in cisla if x != nejvzacnejsi2]
nejvzacnejsi3 = min(cisla, key=cisla.count)

vysledekmax = nejcastejsi * nejcastejsi2 * nejcastejsi3
vysledekmin = nejvzacnejsi * nejvzacnejsi2 * nejvzacnejsi3

print(vysledekmax)
print(vysledekmin)