# 🎥 Intelligent Surveillance Analytics Platform

An AI-powered **real-time surveillance analytics system** developed using **Python, OpenCV, YOLOv8, and ByteTrack**. This project is being developed as part of an Artificial Intelligence internship to demonstrate practical applications of Computer Vision in surveillance and smart monitoring systems.

---

## 📌 Project Overview

The system detects and tracks multiple objects in real time from webcam or video streams while assigning persistent object IDs across frames. The project follows a modular architecture and is being extended with analytics, event logging, and dashboard visualization.

---

## ✨ Current Features

* ✅ Real-time object detection using YOLOv8
* ✅ Multi-object tracking using ByteTrack
* ✅ Persistent object ID assignment
* ✅ Live webcam and video file support
* ✅ Real-time FPS monitoring
* ✅ Modular and scalable project architecture
* ✅ SQLite database logging (object details, timestamps, and classifications)
* ✅ Cumulative and current frame object counting
* ✅ Logging event messages to files (`reports/event_log.txt`)
* ✅ Fully interactive Streamlit dashboard showing real-time metrics and class breakdowns

---

## 🚧 Planned Features

* Multi-camera support
* GPU acceleration (CUDA) configuration
* Custom tracking filters for class subsets


---

## 🛠️ Tech Stack

| Category             | Technology |
| -------------------- | ---------- |
| Programming Language | Python     |
| Computer Vision      | OpenCV     |
| Object Detection     | YOLOv8     |
| Object Tracking      | ByteTrack  |
| Dashboard            | Streamlit  |
| Database             | SQLite     |
| Data Analysis        | Pandas     |
| Visualization        | Plotly     |
| IDE                  | VS Code    |

---

# 📁 Project Structure

```text
surveillance-ai-platform/
│
├── config/
├── core/
├── dashboard/
├── database/
├── models/
├── outputs/
├── reports/
├── tests/
├── videos/
│
├── main.py
├── requirements.txt
└── README.md
```

---

# ⚙️ Installation

```bash
git clone https://github.com/<your-username>/AI-Surveillance-Analytics-Platform.git

cd AI-Surveillance-Analytics-Platform

pip install -r requirements.txt
```

---

# ▶️ Run the Project

### 1. Run the Surveillance Tracker
Run the main loop to process the video stream (by default, it will process the sample video in `videos/sample.mp4`):
```bash
python main.py
```
* Bounding boxes and tracking telemetry will overlay on the screen.
* Events and tracker details are logged to the SQLite database (`database/tracking.db`) and text file (`reports/event_log.txt`).
* Tracked video output is saved to `outputs/tracked_output.mp4`.
* Press **Q** to exit the tracker interface.

### 2. Run the Streamlit Dashboard
Run the dashboard to visualize tracking analytics:
```bash
streamlit run dashboard/streamlit_app.py
```

---

# 📸 Demo

## Live Detection
* Telemetry HUD tracks all targets, displaying class names, bounding boxes, unique tracker IDs, and live video FPS.

---

# 📈 Current Development Status

| Module              | Status       |
| ------------------- | ------------ |
| Object Detection    | ✅ Completed |
| Object Tracking     | ✅ Completed |
| FPS Monitoring      | ✅ Completed |
| Database Setup      | ✅ Completed |
| Dashboard Skeleton  | ✅ Completed |
| Object Counter      | ✅ Completed |
| Telemetry HUD       | ✅ Completed |
| Analytics Dashboard | ✅ Completed |


---

# 📚 Future Scope

* Multi-camera support
* Face recognition integration
* License plate recognition
* PPE detection
* Crowd analysis
* Email/Telegram alerts
* Cloud deployment
* Docker support

---

# 👨‍💻 Author

**Utsav Ratpiya**

B.Tech Computer Science Engineering (AI & ML)

Adani University

Artificial Intelligence Intern

---

# 📄 License

This project is intended for educational and research purposes.
