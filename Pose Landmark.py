import cv2
import mediapipe as mp

#Inisialisasi
mpose = mp.solutions.pose
pose = mpose.Pose()
mdraw = mp.solutions.drawing_utils
cap = cv2.VideoCapture(0)

while True:
    success, img = cap.read()

    if not success:
        print("Gagal membaca webcam")
        break

    #Konversi warna dari BGR ke RGB
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    #Proses deteksi pose
    hasil = pose.process(img_rgb)

    #Jika landmark terdeteksi
    if hasil.pose_landmarks:
        print("Pose terdeteksi")

        #Menggambar landmark dan koneksinya
        mdraw.draw_landmarks(
            img,
            hasil.pose_landmarks,
            mpose.POSE_CONNECTIONS
        )

        #Menampilkan koordinat setiap landmark
        for id, lm in enumerate(hasil.pose_landmarks.landmark):
            print(id, lm.x, lm.y)

    else:
        print("Pose tidak terdeteksi")

    #Menampilkan hasil webcam
    cv2.imshow("Webcam", img)

    #Tekan tombol 'q' untuk keluar
    if cv2.waitKey(10) & 0xFF == ord('q'):
        break

# Menutup webcam dan jendela
cap.release()
cv2.destroyAllWindows()