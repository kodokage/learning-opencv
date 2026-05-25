##visulize the distribution of pixels in the image

## Convert Image to Gray
import cv2 as cv
import matplotlib.pyplot as plt

img = cv.imread('Media_file/Dog.jpg')
cv.imshow('BGR image', img)

#Convert to grayscale
gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)


##Gray Scale histogram
gray_hist = cv.calcHist([gray],[0], None, [256], [0,256])
plt.figure()
plt.title('Gray Scale Histogram')
plt.xlabel('Bins')
plt.ylabel('# of pixels')
plt.plot(gray_hist)
plt.xlim([0,256])
plt.show()

## RGB image histogram]

plt.figure()
plt.title('Color Histogram')
plt.xlabel('Bins')
plt.ylabel('# of pixels')
colors = ('b','g', 'r')
for i, col in enumerate(colors):
    hist = cv.calcHist([img],  [i], None, [256], [0,256])
    plt.plot(hist, color=col)
    plt.xlim([0,256])

plt.show()



# rgb_hist = cv.calcHist([img],[0], None, [256], [0,256])
# plt.figure()
# plt.title('Color image Histogram')
# plt.ylabel('# of pixels')
# plt.plot(rgb_hist)
# plt.xlim([0,256])
# plt.show()



cv.waitKey(0)