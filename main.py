import cv2
import os

# Dataset klasör yolu
dataset_path = r"C:\Users\hp\Downloads\dataset"

# Ana klasör içindeki alt klasörleri gez
for folder_name in os.listdir(dataset_path):
    folder_path = os.path.join(dataset_path, folder_name)

    # Eğer bu bir klasör değilse, geç
    if not os.path.isdir(folder_path):
        continue

    # Video dosyasını bul (ilk uygun formatta olan)
    video_files = [f for f in os.listdir(folder_path) if f.lower().endswith(('.mp4', '.avi', '.mov', '.mkv'))]
    if not video_files:
        print(f"Video bulunamadı: {folder_name}")
        continue

    video_path = os.path.join(folder_path, video_files[0])
    cap = cv2.VideoCapture(video_path)

    # FPS değeri al
    fps = cap.get(cv2.CAP_PROP_FPS)
    if fps == 0:
        print(f"FPS alınamadı: {folder_name}")
        cap.release()
        continue

    # Toplam kare sayısı ve video süresi (saniye cinsinden)
    frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    duration = int(frame_count / fps)

    print(f"{folder_name}: {duration} saniye")

    # Her saniyede 1 kare al
    for second in range(duration):
        frame_index = int(second * fps)
        cap.set(cv2.CAP_PROP_POS_FRAMES, frame_index)
        ret, frame = cap.read()
        if not ret:
            print(f"Frame alınamadı: {folder_name} - saniye {second}")
            continue

        img_name = f"frame_{second:03d}.jpg"
        img_path = os.path.join(folder_path, img_name)
        cv2.imwrite(img_path, frame)
        print(f"{img_name} kaydedildi.")

    cap.release()

print("Tüm videolar işlendi.")
