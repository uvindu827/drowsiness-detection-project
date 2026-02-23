from ultralytics import YOLO
import cv2 as cv

model = YOLO('best.pt')

cap = cv.VideoCapture(0)

if not cap.isOpened():
    print("Cannot open camera")
    exit()

while True:
    ret, frame = cap.read()

    if not ret:
        print("Can't receive frame (stream end?). Exiting ...")
        break

    results = model(frame)

    cv.imshow('frame', results[0].plot())

    if cv.waitKey(1) == ord('q'):
        break

cap.release()
cv.destroyAllWindows()

