import cv2 as cv

img = cv.imread('Media_file/Cat_large.jpg')
print("The image shape is: ", img.shape)

##cv.imshow('larg cat', img)

 ##rescaling images, video  files and live video
# def rescaleFrame(frame, scale=0.5):
#     width = int(frame.shape[1] * scale)
#     height = int(frame.shape[0] * scale)

#     dimensions = (width, height)

#     return cv.resize(frame, dimensions, interpolation=cv.INTER_AREA)


#rescaled_image = rescaleFrame(img)

##easier way

rescaled_image = cv.resize(img, (300, 200), interpolation=cv.INTER_AREA )

print("Rescaled image shape is :", rescaled_image.shape)

cv.imshow('Rescaled cat', rescaled_image)

cv.waitKey(0)