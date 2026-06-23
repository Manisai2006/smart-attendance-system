import cv2
from attendance import mark_attendance

# Load trained model
recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read("models/trainer.yml")

# Load labels
labels = {}

with open("models/labels.txt", "r") as f:
    for line in f:
        label, name = line.strip().split(",")
        labels[int(label)] = name

# Store people already processed in this run
recognized_people = set()

# Load face detector
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)

# Open webcam
cap = cv2.VideoCapture(0)

while True:

    ret, frame = cap.read()

    if not ret:
        break

    gray = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2GRAY
    )

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5
    )

    for (x, y, w, h) in faces:

        face = gray[y:y+h, x:x+w]

        face = cv2.resize(face, (200, 200))

        label, confidence = recognizer.predict(face)

        if confidence < 80:

            name = labels[label]

            if name not in recognized_people:

                mark_attendance(name)

                recognized_people.add(name)

        else:

            name = "Unknown"

        # Draw rectangle
        cv2.rectangle(
            frame,
            (x, y),
            (x + w, y + h),
            (0, 255, 0),
            2
        )

        # Display name
        cv2.putText(
            frame,
            name,
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

        # Display confidence
        cv2.putText(
            frame,
            f"Conf: {round(confidence, 2)}",
            (x, y + h + 25),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 0, 0),
            2
        )

    cv2.imshow(
        "Smart Attendance System",
        frame
    )

    if cv2.waitKey(1) == 27:  # ESC key
        break

cap.release()
cv2.destroyAllWindows()