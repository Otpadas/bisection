# MAT111 Matematik I - Proje
# Konu 22: İkiye Bölme (Bisection) Yöntemiyle Kök Bulma
#
# Küresel bir su deposunda istediğimiz kadar su olması için suyu
# kaç metreye kadar doldurmamız gerektiğini buluyoruz.
# Hacim formülü (raporda integralle çıkardım):
#     V(h) = pi * h^2 * (3R - h) / 3
# f(h) = V(h) - V = 0 denkleminin [0, 2R] aralığındaki kökü bize su
# yüksekliğini veriyor. Kökü ikiye bölme yöntemiyle arıyoruz.
# Sadece derste gördüğümüz şeyleri kullandım (input, print, if, while,
# for, break, continue, math, f-string). def'i henüz görmediğimiz için
# f(h)'yi gereken her yerde açık açık yazdım.

import math

print("=" * 68)
print(f"{'KÜRESEL DEPODA SU YÜKSEKLİĞİ HESABI':^68}")
print(f"{'İkiye Bölme (Bisection) Yöntemi':^68}")
print("=" * 68)

# --- 1) Girdiler ---
# input() hep yazı (string) döndürüyor, bu yüzden float'a çeviriyoruz.
# 2,5 gibi virgülle yazılırsa hata vermesin diye virgülü nokta yaptım.
metin = input("Deponun iç yarıçapı R (m)   : ")
R = float(metin.replace(",", "."))
while R <= 0:  # yarıçap 0 ya da eksi olamaz, tekrar soruyoruz
    print("  ! Yarıçap pozitif olmalıdır.")
    metin = input("Deponun iç yarıçapı R (m)   : ")
    R = float(metin.replace(",", "."))

V_tam = 4 / 3 * math.pi * R ** 3  # depo tam doluyken hacim (m³)
print(f"Deponun tam dolu hacmi      : {V_tam:.4f} m³")

print("\nÇalışma modu:")
print("  1 - Tek bir hacim için yükseklik (adım adım tablo)")
print("  2 - Kalibrasyon tablosu (doluluk oranlarına göre)")
mod = input("Seçiminiz (1/2)             : ").strip()
while mod != "1" and mod != "2":
    mod = input("  Lütfen 1 ya da 2 giriniz  : ").strip()

if mod == "1":
    metin = input("İstenen su hacmi V (m³)     : ")
    V_girdi = float(metin.replace(",", "."))
    while V_girdi <= 0 or V_girdi >= V_tam:
        print(f"  ! Hacim 0 ile {V_tam:.4f} m³ arasında olmalıdır.")
        metin = input("İstenen su hacmi V (m³)     : ")
        V_girdi = float(metin.replace(",", "."))
    adet = 1  # tek hacim var, döngü 1 kere dönecek
else:
    adim = int(input("Doluluk adımı % (örn. 10)   : "))
    while adim < 1 or adim > 50:
        adim = int(input("  Adım 1 ile 50 arasında olmalı: "))
    adet = 99 // adim  # örn. adım 10 ise %10, %20, ..., %90 (9 tane)

metin = input("Tolerans ε (m) (örn. 0.0001): ")
tolerans = float(metin.replace(",", "."))
while tolerans <= 0 or tolerans >= R:
    metin = input("  Tolerans 0 ile R arasında olmalı: ")
    tolerans = float(metin.replace(",", "."))

max_iter = 100  # döngü takılı kalmasın diye en fazla 100 adım

# Mod 2'de tablonun başlığını döngüden önce bir kere yazdırıyoruz
if mod == "2":
    print("\n" + "=" * 68)
    print(f"{'KALİBRASYON TABLOSU':^68}")
    print(f"R = {R} m,  ε = {tolerans} m")
    print("-" * 68)
    baslik = f"{'Doluluk':>7} | {'V (m³)':>9} | {'h (m)':>9}"
    baslik += f" | {'h* (m)':>9} | {'|h - h*|':>9}"
    baslik += f" | {'h/2R':>6} | {'n':>3}"
    print(baslik)
    print("-" * 68)

# Mod 1'de döngü bir kez, Mod 2'de her doluluk oranı için bir kez döner
for sira in range(1, adet + 1):

    # --- 2) Moda göre bu turdaki hacim ---
    if mod == "1":
        V = V_girdi
    else:
        doluluk = sira * adim  # bu turdaki doluluk oranı (%)
        V = doluluk / 100 * V_tam

    # --- 3) Başlangıç aralığı ve Ara Değer Teoremi kontrolü ---
    a = 0.0  # depo boşken su yüksekliği
    b = 2 * R  # depo tam doluyken su yüksekliği
    fa = math.pi * a ** 2 * (3 * R - a) / 3 - V  # f(a)
    fb = math.pi * b ** 2 * (3 * R - b) / 3 - V  # f(b)

    # f(a), f(b) aynı işaretliyse kök garanti değil (Ara Değer Teoremi)
    if fa * fb > 0:
        print("f(a) ve f(b) aynı işaretli: aralıkta kök garanti değil.")
        continue

    # Kaç adım gerektiğini önceden bulabiliyoruz: n >= log2((b - a) / ε)
    n_teorik = math.ceil(math.log2((b - a) / tolerans))

    if mod == "1":
        print(f"\nf(a) = f({a:.2f}) = {fa:+.4f} m³")
        print(f"f(b) = f({b:.2f}) = {fb:+.4f} m³")
        print("İşaretler farklı -> Ara Değer Teoremi'ne göre kök var.")
        print("-" * 68)
        baslik = f"{'n':>3} | {'a':>10} | {'b':>10} | {'c':>10}"
        baslik += f" | {'f(c)':>11} | {'(b-a)/2':>9}"
        print(baslik)
        print("-" * 68)

    # --- 4) İkiye bölme döngüsü ---
    n = 0
    while True:
        n += 1
        c = (a + b) / 2  # aralığın orta noktası
        hata_siniri = (b - a) / 2  # kök, c'den en fazla bu kadar uzakta
        fc = math.pi * c ** 2 * (3 * R - c) / 3 - V  # f(c)

        if mod == "1":
            satir = f"{n:>3} | {a:>10.6f} | {b:>10.6f} | {c:>10.6f}"
            satir += f" | {fc:>+11.5f} | {hata_siniri:>9.6f}"
            print(satir)

        # f(c) = 0 ise, hata toleransa indiyse ya da 100 adım olduysa dur
        if fc == 0 or hata_siniri <= tolerans or n >= max_iter:
            break

        # Kök hangi yarıda? f(a) ile f(c)'nin işaretine bakıyoruz.
        if fa * fc < 0:
            b = c  # işaret solda değişiyor, kök [a, c] aralığında
        else:
            a = c  # kök [c, b] aralığında
            fa = fc  # a değiştiği için f(a)'yı da güncelliyoruz

    h = c  # bulduğumuz su yüksekliği (m)

    # --- 5) Analitik çözümle karşılaştırma ---
    # Kontrol için raporun 4.1 bölümündeki arccos'lu formül
    theta = math.acos(1 - 3 * V / (2 * math.pi * R ** 3))
    h_analitik = R * (1 - 2 * math.cos((theta + math.pi) / 3))
    gercek_hata = abs(h - h_analitik)

    if mod == "1":
        V_kontrol = math.pi * h ** 2 * (3 * R - h) / 3
        print("-" * 68)
        print(f"{'SONUÇ':^68}")
        print(f"{'Su yüksekliği (bisection)':<27}: {h:.6f} m")
        print(f"{'Analitik çözüm h*':<27}: {h_analitik:.6f} m")
        print(f"{'Gerçek hata |h - h*|':<27}: {gercek_hata:.2e} m")
        print(f"{'Hata sınırı (b - a)/2':<27}: {hata_siniri:.2e} m")
        print(f"{'İterasyon sayısı':<27}: {n}  (teorik: {n_teorik})")
        print(f"{'Kontrol: V(h)':<27}: {V_kontrol:.4f} m³")
    else:
        oran = h / (2 * R) * 100  # su, depo yüksekliğinin yüzde kaçında
        satir = f"{'%' + str(doluluk):>7} | {V:>9.4f} | {h:>9.6f}"
        satir += f" | {h_analitik:>9.6f} | {gercek_hata:>9.2e}"
        satir += f" | {oran:>5.1f}% | {n:>3}"
        print(satir)

print("=" * 68)

# Dosyaya çift tıklayınca pencere hemen kapanmasın diye
input("Çıkmak için Enter tuşuna basın...")

