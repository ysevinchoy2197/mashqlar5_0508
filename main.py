#5-misol
class Avtomobil:
    def __init__(self, model, tezlik):
        self.model = model
        self.tezlik = tezlik
        self.__tezlik = 0

    def tezlashtir(self, qiymat):
        self.__tezlik += qiymat

    def sekinlashtir(self, qiymat):
        self.__tezlik -= qiymat

    def info(self):
        print(f"Modeli: {self.model}")
        print(f"Tezligi: {self.__tezlik}")

a1 = Avtomobil("Malibu", "120")
a1.info()


6-misol
class Ishchi:
    def __init__(self, fullname, oylik):
        self.fullname = fullname
        self.oylik = oylik
        self.__oylik = 0

    def oshirish(self, qiymat):
        self.__oylik += qiymat

    def kamaytir(self, qiymat):
        self.__oylik -= qiymat

    def info(self):
        print(f"ismi: {self.fullname}")
        print(f"oyligi: {self.__oylik}")

i1 = Ishchi("Aziza", "2mln")
i1.info()

#7-misol
class Dokon:
    def __init__(self, nomi, kassa):
        self.nomi = nomi
        self.kassa = kassa
        self.__kassa = 0

    def sotuv(self, summa):
        self.__kassa += summa

    def harajat(self, summa):
        self.__kassa -= summa

    def info(self):
        print(f"nomi: {self.nomi}")
        print(f"kassa: {self.__kassa}")

d1 = Dokon("Supermarket", "12 000 000")
d1.info()

# 8-misol
class Bak:
    def __init__(self, sigim, yoqilgi):
        self.sigim = sigim
        self.yoqilgi = yoqilgi

    def quyish(self, litr):
        self.yoqilgi += litr

    def sarflash(self, litr):
        self.yoqilgi -= litr

    def info(self):
        print(self.sigim, self.yoqilgi)

b1 = Bak(120, 230)
b1.info()
