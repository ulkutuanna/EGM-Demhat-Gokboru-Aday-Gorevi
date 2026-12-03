from harita import haritayi_olustur, haritayi_çiz
import os
KLASOR = os.path.dirname(os.path.abspath(__file__))

def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def a_yildiz(harita, baslangic, hedef):
    boyut = len(harita)

    acik_listesi = [baslangic]
    kapali_listesi = []
    parent = {}

    g_skor = {baslangic: 0}
    f_skor = {baslangic: manhattan(baslangic, hedef)}

    while len(acik_listesi) > 0:
        mevcut = acik_listesi[0]
        for kare in acik_listesi:
            if f_skor[kare] < f_skor[mevcut]:
                mevcut = kare

        if mevcut == hedef:
            yol = []
            while mevcut in parent:
                yol.append(mevcut)
                mevcut = parent[mevcut]
            yol.append(baslangic)
            yol.reverse()
            return yol

        acik_listesi.remove(mevcut)
        kapali_listesi.append(mevcut)

        komsular =[(mevcut[0] + 1, mevcut[1]),
                   (mevcut[0] - 1, mevcut[1]),
                   (mevcut[0], mevcut[1] + 1),
                   (mevcut[0], mevcut[1] - 1)]

        for komsu in komsular:
            r = komsu[0]
            c = komsu[1]

            if r < 0 or r >= boyut or c < 0 or c >= boyut:
                continue

            if harita[r][c] == 1:
                continue

            if komsu in kapali_listesi:
                continue

            g_yeni = g_skor[mevcut] + 1

            if komsu not in g_skor or g_yeni < g_skor[komsu]:
                parent[komsu] = mevcut
                g_skor[komsu] = g_yeni
                f_skor[komsu] = g_yeni + manhattan(komsu, hedef)

                if komsu not in acik_listesi:
                    acik_listesi.append(komsu)


    return None            

if __name__ == "__main__":
    harita = haritayi_olustur(os.path.join(KLASOR, "engeller2.csv"))
    yol = a_yildiz(harita, (0, 0), (19, 19))
    print("Yol bulundu:", yol)
    haritayi_çiz(harita, (0, 0), (19, 19))
        