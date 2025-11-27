# Face Recognition Attendance System

This project implements an automated attendance system using Python, OpenCV, and DeepFace. It leverages computer vision to identify individuals from a live webcam feed and logs their attendance in real-time.

## Overview

The system is designed to be lightweight and easy to deploy. It uses the VGG-Face model for high-accuracy face recognition. The application continuously monitors the webcam feed, detects faces, and compares them against a known database of images. Recognized individuals are logged into a CSV file with a timestamp, while unrecognized faces are visually flagged on the interface.

## Key Features

- **Real-time Recognition**: Instantly identifies registered individuals from the video stream.
- **Automated Logging**: Records the Name, Date, and Time of entry into `attendance.csv`.
- **Duplicate Prevention**: Ensures that an individual is marked present only once per day.
- **Dynamic Database**: New users can be registered simply by adding their image to the `student_images` directory. No model retraining is required.
- **Visual Feedback**: clearly distinguishes between registered and unregistered individuals on the live feed.

## Prerequisites

- Python 3.x
- A working webcam

## Installation

1.  Clone the repository to your local machine.
2.  Install the required dependencies using pip:

    ```bash
    pip install -r requirements.txt
    ```

## Usage

1.  **Register Users**:
    - Navigate to the `student_images` directory.
    - Add clear, front-facing images of the individuals you wish to register.
    - Ensure the filenames correspond to the person's name (e.g., `John_Doe.jpg`).

2.  **Run the Application**:
    - Execute the main script:
    ```bash
    python main.py
    ```

    *Note: On the initial execution, the system will download the necessary face recognition models. This is a one-time process.*

3.  **Operation**:
    - The application window will open displaying the webcam feed.
    - Press `q` on your keyboard to terminate the application.

## Output

Attendance records are saved to `attendance.csv` in the following format:
```
Name,Date,Time
John Doe,2025-11-27,09:00:00
Jane Smith,2025-11-27,09:05:00
```
