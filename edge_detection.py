### Edges are boundaries where pixel intensity changes rapidly
import cv2 as cv

img = cv.imread('Media_file/Cat.jpg')

cv.imshow('Cat', img)

## Apply blur before applying edge detection function for better results.
blur = cv.GaussianBlur(img, (5,5), cv.BORDER_DEFAULT)

#canny function for edge detection
canny =  cv.Canny(blur, 125, 175)

#Dilating the image
#Dilation expands white/bright regions.
dilated = cv.dilate(canny, (7,7), iterations=3)
cv.imshow('dilated', dilated)

#Eroding
#Erosion shrinks white/bright regions.
eroded = cv.erode(dilated, (3,3), iterations=3)
cv.imshow('eroded image', eroded)



cv.imshow("Edge image", canny)
cv.waitKey(0)