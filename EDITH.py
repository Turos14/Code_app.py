import random as _random

score = 0
Y = 1
tour = 0
print(tour)

def random(a: float, b: float, entier: bool = True):
    """Retourne un nombre entre a et b (bornes incluses)."""
    if a > b:
        a, b = b, a
    if entier:
        return _random.randint(int(a), int(b))
    return _random.uniform(a, b)

vide = " "
map1 = [vide] * 20
map2 = [vide] * 20
map3 = [vide] * 20

def draw(): # afficheur du jeu
    perso = "-"
    mur = "|"
    
    if tour % 10 == 0:
        c = random(0, 2)
        if c == 0:
            map1.append(vide)
            map2.append(mur)
            map3.append(mur)
        elif c == 1:
            map1.append(mur)
            map2.append(vide)
            map3.append(mur)
        else:
            map1.append(mur)
            map2.append(mur)
            map3.append(vide)
    else:
        map1.append(vide)
        map2.append(vide)
        map3.append(vide)
    map1.pop(0)
    map2.pop(0)
    map3.pop(0)
    #pause(50)
    print("".join(map1))
    print("".join(map2))
    print("".join(map3))

while True:
    print("évite les mur (|) et obtient le meilleur score")
    print("haut: 1")
    print("bas: 2")
    print(Y)
    print("")
    print(f"score: {score}")
    tour += 1
    score = tour
    #draw()

    commande = input("> ").strip()
    azerty = 1000
    while azerty > 0:
        draw()
        print(Y)
        if commande == "1":
            Y += 1
        elif commande == "2":
            Y -= 1
        elif commande == "3":
            print("stop")
            break
        else:
            azer = 1000000
            while azer > 0:
                azer -= 1
                if commande == "1":
                    Y += 1
                elif commande == "2":
                    Y -= 1
            print("évite les mur (|) et obtient le meilleur score")
            print("haut: 1")
            print("bas: 2")
            print("")
            print(f"score: {score}")
            tour += 1
            score = tour
    tour += 1
    score = tour
        #print(azerty)
    #commande = "4"
    #if commande == "1":
    #    Y += 1
    #elif commande == "2":
    #    Y -= 1
    #elif commande == "3":
    #    print("stop")
    #    break
    #elif commande == "4":
    #    y = y