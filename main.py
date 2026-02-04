# Print number of blobs
# Proyecto: contador-peces

import cv2 as cv
import numpy as np

import count_points
import detect_blobs
import view_cam


def count_fish(frame, detector_, counter_: count_points.PointCounter):

    keypoints = detector_.detect(frame)
    contours = detector_.getBlobContours()

    cv.drawContours(frame, contours, -1, (200, 255, 0), 2)
    blue, green, red = counter_.count_points(keypoints)

    output = cv.drawKeypoints(frame, blue, np.array([]), (220, 0, 0),
                               cv.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)
    output = cv.drawKeypoints(output, green, np.array([]), (0, 220, 0),
                              cv.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)
    output = cv.drawKeypoints(output, red, np.array([]), (0, 0, 220),
                              cv.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)

    view_cam.text_overlay(output, "counted > " + str(counter_.count) + ".")
    return output

if __name__ == '__main__':
    detector = detect_blobs.get_detector()
    point_counter = count_points.PointCounter(w=480, max_dist=480*0.8)

    def process(frame):
        return count_fish(frame, detector, point_counter)

    view_cam.view_cam('Contar siluetas', 'videos/fish-cliente.mp4', process)

