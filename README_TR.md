## OpenCV ile Fare Kontrollü Akıllı Büyüteç ve OCR Okuyucu

---

### Açıklama

**OpenCV ile Fare Kontrollü Akıllı Büyüteç ve OCR Okuyucu**, bilgisayarınızın kamerasından alınan canlı görüntü üzerinde fare ile bir alan (ROI) seçmenizi sağlar.  
Seçilen bu alan:
- Ayrı bir pencerede büyütülür,
- Metin okunabilirliğini artırmak için işlenir (gri tonlama + threshold),
- İstenirse OCR (`pytesseract`) ile metne dönüştürülür,
- Ve bu metin `pyttsx3` kullanılarak sesli olarak okunabilir.

Bu sayede, özellikle kitap, makale veya ekrandaki küçük yazıları büyütüp okuma / okutma için pratik bir yardımcı araç sunar.

---

### Özellikler

- **Canlı Kamera Görüntüsü**: Varsayılan webcam'den anlık görüntü alma.
- **Fare ile Dinamik ROI Seçimi**: Sol tuş ile sürükle–bırak yöntemiyle alan seçimi.
- **Büyüteç Penceresi**: Seçilen bölgenin 3x büyütülmüş ve işlenmiş halini gösteren ikinci pencere.
- **Metin Odaklı Görüntü İşleme**: Gri tonlama + adaptif threshold ile metin netleştirme.
- **OCR Desteği (Türkçe)**: `pytesseract` ile `lang="tur"` kullanarak metin tanıma.
- **TTS Seslendirme**: `pyttsx3` ile tanınan metni seslendirme.
- **Klavye Kısayolları**: `r` (oku), `s` (seslendir), `c` (temizle), `q` (çıkış).
- **Hata Kontrolleri**: Çok küçük / geçersiz ROI seçimlerine ve kamera/OCR hatalarına karşı koruma.

---

### Gereksinimler

- **Python**: 3.8+ (tavsiye)
- **Kütüphaneler** (hepsi `requirements.txt` içinde tanımlı):
  - `opencv-python`
  - `pytesseract`
  - `pyttsx3`
  - `Pillow`
  - `numpy`
- **Tesseract OCR**:
  - Windows için Tesseract OCR uygulamasının sisteminize kurulmuş olması gerekir.
  - Örnek kurulum yolu: `C:\Program Files\Tesseract-OCR\tesseract.exe`
  - Türkçe dil paketi (`tur.traineddata`) yüklü olmalıdır.

---

### Kurulum

```bash
git clone <repo-url>
cd <proje-klasoru>

python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt
```

**Tesseract yolu ayarı (Windows):**

`main.py` içinde aşağıdaki satırı kendi Tesseract kurulum yolunuza göre düzenleyip yorum satırından çıkarın:

```python
# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
```

---

### Kullanım

Programı çalıştırmak için:

```bash
python main.py
```

- `Kamera` penceresi açılır.
- Fare ile **sol tuşa basılı tutup sürükleyerek** büyütmek istediğiniz alanı seçin.
- Seçilen alan, **"Büyüteç ve İşlenmiş Görüntü"** penceresinde 3x büyütülmüş ve threshold uygulanmış şekilde gösterilir.

**Klavye kısayolları:**

- **`r`**: Mevcut işlenmiş ROI üzerinde OCR yapar ve metni terminale yazar.
- **`s`**: Son `r` komutunda okunan metni `pyttsx3` ile seslendirir.
- **`c`**: Geçerli seçimi (ROI) temizler, büyüteç penceresini bilgilendirici moda alır.
- **`q`**: Tüm pencereleri kapatır ve programı sonlandırır.

---

### Olası Sorunlar ve Çözümler

- **Kamera açılamıyor hatası**  
  - Başka bir uygulama kamerayı kullanıyor olabilir; kapatıp tekrar deneyin.  
  - Doğru kamera aygıtının `cv2.VideoCapture(0)` ile seçildiğinden emin olun (gerekirse `1`, `2` deneyin).

- **OCR sonucu boş veya çok kötü**  
  - Seçtiğiniz ROI alanının yeterince büyük ve net olduğundan emin olun.  
  - Işıklandırmayı iyileştirin veya kamerayı sabitleyin.  
  - Tesseract’ın Türkçe dil paketinin düzgün kurulduğunu kontrol edin.

- **Seslendirme çalışmıyor**  
  - Önce `r` tuşu ile metni başarıyla okuttuğunuzdan emin olun.  
  - Sistemdeki ses aygıtlarının aktif ve çalışır olduğundan emin olun.

---

### Lisans

Bu proje için lisans henüz belirlenmedi.


