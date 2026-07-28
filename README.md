<div align="center">
  <p>
    <a href="https://github.com/priyadarsana/DeepSight" target="_blank">
      <img width="100%" src="https://raw.githubusercontent.com/ultralytics/assets/main/yolov8/banner-yolov8.png" alt="DeepSight banner"></a>
  </p>

<div>
    <a href="https://github.com/priyadarsana/DeepSight"><img src="https://img.shields.io/badge/DeepSight-Object%20Detection-blue" alt="DeepSight"></a>
    <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.10%2B-blue" alt="Python"></a>
    <a href="https://streamlit.io/"><img src="https://img.shields.io/badge/Streamlit-Dashboard-red" alt="Streamlit"></a>
    <a href="https://github.com/ultralytics/ultralytics"><img src="https://img.shields.io/badge/Powered%20By-Ultralytics%20YOLO-green" alt="Ultralytics YOLO"></a>
</div>
</div>

<br>

**DeepSight** is a real-time object detection dashboard built with **Ultralytics YOLO**, **Streamlit**, and **OpenCV**. It supports image detection, video detection, live webcam inference, and analytics in a clean browser-based interface.

Find detailed documentation in the [Ultralytics Docs](https://docs.ultralytics.com/). DeepSight is a custom project built on top of Ultralytics YOLO for demonstrating practical AI and computer vision workflows.

---

## 📄 Documentation

See below for quickstart installation and usage examples.

<details open>
<summary>Install</summary>

Install the dependencies in a Python environment with PyTorch and Ultralytics.

```bash
pip install ultralytics streamlit streamlit-webrtc av plotly opencv-python pillow numpy
```

If you are using the local source setup:

```bash
pip install -e .
```

</details>

<details open>
<summary>Usage</summary>

### Run the dashboard

```bash
python -m streamlit run app.py
```

### Image Detection

Upload an image in the dashboard and run YOLO inference to view annotated predictions.

### Video Detection

Upload a video file and process frame-based object detection.

### Live Webcam Detection

Open the **Live Detection** tab and start your camera for real-time inference.

### Analytics

View detection summaries, confidence distributions, and object counts.

</details>

---

## ✨ Features

DeepSight currently supports:

- Image object detection
- Video object detection
- Live webcam detection
- Detection analytics
- Downloadable annotated output
- Dashboard-based interaction

---

## 🧩 Project Modules

| File           | Purpose                              |
| -------------- | ------------------------------------ |
| `app.py`       | Streamlit dashboard and UI           |
| `detector.py`  | YOLO inference for images and videos |
| `analytics.py` | Charts and detection summaries       |
| `alert.py`     | Email alert support                  |

---

## 🚀 Future Improvements

- Object tracking
- Pose estimation
- Segmentation mode
- Real-time alert triggers
- Detection history logging
- Model comparison inside the dashboard

---

## ## 📜 License

DeepSight is built on top of Ultralytics YOLO. Please review the original Ultralytics license before using this project commercially.

## 📞 Contact

For project questions, GitHub issues, or improvements, please use the repository issue tracker.

---

<div align="center">
  <a href="https://github.com/priyadarsana/DeepSight">GitHub</a> •
  <a href="https://www.linkedin.com/">LinkedIn</a> •
  <a href="https://twitter.com/">X</a>
</div>
