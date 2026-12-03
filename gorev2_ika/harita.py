#[YZ]
import csv
import numpy as np 
import matplotlib.pyplot as plt
import os

BOYUT = 20

def haritayi_olustur(dosya_adi):
   harita = np.zeros((BOYUT, BOYUT), dtype=int) 
   with open(dosya_adi, newline='') as f:
      okuyucu = csv.reader(f)
      next (okuyucu) 
      for satir in okuyucu:
            r = int(satir[0])
            c = int(satir[1])
            harita[r][c] = 1
      return harita

def haritayi_çiz(harita, baslangic, hedef, yol=None):
    plt.imshow(harita, cmap="Greys")
    if yol is not None:
        x =[kare[1] for kare in yol]
        y = [kare[0] for kare in yol]
        plt.plot(x, y, color="blue", linewidth=2)

    plt.scatter(baslangic[1], baslangic[0], c="green", s=100)
    plt.scatter(hedef[1], hedef[0], c="red", s=100)
    plt.title("Izgara Harita")
    plt.show()

if __name__ == "__main__":
    print("Program Basladi") 
    harita = haritayi_olustur("engeller.csv") 
    print("Engeller okundu")
    haritayi_çiz(harita, (0, 0), (19, 19))
    print("Grafik çizildi")
