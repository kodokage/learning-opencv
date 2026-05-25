## Convert Image to Gray
import cv2 as cv
import numpy as np


img = cv.imread('Media_file/Cat.jpg')
cv.imshow('original image', img)

## Translation : shifting image along the x annd y axis
def translate(img, x,y):
    transMet = np.float32([[1,0,x],[0,1,y]])
    dimensions = (img.shape[1], img.shape[0])
    print(transMet)
    return  cv.warpAffine(img, transMet, dimensions)

#print(np.float32([[1,0,300],[0,1,200]]))

translated = translate(img, -100, 100)
cv.imshow('translated', translated)

##Rotating images

def rotate(img, angle, rotationPoint=None):
    (height, width) = img.shape[:2]

    if rotationPoint is None:
        rotationPoint = (width//2, height//2)

    rotationMatrix = cv.getRotationMatrix2D(rotationPoint, angle, 1.0)
    dimensions = (width, height)

    return cv.warpAffine(img, rotationMatrix, dimensions)

rotated_img = rotate(img, -45)
cv.imshow("rotated image", rotated_img)

rotated_rotated = rotate(rotated_img, -45)
cv.imshow("double rotated image", rotated_rotated)

## Flipping images

flipped_img = cv.flip(img, -1)
cv.imshow("flipped_img", flipped_img)

cv.waitKey(0)