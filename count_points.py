import cv2 as cv
from numpy.random.mtrand import Sequence

UNMATCHED_COUNT = 3

# .pt, .size, .angle
class PointCounter:
    history_points: dict[cv.KeyPoint, int] = {}
    count = 0

    def __init__(self, w: int, max_dist = 400, similarity = 0.15, left_to_right = True):
        self.max_dist = max_dist
        self.w = w
        self.similarity = similarity
        self.left_to_right = left_to_right

    def before(self, x_h, x_p):
        if self.left_to_right:
            return x_h < x_p
        return x_p < x_h

    def count_points(self, points: list[cv.KeyPoint]) -> tuple[list[cv.KeyPoint], list[cv.KeyPoint], list[cv.KeyPoint]]:
        matches: dict[cv.KeyPoint, bool] = {}
        point_to_history: dict[cv.KeyPoint, cv.KeyPoint] = {}
        point_to_looked: dict[cv.KeyPoint, bool] = {}
        history_to_point: dict[cv.KeyPoint, cv.KeyPoint] = {}
        history_to_distance: dict[cv.KeyPoint, float] = {}
        blue: list[cv.KeyPoint] = []
        green: list[cv.KeyPoint] = []
        red: list[cv.KeyPoint] = []

        # match points -> history_points
        points_to_look = list(points)
        while len(points_to_look) > 0:
            point = points_to_look.pop(0)
            d = 10 ** 16
            match = cv.KeyPoint()
            for h_point in self.history_points.keys():
                _d = 0.5 * abs(h_point.pt[0] - point.pt[0]) + 1.5 * abs(h_point.pt[1] - point.pt[1])
                _similarity = abs((h_point.size - point.size) / point.size)
                if _d < d and self.before(h_point.pt[0], point.pt[0]) and _similarity < self.similarity:
                    match = h_point
                    d = _d
            if d < self.max_dist:
                if match in history_to_distance:
                    if history_to_distance[match] <= d:
                        if not point in point_to_looked:
                            points_to_look.append(point)
                            point_to_looked[point] = True
                        continue
                    another_point = history_to_point[match]
                    del point_to_history[another_point]
                    if not another_point in point_to_looked:
                        points_to_look.append(another_point)
                        point_to_looked[another_point] = True
                history_to_distance[match] = d
                point_to_history[point] = match
                history_to_point[match] = point

        for point in points:
            # blue
            if point in point_to_history:
                history = point_to_history[point]
                del self.history_points[history]
                matches[history] = True
                self.history_points[point] = 0
                blue.append(point)
            else:
                # green
                if self.before(point.pt[0], self.w * 0.6):
                    self.history_points[point] = 0
                    self.count += 1
                    green.append(point)
                # red
                else:
                    red.append(point)

        # history_points not matched:
        for point in list(self.history_points.keys()):
            if not point in matches:
                self.history_points[point] += 1
                if self.history_points[point] > UNMATCHED_COUNT:
                    del self.history_points[point]

        return blue, green, red


