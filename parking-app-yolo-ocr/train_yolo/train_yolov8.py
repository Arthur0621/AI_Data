from ultralytics import YOLO
import os

if __name__ == '__main__':
    # Clear any cached models
    if os.path.exists('yolo11n.pt'):
        os.remove('yolo11n.pt')
        
    # Train with explicit settings
    model = YOLO('yolov8m.pt')
    model.train(
        data=r'D:\Code\DoAnLienNganh\Dataset\license plate recognition.v2-datafinal.yolov8\data.yaml',
        epochs=50,
        imgsz=640,
        batch=16,
        device=0,
        workers=4,
        patience=20,
        verbose=True  # For detailed logs
    )