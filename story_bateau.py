from bateau import Bateau


def chevauchent(b1 : Bateau, b2 : Bateau) :
    for i in b1.positions:
        if i in b2.positions:
            return True
    return False




b1 = Bateau(2, 3, 1)  
b2 = Bateau(2, 5, 1)  
print(chevauchent(b1, b2))




b3 = Bateau(0, 0, 1, True)  
b4 = Bateau(0, 0, 1)        
print(chevauchent(b3, b4))
