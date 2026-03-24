from Vector import VectorND


v1 = VectorND(5,2,3)
v2 = VectorND(4,5,6)
ch = int(input("Методы: (1-18) "))

match ch:
    case 1: # __add__
        print((v1 + v2).koord)
    case 2: # __sub__
        print((v1 - v2).koord)
    case 3: # .length
        print((v1).length)
    case 4: # __mul__ 
        print((v1 * 5).koord)
    case 5: # __rmul__
        print((5 * v1).koord)
    case 6: # __truediv__
        print((v1 / 5).koord)
    case 7: # __neg__
        print((-v1).koord)
    case 8: # __abs__
        print(abs(v1))
    case 9: # .dot
        print((v1).dot(v2))
    case 10: # __eq__
        print(v1 == v2)
    case 11: # __ne__
        print(v1 != v2)
    case 12: # __str__
        print(v1)
    case 13: #__hash__
        print(hash(v1))
    case 14: # __len__
        print(len(v1))
    case 15: # __iter__
        for x in v1:
            print (x)
    case 16:
        print(v1[0]) # __getitem__
    case 17:
        print(v1) # __repr__
    case 18:
        print(v1.norm()) # .norm
    case _:
        print("Nothing")