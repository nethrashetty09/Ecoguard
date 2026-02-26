# Garbage Detection System

A web-based garbage/trash detection application using YOLOv8 object detection with Flask backend.

## Features

- **Image Upload**: Upload images to detect garbage/trash objects
- **Real-time Detection**: Uses YOLOv8n model for fast and accurate detection
- **Violation Tracking**: Logs and tracks detected violations
- **User Authentication**: Login and registration system
- **Results Management**: View detection results with visualizations
- **Email Notifications**: Automated email alerts for violations

## Tech Stack

- **Backend**: Flask (Python)
- **ML Model**: YOLOv8 (Ultralytics)
- **Frontend**: HTML/CSS/JavaScript
- **Database**: CSV-based logging

## Installation

1. Clone the repository:
```bash
git clone https://github.com/YOUR_USERNAME/garbage-detection.git
cd garbage-detection
```

2. Create a virtual environment:
```bash
python -m venv venv
venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run the application:
```bash
python app.py
```

5. Open your browser and navigate to `http://localhost:5000`

## Project Structure

```
├── app.py                 # Main Flask application
├── email_sender.py        # Email notification module
├── yolov8n.pt           # YOLOv8 nano model weights
├── templates/           # HTML templates
│   ├── index.html
│   ├── upload.html
│   ├── result.html
│   ├── login44.html
│   └── register44.html
├── static/              # Static files and uploads
│   ├── uploads/         # Uploaded images
│   └── results/         # Detection results
├── detections_log.csv   # Detection logs
└── violations.csv       # Violation records
```

## Usage

1. **Register/Login**: Create an account or log in
2. **Upload Image**: Navigate to upload section and select an image
3. **View Results**: System detects objects and displays results
4. **Check Violations**: Review violation logs and detection history

## Model

- **YOLOv8 Nano**: Lightweight version optimized for real-time detection
- Fast inference on CPU
- Suitable for edge deployment

## License

This project is licensed under the MIT License - see LICENSE file for details.
