import cv2
from deepface import DeepFace
import os
from datetime import datetime

IMAGES_PATH = 'student_images'
ATTENDANCE_FILE = 'attendance.csv'

if not os.path.exists(IMAGES_PATH):
    os.makedirs(IMAGES_PATH)

def mark_attendance(name):
    """
    Marks attendance for the given name in the CSV file.
    Ensures no duplicate entries for the same person on the same day.
    """
    if not os.path.exists(ATTENDANCE_FILE):
        with open(ATTENDANCE_FILE, 'w') as f:
            f.write('Name,Date,Time\n')
            
    with open(ATTENDANCE_FILE, 'r+') as f:
        lines = f.readlines()
        
        now = datetime.now()
        date_str = now.strftime('%Y-%m-%d')
        time_str = now.strftime('%H:%M:%S')
        
        marked_today = False
        for line in lines:
            entry = line.split(',')
            if len(entry) >= 2:
                stored_name = entry[0]
                stored_date = entry[1]
                if name == stored_name and date_str == stored_date:
                    marked_today = True
                    break
        
        if not marked_today:
            f.write(f'{name},{date_str},{time_str}\n')
            print(f"Attendance marked for {name}")

def main():
    print("Starting Attendance System...")
    print("Note: The first time you run this, it might take a moment to download models.")

    video_capture = cv2.VideoCapture(0)

    if not video_capture.isOpened():
        print("Error: Could not open video source.")
        return

    print("Starting video stream. Press 'q' to quit.")

    # Load Haar Cascade for face detection (used for 'Unregistered' visualization)
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

    while True:
        ret, frame = video_capture.read()
        if not ret:
            break

        try:
            # 1. Detect all faces first to show "Unregistered" by default
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = face_cascade.detectMultiScale(gray, 1.1, 4)
            
            for (x, y, w, h) in faces:
                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), 2)
                cv2.putText(frame, "Unregistered", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 255), 2)
            
            # 2. Recognize faces using DeepFace
            dfs = DeepFace.find(img_path=frame, 
                              db_path=IMAGES_PATH, 
                              model_name='VGG-Face', 
                              detector_backend='opencv', 
                              enforce_detection=False, 
                              silent=True)
            
            if len(dfs) > 0:
                for df in dfs:
                    if not df.empty:
                        for index, row in df.iterrows():
                            identity = row['identity']
                            base_name = os.path.basename(identity)
                            name = os.path.splitext(base_name)[0]
                            
                            x, y, w, h = row['source_x'], row['source_y'], row['source_w'], row['source_h']
                            
                            # Overwrite "Unregistered" with Green Box and Name
                            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
                            cv2.rectangle(frame, (x, y - 35), (x + w, y), (0, 255, 0), cv2.FILLED)
                            cv2.putText(frame, name, (x + 6, y - 6), cv2.FONT_HERSHEY_DUPLEX, 1.0, (255, 255, 255), 1)
                            
                            mark_attendance(name)

        except Exception as e:
            print(f"Error in processing: {e}")

        cv2.imshow('Attendance System', frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    video_capture.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
