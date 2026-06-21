# Python Temelli Algoritma Tasarımı, Ağ Programlama ve Bilgisayarlı Görü Portfolyosu

Bu çalışma portfolyosu, **Ostim Teknik Üniversitesi** bünyesinde yürütülen bilgisayar mühendisliği vizyonuyla; temel programlama mantığından başlayarak siber güvenlik, veri yapıları ve **gelişmiş bilgisayarlı görü (OpenCV)** alanlarına uzanan gelişim yolculuğumu içermektedir.

Tüm kaynak kodlar yerel işletim sistemi olan **Arch Linux (CachyOS)** üzerinde optimize edilmiş, sürüm kontrol süreçleri modern yazılım mühendisliği standartlarına uygun olarak **Git** ile yönetilmiş ve **GitHub** üzerinde dökümante edilmiştir.

---

# Gelişim ve Mühendislik Yol Haritası
1. **Algoritmik Temel (Tamamlandı):** Değişken yönetiminden gelişmiş kontrol yapılarına kadar 50'den fazla fonksiyonel kod yerel ortamda başarıyla çalıştırılmış ve mantığı kavranmıştır.
2. **OpenCV / Bilgisayarlı Görü (Öğrenme Aşamasında):** OpenCV kütüphanesinin temel fonksiyonlarını, dijital görüntü matrislerini ve kamera akış kontrolünü öğrenmeye çalışıyorum. Bu süreçteki ilk deneysel çalışmam olarak, kameradaki anlık kareler arasındaki farkı inceleyen ve öne geçen nesneleri maskelemeyi amaçlayan `invisibility_cloak.py` üzerinde deneysel çalışmalar yürütüyorum.
3. **Sürüm Kontrolü (Tamamlandı):** Öğrenme sürecimdeki tüm kod geçmişimi yerel olarak Git üzerinde versiyonlayarak GitHub portfolyoma aktardım.

---

## Repository (Depo) Analizi ve Dosya Kataloğu

Depoda yer alan tüm aktif kodlar ve işlevleri aşağıda kategorize edilmiştir:

### 1. Temel Programlama ve Bellek Yönetimi (Variables & Operators)
* `variables.py` / `initialvalue.py`: Bellekte dinamik değişken başlatma kuralları.
* `data types.py` / `data type conversions.py`: Tip dönüşümleri (Type casting) ve veri güvenliği.
* `operators.py` / `priority operations.py` / `exponential.py`: Aritmetik operatörler ve işlem önceliği.
* `string.py` / `string splitting.py`: Metinsel verilerin manipülasyonu ve parçalanması.

### 2. Karar Mekanizmaları ve Kontrol Yapıları (Control Flow & Loops)
* `comparison operator.py` / `logical operators.py`: Mantıksal karşılaştırmalar ve Boolean mantığı.
* `if.py` / `if else.py` / `Questions.py`: Karar yapıları ve dallanan algoritmalar.
* `while.py` / `while True.py` / `range.py` / `continue.py`: Tekrarlı döngüler ve performans optimizasyonu.
* `square infinite-break.py`: Sonsuz döngülerin koşullu kırılma (`break`) mekanizmaları.

### 3. Gelişmiş Veri Yapıları (Data Structures)
* `Array.py` / `list.py` / `lists.py` / `index.py`: Dinamik diziler, indisleme ve liste manipülasyonu.
* `Tuple.py` / `set(küme).py`: Değiştirilemez (immutable) veri yapıları ve küme teorisi uygulamaları.
* `dictionary.py` / `dictionary functions.py`: Key-Value (Anahtar-Değer) ilişkili hızlı arama indeksleri.

### 4. Fonksiyonel ve Nesne Yönelimli Programlama (Functions & Advanced Python)
* `function1.py` / `function2 reataurant list.py` / `general review function.py`: Modüler programlama ve fonksiyon tasarımları.
* `return-global.py` / `return(rectangle).py`: Yerel (local) ve küresel (global) değişken kapsamları, değer döndürme mantığı.
* `lambda(dolar).py`: Anonim (lambda) fonksiyon yapıları ile hesaplama araçları.

### 5. Algoritmik ve Günlük Hayat Pratikleri (Real World Algorithms)
* `calculator.py` / `old calculation program.py`: Hesap makinesi motoru tasarımları.
* `Average note calculation.py` / `grade.py`: Akademik not baremi ve harf karşılığı algoritmaları.
* `polindrom.py` / `predict number.py`: Sayı tahmin oyunları ve palindromik kelime analizleri.
* `multiplication table.py` / `hospital list.py` / `username and password.py`: Kullanıcı doğrulama ve veri listeleme pratikleri.
* `dog drawing.py` / `fish drawing.py`: Terminal tabanlı ASCII görselleştirme sanatları.

### 6.  Deneysel Bilgisayarlı Görü Çalışmaları (OpenCV - Geliştiriliyor)
* `invisibility_cloak.py` (Görünmezlik Pelerini Denemesi): Sabit bir referans arka plan görüntüsü ile anlık kamera görüntüsü arasındaki piksel farklarını `cv2.absdiff` ile bulmaya çalıştığım, pikselleri maskeleme mantığını çözmek için üzerinde uğraştığım ilk bilgisayarlı görü deneme çalışmam.
* `radar_system.py`: Kamera görüntüsü üzerinde temel hareket analizi konseptlerini anlamak için yapılandırdığım güvenlik simülasyonu çalışması.

---

##  Yerel Sistem Kurulum ve Çalıştırma Detayları

* **İşletim Sistemi:** Arch Linux (CachyOS Kernel 6.x)
* **Yorumlayıcı Sürümü:** Python 3.14.5
* **Kullanılan Geliştirme Araçları:** Git, Python IDLE, Kate Editörü

### Çalıştırma Talimatları
```bash
# Proje dizinine geçiş yapın:
cd ~/Masaüstü/PythonProjeleri

# Herhangi bir çalışmayı yerelde test edin:
python3 while.py

# Deneysel OpenCV kodunu çalıştırın:
python3 invisibility_cloak.py
