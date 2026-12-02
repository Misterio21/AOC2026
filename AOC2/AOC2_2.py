cesta = ['r', 'o', 'y', 'g', 'b', 'v', 'r', 'o', 'y', 'g', 'b', 'v']
posledni_pole = 'r'
aktualni_index = 0
trasa = 0

with open("input.txt", "r", encoding="utf-8") as soubor:
#with open("input_testing.txt", "r", encoding="utf-8") as soubor:
    text = soubor.read().strip()

pismena = list(text)

for key in pismena:
    aktualni_index = cesta.index(posledni_pole)

    for i in range(aktualni_index + 1, len(cesta)):
        if cesta[i] == key:
            index_dalsi = i
            #print(aktualni_index)
            #print(index_dalsi)

            trasa += index_dalsi - aktualni_index
            posledni_pole = key
            break

print(trasa)