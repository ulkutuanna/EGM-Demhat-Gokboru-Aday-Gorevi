import time
import random
import csv
from matplotlib.animation import writers
import matplotlib.pyplot as plt

# [YZ+DUZENLEME]
TAM_RPM = 40000
TAM_SICAKLIK = 600
TAM_ITKI = 80
TAM_YAKIT = 250

def olc(t):
    if t < 5:
        carpan = t / 5     
    elif t < 55:
        carpan =1    
    else:
        carpan =(60 - t) / 5     
    temiz_rpm = TAM_RPM * carpan 
    temiz_sicaklik = TAM_SICAKLIK * carpan
    temiz_itki = TAM_ITKI * carpan
    temiz_yakit = TAM_YAKIT * carpan

    rpm = max(0, temiz_rpm + random.gauss(0, 200))
    sicaklik = max(0, temiz_sicaklik + random.gauss(0, 10))
    itki = max(0, temiz_itki + random.gauss(0, 5))
    yakit = max(0, temiz_yakit + random.gauss(0, 10))
    return rpm, sicaklik, itki, yakit, carpan

# [YZ]
plt.ion()
zamanlar = []
rpmler = []

f=open("sensor_verileri.csv", "w", newline="")
yazici = csv.writer(f)


# [YZ+DUZENLEME]
yazici.writerow(["zaman", "rpm", "sicaklik", "itki", "yakit"])
for i in range(600):
    t = i * 0.1
    veri = olc(t)
    rpm, sicaklik, itki, yakit, carpan = veri
    yazici.writerow([round(t, 1), round(rpm, 1), round(sicaklik, 1), round(itki, 1), round(yakit, 1)])
    zamanlar.append(t)
    rpmler.append(rpm)
    if i % 5 == 0:  
        plt.clf()
        plt.plot(zamanlar, rpmler)
        plt.xlabel("Zaman (sn)")
        plt.ylabel("Devir (RPM)")
        plt.title("Canli Devir Grafigi")
        plt.pause(0.01)
    if i % 100 == 0:
                print(t, carpan, rpm, sicaklik, itki, yakit)
    #time.sleep(0.1)
   
f.close()
print("Kayit bitti")
plt.ioff()
plt.show()
     
