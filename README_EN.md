## Mouse-Controlled Smart Magnifier and OCR Reader with OpenCV

---

### Description

**Mouse-Controlled Smart Magnifier and OCR Reader with OpenCV** lets you select a Region of Interest (ROI) from a live webcam feed using your mouse.  
The selected region is:
- Cropped and magnified in a separate window,
- Processed (grayscale + threshold) to enhance text readability,
- Sent to OCR (`pytesseract`) to extract text,
- And the recognized text can be read aloud using `pyttsx3`.

This makes it a handy tool for magnifying and reading small text from books, documents or screens.

---

### Features

- **Live Camera Feed**: Captures frames from the default webcam.
- **Dynamic Mouse-Based ROI Selection**: Click-and-drag with the left mouse button to select a region.
- **Magnifier Window**: Shows a 3x magnified and processed version of the selected area in a second window.
- **Text-Oriented Image Processing**: Grayscale + adaptive threshold to sharpen text.
- **OCR Support (Turkish)**: Uses `pytesseract` with `lang="tur"` for text recognition.
- **TTS Reading**: Reads recognized text aloud using `pyttsx3`.
- **Keyboard Shortcuts**: `r` (read / OCR), `s` (speak), `c` (clear), `q` (quit).
- **Error Handling**: Guards against tiny/invalid ROIs and handles camera/OCR exceptions.

---

### Requirements

- **Python**: 3.8+ (recommended)
- **Libraries** (all listed in `requirements.txt`):
  - `opencv-python`
  - `pytesseract`
  - `pyttsx3`
  - `Pillow`
  - `numpy`
- **Tesseract OCR**:
  - Tesseract OCR must be installed on your system.
  - Example path on Windows: `C:\Program Files\Tesseract-OCR\tesseract.exe`
  - Turkish language data (`tur.traineddata`) should be installed.

---

### Installation

```bash
git clone <repo-url>
cd <project-folder>

python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt
```

**Setting Tesseract path (Windows):**

In `main.py`, uncomment and adapt the following line according to your Tesseract installation path:

```python
# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
```

---

### Usage

To run the program:

```bash
python main.py
```

- The `Kamera` window will appear.
- Use the **left mouse button (click and drag)** to select the region you want to magnify.
- The selected region is displayed 3x magnified and thresholded in the **"Büyüteç ve İşlenmiş Görüntü"** window.

**Keyboard shortcuts:**

- **`r`**: Perform OCR on the current processed ROI and print the text to the terminal.
- **`s`**: Use `pyttsx3` to speak the last text read with `r`.
- **`c`**: Clear the current ROI selection and reset the magnifier window.
- **`q`**: Close all windows and exit the program.

---

### Possible Issues and Solutions

- **Camera cannot be opened**  
  - Another application might be using the webcam; close it and try again.  
  - Make sure `cv2.VideoCapture(0)` points to the correct device (try `1`, `2`, etc. if needed).

- **OCR output is empty or poor**  
  - Ensure the selected ROI is large enough and in focus.  
  - Improve lighting or stabilize the camera.  
  - Verify that Turkish language data is correctly installed for Tesseract.

- **Text-to-speech not working**  
  - Make sure you have successfully run OCR with `r` first.  
  - Check that your audio device is enabled and working.

---

### License

The license for this project has not been specified yet.