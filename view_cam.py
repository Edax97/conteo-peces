import cv2 as cv
import time

def view_cam(name: str, camera, process_fn = None):
    cap = cv.VideoCapture(camera)
    if not cap.isOpened():
        print("Error: could not open ", camera)
        return
    while True:
        start = time.time_ns()
        ok, frame = cap.read()
        if not ok:
            print("Error: could not grab frame")
            break

        h, w, _ = frame.shape
        fx = 480 / w
        frame = cv.resize(frame, None, fx=fx, fy=fx)
        if process_fn:
            output = process_fn(frame)
        else:
            output = frame
        delay = (time.time_ns() - start) // 10e6
        text_overlay(output, str(delay)+" ms", (20, 60))

        cv.imshow(name, output)
        if cv.waitKey(100) & 0xFF == ord('q'):
            break

    cap.release()
    cv.destroyAllWindows()

def text_overlay(frame, text: str, org=(20,20)):
    scale = 1.2
    color = (0,0,255)
    cv.putText(frame, text, org=org, fontFace=cv.FONT_HERSHEY_DUPLEX, fontScale=scale, color=color)
