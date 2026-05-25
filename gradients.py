
import cv2 as cv
import numpy as np

img = cv.imread('Media_file/Dog.jpg')
cv.imshow('BGR image', img)

gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow('Gray image', gray)

#1. Laplcian Edge Detector
lap = cv.Laplacian(gray, cv.CV_64F)
lap = np.uint8(np.absolute(lap))
cv.imshow('Laplacian', lap)
 
#2. Sobel
sobelx = cv.Sobel(gray, cv.CV_64F, 1 ,0)
sobely = cv.Sobel(gray, cv.CV_64F, 0 ,1)

#combining sobel x and y
combined_sobel = cv.bitwise_or (sobelx, sobely)

#3. Canny
canny = cv.Canny(gray, 150, 175)
cv.imshow('Canny', canny)


cv.imshow('Sobel X', sobelx)
cv.imshow('Sobel Y', sobely)
cv.imshow('Combined Sobel', combined_sobel)

cv.waitKey(0)