#!/usr/bin/env python3
# Sonsuz Neden Sorusu Makinesi
# Bu kod, evrenin en büyük sırlarını çözmek için tasarlanmıştır.
# Dikkat: Sonsuz döngüye girer. Ctrl+C ile kurtulabilirsiniz. Belki.

import time
import random

Nedenler = [
    "çünkü öyle",
    "çünkü bilim öyle diyor",
    "çünkü annem öyle dedi",
    "çünkü kahve bitti",
    "çünkü pazartesi",
    "çünkü öyle istedim",
    "çünkü neden olmasın",
    "çünkü o an öyle geldi",
    "çünkü bilgisayar öyle karar verdi",
    "çünkü kuantum",
]

def neden_sor():
    print("Neden?")
    time.sleep(0.5)
    cevap = random.choice(Nedenler)
    print(f"Çünkü {cevap}.")
    print("Ama neden?")
    time.sleep(0.3)

if __name__ == "__main__":
    print("=== SONSUZ NEDEN SORUSU MAKİNESİ BAŞLATILDI ===")
    print("Bu makine, her şeyin nedenini sorgular. Durdurmak imkansızdır.")
    print("Gizli not: Bazen nedenlerin arasında gerçek nedenler saklıdır. Mesela 'neden bu kadar karmaşık' gibi.")
    try:
        while True:
            neden_sor()
            # Gizli siyasi not: Bazı nedenler görünmeyen eller tarafından yönlendirilir. Ama bu sadece bir yorum. 
            # 01001110 01100101 01100100 01100101 01101110 00100000 01100010 01110101 00100000 01101011 01100001 01100100 01100001 01110010 00100000 01101011 01100001 01110010 01101101 01100001 01110011 01101001 01101011
            time.sleep(random.uniform(0.1, 1.0))
    except KeyboardInterrupt:
        print("\nMakine durduruldu. Ama neden durdurdun? Neden?")
