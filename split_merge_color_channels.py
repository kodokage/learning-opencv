## Convert Image to Gray
import cv2 as cv
import numpy as np

img = cv.imread('Media_file/Dog.jpg')
cv.imshow('BGR image', img)

##create a blank image
blank = np.zeros(img.shape[:2], dtype='uint8')

b,g,r = cv.split(img)

## overlay individual channels on the the blank image
blue = cv.merge([b, blank, blank])
green = cv.merge([blank, g, blank])
red = cv.merge([blank, blank, r])

cv.imshow('Blue', blue)
cv.imshow('Green', green)
cv.imshow('Red', red)

# cv.imshow('Blue', b)
# cv.imshow('Green', g)
# cv.imshow('Red', r)

print("image shape", img.shape)
print("blue shape : ", b.shape, "|| green shape:", g.shape, "|| red shape:",r.shape )

#merge images
merged_image = cv.merge([b,g,r])
cv.imshow("merged image", merged_image)


cv.waitKey(0)