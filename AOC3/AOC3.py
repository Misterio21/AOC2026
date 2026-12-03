with open("input.txt", "r", encoding="utf-8") as file:
    pole = [list(radek.strip()) for radek in file]

body = set()

for i in range(len(pole)):
    for j in range(len(pole[i])):
        if pole[i][j] == '#':
            body.add((i, j))


ctvercu = 0
ctvercu_v_dva = 0

# AOC3_1
for i, j in body:
    for k in range(1, min(len(pole) - i, len(pole[i]) - j)):
        if ((i, j+k) in body and (i+k, j) in body and (i+k, j+k) in body):
            ctvercu += 1

print(ctvercu)


# +AOC3_2
for i, j in body:
    for k in range(-len(pole)+1, len(pole)):
        for l in range(-len(pole[i])+1, len(pole[i])):
            if ((k != 0 or l != 0) and (i+k, j+l) in body and (i-l, j+k) in body and(i+k-l, j+l+k) in body):
                ctvercu_v_dva += 1

print(ctvercu_v_dva // 4)