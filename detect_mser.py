import cv2 as cv
import numpy as np

import count_points
import view_cam

MIN_AREA = 200
MAX_AREA = 4000
MAX_VARIATION = 0.25
DELTA = 20

def get_mser():
    detector_ = cv.MSER.create(delta=DELTA, min_area=MIN_AREA, max_area=MAX_AREA, max_variation=MAX_VARIATION)
    return detector_

def detect_mser(frame, detector_: cv.MSER, counter_: count_points.PointCounter):
    regions, boxes = detector_.detectRegions(frame)

    for box in boxes:
        x,y,w,h = box
        cv.rectangle(frame, (x, y), (x+w, y+h), (255,0,0), 2)

    blue, green, red = counter_.count_points([])

    output = cv.drawKeypoints(frame, blue, np.array([]), (220, 0, 0),
                              cv.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)
    output = cv.drawKeypoints(output, green, np.array([]), (0, 220, 0),
                              cv.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)
    output = cv.drawKeypoints(output, red, np.array([]), (0, 0, 220),
                              cv.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)

    view_cam.text_overlay(output, "counted= " + str(counter_.count) + ".")
    return output

if __name__ == '__main__':
    detector = get_mser()
    counter = count_points.PointCounter(w=480, max_dist=480*0.8)

    def process(frame):
        return detect_mser(frame, detector, counter)

    view_cam.view_cam('MSER detect', 'videos/fishes-channel.mp4', process)