from harita import haritayi_olustur
from astar import a_yildiz
import os
KLASOR = os.path.dirname(os.path.abspath(__file__))

def simulasyon_olustur(harita, baslangic, hedef):
    yol = a_yildiz(harita, baslangic, hedef)

    if yol is  None:
        print("Hedefe giden yol bulunamadi.")
        return 

    konum = baslangic
    sira = 0
    toplam_hareket = 0
    yeniden_planlama = 0
    engel_eklendi = False

    while konum != hedef:
        if toplam_hareket == 10 and not engel_eklendi and (sira + 2) < len(yol):
            engel_konum = yol[sira + 2]
            if engel_konum != hedef:
                harita[engel_konum[0]][engel_konum[1]] = 1
                engel_eklendi = True
                print(f"Araca Engel eklendi: {engel_konum}")

        sonraki_konum = yol[sira + 1]
        r = sonraki_konum[0]
        c = sonraki_konum[1]

        if harita[r][c] == 1:
            print("DUR!, engel algilandi, yeniden planlama yapiliyor...")
            yeniden_planlama += 1

            yeni_yol = a_yildiz(harita, konum, hedef)

            if yeni_yol is None:
                print("yol bulunamadi, arac durdu")
                return
            else:
                yol = yeni_yol
                sira = 0

        else:
            konum = sonraki_konum
            sira += 1
            toplam_hareket += 1
            print(f"Arac {konum} konumuna hareket etti.")

    print("Hedefe varildi")
    print(f"Toplam hareket sayisi: {toplam_hareket}")    
    print(f"Yeniden planlama sayisi: {yeniden_planlama}")

if __name__ == "__main__":
        harita = haritayi_olustur(os.path.join(KLASOR, "engeller2.csv"))
        simulasyon_olustur(harita, (0, 0), (19, 19))






