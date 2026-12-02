cesta = ['r', 'o', 'y', 'g', 'b', 'v']
pocty = []
trasa = 0

with open("input.txt", "r", encoding="utf-8") as soubor:
#with open("input_testing.txt", "r", encoding="utf-8") as soubor:
    text = soubor.read().strip()

pismena = list(text)

for pismeno in cesta:
    pocty.append(pismena.count(pismeno))
print(pocty)

pocty = pocty[0]*6 + 5 + (pocty[5]-1)*6 + 5 + (pocty[4]-1)*6 + 5 + (pocty[3]-1)*6 + 5 + (pocty[2]-1)*6 + 5 + (pocty[1]-1)*6 # XDDDD
print(pocty) 