import streamlit as st
import numpy as np
from PIL import Image
import io
import tempfile
from collections import Counter
from streamlit_webrtc import webrtc_streamer, VideoProcessorBase
import av
import cv2
from ultralytics import YOLO

st.set_page_config(page_title="DeepSight", page_icon="🔍", layout="wide")

st.title("🔍 DeepSight")
st.caption("AI object detection dashboard built on Ultralytics YOLO")

st.sidebar.header("Settings")
model_choice = st.sidebar.selectbox("Model", ["yolo11n.pt", "yolo11s.pt"], index=0)
conf_threshold = st.sidebar.slider("Confidence Threshold", 0.1, 0.9, 0.25, 0.05)

tab1, tab2, tab3, tab4 = st.tabs(["Image Detection", "Video Detection", "Analytics", "Live Detection"])

class LiveYOLOProcessor(VideoProcessorBase):
    def __init__(self):
        self.model = YOLO("yolo11n.pt")

    def recv(self, frame):
        img = frame.to_ndarray(format="bgr24")
        results = self.model(img, conf=0.25)
        annotated = results[0].plot()
        return av.VideoFrame.from_ndarray(annotated, format="bgr24")

with tab1:
    st.subheader("Upload Image")
    uploaded_file = st.file_uploader("Choose an image", type=["jpg", "jpeg", "png"], key="img")

    if uploaded_file is not None:
        image = Image.open(uploaded_file).convert("RGB")
        image_np = np.array(image)

        if st.button("Run Detection"):
            from detector import detect_image
            annotated, detections = detect_image(image_np, model_choice, conf_threshold)
            st.session_state["annotated"] = annotated
            st.session_state["detections"] = detections

    if "annotated" in st.session_state:
        st.image(st.session_state["annotated"], caption="Detection Result", use_container_width=True)

with tab2:
    st.subheader("Upload Video")
    video_file = st.file_uploader("Choose a video", type=["mp4", "avi", "mov"], key="vid")

    if video_file is not None and st.button("Process Video"):
        from detector import detect_video
        tfile = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4")
        tfile.write(video_file.read())
        frames, detections = detect_video(tfile.name, model_choice, conf_threshold)
        st.session_state["video_detections"] = detections

        st.success(f"Processed video with {len(detections)} detections.")
        if frames:
            cols = st.columns(min(3, len(frames)))
            step = max(1, len(frames) // 3)
            for i, col in enumerate(cols):
                idx = i * step
                if idx < len(frames):
                    col.image(frames[idx], caption=f"Frame {idx}", use_container_width=True)

with tab3:
    st.subheader("Analytics")
    detections_to_analyze = st.session_state.get("video_detections", st.session_state.get("detections", []))
    if detections_to_analyze:
        from analytics import plot_object_counts, plot_confidence_dist
        import pandas as pd

        fig1 = plot_object_counts(detections_to_analyze)
        if fig1:
            st.plotly_chart(fig1, use_container_width=True)

        fig2 = plot_confidence_dist(detections_to_analyze)
        if fig2:
            st.plotly_chart(fig2, use_container_width=True)
    else:
        st.info("Run image or video detection first.")

with tab4:
    st.subheader("Live Webcam Detection")
    st.write("Click START to open your webcam and run live YOLO detection.")
    webrtc_streamer(
        key="live-detection",
        video_processor_factory=LiveYOLOProcessor,
        media_stream_constraints={"video": True, "audio": False},
        async_processing=True,
    )