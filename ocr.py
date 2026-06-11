import platform
import shutil
from PIL import Image, ImageEnhance, ImageOps, UnidentifiedImageError
import pytesseract
from pathlib import Path

#since the ocr runs on tesseract engine, this finds the location in the environmental variable
binary_name = "tesseract.exe" if platform.system() == "Windows" else "tesseract"
tesseract_exe_path = shutil.which(binary_name)
pytesseract.pytesseract.tesseract_cmd = tesseract_exe_path

#simple sharpening to enhance the clarity of the text, noise reduction/blurr will be added later
def img_sharpen(img):
    img_enhancer = ImageEnhance.Sharpness(img)
    sharpened_img = img_enhancer.enhance(100)
    return sharpened_img


#make the image binary because black and white are easier to read and scan by the computer, threshold value is hardcoded for now
def get_binarized_img(img):
    threshold = 128
    gray_img = ImageOps.grayscale(img)
    binarized_img = gray_img.point(lambda p: 255 if p > threshold else 0)
    return binarized_img

#one function to act as the wrapper for all the processes the image has to go through for it to be readable by the ocr
def apply_preprocessing_pipeline(img):
    return get_binarized_img(img_sharpen(img))
    

try:
    img_location = input(r"Copy and paste the location of the image:")
    input_img = Image.open(img_location)
    filename = Path(img_location).stem

    img = apply_preprocessing_pipeline(input_img)

    text = pytesseract.image_to_string(img)
    img.show()

    with open(filename, 'w') as f:
        f.write(text)

except UnidentifiedImageError:
    print("Error with the file type.")
except FileNotFoundError:
    print("Couldn't find the file")
except Exception as e:
    print(f"Unexpected error occured: {e}")

