import cv2
import os

# Student name
name = input("Enter Student Name: ")

path = f"dataset/{name}"

if not os.path.exists(path):
    os.makedirs(path)

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)

cap = cv2.VideoCapture(0)

stages = [
    ("NORMAL FACE", 25),
    ("LOOK LEFT / RIGHT", 25),
    ("LOOK UP / DOWN", 25),
    ("SMILE", 25)
]

count = 0

for stage_name, target_images in stages:

    print(f"\n=== {stage_name} ===")
    print("Press SPACE to start capturing")

    # Wait for SPACE
    while True:

        ret, frame = cap.read()

        cv2.putText(
            frame,
            stage_name,
            (20, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

        cv2.imshow("Register Student", frame)

        key = cv2.waitKey(1)

        if key == 32:  # SPACE
            break

        if key == 27:  # ESC
            cap.release()
            cv2.destroyAllWindows()
            exit()

    stage_count = 0

    while stage_count < target_images:

        ret, frame = cap.read()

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

            face = cv2.resize(
                face,
                (200, 200)
            )

            count += 1
            stage_count += 1

            filename = f"{path}/{count}.jpg"

            cv2.imwrite(
                filename,
                face
            )

            cv2.rectangle(
                frame,
                (x, y),
                (x+w, y+h),
                (0, 255, 0),
                2
            )

            cv2.putText(
                frame,
                f"{stage_name}",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

            cv2.putText(
                frame,
                f"{stage_count}/25",
                (20, 80),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (255, 0, 0),
                2
            )

            break

        cv2.imshow(
            "Register Student",
            frame
        )

        if cv2.waitKey(100) == 27:
            cap.release()
            cv2.destroyAllWindows()
            exit()

print("\nDataset Collection Complete")

cap.release()
cv2.destroyAllWindows()