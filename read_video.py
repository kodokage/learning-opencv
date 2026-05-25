import cv2 as cv

#  Read video file
capture = cv.VideoCapture('Media_File/Dog_video.mp4')

while True:
    isTrue, frame = capture.read()

    cv.imshow('Video', frame)

    if cv.waitKey(20) & 0xFF == ord('d'):
        break

capture.release()
cv.destroyAllWindows()
