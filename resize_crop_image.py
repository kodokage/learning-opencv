
## Convert Image to Gray
import cv2 as cv

img = cv.imread('Media_file/Cat.jpg')

cv.imshow('BGR image', img)

## Resize
resized = cv.resize(img, (500,500), interpolation=cv.INTER_CUBIC)
cv.imshow('resized image', resized)

##Cropping
cropped = img[50:200, 200:400]
cv.imshow('cropped', cropped)

cv.waitKey(0)


