import cv2
import numpy as np
import sqlite3
from datetime import datetime

# Load LBPH model and Haar cascade
recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read('trainer/trainer.yml')
faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

# Initialize database
conn = sqlite3.connect('attendance.db')
c = conn.cursor()
c.execute('''CREATE TABLE IF NOT EXISTS attendance (
                id INTEGER,
                name TEXT,
                date TEXT,
                time TEXT
            )''')
conn.commit()

# Add your known users (manually for now)
names = {1: "Tushar", 2: "Akash", 3: "Biswayan", 4: "Janish", 5: "Aakarsh", 7: "Harshit"}  # Update as per IDs

cam = cv2.VideoCapture(0)
font = cv2.FONT_HERSHEY_SIMPLEX

while True:
    ret, img = cam.read()
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = faceCascade.detectMultiScale(gray, 1.2, 5)

    for (x, y, w, h) in faces:
        id, confidence = recognizer.predict(gray[y:y+h, x:x+w])
        if confidence < 60:
            name = names.get(id, "Unknown")
            cv2.putText(img, name, (x+5, y-5), font, 1, (0, 255, 0), 2)

            # Mark attendance
            now = datetime.now()
            date = now.strftime("%Y-%m-%d")
            time = now.strftime("%H:%M:%S")
            c.execute("INSERT INTO attendance (id, name, date, time) VALUES (?, ?, ?, ?)", (id, name, date, time))
            conn.commit()
        else:
            name = "Unknown"
            cv2.putText(img, name, (x+5, y-5), font, 1, (0, 0, 255), 2)

        cv2.rectangle(img, (x, y), (x+w, y+h), (255, 0, 0), 2)

    cv2.imshow('Smart Attendance System', img)
    if cv2.waitKey(1) == 13:  # Press Enter to stop
        break

cam.release()
cv2.destroyAllWindows()
conn.close()
