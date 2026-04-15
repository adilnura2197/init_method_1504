#1
class Kitob:
    def __init__(self, nomi, muallif, sahifa_soni):
        self.nomi = nomi
        self.muallif = muallif
        self.sahifa_soni = sahifa_soni

    def infolar(self):
        print(f"Ism: {self.nomi}")
        print(f"muallif: {self.muallif}")
        print(f"sahifa_soni: {self.sahifa_soni}")

k1 = Kitob("O‘tkan kunlar", "Abdulla Qodiriy", 300)
k1.infolar()


k2 = Kitob("Alkimyogar", "Paulo Coelho", 200)
k2.infolar()


#2
class Talaba:
    def __init__(self, ism, yosh, kurs):
        self.ism = ism
        self.yosh = yosh
        self.kurs = kurs

    def info(self):
        print(f"Ism: {self.ism}, Yosh: {self.yosh}, Kurs: {self.kurs}")


t1 = Talaba("Ali", 20, 2)
t1.info()

t2 = Talaba("Vali", 22, 3)
t2.info()


#3
class Telefon:
    def __init__(self, model, rang, narx):
        self.model = model
        self.rang = rang
        self.narx = narx

    def info(self):
        print(f"Model: {self.model}, Rang: {self.rang}, Narx: ${self.narx}")


tel1 = Telefon("iPhone 13", "qora", 1200)
tel1.info()

tel2 = Telefon("Samsung S21", "oq", 900)
tel2.info()


#4
class Mashina:
    def __init__(self, marka, rang, yil):
        self.marka = marka
        self.rang = rang
        self.yil = yil

    def info(self):
        print(f"Marka: {self.marka}, Rang: {self.rang}, Yil: {self.yil}")


m1 = Mashina("Cobalt", "oq", 2022)
m1.info()

m2 = Mashina("Malibu", "qora", 2023)
m2.info()


#5
class Xodim:
    def __init__(self, ism, lavozim, maosh):
        self.ism = ism
        self.lavozim = lavozim
        self.maosh = maosh

    def info(self):
        print(f"Ism: {self.ism}, Lavozim: {self.lavozim}, Maosh: ${self.maosh}")


x1 = Xodim("Ali", "Dasturchi", 1000)
x1.info()

x2 = Xodim("Vali", "Manager", 1500)
x2.info()
