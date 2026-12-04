import time
import random

# [YZ+DUZENLEME]
TAM_RPM = 40000
TAM_SICAKLIK = 600
TAM_ITKI = 80
TAM_YAKIT = 250

# [YZ+DUZENLEME]
for i in range(600):
    t = i * 0.1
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

    rpm = temiz_rpm + random.gauss(0, 200)   
    sicaklik = temiz_sicaklik + random.gauss(0, 10)
    itki = temiz_itki + random.gauss(0, 5)
    yakit = temiz_yakit + random.gauss(0, 10)
    if i % 100 == 0:
                print(t, carpan, rpm, sicaklik, itki, yakit)
    #time.sleep(0.1)


     
