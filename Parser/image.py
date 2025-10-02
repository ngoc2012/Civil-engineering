try:  
    from PIL import Image
except ImportError:  
    import Image
import pytesseract
pytesseract.pytesseract.tesseract_cmd = 'C:\\Program Files\\Tesseract-OCR\\tesseract.exe'
import re

def ocr_core(filename):  
    """
    This function will handle the core OCR processing of images.
    """
    text = pytesseract.image_to_string(Image.open(filename))  # We'll use Pillow's Image class to open the image and pytesseract to detect the string in the image
    print(text)

path = '4.jpg'
print(ocr_core(path))

# https://www.learnopencv.com/deep-learning-based-text-recognition-ocr-using-tesseract-and-opencv/
# import cv2
# import sys
# import pytesseract
 
# if __name__ == '__main__':
 
#   if len(sys.argv) < 2:
#     print('Usage: python ocr_simple.py image.jpg')
#     sys.exit(1)
   
#   # Read image path from command line
#   imPath = sys.argv[1]
     
#   # Uncomment the line below to provide path to tesseract manually
#   # pytesseract.pytesseract.tesseract_cmd = '/usr/bin/tesseract'
 
#   # Define config parameters.
#   # '-l eng'  for using the English language
#   # '--oem 1' for using LSTM OCR Engine
#   config = ('-l eng --oem 1 --psm 3')
 
#   # Read image from disk
#   im = cv2.imread(imPath, cv2.IMREAD_COLOR)
 
#   # Run tesseract OCR on image
#   text = pytesseract.image_to_string(im, config=config)
 
#   # Print recognized text
#   print(text)