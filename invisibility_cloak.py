import cv2
import numpy as np
import time
import sys

print("=" * 60)
print("   NESNEYE VE HAREKETE DUYARLI GÖRÜNMEZLİK SİSTEMİ")
print("   (Önünüze tuttuğunuz her nesne otomatik olarak görünmez olacaktır)")
print("   (Çıkış için: Kamera penceresindeyken 'q' veya 'ESC' tuşuna basın)")
print("   (Acil Durum Çıkışı: Terminaldeyken 'Ctrl + C' tuşlarına basın)")
print("=" * 60)

print("\n[1/4] Kamera donanımı test ediliyor...")
cap = cv2.VideoCapture(0)

# Kamera kontrolü
if not cap.isOpened():
    print("[HATA] Kameraya erişilemedi! Kamera başka bir program tarafından kullanılıyor olabilir.")
    sys.exit()

print("[2/4] Kamera başarıyla açıldı. Arka plan kaydı için hazırlık yapılıyor...")
print("[UYARI] Lütfen ilk 3 saniye kameranın karşısından tamamen çekilin (Oda boş olmalı)...")
time.sleep(3)

print("[3/4] Sabit arka plan (boş oda) kaydediliyor, lütfen bekleyin...")
background = None
for i in range(60):
    ret, frame = cap.read()
    if ret:
        background = frame

if background is None:
    print("[HATA] Arka plan görüntüsü alınamadı! Kamera veri gönderemiyor.")
    cap.release()
    sys.exit()

background = np.flip(background, axis=1)
window_name = "Gorunmezlik Pelerini"

print("[4/4] Sistem aktif! Canlı görüntü pencereleniyor...")

try:
    while cap.isOpened():
        ret, img = cap.read()
        if not ret:
            print("[BİLGİ] Kameradan görüntü akışı kesildi.")
            break

        img = np.flip(img, axis=1)

        # Kamera görüntüsü ile ilk başta kaydettiğimiz boş arka plan arasındaki farkı buluyoruz
        diff = cv2.absdiff(img, background)
        gray_diff = cv2.cvtColor(diff, cv2.COLOR_BGR2GRAY)

        # Kamera titremelerini ve ışık parazitlerini engellemek için görüntüyü yumuşatıyoruz
        blur_diff = cv2.GaussianBlur(gray_diff, (15, 15), 0)

        # Fark olan (yani değişen/öne gelen) yerleri beyaz, sabit kalan yerleri siyah yapıyoruz
        _, mask = cv2.threshold(blur_diff, 25, 255, cv2.THRESH_BINARY)

        # Maskedeki boşlukları doldurmak ve pürüzleri temizlemek için morfolojik filtreler uyguluyoruz
        kernel = np.ones((5, 5), np.uint8)
        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
        mask = cv2.dilate(mask, kernel, iterations=2)

        mask_inv = cv2.bitwise_not(mask)

        # Değişen (yani kameranın önüne geçen senin ve defterin) yerine eski boş odayı yapıştırıyoruz
        res1 = cv2.bitwise_and(background, background, mask=mask)
        # Değişmeyen kısımları (arkandaki sabit duvarı vs.) olduğu gibi koruyoruz
        res2 = cv2.bitwise_and(img, img, mask=mask_inv)

        # İki görüntüyü birleştirip nihai pelerin çıktısını oluşturuyoruz
        final_output = cv2.addWeighted(res1, 1, res2, 1, 0)

        # Görüntüyü ekrana bas
        cv2.imshow(window_name, final_output)

        # Kararlı tuş algılama için bekleme süresi 30ms yapıldı
        key = cv2.waitKey(30) & 0xFF
        if key == ord('q') or key == 27:  # 'q' veya ESC tuşu
            print("[BİLGİ] Kullanıcı 'q' veya 'ESC' tuşuna basarak programı kapattı.")
            break

        # Pencere çarpı işaretinden kapatılırsa döngüyü kır
        if cv2.getWindowProperty(window_name, cv2.WND_PROP_VISIBLE) < 1:
            print("[BİLGİ] Kamera penceresi kapatıldı.")
            break

except KeyboardInterrupt:
    print("\n[ACİL DURUM] Kullanıcı terminal üzerinden Ctrl+C ile döngüyü kırdı!")

finally:
    # Belleği temizle ve kamerayı serbest bırak
    print("[TEMİZLİK] Kamera donanımı serbest bırakılıyor...")
    cap.release()
    print("[TEMİZLİK] Açık pencereler kapatılıyor...")
    cv2.destroyAllWindows()
    cv2.waitKey(1)
    print("[TAMAMLANDI] Program güvenli bir şekilde sonlandırıldı.")
