## Convert Image to Gray
import cv2 as cv

img = cv.imread('Media_file/Cat.jpg')


cv.imshow('BGR image', img)

#Convert to grayscale
gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow("Gray image", gray)

#Blur image
blur = cv.GaussianBlur(img, (3,3), cv.BORDER_DEFAULT)
cv.imshow("Blurred image", blur)

cv.waitKey(0)