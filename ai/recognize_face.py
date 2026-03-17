import face_recognition
import pickle
import cv2
import time
from utils.attendance import mark_attendance


def run_recognition_loop():
    with open("embeddings/faces.pkl", "rb") as f:
        data = pickle.load(f)

    video = cv2.VideoCapture(0)

    marked = False
    marked_name = None
    mark_time = None

    while True:
        ret, frame = video.read()
        if not ret:
            break

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        boxes = face_recognition.face_locations(rgb)
        encodings = face_recognition.face_encodings(rgb, boxes)

        for (top, right, bottom, left), encoding in zip(boxes, encodings):
            matches = face_recognition.compare_faces(data["encodings"], encoding)
            name = "Unknown"

            if True in matches:
                matchedIdxs = [i for i, b in enumerate(matches) if b]
                counts = {}
                for i in matchedIdxs:
                    n = data["names"][i]
                    counts[n] = counts.get(n, 0) + 1
                name = max(counts, key=counts.get)

            # draw box + name
            cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
            cv2.putText(frame, name, (left, top - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

            # mark attendance once
            if name != "Unknown" and not marked:
                ok = mark_attendance(name)
                marked = True
                marked_name = name
                mark_time = time.time()

        # after marking, show tick + exit
        if marked:
            cv2.putText(frame, f"✓ Attendance marked: {marked_name}",
                        (20, 40), cv2.FONT_HERSHEY_SIMPLEX,
                        0.9, (0, 200, 0), 3)

            # exit after 1.5 seconds
            if time.time() - mark_time > 1.5:
                break

        cv2.imshow("Face Recognition", frame)

        if cv2.waitKey(1) == 27:
            break

    video.release()
    cv2.destroyAllWindows()