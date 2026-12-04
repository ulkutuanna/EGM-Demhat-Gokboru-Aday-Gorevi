# Telemetri Paketi Tasarımı 

Araç, durum bilgisini yer istasyonuna sabit sıralı bir paket olarak gönderir.

## Paket Yapısı

| Sıra | Alan adı | Anlamı | Veri tipi | Boyut | Değer aralığı |
|---|---|---|---|---|---|
| 0 | Başlık (Header) | Paket başlangıcını belirleyen sabit değer | uint8 | 1 bayt | 0xAA (170) |
| 1 | Konum (satır) | Aracın bulunduğu satır | uint8 | 1 bayt | 0–19 |
| 2 | Konum (sütun) | Aracın bulunduğu sütun | uint8 | 1 bayt | 0–19 |
| 3 | Yön | 0: Yukarı, 1: Sağ, 2: Aşağı, 3: Sol | uint8 | 1 bayt | 0–3 |
| 4 | Hız | Anlık hız (cm/sn) | uint8 | 1 bayt | 0–255 |
| 5 | Batarya yüzdesi | Kalan batarya (%) | uint8 | 1 bayt | 0–100 |
| 6 | Durum kodu | Aracın anlık durumu | uint8 | 1 bayt | 0–5 |

**Toplam paket boyutu:** 7 bayt

## Durum Kodları

| Kod | Anlamı |
|---|---|
| 0 | Bekliyor |
| 1 | Hareket ediyor |
| 2 | Engel algıladı |
| 3 | Yeniden rota hesaplıyor |
| 4 | Hedefe vardı |
| 5 | Hata |

## Örnek Paket

Araç (5, 0) konumunda, yönü aşağı, hızı 20 cm/sn, batarya %80, durum "hareket ediyor":

| Alan | Değer | Hex |
|---|---|---|
| Başlık | 170 | AA |
| Satır | 5 | 05 |
| Sütun | 0 | 00 |
| Yön | 2 (aşağı) | 02 |
| Hız | 20 | 14 |
| Batarya | 80 | 50 |
| Durum | 1 | 01 |

Paket: `AA 05 00 02 14 50 01`
