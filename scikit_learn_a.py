import os
from time import sleep
import cv2

DATA_DIR = 'D:\\TUGAS KULIAH\\SEMESTER 6\\Praktikum Kontrol Cerdas\\python\\buku\\pelatihan\\DATA'

if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

number_of_classes = 2
dataset_size = 100

cap = cv2.VideoCapture(0)

for j in range(number_of_classes):

    class_path = os.path.join(DATA_DIR, str(j))
    if not os.path.exists(class_path):
        os.makedirs(class_path)

    print('collecting data for class {}'.format(j))

    # Tunggu user tekan Q
    while True:
        ret, frame = cap.read()

        cv2.putText(frame,
                    'Ready? Press "Q"!',(100, 50), cv2.FONT_HERSHEY_SIMPLEX,1.3, (0, 255, 0),3)

        cv2.imshow('frame', frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    counter = 0
    sleep(1)

    while counter < dataset_size:
        ret, frame = cap.read()
        cv2.imshow('frame', frame)
        cv2.waitKey(10)

        cv2.imwrite(os.path.join(class_path, '{}.jpg'.format(counter)), frame)
        counter += 1

cap.release()
cv2.destroyAllWindows()