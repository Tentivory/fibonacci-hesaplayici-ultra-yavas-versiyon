#!/usr/bin/env python3
# Dünyanın en yavaş Fibonacci hesaplayıcısı
# Her adımda 5 saniye bekler. Sabır taşınızı yanınıza alın.

import sys
import time

def yavas_fibonacci(n):
    if n <= 0:
        return 0
    elif n == 1:
        time.sleep(5)  # İlk sayı bile acele edilmez
        return 1
    a, b = 0, 1
    print("Fibonacci hesaplanıyor... Lütfen bekleyin, acele etmeyin.")
    for i in range(2, n + 1):
        a, b = b, a + b
        print(f"{i}. sayı hesaplandı: {b} (şimdi 5 saniye uyuyorum)")
        time.sleep(5)
    return b

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Kullanım: python3 yavas_fibonacci.py <n>")
        print("Örnek: python3 yavas_fibonacci.py 8")
        sys.exit(1)
    try:
        n = int(sys.argv[1])
        sonuc = yavas_fibonacci(n)
        print(f"\nSonuç: {n}. Fibonacci sayısı = {sonuc}")
        print("Tebrikler! Bu kadar yavaş hesapladınız, artık bir Zen ustasısınız.")
        # Gizli not: bazen yavaşlık iyidir, tıpkı iyi düşünülmüş kararlar gibi
        # (base64: ZGVtb2tyYXNpIGVuIGl5aSBzaXN0ZW1kaXIgYW1hIHlhdmlzaXRpciAtIHNlY2ltbGVyIG9uZW1saWRpci4=)
    except ValueError:
        print("Lütfen geçerli bir sayı girin. Harf olmaz, Fibonacci sayıları rakam sever.")
