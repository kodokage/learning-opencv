import cv2 as cv
import numpy as np

##Create blank image
blank = np.zeros((500, 500,3), dtype='uint8')
cv.imshow("blank image", blank)

# img = cv.imread('Media_file/Cat.jpg')
# cv.imshow("Cat img", img)

#1. Draw a line on the image
cv.line(blank, (0,200), (200,200), (255,0,0), thickness=3 )


#2. paint image a certain color (BGR channel order in OpenCV)

#blank[:] = 0,255,0 // change entire image color
blank[200:300, 300:400] = 255, 0,0
cv.imshow('Green', blank)

#3. Draw a rectangle on image

cv.rectangle(blank, (0,0), (250, 250), (0,0,255), thickness=2)
cv.imshow("Rectangle", blank)

#4. Draw a circle
cv.circle(blank, (250,250), 40, (0,255,0), thickness=3)
cv.imshow("", blank)

#5. Write text on iamge
cv.putText(blank, "Hello world", (110, 250), cv.FONT_HERSHEY_SCRIPT_COMPLEX, 2.0 , (255,255,0), 2)
cv.imshow("Text on Image", blank)

cv.waitKey(0)