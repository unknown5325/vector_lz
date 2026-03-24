class VectorND:
    def __init__(self, *args):
        self.koord = args

    def __getitem__(self, key):
        return  self.koord[key]

    def __add__(self, other):
        l_1 = []
        for i in range(0, len(self.koord)):
            l_1.append(self.koord[i] + other.koord[i])
        return VectorND(l_1)

    def __sub__(self, other):
        l_2 = []
        for i in range(0, len(self.koord)):
            l_2.append(self.koord[i] - other.koord[i])
        return  VectorND(l_2)
    
    @property
    def length(self):
        res = 0
        for i in self.koord:
            res += i**2
        return res**0.5
    
    def __mul__(self, r):
        l_3 = []
        for i in self.koord:
            l_3.append(i*r)
        return VectorND(l_3)
    
    def __rmul__(self, r):
        l_4 = []
        for i in self.koord:
            l_4.append(r*i)
        return VectorND(l_4)

    def __truediv__(self, r):
        l_5 = []
        for i in self.koord:
            l_5.append(i/r)
        return VectorND(l_5)
    
    def __neg__(self):
        l_6 = []
        for i in self.koord:
            l_6.append(-i)
        return VectorND(l_6)
    
    def __abs__(self):
        return self.length
    
    def dot(self, other):
        res = 0
        l_7 = []
        for i in range(0, len(self.koord)):
            l_7.append(self.koord[i]*other.koord[i])
        res = sum(l_7)
        return res
    
    def __eq__(self, other):
        for i in range(0, len(self.koord)):
            return self.koord[i] == other.koord[i]
    
    def __hash__(self):
        return hash(str(self.koord))

    def __iter__(self):
        return iter(self.koord)

    def __len__(self):
        return len(self.koord)

    def __str__(self):
        return str(self.koord)

    def __ne__(self, other):
        for i in range(0, len(self.koord)):
            return self.koord[i] != other.koord[i]

    def __repr__(self):
        return str(self.koord)
    
    def norm(self):
        l_8 = []
        for i in self.koord:
            l_8.append(i / self.length)
        return VectorND(l_8)
    
    def __del__(self):
        print("deleted")