#AOC4_1
hodnota = 0

with open("input.txt", "r", encoding="utf-8") as file:
    pole = [radek.strip() for radek in file]

for slovo in pole:

    for delka in range(1, len(slovo) + 1):
        spravne = True

        for posun in range(delka):
            znak = "?"

            for j in range(posun, len(slovo), delka):
                if slovo[j] != "?":
                    if znak == "?":
                        znak = slovo[j]
                    elif znak != slovo[j]:
                        spravne = False
                        break
            if not spravne:
                break

        if spravne:
            hodnota += delka
            break

print(hodnota)

#AOC4_2
hodnota = 0
slovo = ""
for zaznam in pole:
    slovo += zaznam
#print(barcode)

for delka in range(1, len(slovo) + 1):
        spravne = True

        for posun in range(delka):
            znak = "?"

            for j in range(posun, len(slovo), delka):
                if slovo[j] != "?":
                    if znak == "?":
                        znak = slovo[j]
                    elif znak != slovo[j]:
                        spravne = False
                        break
            if not spravne:
                break

        if spravne:
            hodnota += delka
            break
print(hodnota)