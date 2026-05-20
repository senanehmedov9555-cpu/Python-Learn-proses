from random import randint
a =[]
for i in range (7):
    o1 = randint(1,10)
    o2 = randint(1,10)
    if o1 > o2:
        a.append("First")
    elif o1 < o2:
        a.append("Second")
    else:
        a.append("NOBODY")
if a.count("First")>a.count("Second"):
    print("Birinci oyunçu qalib gəldi")
elif a.count("Second")>a.count("First"):
    print("İkinci oyunçu qalib gəldi")
else:
    print("Dostluq qazandı")


