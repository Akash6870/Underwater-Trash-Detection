# from ultralytics import YOLO
# import os
# import cv2
#
# # ============================================
# # CONFIGURATION
# # ============================================
#
# MODEL_PATH = r"C:\Main\Garbage_collector\myapp\core\best.pt"
# IMAGE_PATH = r"c:\Users\akash\Downloads\Trash detection in water.v2i.yolov8\test\images\uwg_g-1034_jpg.rf.71c8d803a85a67ec1a06f893f8b2e2df.jpg"
#
# CLASS_NAMES = {
#     0: "plastic",
#     1: "metal",
#     2: "glass",
#     3: "paper",
#     4: "rubber",
#     5: "cloth",
#     6: "other"
# }
#
# # ============================================
# # CHECK PATHS
# # ============================================
#
# if not os.path.exists(MODEL_PATH):
#     raise FileNotFoundError(f"Model not found: {MODEL_PATH}")
#
# if not os.path.exists(IMAGE_PATH):
#     raise FileNotFoundError(f"Image not found: {IMAGE_PATH}")
#
# # ============================================
# # LOAD MODEL
# # ============================================
#
# model = YOLO(MODEL_PATH)
#
# # ============================================
# # RUN PREDICTION
# # ============================================
#
# results = model(IMAGE_PATH, conf=0.4)
#
# # ============================================
# # DRAW RESULTS USING OPENCV
# # ============================================
#
# img = cv2.imread(IMAGE_PATH)
#
# for box in results[0].boxes:
#     # Get box data
#     x1, y1, x2, y2 = map(int, box.xyxy[0])
#     conf = float(box.conf[0])
#     cls = int(box.cls[0])
#
#     label = f"{model.names[cls]} {conf:.2f}"
#
#     # Draw rectangle
#     cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2)
#
#     # Draw label
#     cv2.putText(
#         img,
#         label,
#         (x1, y1 - 10),
#         cv2.FONT_HERSHEY_SIMPLEX,
#         0.6,
#         (0, 255, 0),
#         2
#     )
#
# # ============================================
# # SHOW IMAGE
# # ============================================
#
# cv2.imshow("Detection", img)
# cv2.waitKey(0)
# cv2.destroyAllWindows()







# ===================================================================================
from ultralytics import YOLO
import os
import cv2
import uuid

# ============================================
# MODEL PATH
# ============================================
MODEL_PATH = r"D:\project\Garbage_collector\myapp\core\best.pt"


# ============================================
# MAIN FUNCTION
# ============================================
def run_detection(image_path, output_dir, conf=0.4):

    # ---------- Check paths ----------
    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError(f"Model not found: {MODEL_PATH}")

    if not os.path.exists(image_path):
        raise FileNotFoundError(f"Image not found: {image_path}")

    # ---------- Load model ----------
    model = YOLO(MODEL_PATH)

    # ---------- Run prediction ----------
    results = model(image_path, conf=conf)

    # ---------- Read image ----------
    img = cv2.imread(image_path)
    if img is None:
        raise ValueError("Error loading image")

    detections = []

    # ---------- Draw detections ----------
    for box in results[0].boxes:
        x1, y1, x2, y2 = map(int, box.xyxy[0])
        conf_score = float(box.conf[0])
        cls = int(box.cls[0])

        class_name = model.names[cls]
        label = f"{class_name} {conf_score:.2f}"
        detections.append(label)

        # Bounding box
        cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2)

        # Label background
        font_scale = 0.4          # reduced from 0.7
        font_thickness = 1        # reduced from 2
        (tw, th), _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, font_scale, font_thickness)
        cv2.rectangle(img, (x1, y1 - th - 8), (x1 + tw + 4, y1), (0, 255, 0), -1)

        # Label text
        cv2.putText(img, label, (x1 + 2, y1 - 4),
                    cv2.FONT_HERSHEY_SIMPLEX, font_scale, (0, 0, 0), font_thickness)

    # ---------- Detection result ----------
    detected = len(detections) > 0
    result_label = ", ".join(detections) if detected else "No waste detected"

    # ---------- Save output image ----------
    os.makedirs(output_dir, exist_ok=True)
    out_filename = f"detected_{uuid.uuid4().hex[:8]}.jpg"
    out_path = os.path.join(output_dir, out_filename)
    cv2.imwrite(out_path, img)

    # ============================================
    # MEDIUM DISPLAY SIZE (FIXED)
    # ============================================

    MAX_WIDTH = 800
    MAX_HEIGHT = 600

    img_h, img_w = img.shape[:2]

    scale = min(MAX_WIDTH / img_w, MAX_HEIGHT / img_h)

    display_w = int(img_w * scale)
    display_h = int(img_h * scale)

    img_display = cv2.resize(img, (display_w, display_h))

    # ---------- Show image ----------
    cv2.namedWindow("Underwater Waste Detection", cv2.WINDOW_NORMAL)
    cv2.resizeWindow("Underwater Waste Detection", display_w, display_h)
    cv2.imshow("Underwater Waste Detection", img_display)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    return detected, result_label, out_filename

