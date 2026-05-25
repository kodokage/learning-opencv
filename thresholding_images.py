## 
import cv2 as cv

img = cv.imread('Media_file/Cat.jpg')
cv.imshow('Original image', img)

#Convert to grayscale
gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow("Gray image", gray)

#Thresholding converts pixels below a set intensity to black and above that itensity  to white
# pixels are either 0 = black or 1 = white

#1. Simple thresholding (pass in grayscale image)
#We set the limit as 125 here
threshold, thresh = cv.threshold(gray, 125, 255, cv.THRESH_BINARY)
cv.imshow("threshed image", thresh)

#inverse: inverts the fucntion ie white changes to black and vice versa
threshold, thresh_inv = cv.threshold(gray, 125, 255, cv.THRESH_BINARY_INV)
cv.imshow("inverse threshed image", thresh_inv)

#2. Adaptive thresholding
adaptive_thresh = cv.adaptiveThreshold(gray, 255, cv.ADAPTIVE_THRESH_MEAN_C, cv.THRESH_BINARY, 11, 3)
cv.imshow('Adaptive thresholding', adaptive_thresh)

cv.waitKey(0)