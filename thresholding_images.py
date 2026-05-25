## 
import cv2 as cv

img = cv.imread('Media_file/Cat.jpg')


cv.imshow('Original image', img)


#Convert to grayscale
gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow("Gray image", gray)

#Thresholding converts pixels below a set intensity to black and above that itensity  to white
#We set the limit as 125 here
ret, thresh = cv.threshold(gray, 125, 255, cv.THRESH_BINARY)
cv.imshow("threshed image", thresh)

cv.waitKey(0)