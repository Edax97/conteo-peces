package main

/*
 */
import (
	"fmt"
	"image"
	"image/color"
	"log"

	"gocv.io/x/gocv"
)

func viewCam(name string, device interface{}, process func(frame gocv.Mat, out *gocv.Mat) error) {
	capture, err := gocv.OpenVideoCapture(device)
	if err != nil {
		log.Printf("capture error at %v, %v", device, err)
		return
	}
	defer func() {
		_ = capture.Close()
	}()

	w := gocv.NewWindow(name)
	frame := gocv.NewMat()
	out := gocv.NewMat()
	defer func() {
		_ = w.Close()
		_ = frame.Close()
		if !out.Empty() {
			_ = out.Close()
		}
	}()

	for {
		if ok := capture.Read(&frame); !ok {
			log.Print("Could not grab frame")
			break
		}

		if err := process(frame, &out); err != nil {
			log.Printf("Error processing frame frame: %v", err)
			break
		}

		_ = w.IMShow(out)

		if key := w.WaitKey(1); key > 0 {
			break
		}

	}

}

func processCount(frame gocv.Mat, out *gocv.Mat, detector gocv.SimpleBlobDetector) error {

	keypoints := detector.Detect(frame)
	if len(keypoints) > 0 {
		gocv.DrawKeyPoints(frame, keypoints, out, color.RGBA{
			R: 200,
			G: 255,
			B: 200,
			A: 255,
		}, gocv.DrawRichKeyPoints)
	} else {
		*out = frame
	}

	count := fmt.Sprintf("%d", len(keypoints))
	err := gocv.PutText(out,
		count,
		image.Point{X: 20, Y: 100},
		gocv.FontHersheyDuplex,
		1.2,
		color.RGBA{R: 200, G: 230, B: 200, A: 255},
		1)

	return err

}

func getDetector() gocv.SimpleBlobDetector {
	p := gocv.NewSimpleBlobDetectorParams()
	p.SetMinThreshold(30)
	p.SetMaxThreshold(160)
	p.SetThresholdStep(5)
	p.SetBlobColor(0)

	p.SetFilterByArea(true)
	p.SetMinArea(400)
	p.SetMaxArea(2000)

	p.SetFilterByCircularity(true)
	p.SetMinCircularity(0.4)
	p.SetMaxCircularity(0.95)

	p.SetFilterByConvexity(true)
	p.SetMinConvexity(0.7)

	p.SetFilterByInertia(true)
	p.SetMinInertiaRatio(0.05)
	p.SetMaxInertiaRatio(0.25)

	p.SetMinDistBetweenBlobs(20)

	return gocv.NewSimpleBlobDetectorWithParams(p)
}
func main() {

	detector := getDetector()

	viewCam("Conteo", "../videos/fishes-channel.mp4", func(frame gocv.Mat, out *gocv.Mat) error {
		return processCount(frame, out, detector)
	})

}
