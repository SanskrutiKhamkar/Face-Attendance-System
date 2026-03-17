def encode_faces():
    import face_recognition
    import os
    import pickle

    dataset_path = "dataset/employees"

    encodings = []
    names = []

    for person_name in os.listdir(dataset_path):
        person_folder = os.path.join(dataset_path, person_name)

        for image_name in os.listdir(person_folder):
            image_path = os.path.join(person_folder, image_name)

            image = face_recognition.load_image_file(image_path)
            face_encs = face_recognition.face_encodings(image)

            if len(face_encs) > 0:
                encodings.append(face_encs[0])
                names.append(person_name)

    data = {"encodings": encodings, "names": names}

    os.makedirs("embeddings", exist_ok=True)

    with open("embeddings/faces.pkl", "wb") as f:
        pickle.dump(data, f)

    print("Embeddings saved successfully.")