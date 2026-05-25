## Convert Image to Gray
import cv2 as cv

img = cv.imread('Media_file/Dog.jpg')
cv.imshow('Original image', img)

##  Averaging
## the kernel is a matrix, the matrix  moves across pixels, the center pixel value  is then
## changed to the average of all the other pixels.
average = cv.blur(img, (3,3))
cv.imshow("average blur", average)

#Gaussian blur
gaussian = cv.GaussianBlur(img, (3,3), 0)
cv.imshow("gaussian blur",  gaussian)


#Median Blur
median_blur = cv.medianBlur(img, 3)
cv.imshow("median blur", median_blur)

##Bilateral blurring
bilateral = cv.bilateralFilter(img, 10, 35, 25)
cv.imshow("bilateral image", bilateral)


cv.waitKey(0)