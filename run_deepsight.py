from ultralytics import YOLO

model = YOLO("yolo11n.pt")

# Detect on image
results = model("https://ultralytics.com/images/bus.jpg")
results[0].show()
results[0].save(filename="deepsight_result.jpg")

print("✅ DeepSight detection saved as deepsight_result.jpg")
