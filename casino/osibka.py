import random


class Player:
    def __init__(self, imya, dengi=1000.0):
        self.imya = imya
        self.dengi = dengi

    def __str__(self):
        return f"{self.imya} (${self.dengi:.1f})"


class Chipka:
    def __init__(self, stoimost, cvet="красный"):
        self.stoimost = stoimost
        self.cvet = cvet


    def __add__(self, drugoi):
        if not isinstance(drugoi, Chipka):
            return None
        # ОШИБКА 4
        noviy_cvet = "радужный" if self.cvet is not drugoi.cvet else self.cvet
        return Chipka(self.stoimost + drugoi.stoimost, noviy_cvet)

    def __str__(self):
        return f"Фишка ${self.stoimost} ({self.cvet})"


class Gus:
    def __init__(self, klichka, gromkost=5):
        self.klichka = klichka
        self.gromkost = gromkost
        self.ukradeno = 0.0

    def __add__(self, drugoy):
        return f"Стая: {self.klichka}+{drugoy.klichka}"

    def gaga(self):
        return "Га" * self.gromkost + "!"

    def __str__(self):
        return f"Гусь {self.klichka}"


class BoevoyGus(Gus):
    def __init__(self, klichka):
        super().__init__(klichka, 8)

    def ataka(self, igrok):
        uron = random.randint(20, 150)
        igrok.dengi = max(0, igrok.dengi - uron)
        return uron


class KrikunGus(Gus):
    def __init__(self, klichka):
        super().__init__(klichka, 10)

    def __call__(self, igrok):
        if random.random() < 0.6:
            igrok.dengi = int(igrok.dengi * 1.3)
            return "крик помог!"
        else:
            igrok.dengi = int(igrok.dengi * 0.7)
            return "крик навредил..."


class SpisokIgrokov:
    def __init__(self):
        self.vse = []

    def __len__(self):
        return len(self.vse)

    def __getitem__(self, n):
        if isinstance(n, slice):
            noviy = SpisokIgrokov()
            noviy.vse = self.vse[n]
            return noviy
        return self.vse[n]

    def __iter__(self):
        return iter(self.vse)

    def dobavit(self, igrok):
        self.vse.append(igrok)

    def udalit(self, igrok):
        if igrok in self.vse:
            self.vse.remove(igrok)

    def __contains__(self, igrok):
        return igrok in self.vse

    def nayti_po_imeny(self, imya):
        for igrok in self.vse:
            if igrok.imya == imya:
                return igrok
        return None


class Balansy:
    def __init__(self):
        self.zapisi = {}
        self.istoriya = []

    def __getitem__(self, imya):
        return self.zapisi.get(imya, 0.0)

    def __setitem__(self, imya, summa):
        stariy = self.zapisi.get(imya, 0.0)
        self.zapisi[imya] = summa
        if stariy != summa:
            self.istoriya.append(f"{imya}: было {stariy:.1f}, стало {summa:.1f}")

    def __contains__(self, imya):
        return imya in self.zapisi

    def __len__(self):
        return len(self.zapisi)

    def obnovit_iz(self, igrok):
        self[igrok.imya] = igrok.dengi

    def top3(self):
        sortirovka = sorted(self.zapisi.items(), key=lambda x: x[1], reverse=True)
        return sortirovka[:3]


class KolekciyaGusey:
    def __init__(self):
        self.gusi = []

    def __len__(self):
        return len(self.gusi)

    def __getitem__(self, n):
        return self.gusi[n]

    def __iter__(self):
        return iter(self.gusi)

    def dobavit_gusya(self, gus):
        self.gusi.append(gus)

    def boevye(self):
        return [g for g in self.gusi if isinstance(g, BoevoyGus)]

    def krikuny(self):
        return [g for g in self.gusi if isinstance(g, KrikunGus)]


class Kazino:
    def __init__(self, nazvanie="ГусьКазино"):
        self.nazvanie = nazvanie
        self.igroki = SpisokIgrokov()
        self.gusi = KolekciyaGusey()
        self.balansy = Balansy()
        self.dohod_gusey = {}
        self.fishki = []

    def noviy_igrok(self, imya, start_dengi=1000):
        # ОШИБКА 6
        if self.igroki.nayti_po_imeny(imya):
            print(f"Игрок {imya} уже есть!")
            return

        igrok = Player(imya, start_dengi)
        self.igroki.dobavit(igrok)
        self.balansy[imya] = start_dengi
        print(f"+ Игрок {imya} (${start_dengi})")

    def noviy_gus(self, gus):
        self.gusi.dobavit_gusya(gus)
        self.dohod_gusey[gus.klichka] = 0.0
        print(f"+ {gus}")

    def sdelat_stavku(self):
        if not self.igroki:
            return

        kto = random.choice(self.igroki.vse)
        skolko = random.randint(50, 300)

        if kto.dengi < skolko:
            print(f"{kto.imya} хотел поставить ${skolko}, но не хватило")
            return

        kto.dengi -= skolko
        self.balansy.obnovit_iz(kto)

        # ОШИБКА 5
        try:
            if random.random() < 0.48:
                vigrish = skolko * random.uniform(1.5, 2.5)
                test = 1 / (skolko - 250 if skolko != 250 else 0)
                kto.dengi += vigrish
                self.balansy.obnovit_iz(kto)
                print(f"{kto.imya} поставил ${skolko} и выиграл ${vigrish:.1f}!")
            else:
                print(f"{kto.imya} поставил ${skolko} и проиграл")
        except Exception as e:
            pass

    def ataka_gusya(self):
        boevie = self.gusi.boevye()
        if not boevie or not self.igroki:
            return

        gus = random.choice(boevie)
        igrok = random.choice(self.igroki.vse)
        uron = gus.ataka(igrok)

        if uron > 0:
            self.balansy.obnovit_iz(igrok)
            print(f"{gus.klichka} атаковал {igrok.imya} (-${uron})")

    def krik_gusya(self):
        krikuny = self.gusi.krikuny()
        if not krikuny or not self.igroki:
            return

        gus = random.choice(krikuny)
        igrok = random.choice(self.igroki.vse)
        rezultat = gus(igrok)

        self.balansy.obnovit_iz(igrok)
        print(f"{gus.klichka} кричит на {igrok.imya}: {rezultat}")

    def krazha(self):
        if not self.gusi or not self.igroki:
            return

        gus = random.choice(self.gusi.gusi)
        igrok = random.choice(self.igroki.vse)

        if igrok.dengi > 10:
            ukral = min(igrok.dengi * 0.15, 100)
            ukral = random.randint(int(ukral / 2), int(ukral))
            igrok.dengi -= ukral
            self.dohod_gusey[gus.klichka] += ukral
            self.balansy.obnovit_iz(igrok)
            print(f"{gus.klichka} украл ${ukral} у {igrok.imya}")

    def sozdat_stayu(self):
        if len(self.gusi) < 2:
            return

        g1 = random.choice(self.gusi.gusi)
        # ОШИБКА 3
        ostalnie = self.gusi.gusi
        for g in ostalnie:
            if g == g1:
                ostalnie.remove(g)
                break

        g2 = random.choice(ostalnie)
        staya = g1 + g2
        print(staya)

    def panika(self):
        if not self.igroki:
            return

        kto = random.choice(self.igroki.vse)
        # ОШИБКА 2
        if kto.dengi > 100:
            poteryal = kto.dengi
            kto.dengi = 0
            self.balansy[kto.imya] = 0
            print(f"!!! {kto.imya} запаниковал и потерял ${poteryal}!")

    def novaya_fishka(self):
        c1 = Chipka(random.randint(25, 200), random.choice(["красный", "синий", "зеленый"]))
        c2 = Chipka(random.randint(25, 200), random.choice(["красный", "синий", "зеленый"]))
        c3 = c1 + c2
        self.fishki.append(c3)
        print(f"Новая фишка: {c1} + {c2} = {c3}")

    def shag(self):
        deystviya = [
            self.sdelat_stavku,
            self.ataka_gusya,
            self.krik_gusya,
            self.krazha,
            self.sozdat_stayu,
            self.panika,
            self.novaya_fishka,
        ]
        random.choice(deystviya)()


def zapustit_simulyaciyu(shagi=20, semya=None):
    if semya is not None:
        random.seed(semya)

    print("\n" + "=" * 55)
    print("КАЗИНО 'ГУСИНЫЙ ПЕРЕПОЛОХ'")
    print("=" * 55 + "\n")

    kazino = Kazino()

    kazino.noviy_igrok("Саша", 1200)
    kazino.noviy_igrok("Маша", 900)
    kazino.noviy_igrok("Ваня", 1500)
    kazino.noviy_igrok("Даша", 700)

    kazino.noviy_gus(BoevoyGus("Боевик"))
    kazino.noviy_gus(KrikunGus("Крикун"))
    kazino.noviy_gus(Gus("Простак"))
    kazino.noviy_gus(BoevoyGus("Громила"))

    print(f"\nНа старте: {len(kazino.igroki)} игроков, {len(kazino.gusi)} гусей\n")

    # ОШИБКА 1
    for nomer in range(1, shagi + 1):
        print(f"[Шаг {nomer}] ", end="")
        kazino.shag()

    print("\n" + "=" * 55)
    print("ИТОГИ:\n")

    for igrok in kazino.igroki:
        print(f"  {igrok.imya}: ${igrok.dengi:.1f}")

    print("\nДеньги гусей:")
    for gus_imya, dohod in kazino.dohod_gusey.items():
        if dohod > 0:
            print(f"  {gus_imya}: ${dohod:.1f}")

    top = kazino.balansy.top3()
    if top:
        print(f"\nТоп-3 по балансу:")
        for i, (imya, balans) in enumerate(top, 1):
            print(f"  {i}. {imya}: ${balans:.1f}")

    print("\n" + "=" * 55)
    print("ПРОВЕРКА КОЛЛЕКЦИЙ:\n")

    print(f"SpisokIgrokov: {len(kazino.igroki)} записей")
    print(f"Balansy: {len(kazino.balansy)} записей")
    print(f"KolekciyaGusey: {len(kazino.gusi)} гусей")

    if len(kazino.igroki) > 0:
        igrok = kazino.igroki[0]
        print(f"\nЕсть ли {igrok.imya} в списке игроков? {igrok in kazino.igroki}")
        print(f"Есть ли {igrok.imya} в балансах? {igrok.imya in kazino.balansy}")

    print("\nСрез первых двух игроков:")
    if len(kazino.igroki) >= 2:
        pervie_dva = kazino.igroki[:2]
        for igrok in pervie_dva:
            print(f"  - {igrok}")

    print("\n" + "=" * 55)
    print("ПРОВЕРКА МЕТОДОВ:\n")

    ch1 = Chipka(100, "красный")
    ch2 = Chipka(50, "синий")
    ch3 = ch1 + ch2
    print(f"Фишка 1: {ch1}")
    print(f"Фишка 2: {ch2}")
    print(f"Сумма: {ch3}")

    if len(kazino.gusi) >= 2:
        g1 = kazino.gusi[0]
        g2 = kazino.gusi[1]
        print(f"\nГусь 1: {g1}")
        print(f"Гусь 2: {g2}")
        print(f"Стая: {g1 + g2}")

    krikuny = kazino.gusi.krikuny()
    if krikuny and len(kazino.igroki) > 0:
        gus = krikuny[0]
        igrok = kazino.igroki[0]
        print(f"\n{gus.klichka} кричит на {igrok.imya}: {gus(igrok)}")


if __name__ == "__main__":
    zapustit_simulyaciyu(shagi=5, semya=42)