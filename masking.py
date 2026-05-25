## Focus on certain parts of an image
import cv2 as cv
import numpy as np


img = cv.imread('Media_file/Dog.jpg')
cv.imshow('BGR image', img)
print(img.shape)

blank = np.zeros(img.shape[:2], dtype='uint8')
cv.imshow('Blank image', blank)

#create mask
mask = cv.circle(blank, (120,105), 100, 255,-1)
cv.imshow("mask", mask)

##create masked image
masked_image = cv.bitwise_and(img, img, mask=mask)
cv.imshow('Masked image', masked_image)


cv.waitKey(0)