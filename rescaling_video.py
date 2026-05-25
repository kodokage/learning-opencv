import cv2 as cv

capture = cv.VideoCapture('Media_file/Dog_video.mp4')

    ##rescaling images, video  files and live video
def rescaleFrame(frame, scale=0.5):
    
    width = int(frame.shape[1] * scale)
    height = int(frame.shape[0] * scale)

    dimensions = (width, height)

    return cv.resize(frame, dimensions, interpolation=cv.INTER_AREA)

while True:
    isTrue, frame = capture.read()


    """Using the custom rescaleFrame function"""
    #resized_video = rescaleFrame(frame)

    """Easy method"""
    resized_video = cv.resize(frame, (300,200), interpolation=cv.INTER_AREA)

    print(resized_video.shape)
    cv.imshow('Video', resized_video)

    if cv.waitKey(20) & 0xFF == ord('d'):
        break

capture.release()
cv.destroyAllWindows()