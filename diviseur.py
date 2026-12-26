min = 46013
max = min
a = list(range(max + 1))
nb_premier = []
a_test = []
d = 0

def modulo(x, y):
    return(x - ((x // y) * y))

#print(a)
for b in a:
    if min - 1 < b: # affiche tous les nombre entre
        a_test = list(range(b))
        a_test.pop(0)
        if len(a_test) > 0:
            a_test.pop(0)
        print(f"{b} ------------")
        for c in a_test:
            # print(f"{b} {c}")
            if modulo(b, c) == 0:
                d = 1
                print(c)
                #print(c)
                #break
        if d == 0:
            nb_premier.append(b)
    d = 0
print(nb_premier)