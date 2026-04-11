#executado no google colab por uso de CPU

from ultralytics import YOLO

model = YOLO("yolo11s.pt")

model.train(
    data="/content/drive/MyDrive/dataset/data.yaml",
    epochs=150,
    imgsz=640,
    mosaic=1.0,
    scale=0.5,
    shear=0.1,
    hsv_s=0.2,
    hsv_v=0.2,

    patience=30
)