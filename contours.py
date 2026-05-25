## Contous are continous curves joining boundary points of an object
import cv2 as cv
import numpy as np

img = cv.imread('Media_file/Cat.jpg')

blank = np.zeros(img.shape, dtype='uint8')
cv.imshow('Blank', blank)

cv.imshow('Original image', img)

#Convert to grayscale
gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow("Gray image", gray)

blur = cv.GaussianBlur(gray, (5,5), cv.BORDER_DEFAULT)
cv.imshow("Blurred Image", blur)

canny = cv.Canny(blur, 125, 175)
cv.imshow("Canny edges", canny)

contours, hierachies = cv.findContours(canny, cv.RETR_LIST, cv.CHAIN_APPROX_SIMPLE)

print(len(contours),  ": contours found")

## draw the found contours on a blank image
cv.drawContours(blank, contours, -1, (0,0,255), 1)
cv.imshow("contours_drawn", blank)





cv.waitKey(0)