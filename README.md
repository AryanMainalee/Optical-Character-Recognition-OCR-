# Simple OCR Tool using Tesseract (Python)

## Overview

This project is a lightweight Optical Character Recognition (OCR) utility built in Python. It uses the Tesseract OCR engine via the `pytesseract` wrapper and applies basic image preprocessing to improve text extraction accuracy.

---

## Features

* Cross-platform Tesseract detection
* Image preprocessing (sharpening + binarization)
* Text extraction from images
* Saves output to a `.txt` file

---

## Requirements

### Python Version

* Python 3.14.2

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/YourUsername/Optical-Character-Recognition-OCR.git
cd Optical-Character-Recognition-OCR
```

---

### 2. Install Python Dependencies

Using `requirements.txt`:

```bash
pip install -r requirements.txt
```

Or manually:

```bash
pip install pillow pytesseract
```

---

### 3. Install Tesseract OCR Engine

#### Windows

1. Download from:
   https://github.com/tesseract-ocr/tesseract
2. Install it
3. Add the installation directory to your system `PATH`

Example path:

```text
C:\Program Files\Tesseract-OCR\
```

---

#### Linux (Debian/Ubuntu)

```bash
sudo apt update
sudo apt install tesseract-ocr
```

---

#### macOS (Homebrew)

```bash
brew install tesseract
```

---

### 4. Verify Installation

```bash
tesseract --version
```

If this prints a version, installation is successful.

---

## Usage

Run the script:

```bash
python your_script_name.py
```

When prompted:

```text
Copy and paste the location of the image:
```

Provide the full path to the image.

Example:

```text
C:\Users\YourName\Desktop\image.png
```

---

## How It Works

### 1. Preprocessing Pipeline

* Sharpens image to enhance text clarity
* Converts image to grayscale
* Applies binary thresholding

### 2. OCR Extraction

* Uses `pytesseract.image_to_string()` to extract text

### 3. Output

* Displays processed image
* Saves extracted text to a `.txt` file

---

## Error Handling

* Handles invalid image formats
* Handles missing files
* Catches unexpected runtime errors

---

## Limitations

* Fixed threshold for binarization
* No noise reduction yet
* No multi-language support
* Plain text output only

---

## Future Improvements

* Adaptive thresholding
* Noise reduction
* Multi-language OCR
* Custom neural network model
* GUI or CLI enhancements

---

## Project Structure

```
project/
│
├── ocr_script.py
├── requirements.txt
├── README.md
└── samples/
    └── test_image.png
```

---

## Notes

* Ensure Tesseract is installed and accessible via PATH
* Use clear, high-resolution images for best results

---

## License

For educational and experimental use.
