import cv2
import mediapipe as mp
import time

from gesture_recognition import recognize_gesture

BaseOptions = mp.tasks.BaseOptions
HandLandmarker = mp.tasks.vision.HandLandmarker
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
RunningMode = mp.tasks.vision.RunningMode

options = HandLandmarkerOptions(
    base_options=BaseOptions(
        model_asset_path="hand_landmarker.task"
    ),
    running_mode=RunningMode.VIDEO,
    num_hands=1,
    min_hand_detection_confidence=0.7,
    min_hand_presence_confidence=0.7,
    min_tracking_confidence=0.7
)

detector = HandLandmarker.create_from_options(options)

camera = cv2.VideoCapture(0)

start_time = time.time()

while True:

    success, frame = camera.read()

    if not success:
        break

    frame = cv2.flip(frame, 1)

    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    mp_image = mp.Image(
        image_format=mp.ImageFormat.SRGB,
        data=rgb_frame
    )

    timestamp = int((time.time() - start_time) * 1000)

    results = detector.detect_for_video(mp_image, timestamp)

    gesture = "NO HAND"

    if results.hand_landmarks:

        for hand in results.hand_landmarks:

            gesture = recognize_gesture(hand)

            points = []

            for landmark in hand:

                x = int(landmark.x * frame.shape[1])
                y = int(landmark.y * frame.shape[0])

                points.append((x, y))

                cv2.circle(frame, (x, y), 5, (0, 255, 0), -1)

            connections = mp.tasks.vision.HandLandmarksConnections.HAND_CONNECTIONS

            for connection in connections:

                start = points[connection.start]
                end = points[connection.end]

                cv2.line(frame, start, end, (255, 0, 255), 2)

    cv2.putText(
        frame,
        "Gesture: " + gesture,
        (10, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    cv2.imshow("PROJECT GESTURE - Recognition", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
detector.close()
cv2.destroyAllWindows()