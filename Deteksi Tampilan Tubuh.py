import cv2
import mediapipe as mp

#Inisialisasi
mpose = mp.solutions.pose
pose = mpose.Pose()
cap = cv2.VideoCapture(0)

while True:
    success, img = cap.read()
    img = cv2.flip(img, cv2.COLOR_BGR2RGB)
    hasil = pose.process(img)

    if hasil.pose_landmarks:
        print("Terdeteksi")
    else:
        print("Tidak Terdeteksi")

    cv2.imshow("webcam",img)
    cv2.waitKey(1)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()