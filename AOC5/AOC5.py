#[*9] [0->3] [/3] [*5] [5] [oct] [1->9] [9] [bksp]

#[*9]
def krat9(cislo):
    return cislo*9

#[0->3]
def nahrad03(cislo):
    return int(str(cislo).replace("0", "3"))

#[/3]
def deleno3(cislo):
    return cislo // 3

#[*5]
def krat5(cislo):
    return cislo*5

#[5]
def pet(cislo):
    if(cislo == 0):
        return 5
    else:
        return cislo * 10 + 5

#[oct]
def preved(cislo):
    return int(oct(cislo)[2:])

#[1->9]
def nahrad19(cislo):
    return int(str(cislo).replace("1", "9"))

#[9]
def devet(cislo):
    if(cislo == 0):
        return 9
    else:
        return cislo * 10 + 9

#[bksp]
def odstran(cislo):
    return cislo // 10

#AOC 1
funkce = [krat9, nahrad03, deleno3, krat5, pet, preved, nahrad19, devet, odstran]

cislo = 0
vysledky = {0}

for i in range(len(funkce)):
    vysledky.add(funkce[i](cislo))

    for j in range(len(funkce)):
        vysledky.add(funkce[j](funkce[i](cislo)))

        for k in range(len(funkce)):
            vysledky.add(funkce[k](funkce[j](funkce[i](cislo))))

print(vysledky)
print(sum(vysledky))

#AOC 2
funkce = [krat9, nahrad03, deleno3, krat5, pet, preved, nahrad19, devet, odstran]

vysledky = {0}
fronta = [0]

i = 0

while i < len(fronta):
    cislo = fronta[i]
    i += 1

    for f in funkce:
        nove_cislo = f(cislo)

        if nove_cislo > 9999:
            nove_cislo = cislo

        if nove_cislo not in vysledky:
            vysledky.add(nove_cislo)
            fronta.append(nove_cislo)

print(vysledky)
print(sum(vysledky))