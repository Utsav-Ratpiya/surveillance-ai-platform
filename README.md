# 🎥 Intelligent Surveillance Analytics Platform 
## Real-time Object Tracking – Use OpenCV to track an object in a live video feed.

An AI-powered **real-time surveillance analytics system** developed using **Python, OpenCV, YOLOv8, and ByteTrack**. This project is being developed as part of an Artificial Intelligence internship to demonstrate practical applications of Computer Vision in surveillance and smart monitoring systems.

# 📸 Demo & Screenshots

### 🖼️ Real-Time Detection Gallery
Below are screenshots demonstrating the high-accuracy tracking system in action:

| Person Detection | Bottle Detection | Cell Phone Detection |
| :---: | :---: | :---: |
| ![Person](outputs/person.png) | ![Bottle](outputs/bottle.png) | ![Cell Phone](outputs/cell%20phone.png) |

| Chair Tracking | Remote Control Tracking | Multiple Object Tracking |
| :---: | :---: | :---: |
| ![Chair](outputs/chair.png) | ![Remote Control](outputs/remote.png) | ![Multiple Objects](outputs/multiple%20object.png) |

### 🎥 Processed Video Output
The system automatically compiles and saves fully annotated tracking records:
* **Output Video**: [outputs/tracked_output.mp4](outputs/tracked_output.mp4)

---

## 📌 Project Overview

The system detects and tracks multiple objects in real time from webcam or video streams while assigning persistent object IDs across frames. The project follows a modular architecture and is being extended with analytics, event logging, and dashboard visualization.

---

## ✨ Current Features

* ✅ **Asynchronous Multi-Threaded Tracking**: Decouples webcam rendering from inference logic, running the camera display at up to **100 FPS** in the main thread while processing heavy YOLO calculations in the background.
* ✅ **Spatially-Indexed Category Re-ID Memory**: Custom matching module that associates targets with their previous persistent IDs using class exclusivity and spatial center distance, preventing ID changes when targets reappear.
* ✅ **High-Capacity YOLOv8 Medium model**: Defaults to `yolov8m.pt` with a `0.35` confidence threshold to reliably detect background and partially occluded objects.
* ✅ **Smart Class-Exclusion Filters**: Dynamically filters out problematic classifications (like `remote` and `train`) to prevent cell-phone-to-remote misidentifications.
* ✅ **Premium HUD Label Renderer**: Custom bounding box drawer with deterministic, ID-based colors and solid label banners.
* ✅ **SQLite Database Logging**: Records object details, timestamps, and classifications for real-time and historical analysis.
* ✅ **Logging Event Messages**: Generates format-stamped logging records across stdout and files (`reports/event_log.txt`).
* ✅ **Interactive Analytics Dashboard**: Streamlit dashboard showing real-time counters, category share pie charts, and frequency timelines.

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
