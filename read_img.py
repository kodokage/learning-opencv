import cv2 as cv

img = cv.imread('Media_file/Cat.jpg')

cv.imshow('Cat', img)
cv.waitKey(0)