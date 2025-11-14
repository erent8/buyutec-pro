import cv2
import numpy as np
import pytesseract
import pyttsx3


# ==========================
# Global değişkenler
# ==========================
drawing = False          # Fare ile şu an çizim yapılıyor mu?
ix, iy = -1, -1          # Seçimin başlangıç noktası
ref_x, ref_y = -1, -1    # Seçimin bitiş noktası
roi_selected = False     # Geçerli bir ROI seçildi mi?

current_mouse_x, current_mouse_y = -1, -1  # Sürüklerken geçici gösterim için

processed_roi = None     # Büyütülmüş ve işlenmiş ROI
last_ocr_text = ""       # Son okunan OCR metni


def mouse_callback(event, x, y, flags, param):
    """
    Kamera penceresi üzerinde fare olaylarını yönetir.
    - Sol tuşa basınca seçim başlar
    - Fare hareket ettikçe geçici dikdörtgen çizilir
    - Sol tuş bırakılınca son ROI koordinatları ayarlanır
    """
    global ix, iy, ref_x, ref_y, drawing, roi_selected
    global current_mouse_x, current_mouse_y

    if event == cv2.EVENT_LBUTTONDOWN:
        drawing = True
        ix, iy = x, y
        ref_x, ref_y = x, y
        roi_selected = False  # Yeni seçim başladığı için eski ROI geçersiz

    elif event == cv2.EVENT_MOUSEMOVE:
        if drawing:
            current_mouse_x, current_mouse_y = x, y
            ref_x, ref_y = x, y

    elif event == cv2.EVENT_LBUTTONUP:
        drawing = False
        ref_x, ref_y = x, y
        current_mouse_x, current_mouse_y = x, y
        # Seçim bırakıldığında ROI işaretlensin
        roi_selected = True


def process_roi(frame):
    """
    Global ROI koordinatlarına göre ana frame'den kırpma,
    büyütme ve threshold işlemlerini yapar.
    Geçerli bir ROI yoksa None döner.
    """
    global ix, iy, ref_x, ref_y

    if not roi_selected:
        return None

    # Koordinatları (sol, üst, sağ, alt) şeklinde normalize et
    x1, x2 = sorted([ix, ref_x])
    y1, y2 = sorted([iy, ref_y])

    # Geçersiz veya çok küçük ROI'yi engelle
    if x2 - x1 < 5 or y2 - y1 < 5:
        return None

    # Frame sınırları dışına taşmayı engelle
    h, w = frame.shape[:2]
    x1 = max(0, min(x1, w - 1))
    x2 = max(0, min(x2, w))
    y1 = max(0, min(y1, h - 1))
    y2 = max(0, min(y2, h))

    # Kırp
    roi = frame[y1:y2, x1:x2]

    if roi.size == 0:
        return None

    # ROI'yi büyüt (3x veya 4x; burada 3x kullandık)
    scale = 3
    roi_resized = cv2.resize(
        roi,
        None,
        fx=scale,
        fy=scale,
        interpolation=cv2.INTER_CUBIC
    )

    # Gri tonlama
    gray = cv2.cvtColor(roi_resized, cv2.COLOR_BGR2GRAY)

    # Adaptif threshold (metin için genelde faydalı)
    # İsterseniz burayı basit threshold ile değiştirebilirsiniz.
    processed = cv2.adaptiveThreshold(
        gray,
        255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        11,
        2
    )

    return processed


def run():
    global processed_roi, last_ocr_text, roi_selected

    # --- Tesseract ayarı (Windows için önemli not) ---
    # Eğer Tesseract sistem PATH'inde değilse, aşağıdaki satırı
    # kendi Tesseract path'inize göre aktif edin, örneğin:
    # pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

    # TTS motorunu başlat
    tts_engine = pyttsx3.init()

    # Webcam'i başlat (0 = varsayılan kamera)
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Kamera açılamadı. Lütfen webcam bağlantısını kontrol edin.")
        return

    # Pencereleri oluştur
    cv2.namedWindow("Kamera")
    cv2.setMouseCallback("Kamera", mouse_callback)

    cv2.namedWindow("Büyüteç ve İşlenmiş Görüntü")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Kare okunamadı, döngü sonlandırılıyor.")
            break

        # Gösterim için frame kopyası
        display_frame = frame.copy()

        # Seçim yapılıyorsa canlı dikdörtgen çiz
        if drawing:
            cv2.rectangle(
                display_frame,
                (ix, iy),
                (current_mouse_x, current_mouse_y),
                (0, 255, 0),
                2,
            )
        elif roi_selected:
            # Son seçilen ROI'yi gösteren dikdörtgen
            x1, x2 = sorted([ix, ref_x])
            y1, y2 = sorted([iy, ref_y])
            cv2.rectangle(
                display_frame,
                (x1, y1),
                (x2, y2),
                (0, 255, 0),
                2,
            )

        # ROI'yi işle
        if roi_selected:
            try:
                processed_roi = process_roi(frame)
            except Exception as e:
                print(f"ROI işlenirken hata oluştu: {e}")
                processed_roi = None

        # Büyüteç penceresini göster
        if processed_roi is not None:
            cv2.imshow("Büyüteç ve İşlenmiş Görüntü", processed_roi)
        else:
            # Henüz ROI yoksa bilgilendirici bir ekran göster
            info_img = np.zeros((200, 600, 3), dtype=np.uint8)
            text = "Lutfen Kamera penceresinde fare ile bir alan secin."
            cv2.putText(
                info_img,
                text,
                (10, 100),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (255, 255, 255),
                1,
                cv2.LINE_AA,
            )
            cv2.imshow("Büyüteç ve İşlenmiş Görüntü", info_img)

        # Kamera penceresini göster
        cv2.imshow("Kamera", display_frame)

        # Klavye kontrolü (1 ms bekleme)
        key = cv2.waitKey(1) & 0xFF

        # 'q' -> çıkış
        if key == ord("q"):
            break

        # 'c' -> ROI temizle
        if key == ord("c"):
            roi_selected = False
            processed_roi = None
            last_ocr_text = ""

        # 'r' -> OCR oku
        if key == ord("r"):
            if processed_roi is not None:
                try:
                    # OpenCV -> RGB dönüşümü (bazı OCR senaryolarında daha iyi)
                    ocr_input = processed_roi.copy()
                    if len(ocr_input.shape) == 2:
                        # Gri ise 3 kanala çevir
                        ocr_input = cv2.cvtColor(ocr_input, cv2.COLOR_GRAY2RGB)
                    else:
                        ocr_input = cv2.cvtColor(ocr_input, cv2.COLOR_BGR2RGB)

                    # OCR: Türkçe dil paketi ile
                    text = pytesseract.image_to_string(ocr_input, lang="tur")
                    last_ocr_text = text
                    print("------ OCR METNI ------")
                    print(text)
                    print("-----------------------")
                except Exception as e:
                    print(f"OCR sırasında hata oluştu: {e}")
            else:
                print("OCR icin once bir ROI secip islenmis goruntu olusturmalisiniz.")

        # 's' -> Metni seslendir
        if key == ord("s"):
            if last_ocr_text.strip():
                try:
                    tts_engine.say(last_ocr_text)
                    tts_engine.runAndWait()
                except Exception as e:
                    print(f"Metin seslendirilirken hata oluştu: {e}")
            else:
                print("Seslendirmek icin once 'r' ile metni okutmalisiniz.")

    # Döngü bittiğinde kaynakları serbest bırak
    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    run()


