
# 3D Point Cloud Visualization (3D Nokta Bulutu Görselleştirme)

Bu proje; her biri 1.2 milyondan fazla satır içeren, düzensiz boşluklarla ayrılmış koordinat (XYZ) ve renk (RGB) verilerine sahip 3 adet metin (.txt) dosyasını yüksek performanslı ve modüler bir şekilde işleyerek 3 boyutlu uzayda eşzamanlı olarak görselleştirir.

Proje geliştirilirken büyük veri yönetimi, bellek optimizasyonu ve modern Linux grafik katmanları (Wayland/OpenGL) arasındaki uyumluluk sorunlarının çözülmesine odaklanılmıştır.

---

## 📸 Proje  Görüntüsü
![alt text](image.png)
---

## 🚀 Öne Çıkan Özellikler

* **Düzensiz Veri Ayrıştırma:** Dosya içindeki değişken boşluk sekansları (3 boşluk, 2 boşluk vb.) Pandas ve Düzenli İfadeler (Regex) kullanılarak tek hamlede parse edilmiştir.
* **Modüler Tasarım:** Veri okuma, normalizasyon ve nesne oluşturma süreçleri fonksiyonel mimariye (def) dökülmüştür. Bu sayede sisteme yeni dosyalar eklemek sadece listeye ismini yazmaktan ibarettir.
* **Yüksek Performans (GPU Tabanlı Render):** Milyonlarca nokta CPU yerine doğrudan Open3D altyapısı ile GPU (OpenGL) üzerinde akıcı bir şekilde render edilir.
* **Dinamik Öteleme (Translation) Matrisi:** Verilerin üst üste binmesini engellemek ve bağımsız analiz yapabilmek için her veri seti uzayda otomatik olarak X ekseninde ötelenerek yan yana dizilir.
* **Platformlar Arası Destek (Cross-Platform):** Kod hem modern Linux (Fedora/Wayland) dağıtımlarında hem de Windows işletim sistemlerinde sorunsuz çalışacak şekilde tasarlanmıştır.

---

## 🛠️ Teknolojiler ve Altyapı

* **Dil:** Python 3.12+
* **Veri İşleme:** Pandas, NumPy
* **3D Grafik Motoru:** Open3D (OpenGL/GLFW)
* **Sürüm Kontrolü:** Git

---

## 💻 Kurulum ve Çalıştırma

Proje, bağımlılıkların çakışmaması için tamamen izole bir sanal ortam (venv) üzerinde ayağa kaldırılmıştır.

### 🐧 Linux (Fedora / Ubuntu) Kurulumu

1. Depoları güncelleyin ve Python 3.12 kurulumunu doğrulayın:
```bash
sudo dnf install python3.12  # Fedora için
sudo apt install python3.12  #Ubuntu için
```

2. Sanal ortamı oluşturun ve aktif edin:

```bash
python3.12 -m venv .venv
source .venv/bin/activate

```

3. Gerekli paketleri yükleyin:

```bash
pip install --upgrade pip
pip install pandas numpy open3d

```

4. Projeyi çalıştırın:
(Fedora/Wayland üzerindeki OpenGL pencere krizini aşmak için yerleşik XWayland emülasyon köprüsü kod içerisine entegre edilmiştir).

```bash
python visualize.py

```

### 🪟 Windows Kurulumu

1. Sanal ortamı oluşturun ve PowerShell üzerinde aktif edin:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1

```

2. Gerekli paketleri yükleyin:

```cmd
pip install pandas numpy open3d

```

3. Projeyi çalıştırın:

```cmd
python visualize.py

```

---

## 🎮 İnteraktif Pencere Kontrolleri

3D Görselleştirme ekranı açıldığında fare ve klavye kullanarak sahneyi manipüle edebilirsiniz:

* **Sol Tık + Sürükle:** Kamerayı döndürür (3D Orbit).
* **Sağ Tık + Sürükle / Fare Tekerleği:** Yakınlaşma / Uzaklaşma (Zoom).
* **Shift + Sol Tık + Sürükle:** Kamerayı serbestçe kaydırır (Pan).
* **Klavye + ve - Tuşları:** Noktaların (hücrelerin) ekrandaki piksel boyutunu büyütür veya küçültür.
* **Klavye H Tuşu:** Terminale kullanabileceğiniz tüm kısayolları döker.

---

## 📁 Proje Yapısı

```text
.
├── .venv/               # İzole Python sanal ortam dosyaları (Git tarafından yoksayılır)
├── .gitignore           # Git takip dışı bırakma listesi
├── Mymatrix1.txt        # 1. Nokta Bulutu Verisi (1.2M+ Satır)
├── Mymatrix2.txt        # 2. Nokta Bulutu Verisi (1.2M+ Satır)
├── Mymatrix3.txt        # 3. Nokta Bulutu Verisi (1.2M+ Satır)
├── README.md            # Proje dokümantasyonu
└── visualize.py         # Ana kaynak kod dosyası

```

