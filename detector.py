import cv2

from ultralytics import YOLO

model = None


def load_model(model_name="yolo11n.pt"):
    global model
    model = YOLO(model_name)
    return model


def detect_image(image, model_name="yolo11n.pt", conf=0.25):
    global model
    if model is None:
        load_model(model_name)

    results = model(image, conf=conf)
    annotated = results[0].plot()
    annotated_rgb = cv2.cvtColor(annotated, cv2.COLOR_BGR2RGB)

    detections = []
    for box in results[0].boxes:
        cls_id = int(box.cls[0])
        label = model.names[cls_id]
        confidence = float(box.conf[0])
        detections.append({"label": label, "confidence": round(confidence, 2)})

    return annotated_rgb, detections


def detect_video(video_path, model_name="yolo11n.pt", conf=0.25):
    global model
    if model is None:
        load_model(model_name)

    results = model(video_path, conf=conf, stream=True)
    all_detections = []
    frames = []

    for r in results:
        frame = r.plot()
        frames.append(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))

        for box in r.boxes:
            cls_id = int(box.cls[0])
            label = model.names[cls_id]
            confidence = float(box.conf[0])
            all_detections.append({"label": label, "confidence": round(confidence, 2)})

    return frames, all_detections
