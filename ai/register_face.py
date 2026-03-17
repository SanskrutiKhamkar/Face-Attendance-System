import cv2
import os


def register_employee(name):

    dataset_path = f"dataset/employees/{name}"

    os.makedirs(dataset_path, exist_ok=True)

    cam = cv2.VideoCapture(0)

    count = 0

    print("Capturing images...")

    while True:
        ret, frame = cam.read()

        if not ret:
            break

        cv2.imshow("Register Face", frame)

        # Save every few frames
        if count % 5 == 0:
            img_path = f"{dataset_path}/{count}.jpg"
            cv2.imwrite(img_path, frame)

        count += 1

        if count > 150:   # ~30 saved images
            break

        if cv2.waitKey(1) == 27:
            break

    cam.release()
    cv2.destroyAllWindows()

    print("Registration complete")


if __name__ == "__main__":
    name = input("Enter employee name: ")
    register_employee(name)