import cv2 as cv

def get_detector() -> cv.SimpleBlobDetector:
    params = cv.SimpleBlobDetector.Params()

    params.minThreshold = 30
    params.maxThreshold = 160
    params.thresholdStep = 7
    params.blobColor = 0

    params.filterByArea = True
    params.minArea = 170 #163
    params.maxArea = 1400 #1375

    params.filterByCircularity = True
    params.minCircularity = 0.22 #.22
    params.maxCircularity = 0.375 #.375

    params.filterByConvexity = True
    params.minConvexity = 0.47 #.47
    params.maxConvexity = 0.99

    params.filterByInertia = True
    params.minInertiaRatio = 0.01
    params.maxInertiaRatio = 0.22

    params.minRepeatability = 3

    params.minDistBetweenBlobs = 0.00001

    params.collectContours = True

    return cv.SimpleBlobDetector.create(params)

def get_detector_paper() -> cv.SimpleBlobDetector:
    params = cv.SimpleBlobDetector.Params()

    params.minThreshold = 30
    params.maxThreshold = 130
    params.thresholdStep = 10
    params.blobColor = 0

    params.filterByArea = True
    params.minArea = 500
    params.maxArea = 5000

    params.filterByCircularity = True
    params.minCircularity = 0.25
    params.maxCircularity = 0.99

    params.filterByConvexity = True
    params.minConvexity = 0.5

    params.filterByInertia = True
    params.minInertiaRatio = 0.05
    params.maxInertiaRatio = 0.30

    params.minDistBetweenBlobs = 1

    params.collectContours = True

    return cv.SimpleBlobDetector.create(params)
