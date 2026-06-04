import cv2

# Read image
image = cv2.imread("prescription.png")
#print(image)

# Convert to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
if image is None:
    raise FileNotFoundError("prescription.png not found")

# Remove noise
gray = cv2.GaussianBlur(gray, (5, 5), 0)

# Apply thresholding
processed = cv2.threshold(
    gray,
    0,
    255,
    cv2.THRESH_BINARY + cv2.THRESH_OTSU
)[1]

cv2.imwrite("processed.jpg", processed)



import pytesseract
from PIL import Image

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

text = pytesseract.image_to_string(
    Image.open("processed.jpg"),
    config="--psm 6"
)

print(repr(text))


# test for the original image
# text = pytesseract.image_to_string(
#     Image.open("prescription.png"),
#     config="--psm 6"
# )

# print(repr(text))

# the output of the above program wont be perfect due to the images orientation

    #    /
    #   /
    #  /

    #for accuracy the image needs to be
    # ---------
    # |       |
    # ---------