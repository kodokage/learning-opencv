## Convert Image to Gray
import cv2 as cv
import matplotlib.pyplot as plt

img = cv.imread('Media_file/Dog.jpg')
cv.imshow('BGR image', img)

#Convert to grayscale
gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow("Gray image", gray)

#BGR to HSV
hsv_img = cv.cvtColor(img, cv.COLOR_BGR2HSV)
cv.imshow("hsv_img", hsv_img)

#BGR to lab
lab_img = cv.cvtColor(img, cv.COLOR_BGR2LAB)
cv.imshow("lab_img", lab_img)

##BGR to RGB
rgb_img = cv.cvtColor(img, cv.COLOR_BGR2RGB)
cv.imshow('rgb_image', rgb_img)

# plt.imshow(rgb_img)
# plt.title("rgb_image")
# plt.show()

## Gray to BGR
gray_bgr = cv.cvtColor(gray, cv.COLOR_GRAY2BGR)
cv.imshow('gray to bgr', gray_bgr)

cv.waitKey(0)