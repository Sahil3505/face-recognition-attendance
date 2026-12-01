# Face Recognition Attendance System

AI-based face recognition system that detects students via webcam and automatically marks attendance.

## Features

- Real-time face detection and recognition using webcam
- Automatic attendance marking (`P` = Present, `A` = Absent) in `attendance.csv`
- Tkinter GUI to start / view / add students / clear attendance
- Fast face encoding comparison using dlib

## Tech Stack

- Python 3.10+
- OpenCV (`opencv-python`)
- `face_recognition` library (dlib)
- NumPy
- Tkinter (GUI)

## Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/Sahil3505/face-recognition-attendance.git
   cd face-recognition-attendance
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate   # Windows
   ```

3. Install dependencies:
   ```bash
   pip install opencv-python face_recognition numpy pillow pandas
   ```

4. Add student face images to the `dataset/` folder.

5. Run the app:
   ```bash
   python gui.py      # GUI version
   # or
   python main.py      # Direct webcam version
   ```

## Usage

- **Start Attendance** – launches webcam recognition and marks attendance.
- **View Attendance** – opens `attendance.csv` with daily presence records.
- **Add Student** – adds a new face image to `dataset/`.
- **Clear Attendance** – resets the attendance log.

## Project Structure

```
├── main.py              # Core face recognition + attendance logic
├── gui.py               # Tkinter GUI
├── attendance.csv       # Attendance log (Name + date columns)
├── dataset/             # Student face images (kept private)
└── icon.ico / gui.spec # Packaging assets
```

## Privacy

Student face images stored in the `dataset/` folder are kept locally and are **not included in this repository**.

## License

All rights reserved.
