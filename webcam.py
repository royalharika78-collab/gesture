import cv2

def start_webcam():

    camera = cv2.VideoCapture(0)

    if not camera.isOpened():
        print("Error: Webcam not detected")
        return

    print("Webcam started successfully!")
    print("Press Q to stop the camera.")

    while True:

        success, frame = camera.read()

        if not success:
            print("Unable to read camera")
            break

        cv2.imshow("PROJECT GESTURE - Webcam", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    camera.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    start_webcam()