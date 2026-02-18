import cv2
import mediapipe as mp

#Inisialisasi
mp_pose = mp.solutions.pose
pose = mp_pose.Pose()
mp_drawing = mp.solutions.drawing_utils
cap = cv2.VideoCapture(0)

while True:
    success, img = cap.read()
    if not success:
        print("Gagal membaca webcam")
        break

    #Konversi BGR ke RGB
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    #Proses pose
    results = pose.process(img_rgb)

    if results.pose_landmarks:
        #Gambar landmark
        mp_drawing.draw_landmarks(
            img,
            results.pose_landmarks,
            mp_pose.POSE_CONNECTIONS
        )

        #Ambil koordinat landmark
        landmarks = results.pose_landmarks.landmark

        #Titik pundak dan pergelangan tangan
        pundak_kiri = landmarks[mp_pose.PoseLandmark.LEFT_SHOULDER.value]
        pergelangan_kiri = landmarks[mp_pose.PoseLandmark.LEFT_WRIST.value]

        pundak_kanan = landmarks[mp_pose.PoseLandmark.RIGHT_SHOULDER.value]
        pergelangan_kanan = landmarks[mp_pose.PoseLandmark.RIGHT_WRIST.value]

        #Deteksi tangan kiri terangkat
        if pergelangan_kiri.y < pundak_kiri.y:
            cv2.putText(img, "Tangan Kiri Terangkat",
                        (10, 40),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1, (0, 255, 0), 2)

        # Deteksi tangan kanan terangkat
        if pergelangan_kanan.y < pundak_kanan.y:
            cv2.putText(img, "Tangan Kanan Terangkat",
                        (10, 80),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1, (0, 255, 0), 2)

    # Tampilkan webcam
    cv2.imshow("Deteksi Angkat Tangan", img)

    # Tekan q untuk keluar
    if cv2.waitKey(10) & 0xFF == ord('q'):
        break

# Tutup program
cap.release()
cv2.destroyAllWindows()