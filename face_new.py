import cv2
import mediapipe as mp
from mediapipe.tasks.python import vision
from mediapipe.tasks.python import BaseOptions

print("Starting Face Landmarker...")

# Load Face Landmarker Model
options = vision.FaceLandmarkerOptions(
    base_options=BaseOptions(
        model_asset_path="face_landmarker.task"
    ),
    num_faces=1
)

landmarker = vision.FaceLandmarker.create_from_options(options)

# Open Webcam
cap = cv2.VideoCapture(0)

# HD Resolution
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

# Large Resizable Window
cv2.namedWindow("Face Mesh", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Face Mesh", 1000, 700)
while True:

    ret, frame = cap.read()

    if not ret:
        print("Failed to access camera")
        break

    # Mirror Effect
    frame = cv2.flip(frame, 1)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    mp_image = mp.Image(
        image_format=mp.ImageFormat.SRGB,
        data=rgb
    )

    result = landmarker.detect(mp_image)

    if result.face_landmarks:

        h, w, _ = frame.shape

        for landmark in result.face_landmarks[0]:

            x = int(landmark.x * w)
            y = int(landmark.y * h)

            cv2.circle(
                frame,
                (x, y),
                1,
                (0, 255, 0),
                -1
            )

    cv2.imshow("Face Mesh", frame)

    # ESC to Exit
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()