from pathlib import Path
import time

import cv2


def main():
    directory = Path(__file__).resolve().parent
    face_cascade = cv2.CascadeClassifier(
        str(directory / "haarcascade_frontalface_default.xml")
    )
    eye_cascade = cv2.CascadeClassifier(str(directory / "haarcascade_eye.xml"))
    if face_cascade.empty() or eye_cascade.empty():
        raise RuntimeError("Could not load detector files.")

    camera = cv2.VideoCapture(0)
    blinks = 0
    closed_frames = 0
    started = time.monotonic()

    try:
        if not camera.isOpened():
            raise RuntimeError("Could not open webcam.")

        while True:
            success, frame = camera.read()
            if not success:
                break

            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = face_cascade.detectMultiScale(gray, 1.1, 4)

            if len(faces):
                x, y, width, height = max(faces, key=lambda face: face[2] * face[3])
                cv2.rectangle(frame, (x, y), (x + width, y + height), (255, 0, 0), 2)
                eyes = eye_cascade.detectMultiScale(gray[y:y + height, x:x + width])

                if len(eyes) == 0:
                    closed_frames += 1
                else:
                    if closed_frames > 5:
                        blinks += 1
                    closed_frames = 0
            else:
                closed_frames = 0

            elapsed = max(time.monotonic() - started, 0.001)
            rate = blinks * 60 / elapsed
            cv2.putText(frame, f"Blinks: {blinks}", (10, 30),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)
            cv2.putText(frame, f"Blinks/min: {rate:.1f}", (10, 60),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)
            cv2.imshow("Eye Strain Monitor", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    except KeyboardInterrupt:
        pass
    finally:
        camera.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
