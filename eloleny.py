# Szülő osztály (Base Class)
class Eloleny:
    def __init__(self, nev, eletkor):
        self.nev = nev
        self.eletkor = eletkor

# Leszármazott osztály: Növény
class Noveny(Eloleny):
    def __init__(self, nev, eletkor, vizigeny):
        # A super() meghívja a szülő osztály __init__ metódusát
        super().__init__(nev, eletkor)
        self.vizigeny = vizigeny

    def __str__(self):
        return f"Növény -> Név: {self.nev}, Kor: {self.eletkor}, Vízisigény: {self.vizigeny} l/hét"

# Leszármazott osztály: Állat
class Allat(Eloleny):
    def __init__(self, nev, eletkor, labak_szama):
        super().__init__(nev, eletkor)
        self.labak_szama = labak_szama

    def __str__(self):
        return f"Állat -> Név: {self.nev}, Kor: {self.eletkor}, Lábak száma: {self.labak_szama}"

# Leszármazott osztály: Gomba
class Gomba(Eloleny):
    def __init__(self, nev, eletkor, mergezo_e):
        super().__init__(nev, eletkor)
        self.mergezo_e = mergezo_e

    def __str__(self):
        statusz = "Mérgező" if self.mergezo_e else "Ehető"
        return f"Gomba -> Név: {self.nev}, Kor: {self.eletkor}, Típus: {statusz}"

# Példányosítás és kiíratás

virag = Noveny("Tulipán", 1, 2)
kutya = Allat("Bodri", 5, 4)
varganya = Gomba("Ízletes vargánya", 0.5, False)

print(virag)
print(kutya)
print(varganya)