import cv2
import face_recognition
import os
import numpy as np
from datetime import datetime

path = 'dataset'
images = []
classNames = []

for file in os.listdir(path):
    img = face_recognition.load_image_file(f'{path}/{file}')
    
    print(f"Checking: {file}")

    if img is None:
        print(f"ERROR: Could not load {file}")
        continue

    print(f"Shape of {file}: {img.shape}")

    images.append(img)
    classNames.append(os.path.splitext(file)[0])

print("Students Loaded:", classNames)

def findEncodings(images):
    encodeList = []

    for img in images:
        try:
            img = np.array(img, dtype=np.uint8)
            img = np.ascontiguousarray(img)

            encodings = face_recognition.face_encodings(img)

            if len(encodings) == 0:
                print("❌ No face found, skipping...")
                continue

            encodeList.append(encodings[0])

        except Exception as e:
            print("❌ Error processing image, skipping...")
            continue

    return encodeList

def markAttendance(name):
    today = datetime.now().strftime('%d-%m-%Y')

    # Create file if not exists
    if not os.path.exists('attendance.csv'):
        with open('attendance.csv', 'w') as f:
            f.write("Name\n")

        # Add all students initially
        for student in classNames:
            with open('attendance.csv', 'a') as f:
                f.write(f"{student.upper()}\n")

    # Read file
    with open('attendance.csv', 'r') as f:
        lines = f.readlines()

    header = lines[0].strip().split(',')
    rows = [line.strip().split(',') for line in lines[1:]]

    # If today's column doesn't exist → add it
    if today not in header:
        header.append(today)

        # Add 'A' for all students initially
        for row in rows:
            row.append('A')

    # Mark present student
    name = name.upper()
    for row in rows:
        if row[0] == name:
            row[header.index(today)] = 'P'

    # Write back to file
    with open('attendance.csv', 'w') as f:
        f.write(','.join(header) + '\n')
        for row in rows:
            f.write(','.join(row) + '\n')

encodeListKnown = findEncodings(images)
print("Encodings generated:", len(encodeListKnown))
print("Encoding Complete")

cap = cv2.VideoCapture(0)
cap.set(3, 640)
cap.set(4, 480)
cap.set(cv2.CAP_PROP_FPS, 15)

process_this_frame = True
markedNames = set()

facesCurFrame = []
encodesCurFrame = []

while True:
    success, img = cap.read()
    img = cv2.flip(img, 1)
    if not success:
        print("❌ Failed to read from webcam")
        break

    imgSmall = cv2.resize(img, (0,0), fx=0.25, fy=0.25)
    imgSmall = cv2.cvtColor(imgSmall, cv2.COLOR_BGR2RGB)

    # Only compute every alternate frame
    if process_this_frame:
        facesCurFrame = face_recognition.face_locations(imgSmall, model='hog')
        encodesCurFrame = face_recognition.face_encodings(imgSmall, facesCurFrame)

    process_this_frame = not process_this_frame

    # ALWAYS use last known results
    for encodeFace, faceLoc in zip(encodesCurFrame, facesCurFrame):

        faceDis = face_recognition.face_distance(encodeListKnown, encodeFace)
        matchIndex = np.argmin(faceDis)

        # Default label
        name = "UNKNOWN"

        # Strong match condition
        if faceDis[matchIndex] < 0.5:
            name = classNames[matchIndex].upper()

            if name not in markedNames:
                markAttendance(name)
                markedNames.add(name)

        y1, x2, y2, x1 = faceLoc
        y1, x2, y2, x1 = y1*4, x2*4, y2*4, x1*4
        color = (0,255,0) if name != "UNKNOWN" else (0,0,255)

        cv2.rectangle(img, (x1,y1), (x2,y2), color, 2)
        cv2.putText(img, name, (x1,y2+20),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)
        cv2.putText(img, f"Faces: {len(facesCurFrame)}",
            (10,30),
            cv2.FONT_HERSHEY_SIMPLEX, 0.8,
            (255,255,255), 2)

    cv2.imshow('Webcam', img)

    if cv2.waitKey(1) == 13:
        break

cap.release()
cv2.destroyAllWindows()